# Conformance and maintenance

Use this reference when connecting a model to code or observations, introducing checks, or changing an existing modeled boundary. Keep existing property IDs and verification records. Do not run a new repository-wide selection study unless the current evidence calls adoption into question.

## Build an executable connection

Before writing an adapter, map each claimed property to these elements:

| Element | Required evidence |
| --- | --- |
| Action | The real domain/application entry point and its input, actor, and precondition. |
| Projection | How actual persisted state and externally visible effects become abstract model values. |
| Checkpoint | Where comparison is meaningful: after commit, quiescence, acknowledgment, or a modeled in-flight step. |
| Environment | Database isolation, queue delivery, clock, provider behavior, and faults actually controlled. |
| Isolation | Fresh state per run, reproducible IDs/time/randomness, cleanup, and absence of cross-run effects. |

Observe values the implementation produced. Do not calculate expected state and return it as observed state, replace the real reducer/service with a model copy, or compare only function return values when the property concerns durable effects. Inspect database rows, outbox entries, provider receipts, or other relevant observations. Make intentionally unobserved state explicit.

Start with one short successful trace and one failing/forbidden case before generating a large corpus. Validate that initialization, every non-initial action, parameters/nondeterministic choices, and final observations survive the actual trace format and adapter. Decode ITF values without precision or type loss. Unknown actions, failed resets, missing observations, or silently disabled state comparisons invalidate that run.

### Account for abstraction

Define the relation between a concrete state and the abstract state; do not require equality with every internal field. Explain which implementation steps are internal stuttering steps and when state is compared. Preserve externally observable intermediate states. A model action may span several implementation steps only when its atomicity/linearization argument covers the target property; otherwise expose those interruption points in the model and harness.

Control concurrency at real seams using barriers, failpoints, transaction boundaries, or a deterministic scheduler. Show which interleavings the harness can cause. A sequential trace of abstract concurrent actors establishes only the schedules actually replayed. Use real persistence tests for claims that depend on locks, constraints, isolation, or crashes between commits and external effects.

### Challenge the connection

Freeze the property's role, statement and source before challenging the implementation. Require independent authority for a product-correctness verdict; matching an as-is model establishes only the observed correspondence. Use a relevant known regression or a small semantic mutation/fault that violates the query. The connected check must observe the violation; a syntax error, process crash, missing dependency, or rejected test input is not detection of the intended bug.

Also attempt operations forbidden by the model: a stale worker publishing, a canceled job completing, an unauthorized actor mutating state, or an invalid repeated effect, as appropriate to the contract. Confirm rejection and absence of forbidden durable effects. A generator restricted to legal model actions cannot expose all extra transitions the implementation accepts.

If only the model mutation fails while the real-code mutation passes, investigate the adapter, reachable workload, and oracle. Do not claim conformance until that gap is resolved or state the exact weaker coverage. Passing a sampled trace corpus is evidence about that corpus, not a proof of refinement.

## Validate observed histories only with a telemetry contract

Use existing authorized, minimized histories where feasible; do not require production access for other routes. Specify entity/correlation IDs, event identity and version, causal relationships, commit/effect boundaries, duplicates, and collection completeness. Check that recorded events represent actual effects rather than attempted calls.

Do not infer a global order from wall-clock timestamps across processes. Represent a partial order or restrict claims to an order actually established by the system. State which hidden operations and missing events are allowed. A log sample can reveal a violation but absence of violations cannot establish universal behavior or progress.

Classify an incompatible history as a candidate implementation violation, an incorrect model/assumption, or a telemetry defect after investigation. Missing observations or unknown order can make the result inconclusive. Retain a minimized, redacted reproducer and the model and application versions involved; do not export raw customer payloads or credentials.

## Introduce checks incrementally

1. Keep the model and its assumptions near the relevant code. Reuse existing verification records; create the optional manifest only if needed. Record exact commands, selected properties, tools, bounds, reproducible seeds/traces, and interpretation of results.
2. Map affected code, model imports, schemas/migrations, adapters, shared services, environment assumptions, and the check configuration itself. A filename-only filter that ignores shared or configuration changes is insufficient. Use periodic broader runs if they address a real filter gap.
3. Default a new check to informative while establishing runtime, diagnostic quality, stability, and ownership. Promote it to blocking only when the project's task/authority justifies that gate and failure has a clear interpretation. Honor an already-required check; never downgrade it for convenience.
4. Keep a small deterministic regression corpus in the normal change loop. Run broader exploration separately when its marginal coverage warrants the cost. Pin tool/connector versions and record the configured bounds; never silently fetch an arbitrary latest executable.
5. Preserve actual failures and inconclusive results. A wrapper must not turn timeout, zero executed cases, skipped properties, unsupported syntax, or adapter errors into success. Check the selected property results and evidence files, not just exit status.

Do not add every available backend, MCP server, connector, scheduled job, or repository-wide policy. Register only executable checks with a known owner/review route and a clear relationship to a property. A standalone design model may remain a documented decision artifact without any CI integration.

## Maintain an existing boundary

Take this short path for ordinary changes:

1. Inspect the diff and existing property/assumption records. Identify affected behavior and dependencies; do not fetch 180 days of history by default.
2. Classify changes to implementation, contract, model, adapter/projection, environment, and gate configuration. Check whether an allegedly internal change exposes a new actor, effect, interleaving, or authorization state.
3. If the contract is unchanged, keep its properties stable and update only necessary abstraction/mapping details. A newly extracted as-is model may expose drift; do not overwrite the accepted specification with that behavior. If the contract intentionally changes, record its authority and update properties and checks coherently; do not derive the new contract only from the patch being verified.
4. Run the affected registered checks on the final model and code. For model or adapter changes, recheck meaningful reachability and a relevant negative control. For an unrelated UI change, use the existing impact map rather than inventing a new formal study.
5. Return scoped evidence with revisions, checking mode and bounds, and remaining gaps. If a required checker is unavailable, report the unavailable gate and concrete recovery step; use a fallback only with its distinct coverage and an authorized policy basis.

Reopen the adoption decision when a new protocol/actor changes the model's value, an incident escapes its scope, repeated drift obscures the contract, or maintenance/CI cost exceeds the recorded budget. Decide whether to repair, simplify, downgrade to design-only, or retire the setup. Keep useful counterexamples and regression tests when retiring a model.

## Final evidence check

- Does every property have explicit provenance and evidence about the stated subject, with independent authority for normative claims?
- Could the adapter detect the relevant implementation violation, including forbidden operations?
- Are revisions, actual executed cases, bounds, assumptions, and command results recorded?
- Are missing evidence and unavailable gates still visible to the calling workflow?

Use these questions to resolve concrete remaining gaps; do not expand testing after the scoped decision is adequately supported.
