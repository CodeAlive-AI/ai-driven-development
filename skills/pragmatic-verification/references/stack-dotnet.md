# .NET tooling

Read when the stack at hand is C# or another .NET language. The repository's existing tools win.
These are defaults for a role that nothing fills yet.

| Role | Common choice | Notes |
|---|---|---|
| Runner and case tables | xUnit `[Theory]` with `[InlineData]`, or NUnit | Use the one already configured |
| Doubles | NSubstitute, Moq | At unmanaged boundaries only |
| In-process host | `WebApplicationFactory` | Real routing, model binding, filters and serialization |
| Real database and services | Testcontainers for .NET | The real provider, not the EF Core in-memory provider, for relational behaviour |
| Data reset | Respawn, or unique data per test | Cheaper than a container per test |
| HTTP stubbing | WireMock.Net, or a stub `HttpMessageHandler` | Fail on unmatched requests |
| Time | `TimeProvider` with a fake provider | No `DateTime.Now` in domain code |
| Property-based | FsCheck, CsCheck | Constrain generators |
| Snapshots | Verify | Small and reviewed |
| UI | Playwright for .NET; bUnit for Blazor components | See `ui-automation.md` |
| API contract | PactNet | Needs provider verification to mean anything |
| Sensitivity probe | Stryker.NET with diff scoping | Read survivors; do not chase a percentage |
| Kills per test, for a Thanos pass | Stryker.NET with `disable-bail` and the JSON reporter | Without it a mutant's run stops at the first failing test. Check that the report lists the tests per mutant before `suite_overlap.py import mutation-report` |

## Traps

- **In-memory database:** the in-memory provider and SQLite do not reproduce the constraints,
  transactions, collation or SQL translation of the production engine.
- **Change tracker:** read the result through a new context instance, or the assertion is served
  from tracked entities.
- **`async void`:** an exception in an `async void` test or handler is not observed by the
  runner. Return `Task`.
- **Waiting:** no `Task.Delay` as synchronization. Await the completion signal, or poll a
  condition with a timeout.
- **Vacuous assertions:** `All(…)` on an empty sequence is `true`, and a `foreach` with assertions
  checks nothing on an empty collection.
- **Shared fixtures:** class and collection fixtures share state across tests. Data created there
  needs unique keys, and tests must not rely on order.
- **Over-mocked handlers:** a handler test in which every collaborator is a substitute proves only
  that the substitutes were called. Run the handler through the in-process host with a real
  database.
- **Skipped tests:** `Skip = "…"` leaves a green run. Check the counts of run and skipped tests.
- **Stale binaries:** `--no-build` and "use the published tool if it exists" can test last week's
  code. Compare with every input, including linked files outside the project folder.
- **Published form:** trimmed and Native AOT builds can fail where JIT tests pass. One binary printed
  `{}` and exited with 0. Test the published output and assert its content.

## Speed

General method: `faster-checks.md`. Numbers are from one repository. Results marked * come from a
238-test subset of an unfinished study; its full suite still failed in parallel, so treat them as
things to try.

- **Look for what forbids parallelism:** `DisableTestParallelization` and collection attributes. In
  xUnit, v3 included, a class is by default one collection and runs serially, so a giant class is the
  floor. Split it, or try the mode of recent v3 versions that runs all tests in parallel once they share
  no state.
- **Profile before changing the framework.** When a test takes hundreds of milliseconds, framework
  overhead is noise. Look at processor time, garbage collection pauses and the product code under
  test. A forced full collection in product code cost about a fifth of the run*.
- **Host settings:** for tests that allocate a lot, try `ServerGarbageCollection` in the test
  project and `DOTNET_TieredPGO=0` for short runs. Together with parallel execution, a cached
  fixture and the fix above, 68 s became 27 s*. They differ from production, so keep memory-limit
  tests out. Server collection keeps a heap per core: watch memory when several test processes run
  at once. Read the settings back: a misspelled variable is ignored.
- **Parallel builds share `obj` and `bin`.** Build once, then `dotnet test --no-build` in the same
  step, with the same configuration and framework and a results folder per process. Or put one lock
  around every builder.
- **Foreign native files:** packages can copy libraries for every platform, and their debug symbols,
  into `bin`. Removing both from build output took 38 projects from 10.9 to 0.8 GB and a clean build
  from 132 to 95 s. Leave publish output unchanged and compare it.
- **Build servers outlive the job** and may keep its lock or slot. On shared machines use
  `--disable-build-servers`.
- **Zero tests:** a filter that matches nothing can look like success. Assert the executed count.

When the `unit-testing-principles` skill is installed, it carries detailed C# examples for unit
and integration tests.
