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
| Static | `tsc --noEmit`, ESLint | A type check is not a behaviour test |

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
