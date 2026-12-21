# Go tooling

Read when the stack at hand is Go. The repository's existing tools win. These are defaults for a
role that nothing fills yet.

| Role | Common choice | Notes |
|---|---|---|
| Runner and case tables | `testing` with table-driven subtests via `t.Run` | An assertion library is optional |
| Doubles | Small interfaces defined by the consumer, hand-written fakes | At external boundaries only |
| HTTP | `net/http/httptest` | Real handlers, a real client, no network |
| Real database and services | testcontainers-go, or services the repository provides | Real migrations, isolated data |
| Files and environment | `t.TempDir()`, `t.Setenv` | `t.Setenv` cannot be combined with `t.Parallel` |
| Concurrency | The race detector, `testing/synctest`, channel or `sync.WaitGroup` barriers | Instead of `time.Sleep` |
| Fuzzing and properties | Native fuzzing, `rapid` | `go test` runs the seed corpus. Use `go test -fuzz` to search for new inputs. Keep useful minimised failures in `testdata/fuzz` for regression coverage. |
| Golden files | A small file with an `-update` flag | Review every update of the file |
| Sensitivity probe | A mutation tool scoped to the changed packages, or a manual break | Read survivors |
| Coverage per test, for a Thanos pass | Compile once per package: `go test -c -cover -coverpkg=./... -o pkg.test ./pkg`. Then, from the package directory, per test or subtest: `pkg.test -test.run '^TestX$/^row$' -test.coverprofile=TestX/row.out` | Then `suite_overlap.py import go-cover-dir`: the path under the directory is the test id. Take the names from a `go test -json` run, with regex characters escaped. A subtest name does not always survive as a path. One that holds `//` or `..` lands at another path and comes back as `not-in-cover` plus a `not-in-run` record; one longer than a file name may be writes no profile and is `not-in-cover`. Both are unknown. A test behind a build tag does not run here: off on this platform, not dead |
| Coverage per case of a separate binary, for a Thanos pass | A test that runs the handler or the command in its own process is recorded like any test. For a binary the tests start: `go build -cover -covermode=atomic -coverpkg=./...`, and a test-only hook that, after each case, calls `coverage.WriteMetaDir(dir)`, `coverage.WriteCountersDir(dir)` and `coverage.ClearCounters()` from `runtime/coverage`, with a directory of that case's own. Then `go tool covdata textfmt -i=<dir> -o=<case>.out` | The units are named as in a `go test` profile, so both meet in one matrix. `textfmt` merges every counter file in a directory, hence one directory per case. Before the first case call `coverage.ClearCounters()` alone, or the hook with a directory to throw away: the start-up counts otherwise land in the first case. Without a hook the counters are written once, when the program exits, and not at all when it crashes: restart the binary per case with its own `GOCOVERDIR`, or report the remainder as not measured |

## Useful flags

| Flag | Use |
|---|---|
| `-race` | Data races in the code the tests exercise |
| `-shuffle=on` | Dependence on test order |
| `-count=1` | A fresh run that bypasses the test cache |
| `-run` with `-count=N` | Repeating a suspect to study a flake |

## Traps

- **Cached results:** `go test` reports cached passes. A cached pass is not a run on the current
  environment. Use `-count=1` when the environment or an external dependency matters.
- **Build tags:** tests behind a build tag that the pipeline never selects verify nothing and stay
  green. Confirm that the tagged suite ran.
- **Parallel subtests:** `t.Parallel` with shared state or a captured loop variable in older
  language versions gives order-dependent results.
- **Goroutine failures:** `t.Fatal` from another goroutine does not stop the test correctly.
  Report through a channel and assert in the test goroutine.
- **Ignored errors:** a test helper that drops an `err` hides the failure. Fail on it.
- **Vacuous loops:** a `for` over an empty slice with assertions inside checks nothing. Assert the
  length first.
- **Interface for mocking only:** an interface added to the producer package only to mock it
  changes the design for the test's sake. Define it where it is consumed, and only at a real
  boundary.
- **Race detector scope:** `-race` finds races on the paths that ran. It does not prove their
  absence elsewhere.
