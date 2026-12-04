# A bounded Quint pilot

Use this procedure for a selected boundary. For an inspection-only assessment, return the experiment plan. Execute a requested pilot, integration, or experimental audit within existing authorization. For reverse engineering alone, use the abstraction and model-adequacy checks without requiring an adoption comparison. Reuse the caller's property IDs, evidence and budget.

## 1. Freeze the question and stopping rule

Write a short pilot card before tuning either approach:

| Field | Record |
| --- | --- |
| Decision | The design or reliability decision this experiment could change. |
| Boundary | Actors, durable state, external effects, entry points and relevant revisions. |
| Oracle / query | A few falsifiable properties with existing IDs, roles, provenance and any authority. Separate accepted contracts, descriptive queries and hypotheses. |
| Baseline | The cheapest credible check or protection for the same failure mechanism, including an improved baseline if the existing tests are weak. |
| Experiment | One principal comparison, the relevant schedules/faults, exploration bounds and necessary supporting checks. |
| Budget | Permitted changes, tool/compute limits, author/reviewer effort and a stop condition. |
| Acceptance | What additional actionable finding, resolved design question or lower ongoing cost would justify the proposed use. |

Default to one behavior and one principal experiment. Add another experiment only to resolve a concrete remaining uncertainty. A focused concurrency integration test or stateful property-based test may already answer the question; do not compare Quint only with a weak happy-path test.

Anchor product-correctness properties in requirements, protocols or accepted incident conclusions before tuning a model to pass them. Reuse authoritative property cards. Code-first recovery may discover descriptive properties and hypotheses; freeze their statements before testing them and record their provenance. Missing business intent blocks a normative verdict, not all model extraction. A second agent can challenge assumptions, but agreement between agents does not establish intended behavior.

## 2. Preserve the failure mechanism in the abstraction

Keep the minimum state that can distinguish acceptable from unacceptable outcomes. Record what each state variable represents, the concrete boundaries of an action, and omitted behavior that could affect the claim.

- Separate initiation, external outcome, durable write and acknowledgment when they can fail independently. Model a lost response after a successful effect separately from failure before the effect.
- Preserve relevant interleavings: duplicate/reordered deliveries, retries, stale reads or workers, cancellation, authorization changes and crashes only where the actual boundary allows them.
- Justify atomic actions using actual transaction, locking or provider guarantees. An action spanning multiple real failure points can erase the bug being investigated.
- Specify domain sizes, queue/history bounds, time abstraction, symmetry reductions and environmental guarantees. Two actors exposing one race does not establish correctness for every population size.
- State terminal, rejection, deadlock and stuttering semantics. Bound retries only as an exploration limit unless the product really limits them.

Separate safety from progress. For bounded progress, define what a step or clock advance means. For liveness, state fairness and environmental assumptions and check backend support. A provider that may fail forever cannot imply eventual success without an additional assumption. Successful finite traces do not establish liveness.

## 3. Challenge the model before relying on it

Complete these checks for the relevant properties:

1. Show nonempty initialization and a reachable successful operation. Add witnesses for the critical guards and recovery/rejection paths; a model that disables work can satisfy safety vacuously.
2. Confirm that the executed command actually selects each claimed property and the intended transition relation. Preserve the command and output, not just the source declaration.
3. Demonstrate sensitivity with an existing faithful counterexample or one plausible model fault that should violate the query; restore the original model variant afterward. Preserve real bugs in an as-is model. Keep this distinct from implementation mutation testing.
4. Review whether bounds or assumptions exclude the target failure, including whether the modeled transaction is stronger than the real one.
5. Check the restored model within the agreed scope. Record checker mode, versions, revision, bounds, assumptions, seed where applicable and counterexample/witness artifacts. A faithful as-is model violating a property is an extraction finding, not permission to repair its semantics silently.

Report `violation`, `no-counterexample` **within the named exploration scope**, `inconclusive`, or `not-run`. A checked inductive result must identify the obligations and assumptions actually established. Timeout, unsupported properties, malformed traces, an empty trace batch or harness errors cannot support a successful result. Keep model failures, implementation failures and infrastructure failures separate.

A model counterexample is evidence about the modeled behavior. Establish concrete feasibility and property authority before calling it a product defect; reserve “reproduced” for an actual code execution. A failed inferred hypothesis may be legitimate current behavior. A model without a counterexample is not evidence that the implementation follows it.

## 4. Choose the smallest informative comparison

