# Audit Quint's additional value

Use this procedure to determine where a model adds useful reliability or design evidence beyond credible alternatives. Reuse the current plan, property IDs and evidence. Assess value per behavior and proposed use; do not turn a promising component into a repository-wide adoption claim.

## Contents

1. Bound the audit
2. Map risk to actual protection
3. Recover one model when it resolves uncertainty
4. Establish what each finding means
5. Compare discovery and retention separately
6. Decide and stop
7. Return scoped evidence

## 1. Bound the audit

Infer execution scope and allowed operations from the request and caller. If probes are excluded, inspect and propose. Preserve application files during read-only work while honoring any separately authorized local checks or scratch artifacts. An ordinary assessment can stop at candidates and a proposed experiment. A request to demonstrate value using local experiments permits bounded scratch/local probes within existing authorization; do not insert another generic permission gate or silently migrate CI. Do not experiment on production.

Fix the repository/revision, relevant working-tree changes, finite work/runtime budget and decision to resolve. Default to at most eight candidate behaviors, three finalists and one principal experiment. Reuse supplied selection evidence. Add Git history, incidents or minimized telemetry only when they can change the choice; missing production access is not a blocker.

## 2. Map risk to actual protection

Group code into behaviors with state owners, actors, durable writes and effects. Prioritize consequential interactions with unresolved ordering, failure, recovery or consistency questions. Inspect stable critical behavior as well as changed hotspots. A file's size, churn or business label does not establish a verification gap.

Build a qualitative property/risk-to-check map for the shortlisted behaviors:

| Property or hypothesis / consequence | Relevant transition or harmful ordering | Existing check and observable assertion | Variations actually exercised / execution evidence | Remaining gap |
| --- | --- | --- | --- | --- |
| <ID, authority or candidate status> | <state transition, failure window> | <real state/effect asserted, or missing> | <duplicates, reordering, faults; revision/result or not run> | <specific unresolved question> |

Inspect assertions and execution evidence. A test name, mocked call expectation or line-coverage percentage does not establish that durable effects, forbidden operations or relevant failures were checked. Distinguish authored tests from executed checks and meaningful assertions from a non-crashing replay. Do not invent coverage percentages from this map.

For each finalist, name the strongest plausible cheaper baseline: constraint/transaction, direct regression, property-based/stateful testing, controlled scheduler, integration test or protocol simplification. Preserve rejected candidates and the nearest cheaper alternative with short reasons. Route obvious directly testable defects to the adequate conventional fix/check; attribute their discovery honestly.

## 3. Recover one model when it resolves uncertainty

Select at most one finalist for an initial as-is recovery when uncertain semantics or composed orderings obstruct the decision. Map actual actions, shared state, interruptions and external effects; preserve current defects. Keep corrected/proposed variants separate. Do not model every function or translate the entire repository.

Missing documentation permits descriptive reconstruction and candidate-invariant discovery. Record which statements are accepted requirements, observed behavior or hypotheses. Uncertain intent defers the corresponding correctness verdict, not all useful extraction. Use the reverse-engineering procedure for source mapping, adequacy checks and refutation; use the pilot procedure for a bounded executable experiment.

Choose a falsifiable question: can the model expose an otherwise unresolved schedule, distinguish two designs, reveal a necessary assumption, or give equivalent useful checking at lower cost? Declare what evidence would support the claim and what would stop the experiment before tuning either approach. Static inspection alone supports a plausible candidate, not measured model-checking benefit.

## 4. Establish what each finding means

Track evidence states per finding. They are not a numerical score or a compulsory linear sequence; a one-off design decision need not have an implementation adapter.

| Evidence available | Supported conclusion |
| --- | --- |
| Source/history inspection | A concrete observation or risk hypothesis; attribute it to that inspection. |
| Model construction or property clarification | An explicit behavior, assumption or design question; distinguish observation from intended correctness. |
| Checker counterexample | A modeled violation within the recorded semantics, assumptions and bounds. |
| Feasible concrete schedule | A credible implementation hypothesis after checking guards, transactions, provider guarantees and omitted behavior. |
| Real-code reproducer against an accepted requirement | An implementation violation within the reproduced scope. |
| Credible paired baseline or measured cost comparison | Additional value of the compared setup within that experiment. |

Record where the finding was first observed: source inspection, model construction, checker exploration or runtime/history. A bug noticed while reading or writing a model is not a model-checker discovery. Model construction can still have design value; name the actual contribution rather than claiming that only Quint could have found it.

