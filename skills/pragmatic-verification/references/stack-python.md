# Python tooling

Read when the stack at hand is Python. The repository's existing tools win. These are defaults
for a role that nothing fills yet.

| Role | Common choice | Notes |
|---|---|---|
| Runner and case tables | pytest, `pytest.mark.parametrize` | Parametrize with lists, not sets: parallel workers need the same collection order |
| Property-based | Hypothesis | Build related values with composite strategies. Try `RuleBasedStateMachine` for histories, `@precondition` for applicable actions and `@invariant` for checks between steps. |
| HTTP stubbing | `respx` for httpx, `responses` for requests, or a local stub server | Make unmatched requests fail |
| Real database and services | Testcontainers, or services the repository already provides | Apply the real migrations; a schema or database per worker |
| Time | An injected clock; `time-machine` or `freezegun` when injection is not possible | Pin a non-UTC zone when the zone matters |
| Async | `pytest-asyncio` or anyio | Wait on an `asyncio.Event`, not on `sleep`; do not define a custom event-loop fixture |
| Parallel and order | `pytest-xdist`, `pytest-randomly` | Session fixtures run once per worker; group contended resources. See "Speed" below |
| API contract | Schemathesis for OpenAPI, `pact-python` | Schema conformance is not behaviour |
| Browser | Playwright for Python | See `ui-automation.md` |
| Sensitivity probe | mutmut or cosmic-ray, scoped to the changed modules | Check how the tool reports survivors; see below |
| Coverage per test, for a Thanos pass | coverage.py contexts: `pytest --cov-context=test` with pytest-cov | Set `COVERAGE_CORE=ctrace`: the `sysmon` core, the default on recent Python, credits a line to the first test only and warns `no-sysmon-context`. Then `suite_overlap.py import coverage-py` |

## Traps

- **Vacuous assertions:** `assert all(check(x) for x in items)` and `for x in items: assert …`
  pass on an empty `items`. Assert `items` first.
- **Environment leaks:** `monkeypatch.setenv` is undone after the test. A direct write to
  `os.environ` in production code is not. Wrap it with `mock.patch.dict(os.environ)`.
- **Parallelism hides leaks.** Workers isolate modules from each other, so a leak may appear only
  in a serial run. Run suspects with `-p no:xdist` and in random order.
- **Hypothesis replay.** The local example database can lose entries across changes. Use
  `@example` for a lasting input regression or a direct test for a particular history.
  Choose repeatable or varied exploration to suit the run. Investigate slow generation and
  excessive filtering before relaxing a deadline or suppressing a health check.
- **Property that restates the code:** ask whether a function returning `[]` or `None` would pass.
- **Validation path:** validate test payloads the way production does. Parsing JSON text directly
  into a model and validating an already parsed dict can differ in strictness.
- **Mutation tools:** an exit status of 0 may not mean "no survivors", and decorated functions may
  produce no mutants at all. Zero mutants is not a pass. Read the counts.
- **Skips:** a suite that reports only skips is green and verified nothing. An optional plugin or
  marker that silently disables a group of tests needs a check that the group ran.
- **Type checks:** mypy or pyright confirm types, not business rules.

## Speed

General method: `faster-checks.md`. Numbers are single runs from one repository.

- **Use the cores.** Plain pytest keeps one core busy. For tests of very different length try
  `-n auto --dist worksteal`: on two cores one half of a suite took 14:21 serially, 11:58 with
  `loadfile` and 9:17 with `worksteal`. It ignores `xdist_group` and scatters the tests of a module, so
  contended resources need `loadgroup` and costly module fixtures `loadfile`. In a container with a CPU
  quota give a number: `auto` may see the cores of the host. A trial needs no change to the lock file:
  `uv run --locked --with pytest-xdist pytest -n auto`.
- **Prove that everything ran.** With xdist 3.9.0, workers that died while importing left "no tests
  ran" and exit code 0. In the controller fail when a worker goes down (`pytest_testnodedown` with
  an error), when nothing was collected, or when a collected test did not report
  (`pytest_xdist_node_collection_finished`, `pytest_runtest_logreport`). Comparing counts alone
  misses a crash before collection: zero equals zero. Count a test as reported after its teardown,
  mark the hooks `optionalhook=True`, and skip the guard without xdist. Kill a worker during import
  and in the middle of a run.
- **Plugins under workers.** Every worker runs the hooks, so report files overwrite each other. The
  controller merges collection skips from one location, so an unexpected skip can disappear. Try
  each custom plugin with `-n 2`.
- **State outside the process:** compiled tools, fixed `/tmp` paths, a reused virtual environment,
  the user profile of a program such as LibreOffice
  (`-env:UserInstallation=file:///<tmp_path>/profile`). Give each test its own, or build once behind
  a file lock that readers respect too. Clear the old output under the lock, or build aside and swap it
  in, so that a failed build cannot look current.
- **Costly pure input:** `functools.cache` plus a `deepcopy` for each caller. The cache is per worker.
- **Scripts:** `runpy.run_path(…, run_name="__main__")` replaces a child process when only output
  and exit code matter. Patch arguments, environment, working directory and streams, catch
  `SystemExit`, and remove the script's own modules from `sys.modules`. Keep real processes for
  isolation flags, signals, time limits and missing packages. The gain is modest.
- **Polling servers:** `serve_forever()` notices a shutdown every 0.5 s. Pass a shorter
  `poll_interval` in tests.
- **Native threads:** when workers fill the cores, set `OMP_NUM_THREADS`, `OMP_THREAD_LIMIT` and the
  BLAS limit to 1 for them and their child processes.
- **Complexity checks:** bound `time.process_time()` instead of wall time. It ignores child
  processes, databases and waiting, so a regression there passes, and it adds up all threads. Counting
  operations is better when the code allows it. Keep an outer timeout.
