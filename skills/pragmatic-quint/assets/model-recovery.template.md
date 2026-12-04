# Recovered Quint model: <behavior / revision>

<!-- Optional record for model extraction. Reuse the caller's existing record if it covers these fields. Remove unused sections and this note. A recovered model is not an adoption decision. -->

## Scope and artifacts

- Behavior, actors, state owners and effects:
- Source revision and relevant working-tree changes:
- Model path / revision / role: <as-is; separately identified intended or proposed variant if requested>
- Existing normative model preserved, if any:
- Execution status: <draft / typechecked / explored; record exact evidence below>
- Authorized work, budget and stopping point:

## Source correspondence

| Model state/action | Code path and symbol | Guard / reads / writes / effects | Atomicity or interruption point | Evidence: observed / inferred / unknown |
| --- | --- | --- | --- | --- |
| <element> | <revision + path + symbol> | <behavior actually present> | <transaction, suspension, acknowledgment> | <source and uncertainty> |

## Abstraction and environment

<Initial-state scope; finite domains; shared and request-local state; pending continuations; queue order/multiplicity; IDs/versions; provider failures; database/runtime guarantees. Explain omissions and conditional assumptions. Preserve known missing guards and undesired behavior in the as-is model.>

## Property ledger

| ID / statement | Role: contract / hypothesis / descriptive | Authority or discovery provenance | Scope / assumptions / falsifying scenario | Actual check status and evidence |
| --- | --- | --- | --- | --- |
| <property> | <role> | <requirement, task, code, assertion, inference> | <conditions and possible counterexample> | <not-run / violation / no-counterexample within bounds / inconclusive> |

<Record refuted hypotheses and unresolved intent. Passing a check does not change a property's authority.>

## Fidelity and executed checks

| Check / scenario | Subject | Method / bounds / versions | Result | Reproducer or source correspondence | Limit |
| --- | --- | --- | --- | --- | --- |
| <normal, adverse, reachability, negative control, property> | <model / implementation> | <manual walk, actual command, schedule> | <actual outcome> | <artifact / source anchor> | <what remains unestablished> |

<Separate manually inspected correspondence from executed replay. Record empty or failed runs, missing witnesses and unavailable tools.>

## Findings and counterexample triage

| Finding / property | Discovery origin | Trace and concrete feasibility | Classification | Real-code reproduction | Next action |
| --- | --- | --- | --- | --- | --- |
| <finding> | <code reading / spec writing / checker / replay> | <minimized schedule and assumptions> | <model error / environment uncertainty / ambiguous intent / implementation issue / harness gap> | <observed violation / static finding / not run / unresolved> | <bounded action> |

## Audit handoff

- What this extraction established:
- What remains hypothetical or untested:
- Existing or stronger cheaper baseline:
- Additional discovery value, if demonstrated:
- Whether continued model maintenance adds value beyond a regression test:
- Reused claim/evidence IDs and next decision:
