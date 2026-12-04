# Pragmatic Quint audit: <project / revision>

<!-- Use for a requested standalone assessment/audit. Remove irrelevant sections and this note. For delegated work, append the relevant rows to the existing plan. -->

## Decision

<Smallest justified setup or no-Quint result. State the contribution actually supported, its limits, and what evidence could change the choice.>

| Boundary | Decision: adopt / skip / defer | Use: design / conformance / observed-history / none | Lifecycle if adopted | Benefit status and rationale |
| --- | --- | --- | --- | --- |
| <behavior> | <decision> | <use> | <one-off / maintained> | <demonstrated / plausible / not-shown / inconclusive; specific contribution and comparison> |

## Scope and evidence

- Route and execution scope: <inspection / experimental>:
- Task budget and authorization inherited from caller:
- Code/model revision, working-tree changes, as-of time:
- Existing property/claim IDs, roles and sources of intended behavior:
- Available evidence, missing inputs, history/telemetry limitations:

## Candidate comparison

| Behavior / consequence | Evidence and unresolved state/ordering question | Credible cheaper baseline | Model / adapter / upkeep cost | Choice and nearest rejected alternative |
| --- | --- | --- | --- | --- |
| <behavior> | <source IDs; observations versus hypotheses> | <baseline> | <measured, estimate, or unknown> | <reason> |

## Risk-to-check map

| Property / role | Consequential transition or ordering | Existing test and actual state/effect assertion | Executed variations and revision/result | Remaining gap |
| --- | --- | --- | --- | --- |
| <ID; contract / hypothesis / descriptive> | <behavior> | <check or none> | <actual execution evidence or not run> | <question> |

## Recovered model and experiment

<If useful, link one selected as-is model and source correspondence. Keep accepted and proposed specifications distinct. Record actors, local/shared state, actual atomicity, property provenance, environment assumptions, bounds and abstraction limits. Reuse a recovery record instead of duplicating it.>

<State the baseline, exploration/effort budget, acceptance and stop criteria. Mark an unexecuted experiment as proposed.>

## Actual evidence and contribution

| Finding / property | First observed by | Model result / bounds / feasibility | Real-code evidence | Baseline timing and result | Contribution and retention |
| --- | --- | --- | --- | --- | --- |
| <ID> | <inspection / construction / checker / runtime> | <result and classified gaps> | <reproducer/revision, static finding, or not run> | <pre-discovery / counterexample-informed / not run> | <scoped benefit; maintained model or cheaper regression> |

<Include exact commands, tool versions, revisions and artifacts. Separate model fidelity from property results, accepted contracts from refuted hypotheses, and code reproduction from model-only findings. Deduplicate failure mechanisms. Do not count infrastructure errors or impossible counterexamples as product defects.>

## Proposed or implemented setup

<Distinguish proposals from created artifacts and executed checks. For maintained use: model/adapter/trace paths, pinned tools, impact mapping, CI budget, owner/review route, maintenance evidence and retirement triggers. Explain discovery value separately from ongoing protection and cost.>

## Remaining gaps and next action

<Give one bounded action or a reason to stop. An unresolved critical property remains unresolved even if Quint is skipped. A static audit supports hypotheses and a plan, not demonstrated improvement. Link evidence with revisions/time ranges.>
