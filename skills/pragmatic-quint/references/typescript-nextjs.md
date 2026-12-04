# TypeScript / Next.js boundaries

Read this when the selected application uses TypeScript or Next.js. Use the examples as hypotheses; confirm each against the actual code, contracts and runtime.

## Find application-owned behavior

Inspect package/lock metadata, router and hosting/runtime configuration, server entry points, domain modules, ORM migrations/constraints, workers, queues and provider clients. Trace one consequential operation through authorization, state reads, transaction boundaries, external effects, durable writes and acknowledgment. Reuse a supplied boundary map; do not repeat a whole-project audit.

Do not assume one Next.js instance, one process or one queue consumer serializes all work. Establish where authoritative state lives and which reads may be stale. Read the actual cache/database/provider guarantees; do not model framework internals as whatever makes the property pass. Keep rendering and unrelated framework behavior outside the model.

| Boundary hypothesis | Candidate property; derive its exact meaning from the contract | Cheaper baseline to inspect first |
| --- | --- | --- |
| Webhook and fulfillment | Repeated logical events do not repeat a business effect; refund/cancel ordering follows the product rule. | Unique constraints, provider idempotency and real-DB integration tests. |
| Job or agent lifecycle | Only the current lease/generation may commit; cancellation forbids the specified late effects. | Explicit transitions, fencing and deterministic worker tests. |
| Credits or reservations | Reserved plus committed consumption respects the agreed budget; retries do not consume twice. | Atomic conditional updates/transactions and property tests. |
| Tenant/role lifecycle | Each operation uses the intended tenant and revocation semantics, including asynchronous work. | Direct server authorization tests and database isolation/constraints. |
| Autosave or optimistic UI | An older response cannot replace a newer accepted version; conflicts are visible. | Version checks, reducer/property tests and controlled promise scheduling. |
| Offline sync or compensation | Permitted concurrent histories converge or expose defined conflicts. | Existing protocol/library checks and targeted integration tests. |
| Rendering, forms or simple CRUD | Usually no costly interaction of state machines to justify a separate formal model. | Types, schema validation, component/API checks and focused browser tests. |

Simple authorization checks normally need direct negative server tests. Temporal revocation, delegated capabilities or long-running tenant work may justify modeling. Settle whether an already-authorized operation may complete after revocation before writing an invariant. [Next.js guidance](https://nextjs.org/docs/app/guides/data-security) requires authorization at the Server Action/data-access boundary; a page guard or disabled button is not that check.

## Start at the existing application seam

Reuse the test runner, business API and project folders. A possible small layout is:

```text
verification/<behavior>/
  model.qnt
  properties.md
  manifest.json
  regressions/
tests/model/<behavior>.test.ts
tests/model/<behavior>.driver.ts
```

Keep models and checking tools in development/CI workflows. Introduce a clock/provider/persistence seam only if it makes the chosen risk testable; avoid reorganizing the application around the test. For an in-memory state machine, use existing Vitest/Jest plus fast-check commands or a controlled scheduler as the default comparison baseline.

If the pilot justifies Quint conformance, reuse a compatible existing connector. With no connector, start with a small explicit ITF driver when the trace/action set is small; evaluate a library when it demonstrably removes decoder or lifecycle work. Do not write speculative imports against a remembered API.

The [community `@firfi/quint-connect` project](https://github.com/dearlordylord/quint-connect-ts) provides TypeScript drivers and simple/Vitest integrations. Confirm its installed API and compatibility. State comparison is optional in that library: enable it, or supply equally meaningful state/effect assertions. Without these, a non-crashing replay is a smoke test. Pin executable selection explicitly; an unconfigured missing `quint` command can trigger a package-download fallback. The official Rust connector does not remove the application-specific TypeScript driver work.

## Keep the experiment faithful to this stack

- Observe durable state and the business effects in the property: accepted commits, logical provider charges or published results. A matching `status` field alone can conceal a duplicate effect.
- Use the actual database in focused tests for conditional writes, uniqueness, isolation and fencing. An in-memory repository can test orchestration while leaving these guarantees unestablished.
- Preserve multiple in-flight operations and place barriers at the relevant reads/writes. Awaiting every handler to completion before the next call tests serialized histories only.
- Distinguish a provider failure **before** an effect from a lost response **after** an effect. Model the latter only when the provider contract permits it, and verify its idempotency/reconciliation mechanism.
- For cached reads or optimistic UI, separate the authoritative durable version from the displayed/observed version. Define the required consistency and accepted staleness before choosing assertions.
- Validate an emitted ITF trace before scaling replay: initialization, action names, chosen values and state projection must correspond to real code. Reject unknown actions and lossy values rather than ignoring them.

For example, a job boundary may need states for lease generation, cancellation, provider completion and publication. Test the ordering that threatens the declared product rule; do not assume that one model action can atomically cover a database write and an external provider call. A design finding does not establish that the real repository adapter enforces that ordering.

Use the core conformance/maintenance procedure for mapping, CI and change handling. Include schema/migrations, shared services, model imports, provider contracts and toolchain changes in impact selection, even when the `.qnt` file is untouched. Reuse the caller's property IDs and report model results separately from real implementation results.