For a design question, compare candidate protocols against the same properties and record the architectural consequence of each counterexample or assumption. An implementation adapter is unnecessary for a deliberately temporary design study.

For implementation conformance, require a real adapter, meaningful state/effect observations and a negative control; apply the conformance reference. Generated valid commands alone can miss forbidden transitions accepted by the implementation, so include relevant invalid commands or observed-history checking. Sequential replay alone cannot establish absence of races inside an operation.

Use only the experiments that bear on the decision:

| Experiment | Execution | Interpretation |
| --- | --- | --- |
| Historical regression | Inspect faulty/fixed revisions; reproduce the failure on the former and check the latter with the same oracle and controlled schedule; run the credible baseline too. | Retrospective coverage if the incident or fix informed the model. |
| Held-out change | Freeze model, properties and scenarios before opening the withheld artifacts; use raw artifacts with a fresh evaluator. | Stronger evidence of generalization, limited by sample and any contamination. |
| Semantic mutation | Introduce a plausible local fault while keeping the oracle fixed; compare observable detection by both approaches. | Sensitivity to that fault class, not a percentage of all bugs prevented. |
| Failure/interleaving injection | Control the relevant I/O or durability seam and replay the same schedule. | Evidence only for the behavior and scheduling mechanism actually exercised. |

Use isolated local worktrees/environments for historical or destructive experiments, preserving user changes. Do not run historical hooks or workloads against live services.

For strict historical evaluation, construct the model from pre-cutoff requirements and code. If the evaluator has already seen the fix, disclose contamination; do not call the exercise blinded. A small repository need not have a holdout: label the weaker evidence and proceed if it still informs the decision.

Prefer mutations that match the risk: remove durable idempotency, accept a stale fencing token, move a write across an external call, omit a tenant predicate, or allow a prohibited completion after cancellation. Record the expected observable difference and actual failure reason. Exclude equivalent or invalid mutations with reasons. Compilation errors, broken fixtures and timeouts are not behavioral detections. Do not pool model-fault sensitivity and implementation-fault detection into one score.

## 5. Decide per use and preserve the evidence

Compare results against the same query and relevant failure scenarios, disclosing differences in workload, bounds and budget. Attribute each finding to its first observation: code inspection, model construction, checker exploration, or runtime/history. Deduplicate by failure mechanism; an obvious bug noticed while reading is not additional checker detection.

Freeze a credible baseline before exploration when comparing discovery. If a counterexample later informs an ordinary regression test, mark that test as counterexample-informed retention; its later success does not establish that the baseline would have discovered the scenario. Separately decide whether a maintained model is worth more than retaining the focused regression test. Apply the value-audit reference when evaluating marginal benefit.

Distinguish a proposed test, an executed check and an established finding. Report scoped additional findings or resolved decisions, reproducibility, false alarms, effort and maintenance cost; leave unknown measurements unknown. “No added value shown in this experiment” is not a universal claim about Quint. State a high-impact risk rationale explicitly instead of inventing measured ROI.

| Proposed use | Evidence supporting adoption |
| --- | --- |
| `design` | The model resolves a consequential behavior/design question, exposes a relevant assumption/counterexample, or makes a useful comparison within budget. An extracted model alone is not evidence of fewer implementation defects. |
| `conformance` | Meaningful independent properties, useful model checking, a challenged real adapter, and additional signal or equivalent signal at lower ongoing cost. Identify an existing ownership route and affordable runtime/maintenance before proposing maintained use. |
| `observed-history` | A justified observation contract and a demonstrated check of supplied histories. Establish completeness/ordering limits before proposing ongoing operational use. |

Record one row per proposed use: `decision: adopt | skip | defer`, `use: design | conformance | observed-history`, and `lifecycle: one-off | maintained` for adoption, otherwise `null`. Use `none` when no use merits consideration. Split decisions when needed: adopt a one-off design model while deferring conformance until a real database adapter exists. Adoption is a setup decision, not a claim that the product is verified.

Before committing to maintained use, estimate effort from a representative change when available: which properties, model actions, adapter mappings and fixtures need updates? Prefer a real recent change; do not make unrelated edits just to manufacture a maintenance measurement. If the estimate remains uncertain, retain that uncertainty in the decision.

Stop or defer when the baseline answers the question adequately, assumptions remove the relevant risk, intended behavior remains unresolved, useful checking does not fit the budget, or adapter/maintenance work dominates the likely benefit. Preserve useful regression tests and findings when declining Quint. A critical unresolved requirement still needs adequate verification or an explicit gap; declining Quint does not waive it.
