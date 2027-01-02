# TypeScript and JavaScript tooling

Read when the stack at hand is TypeScript or JavaScript, in the browser or on Node. The
repository's existing tools win. These are defaults for a role that nothing fills yet.

| Role | Common choice | Notes |
|---|---|---|
| Runner and case tables | Vitest or Jest, `test.each` | Use the one already configured |
| Component tests | Testing Library | `getByRole` first; `userEvent`, not `fireEvent`, for typing |
| Network stubbing | MSW | Set `onUnhandledRequest: 'error'`; model multi-stage lifecycles |
| Property-based | fast-check | Build related values together. Use `fc.commands` for histories and `fc.scheduler` for controlled asynchronous work. |
| Browser and e2e | Playwright | Role locators and auto-retrying assertions; see `ui-automation.md` |
| Real database and services | Testcontainers for Node, or services the repository provides | Real migrations, isolated data |
| Time | Fake timers of the runner, an injected clock | Set `TZ` before the process starts: Node caches the zone |
| API contract | Pact JS, OpenAPI validation | Message compatibility is not behaviour |
| Sensitivity probe | StrykerJS scoped with `--mutate` to changed files | Run only related tests per mutant, or it runs the whole suite each time |
| Kills per test, for a Thanos pass | StrykerJS with `coverageAnalysis: perTest`, `disableBail` and the JSON reporter | Without `disableBail` a mutant's run stops at the first failing test. `perTest` records which tests cover a mutant, not which code a test runs. Then `suite_overlap.py import mutation-report` |
| Coverage per test file, for a Thanos pass | One test file alone with the `lcov` coverage reporter, one tracefile per file | Then `suite_overlap.py import lcov-dir`. The sets are per file: they compare files, never cases or rows. Without a recorder per case, report coverage per case as not measured |
| Coverage per case of a Node server, for a Thanos pass | Start the server with `NODE_V8_COVERAGE=<dir>` and call `v8.takeCoverage()` from a test-only hook after each case, and once before the first | Each call writes one report and resets the counters, and the process writes one more when it exits. The first report is start-up and the last is what ran after the last case: discard both. The rest are one per case, in the order written. They are V8's JSON: convert each with the reporter the project uses for V8 coverage, and check that it names files as the unit run does, source maps included. A lower suite recorded per file is enough as the level below, and so is its whole run, given to `--suite-cover` |
| Static | `tsc --noEmit`, ESLint | A type check is not a behaviour test. A type-aware linter may report compiler errors in the same pass; see "Speed" below |

## Traps

- **Generated versus executed.** `fc.statistics` on an arbitrary helps inspect inputs. For a
  stateful test, also inspect the commands that passed their guards and ran. For replay, keep
  `seed` and `path` for `fc.assert` plus the reported `replayPath` for `fc.commands`.
- **Order of effects.** The scheduler's `scheduleFunction` starts the wrapped call immediately
  and controls when its promise resolves. To vary when a write starts, control the call itself.
- **Vacuous assertions:** `[].every(…)` is `true`, and `items.forEach(i => expect(…))` asserts
  nothing on an empty array. Assert the length first.
- **Floating promises:** an unawaited `expect(promise).resolves…` passes before it runs. Await it,
  enable the `no-floating-promises` lint rule, or use `expect.assertions(n)`.
- **Swallowed errors:** a rejected promise or a throwing handler can be hidden by polling. Await a
  settled state and assert that no unhandled error was captured.
- **Simulated DOM limits:** jsdom and similar environments have no layout, no real focus movement
  and no computed colours. Move a check to a real browser when the risk is layout, focus,
  scrolling or contrast.
- **Typing:** in Playwright use `pressSequentially` when input handling is the risk, and `fill`
  for paste, autofill and native pickers.
- **Waiting:** no `waitForTimeout` and no `networkidle` as a business signal. Wait for the element
  or the state that shows the outcome.
