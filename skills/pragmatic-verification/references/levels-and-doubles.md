# Levels and test doubles: where to check and what must be real

Read when deciding between unit, integration, contract and e2e, when about to mock something,
when testing a database, concurrency, a migration or an external service, or when an existing
test could run at a cheaper level.

## Contents

- [Vocabulary](#vocabulary)
- [Selection algorithm](#selection-algorithm)
- [Level and scenario source are separate choices](#level-and-scenario-source-are-separate-choices)
- [Checks that are not tests](#checks-that-are-not-tests)
- [Test doubles: purpose first](#test-doubles-purpose-first)
- [Defaults and the gap each double leaves](#defaults-and-the-gap-each-double-leaves)
- [Fidelity of a significant fake](#fidelity-of-a-significant-fake)
- [Database](#database)
- [Concurrency and idempotency](#concurrency-and-idempotency)
- [Migrations](#migrations)
- [External services and contracts](#external-services-and-contracts)
- [Moving an existing test to a cheaper level](#moving-an-existing-test-to-a-cheaper-level)
- [Worked example: autosave](#worked-example-autosave)

## Vocabulary

- **Unit:** a small coherent behaviour, usually in one process and without real external
  infrastructure. The unit may be a group of objects. Several classes do not make it an
  integration test.
- **Component:** a module or UI component as a whole behind a stated boundary.
- **Integration:** a chosen boundary between components, or the application with infrastructure:
  database, HTTP, file system, transport.
- **Contract:** compatibility of two interacting sides.
- **E2E:** a chosen working route through the whole system.

The names overlap. A browser test of one component is not e2e, and an e2e route may start at the
API. For a wide test, state where it starts, where it ends and which dependencies are substituted.
Use the repository's own vocabulary where it differs.

## Selection algorithm

1. State the contract violation: a wrong value, a lost record, wrong access, a repeated effect,
   input that does not work.
2. Identify the mechanism. Does it need SQL, browser layout, the OS, the network, several
   processes, real serialization?
3. Choose the smallest environment that keeps that mechanism. Removing the boundary the defect
   lives in makes the test cheaper and meaningless.
4. Check that the result is observable there. If not, move the observation point or go up a level.
5. Add a whole-chain check only for the remaining risk that the parts are wired wrongly. Do not
   repeat the combinations of a domain rule on it.

Going up a level is justified by a new observable mechanism: a real transaction, routing,
configuration, browser behaviour.

## Level and scenario source are separate choices

Where a check executes and how its scenarios are chosen are independent. The level is the
smallest boundary that keeps the failure mechanism. The scenario source is a concrete example,
generated inputs, stateful commands, a controlled schedule or a separate model. Decide the level
first.

- A generator does not make up for a missing real dependency. A thousand generated inputs
  against an in-memory fake say nothing about the database's constraints.
- A scheduler controls only what is wired to it. fast-check's scheduler, for example, decides
  when a wrapped promise resolves, while the wrapped call itself starts at once, so it does not
  order the side effects that the call begins.
- A model explores orders of the events it was given. A step the model fused into one action
  cannot be interrupted in it, whatever the code does.

## Checks that are not tests

| Risk | Fitting evidence |
|---|---|
| Types, dependencies, build, packaging | Type check, the relevant lint, a real build and a launch of the package |
| Access and confidentiality | Analysis of trust boundaries and negative checks at the server boundary |
| Speed or resource use | Measurement on representative data and load against a stated budget |
| Usability and accessibility | Completing the user goal; input, errors and the relevant assistive technology |
| Recovery and operations | A failure scenario, state recovery, diagnostics that are actually useful |

A type check does not confirm a business rule. A clean build does not confirm a user goal. Do not
have a model re-interpret what a deterministic tool already checks reliably.

## Test doubles: purpose first

A **stub** supplies inputs or answers. A **spy** records interactions. A **mock** verifies
expected interactions. A **fake** is a simplified working implementation. The purpose of the
check matters more than the name of the library.

- **Assert a call only when the call is the promise.** "After confirmation, notify the recipient"
  can be checked at the delivery boundary. "Call the internal helper exactly once" pins the
  internals, unless there is a contract on cost, idempotency, performance or resources.
- **Requests are not effects.** Two network calls with one idempotency key may be a valid retry
  that produces one charge. Assert the business effect on the boundary where it is visible.
- **Managed or unmanaged.** What matters is whether the interaction is observable outside the
  system. A database only this application uses is managed: use the real one in integration
  tests. A database other applications read directly carries external contracts. Cloud or Docker
  hosting decides nothing.
- **No mock chains.** Test a thin orchestrator integrated, and move real computation into logic
  that can be tested directly when that improves the code itself. A temporary double in legacy
  code is a stated limitation, not proof of integration.
- **No design for the mock's sake.** Do not change a public API or add interfaces only to suit a
  mocking framework.

## Defaults and the gap each double leaves

| Dependency and purpose | Default | What stays unproven |
|---|---|---|
| Own pure logic | Real objects | Infrastructure outside the test |
| Time, UUIDs, randomness | A controlled source or a fixed input | Real timers and distributed time |
| Database when checking storage | A real compatible engine and schema | Nothing about SQL or transactions is proven by an in-memory fake |
| External API in CI | Stub, plus a separate adapter or contract check | Current compatibility and availability of the provider |
| Outgoing notification | Spy or mock at the external contract, or a test receiver | Delivery to the real recipient |
| Network and rate limits | Controlled injection of the failure | The other real network modes |
| UI in isolation | Network stub for the needed state | Frontend and backend working together |
| Message broker | Real broker for ack and redelivery; a double for the reaction | Real delivery when the callback runs in memory |
| Export to a file | A real temporary file system | The result opened by the external consumer |

Every double leaves a gap. Name it, and close it with a separate check when it matters for
acceptance.

## Fidelity of a significant fake

When a substitute carries real weight in the proof, answer five questions:

1. Which behaviour of the real dependency is modelled?
2. Where is that behaviour known from: a specification, provider verification, a real sandbox, a
   recorded and checked example?
3. Which states, errors and timing properties are not represented?
4. Which rules does the real platform enforce that the substitute does not: required
   user-visible effects, permissions, background limits, quotas, payload sizes, signing?
5. Which separate check closes the remaining material risk?

- A rule the substitute does not enforce is still a requirement on the code. A browser may
  require each push message to show a notification; a fake push service or a synthetic event in
  a unit test does not, so code that sometimes stays silent passes them. Take such rules from
  the platform's current documentation and check them where the platform runs.
- An API schema confirms the shape of a request. It does not confirm redelivery, idempotency or
  recovery after a lost response.
- A fake written from the author's own understanding of an API is not external confirmation of
  that understanding. Cross-check mock and production against a third source.
- At least one test starts from the raw payload in the provider's shape and passes through the
  production parser and validator.
- A stub that returns the final state on the first call hides a missing polling loop. Model the
  lifecycle the code has to wait through.
- A rich local emulator is verified against the real system on chosen interactions first, and its
  known differences are kept in a list.

## Database

1. Bring up an isolated environment and apply the real migrations.
2. Prepare minimal data with an explicit owner and a unique namespace.
3. Call the real write path through the chosen public boundary.
4. Read the result with a new session or connection, so it is not served from ORM memory.
5. Check the significant values, the number of records and the forbidden side effects.
6. Release data and resources without depending on the order of neighbouring tests.

- **Observation:** use the existing read API when it shows what is needed. A direct query is fine
  when the public API does not expose the state. When the risk is in the mapping or a migration,
  an independent read is better than reading through the same faulty mapping.
- **Isolation:** a container per test is one method, not the goal. A schema per worker, unique
  data and controlled cleanup can be cheaper.
- **Rollback wrappers:** a test wrapped in a rolled-back transaction never exercises the real
  commit, deferred constraints or after-commit processing.
- **Engine:** a different engine in memory proves nothing about the production dialect, types,
  constraints, collation or transactions. The real engine embedded in the process, such as PGlite, keeps
  the dialect and constraints for one session. Locks, races, extensions and a running application still
  need a server.

## Concurrency and idempotency

- A sequential double call and concurrent requests probe different risks.
- Arrange the overlap with a controlled barrier or another fitting synchronization. A random
  sleep rarely produces the intended schedule.
- Uniqueness and atomicity need the real database. A mock that always "saves successfully"
  confirms neither.
- Assert the state after the operations finish: number of objects, status, no doubled external
  effect.
- One schedule does not prove the absence of all races. Choose the schedule that matches the
  risk. When the rule depends on combinations nobody can list, see "When examples are not
  enough" in `case-design.md`.

## Migrations

Creating an empty database does not cover updating existing data. Use representative old rows,
the real migration and a read by the new version. For a staged rollout, check the versions that
run side by side. Test a rollback only in the form that is really supported: a `down` file does
not make an irreversible migration reversible.

## External services and contracts

Separate the business reaction to a response from the technical compatibility of the adapter.

- **Regular suite:** reproduce the needed responses and failures.
- **Adapter:** check what the task changes: serialization, parameters, signature, timeouts,
  interpretation of the response.
- **Live sandbox smoke:** run it when the risk of a contract or environment change is real, and
  keep its instability out of local unit tests.
- **Lost response:** let the stub record the effect and then fail the reply with a timeout or a
  dropped connection. Assert that the retry reuses the provider-side idempotency key or looks the
  result up, and that the stub holds exactly one effect. A stub that fails before recording tests
  a different failure point.
- **Recordings:** an old recorded response does not prove the provider has not changed.
- **Contract tests:** a verified message contract does not prove that the order was written or
  the side effect delivered. Without provider verification it holds only the consumer's
  assumptions.

## Moving an existing test to a cheaper level

A test moves down when the boundary it drops is not where its defect lives, and the wiring across
that boundary is still crossed by a check that stays. Judge the defect the test guards, not the
folder it sits in: level labels predict little about which defects a test finds.

**Four questions:**

1. Which defect turns the test red, by mechanism? Use "Where each defect is caught" in `SKILL.md`.
2. Which boundaries does it cross that the lower level will not: browser, router and middleware
   order, validation, serialization, authorization, the database engine, a broker, another
   service, configuration and start-up wiring?
3. For each dropped boundary: would a defect in it turn this test red? If so, which test that
   stays turns red for it? Name that test, or keep one case at the upper level.
4. Can the lower test take the same inputs and the same expected values? The old test is the
   oracle. The lower test calls the logic through its own public entry. When it needs the
   production code restructured first, or doubles for the code's own collaborators, it is a
   proposal with a cost, not a move.

**What a move buys and costs.** It buys run time, stability and a failure that points at the
rule. It costs some freedom to restructure: a test through the public boundary survives any
change behind it. Cases that are fast and stable where they are stay there.

**An area that is all wiring has nothing to move.** Where a service reads, maps and writes with
little logic of its own, the tests through its public boundary are the right ones, and unit
tests would only pin the internals. Variants of one request are then judged at their own
level, as twins and redundant rows.

| Shape at the upper level | Move to | Lossless when | Stays above |
|---|---|---|---|
| Many variants of one rule through the browser, the API or e2e | A unit table | The variants differ only in domain data and share one route | One case per distinct route, response shape and kind of input the boundary itself treats differently (a fraction, an empty list, text in another script; a flag and an environment variable): usually one accepted, on the longest route through every real dependency of the scenario, and one refused |
| Browser e2e whose assertion is a server outcome | Integration through the public API | The interface holds no logic for that outcome | One route per user flow that ends in the durable result; the form's own logic in a component test |
| Browser test of form logic against a stubbed backend | Component test with the real UI tree | The claim has no layout, focus, navigation, cookie, file or browser API in it | Those claims, in a real browser: a simulated DOM has no layout and no navigation |
| A test in an integration or e2e harness where everything is doubled | Unit or component, in the fast runner | Always: nothing real ran | Nothing. If no test crosses the real boundary at all, report the gap |
| Integration test with a real database that asserts a computed value | Unit test of the logic | The database only carries data in and out: no query, constraint, transaction, mapping or migration in the claim | One persistence test per query and mapping, on the production engine |
| Many HTTP tests that differ in a domain branch | A unit table | Each status and each error shape keeps one HTTP case | Routing, validation, serialization, status mapping: one case each |
| Multi-service e2e that asserts message compatibility | Narrow integration against a double, plus a contract test | The double is verified against the provider | Side effects and behaviour across services, since a contract checks shape only; a few routes run after deploy |
| The whole application started per test for one module | The same level with a narrower start | The mechanism sits inside the module's boundary | One start-up test per deployable: it finds wiring and configuration errors |

**Never moves down,** because the level is the mechanism: SQL, constraints, transactions and
migrations; authorization through the server with two users; a specific race or redelivery on
real storage; routing, validation and serialization at the public boundary, once per shape;
layout, focus and navigation; configuration and start-up wiring; a platform feature. Replacing a
real dependency with a mock is not a move down. It is a different test.

**Proof, in this order:**

1. Write the lower test with the old inputs and expected values, and see it pass.
2. Break the rule once in an isolated copy. The old test and the new one both go red for that
   reason. If only one does, they are not the same check.
3. Break what the old test crossed and the new one does not: a route, a mapping, a missing
   registration, and the boundary's own handling of the input that moved (a fraction truncated
   on the way in). A test that stays above goes red for each. A case that stays only shows the
   route is there says nothing about how the route reads this kind of input.
4. Only then delete the upper cases, and run both levels in the gates that block.

Seeded faults do not reach configuration, environment, another version's data or load. When that
is what the upper test guards, it stays where it is.

With coverage per case at both levels, `suite_overlap.py facts --levels` names the upper cases
that ran the same code of their own level (`thanos-signals.md`). It nominates. The four
questions and the proof decide.

## Worked example: autosave

Agreed contract: an editor can save a change; a reader cannot; a failed save shows no false
success and keeps recovery possible; concurrent edits follow the chosen policy.

| Case | What must be established | Main check | Why there |
|---|---|---|---|
| A valid change is saved | A later read returns the new content | Integration with real storage | Actual persistence is the claim |
| A reader sends the change request directly | Rejected, data unchanged | Server-side integration | A hidden button says nothing about server authorization |
| The request never reaches the server | The UI reports it and keeps the draft | Component test with controlled transport | Needs a reproducible failure and UI state |
| The write succeeds and the response is lost | Recovery accounts for the stored state | Integration with controlled response loss | The failure point relative to the write matters |
| An old response arrives after a newer one | The stale response does not overwrite current state | Unit test of the state model if separable, otherwise component | A specific order of events |
| Two editors change the same version | The agreed conflict policy holds | Integration with the real concurrency mechanism | A mocked store hides the mechanism |
| The user edits and reopens the document | The whole path works and shows the stored result | One short e2e route | Wiring of the UI and the rest |
| The form is used with a phone keyboard | Field, actions and messages stay reachable | Targeted mobile UI check | Needs the real interaction |

This shows the distribution for that contract. It does not mean every autosave feature needs eight
new tests: part of the behaviour may already be covered, and part may be outside the change.