For a material finding, three short entries in the existing record are enough:

| Entry | Example |
| --- | --- |
| First observation and baseline | Source reading found a missing wake-up. A direct test, written before the checker ran, reproduced it when the waiter arrived second. |
| Checker contribution | The checker found a different order in which the waiter arrived first. Link its trace and retain the same finding ID. If it only repeated the baseline, say so. |
| Real-code replay | Replay the new order against the real boundary. Record the observed effect and reproduction command, or mark it `not run` or `inconclusive`. |

This example supports additional schedule coverage if the replay succeeds. It counts as one failure mechanism. If source reading already predicted the checker schedule, the check corroborates that hypothesis.

Judge a counterexample before calling it a product defect: check property authority, concrete schedule feasibility and source-to-model correspondence. Classify abstraction mistakes, disputed requirements, environment mismatches and telemetry defects separately. Where authorized, minimize the trace and reproduce it through real code with observations of the relevant state/effect; a model-copy test is not that reproduction. Preserve unresolved feasibility instead of guessing.

## 5. Compare discovery and retention separately

For a discovery comparison, freeze a credible baseline before viewing the new counterexample when feasible. Compare the same property, relevant workload and stated effort budget. Record contamination and unequal bounds. A baseline that failed to detect a bug in this experiment is not proven incapable of detecting it.

For retention, a counterexample-informed ordinary regression test may cheaply preserve a model-discovered failure. That does not show it could have discovered the schedule beforehand. Record, for example, **model-discovered; integration-test-retained**. It can justify one-off modeling while leaving maintained formal checks unjustified. Conversely, adding a model after a known code-review defect does not establish incremental discovery value.

Compare distinct actionable failure mechanisms, resolved design choices, useful additional schedule families or equivalent signal at measured lower ongoing cost. Count a shared root cause once even if several properties fail. Distinguish current bugs, historical replay, controlled mutations and model negative controls. Do not convert explored states, trace counts or mutation percentages into a reliability gain.

Include abstraction, oracle review, adapter/observability work, triage, check runtime and maintenance. Label measured versus estimated effort. Test a representative maintenance change only when relevant and authorized. Better observability or a reusable test seam may be a useful by-product without demonstrating model-checking superiority. Leave unknown cost and benefit unknown.

## 6. Decide and stop

Use the existing independent decision/use/lifecycle fields. Add `benefit_status` for the specific claimed contribution:

| Status | Meaning |
| --- | --- |
| `demonstrated` | A completed comparison supports a specific additional finding/design decision or equivalent useful checking at measured lower cost. Name the checked subject and comparison; model-only design value does not establish implementation reliability. |
| `plausible` | Evidence identifies a credible gap and modeling mechanism, but the necessary experiment/comparison has not been completed. |
| `not-shown` | The bounded comparison completed without supporting incremental value over the credible alternative; this is not a universal claim about Quint. |
| `inconclusive` | Missing intent, inadequate abstraction/observations, tooling failure or exhausted resources prevent interpreting the required comparison. |

A critical new protocol can justify risk-based design modeling before a historical defect exists; label that rationale instead of inventing observed ROI. A design result can support one-off use while conformance remains deferred. A recovered model passing its own descriptive properties establishes neither independent correctness nor additional protection.

Stop when the baseline adequately resolves the question, the principal experiment answers the choice, or its budget is exhausted. Keep findings and cheaper regressions when skipping maintained Quint. Do not expand scope to justify sunk effort. Revisit ongoing adoption only for a supported recurring gap and affordable upkeep; unresolved critical properties remain visible.

## 7. Return scoped evidence

Append a compact table to the existing plan rather than creating another report:

| Boundary / property IDs | Baseline and remaining gap | Finding provenance and evidence | Incremental contribution / benefit status | Decision / use / lifecycle / next step |
| --- | --- | --- | --- | --- |
| <behavior / IDs> | <nearest adequate alternative> | <first observation, model bounds, feasibility, code result, comparison timing> | <actual contribution and limits> | <adopt/skip/defer; scope; stop or bounded action> |

For each material finding, link the source revision, model/check result and code reproducer if present. Mark proposals and not-run checks explicitly. Include rejected candidates, missing evidence, effort and the maintenance decision only to the extent they explain the result. A static audit returns hypotheses and an executable next experiment, not a claim that a reliability improvement has already occurred.