- **Label matching:** when one label is a prefix of another, match exactly.
- **Stub fidelity:** a handler that returns the final status on the first request hides a missing
  polling loop. Give it the pending states.
- **Retries:** a test that passes on retry is flaky. Keep a trace of the first failure.
- **Mocked modules:** mocking the module under test, or its immediate collaborators inside the
  same feature, leaves a test in which only mocks run.
- **Vitest 5:** the Duration breakdown and its hints show where time goes, and `vitest doctor`
  measures other pools and settings on the suite itself. For jsdom, `threads` is usually cheaper
  than `forks` with the same isolation; after changing the pool, confirm that guard setup files
  and `execArgv` still take effect in the worker. The transformed-module cache on disk is on by
  default: a plugin whose output depends on environment variables (coverage, instrumentation)
  needs its own cache key, and a disposable tree such as an exported commit should turn the cache
  off (`VITEST_FS_MODULE_CACHE=false`) or it grows without bound. `--repeats=N` reproduces a
  suspected flake and is never a way to pass. `--lastFailed` and `--sinceLastRun` shorten a local
  loop in one checkout: the first `--sinceLastRun` run covers its whole scope, and files a test
  reads through `fs` are not tracked, so neither replaces a gate's own selection.
- **Snapshots:** large component snapshots pin markup nobody promised. Keep them small, or assert
  the roles and the text.
- **Runtime:** run the tests on the runtime production uses, and its version. Code green on Node
  broke dates on Bun. The same runtime can differ between
  systems too, for instance in locale data. If it is missing, report "not checked" and do not fall back.

## Speed

General method: `faster-checks.md`. Numbers are single runs from one repository.

- **A file is the unit of parallelism** for workers and shards. `test.concurrent` only overlaps waiting
  inside one worker. Split a file that dwarfs the rest. `--shard` gives each
  shard an equal number of files, not equal time. To balance by recorded seconds supply a custom
  `sequence.sequencer` ([an example](https://github.com/pingdotgg/t3code/blob/main/apps/server/src/testUtils/weightedShardSequencer.ts)).
- **Workers:** set `maxWorkers` from a measurement of time and memory. On a large machine one Vitest
  process may flatten early. Compare it with several processes that each take a shard.
- **Database files:** migrate once in global setup, dump a snapshot, and let each file open a copy.
  Publish the snapshot by writing a temporary file and renaming it. Six PGlite files went from 28 to
  16 s. PGlite keeps the SQL dialect but has one session, so locks, races and a running
  application need a server.
- **Cleaning PostgreSQL:** `TRUNCATE … CASCADE` creates new files for every table and index it
  reaches. Deleting only from non-empty tables took a cleanup from 575 to 218 ms. Read the table
  list from the catalogue, but test emptiness with `EXISTS`: row statistics lag and would leave data
  behind. `DELETE` also differs from `TRUNCATE`: it fires delete triggers, obeys row-level security,
  so clean up as a role that sees every row, and does not wait for open readers, so look for
  forgotten transactions or take the lock yourself. Order by foreign keys. Restart sequences of
  empty tables too: a rolled-back insert moves them. Keep the lock order and set a lock timeout.
  Large tables still favour `TRUNCATE`. Recording the tables a test wrote to and truncating only
  those keeps most of its guarantees, and is the simpler choice where `CASCADE` does not pull in the
  rest.
- **Async waits:** the 1 s default of Testing Library measures the load of the machine. Set
  `asyncUtilTimeout` once for the tier, below the test limit, and add a test that fails if the
  setting stops applying.
- **Types in the lint pass:** if the linter already builds types, let it report compiler errors and
  drop the separate pass. Plant type errors to prove it, and check the files the linter ignores.
- **Generated histories:** run fewer in the gate with the same seed and assert that the key actions
  happened. Keep the full search elsewhere.
- **Second runner:** compare the file list, global setup, default time limits, mocks and guards
  before trusting it. One pilot was faster on a laptop and was still removed: it cost a full
  extra pass and never met its own condition for replacing the first.
