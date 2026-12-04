---
name: pragmatic-quint
description: Reverse-engineer Quint models from code, discover and challenge candidate invariants, and audit where formal modeling adds reliability beyond simpler checks. Use for code-to-model or Quint Studio-style analysis, repository adoption audits, bounded pilots, implementation conformance, existing-model maintenance, or a state/ordering question delegated by pragmatic-verification. Separate current behavior, inferred hypotheses, and accepted requirements; connect findings to real-code evidence and incremental value. Use code, optional Git/incidents/telemetry, and credible alternatives. Stack agnostic with TypeScript/Next.js guidance. Allow a justified no-Quint outcome; do not activate for routine UI or test work without a modeling question.
---

# Pragmatic Quint

Recover understandable executable behavior, challenge its properties, and choose the smallest useful formal-model setup. Connect claims of additional reliability to evidence. Treat skipping Quint as a valid result. Answer in the user's language.

## Start with the existing task

Read applicable project instructions, the requested scope, relevant code and existing verification artifacts. Identify the revision and any uncommitted changes being assessed. Infer the route from the request; do not ask the user to select a mode when intent is clear.

| Route | Default work | Stop at |
| --- | --- | --- |
| **Assess / Audit** | Screen behaviors, recover a small model when useful, and assess additional value against simpler checks. | A scoped value judgment, evidence, and the smallest useful next action. |
| **Reverse-engineer** | Recover an as-is Quint model for a selected component and discover/challenge candidate properties. | Model, source correspondence, property provenance, assumptions, and actual validation results. |
| **Pilot** | Run one local experiment on one behavior against a credible baseline. | Its acceptance/stop criterion and scoped results. |
| **Integrate** | Establish the missing justification, then implement the smallest supported setup. | Reproducible checks and verified integration, with remaining gaps. |
| **Maintain** | Inspect the change against existing properties, assumptions, adapters, and checks; run affected checks. | Evidence for the current change, or a concrete drift/reassessment finding. |

For an existing model change, take **Maintain** and go to section 6; revisit selection only when the change calls the setup into question. For a code-to-model request, go to section 2 and recover the requested behavior without requiring a new adoption study. For a whole-project audit, screen candidates first. For a named or delegated boundary, skip unrelated discovery.

When `pragmatic-verification` delegates work, reuse its boundary, claim/property IDs, source of truth, baseline evidence, remaining budget, and authorized operations. Fill only missing inputs. Return scoped evidence to its existing plan; it retains the overall verification decision. Do not invoke a second full audit or require it to be installed. The same agent can apply both skills.

Record the execution scope and permitted operations: **inspection** for analysis without probes, or **experimental** for authorized local modeling/checks. Respect explicit no-execution/no-write constraints; preserving application files does not forbid otherwise authorized tests or scratch artifacts. A request to demonstrate value through local experiments should proceed through one useful probe, not stop at a proposed plan. Reuse authorization without another generic approval gate. An audit does not silently become a tool installation or CI migration; do not mutate production. If no project is available, produce a labeled proposal, not an invented assessment.

## 1. Identify the decision that a model could improve

For each considered behavior, establish:

1. The consequential behavior question. Reuse independently sourced properties when available; otherwise label inferred properties as hypotheses and continue descriptive recovery. Code describes current behavior; it does not by itself authorize the intended rule.
2. The actors, state owners, durable writes, external effects, and ordering/failure combinations that make the property difficult to check.
3. The strongest plausible cheaper baseline: a constraint, transaction, focused integration test, property-based/stateful test, deterministic scheduler, or design simplification.
4. The remaining question a separate executable model can answer, and the cost of its abstraction, adapter, checking, and upkeep.

For whole-project discovery or uncertain prioritization, read [Evidence and selection](references/evidence-and-selection.md). Use Git history or authorized, minimized incident/telemetry data only if it can change the decision. Default to at most eight behavioral candidates, three finalists, and one pilot; narrow further when evidence is sufficient. These are work limits, not reliability scores. Do not run the collector merely because it exists.

For an audit of genuine additional value, read [Value audit](references/value-audit.md). Screen first, then recover at most one finalist's model if that can resolve the remaining question. Inspect whether tests reach a consequential transition, observe its effects, and assert the property under relevant failure/order variations; transition counts alone are not assurance. For each material finding, keep first observation, any additional checker schedule, and the actual real-code replay result distinct. Separate discovery value from the cheapest way to retain a known regression.

Skip Quint where a simpler mechanism adequately answers the question. Defer only the claim or use blocked by missing intent, observability, or execution seams; weak documentation does not prevent an as-is model or a hypothesis inventory. Missing telemetry is unknown, not evidence of no failures. A consequential new protocol can justify modeling without prior incidents.

## 2. Recover a model and discover properties from code

Read [Reverse engineering](references/reverse-engineering.md) for code-first work, including an audit's extraction probe. Use the selected component's entry points, state owners, operations, concurrency/durability boundaries, tests, and relevant history to build a compact source-to-model map. Recover current behavior before proposing corrected behavior.

Preserve missing guards, stale local snapshots, retries, duplicate multiplicity, observable ordering, and actual interruption points when they affect the question. Do not silently repair the implementation in its model. Keep a recovered **as-is** model distinct from an existing accepted specification or a proposed **to-be** variant; never overwrite an intended contract with current buggy behavior and call it synchronization.

For each discovered property, record its role (**contract**, **hypothesis**, or **descriptive**), source/provenance, assumptions, and result separately. Search for falsifying behaviors. A hypothesis must not become a transition guard or environmental assumption merely to make it hold. Its failure is not automatically a product defect; its survival in bounded exploration does not authorize it as a requirement.

Deliver a `.qnt` model, source correspondence, property inventory, and explicit limits when model creation is requested and authorized. Use the optional [Model recovery record](assets/model-recovery.template.md) or the existing project format. Validate syntax/types and meaningful normal/adverse behavior with available tooling; if execution is unavailable, deliver a clearly labeled unvalidated draft and exact next check. Apply section 3's adequacy checks without forcing a comparative adoption experiment on every extraction. A faithful model exposing a violation is a useful finding, not a reason to sanitize the extraction.

Judge counterexamples against concrete code and environment. Distinguish model error, unsupported assumption, uncertain intent, harness failure, and feasible implementation behavior. Claim a reproduced implementation defect only after a real-code test violates an accepted requirement; retain separately any static findings. Reuse the model and its evidence in the audit rather than extracting it twice.

## 3. Run a bounded pilot only when the task calls for it

For an inspection-only audit, describe the necessary experiment and do not claim execution. For **Pilot/Integrate** or an authorized experimental audit, read [Evaluation](references/evaluation.md), then fix the property role/oracle, baseline, scope, finite work/runtime budget, and acceptance/stop criteria before tuning the model. For recovery alone, use its model-adequacy checks and keep unresolved intent explicit.

Model the minimum state needed to expose the target failure. Preserve real interruption and interleaving points; do not make a multi-step operation atomic for convenience. State domain bounds, provider/database guarantees, progress assumptions, and abstraction losses. Validate nonempty initialization, reachable meaningful actions, successful witnesses, and sensitivity to a plausible defect before trusting absence of counterexamples.

Read [Toolchain](references/toolchain.md) before selecting or changing commands, a checker, or a connector. Prefer existing pinned tooling; inspect its version and help. Start with a small executable model and simulation for feedback; choose stronger checking only when its coverage answers the actual question. Use an available Quint authoring skill for syntax help without restarting the assessment.

Compare the model and baseline on the same property and relevant scenarios. Freeze the credible baseline before exploration when comparing discovery; label a later test built from a counterexample as counterexample-informed retention. Record actionable findings, reproducibility, effort, and operating cost. Separate retrospective replay from held-out evidence and controlled faults. Stop when the choice is resolved or the budget is reached.

## 4. Connect evidence to the subject actually checked

A recovered or design model can be useful without an executable adapter. Label implementation conformance **not checked** in that case. Matching code to an as-is model does not establish that either satisfies the intended product contract.

Before claiming conformance or validating observed histories, read [Conformance and maintenance](references/conformance-and-maintenance.md). Define real action mapping, observable state/effect projection, checkpoints, isolation, and fault/scheduling controls. Exercise real application code. Include forbidden operations: replaying only model-permitted actions cannot detect every extra behavior the implementation allows. Sequential replay cannot establish concurrent implementation behavior.

Read [TypeScript and Next.js](references/typescript-nextjs.md) when that stack is present. Use real database/provider semantics where a fake cannot establish the property; a successful model does not establish transaction isolation, authorization enforcement, or provider guarantees.

For every executed result identify the subject (**model**, **implementation**, or **observed history**), method, actual outcome, revision, assumptions, bounds, tool versions, and reproduction artifact/command. Distinguish sampled simulation, bounded checking, completed finite exploration, and checked inductive obligations. A timeout, unsupported formula, absent required witness, empty trace batch, skipped action, or harness error is a gap or inconclusive result, never a pass. Do not call bounded exploration or sampled conformance a proof of the application.

## 5. Decide separately about use and maintenance

Record one decision per proposed use; combine rows only when the rationale and lifecycle match.

| Field | Values |
| --- | --- |
| Decision | `adopt`, `skip`, or `defer` |
| Use | `design`, `conformance`, or `observed-history`; `none` when no use is worth pursuing |
| Lifecycle | `one-off` or `maintained` for an adopted use; otherwise unset |

For example, adopt a one-off design model while deferring maintained conformance until a real persistence adapter exists. A recommendation is separate from execution evidence: “adopt” does not mean checks have run or product behavior is verified.

For each proposed contribution in an audit, record `benefit_status: demonstrated | plausible | not-shown | inconclusive`, tied to a specific comparison. These describe evidence, not a global reliability score; omit the field when no contribution is proposed. A model-discovered counterexample can justify a one-off study while an ordinary regression test is the cheapest lasting protection. A bug already visible during code reading is not a model-checker discovery.

For maintained use, require plausible incremental value over the baseline, a real evidence path to the claimed subject, and affordable upkeep. Assess one representative maintenance change before committing to a new continuing setup; distinguish estimated effort from an executed exercise. Keep useful baseline work when Quint is skipped. An unresolved critical property stays unresolved regardless of the adoption decision.

## 6. Integrate or maintain only the justified boundary

Read [Conformance and maintenance](references/conformance-and-maintenance.md) before altering checks or CI. Prefer existing project locations and verification records. Add only needed models, property/assumption records, adapters, regression traces, and commands. Use the optional [Boundary manifest](assets/boundary-manifest.template.json) only when no existing record supplies that mapping; fill it before registering maintained checks, never register an empty template as a check.

On a change, inspect whether properties, atomicity, actors, model imports, real-state projection, or provider/runtime assumptions changed. Reuse unaffected checks and run relevant ones on the final code. Reassess adoption only when new risks, repeated drift, or measured costs could change the decision. Retire or downgrade models that no longer earn maintenance.

Never weaken an invariant, remove a negative case, shrink bounds, change the projection, or disable a gate merely to obtain a green run. Treat intentional contract changes through existing project review and user authority. A required check that cannot run remains unavailable; an informative check does not silently become a blocking policy.

## Return a compact result

For delegated work or a small change, append this to the existing verification record; do not create a parallel report:

```text
Boundary / revision / route / execution scope:
Recovered model and source correspondence, if requested:
Property IDs / roles / provenance and authority:
Decision / use / lifecycle / rationale:
Audit benefit status / baseline timing and result:
First observation / additional checker schedule / real-code replay (or not run):
Discovery contribution versus ongoing retention choice:
Executed evidence: subject; method; outcome; bounds; assumptions; versions; reproducer
Implementation conformance: checked scope or not checked
Gaps / limits / created artifacts versus proposals:
Next action or reason to stop:
```

For a requested whole-project assessment, adapt [Assessment template](assets/assessment.template.md); remove irrelevant sections. Close only the claims supported by actual evidence. Do not give an overall “product verified” verdict on behalf of a calling verification workflow.

## Resource loading

- [Evidence and selection](references/evidence-and-selection.md): candidate discovery, optional collector/history/telemetry, comparative selection.
- [Reverse engineering](references/reverse-engineering.md): code-to-model extraction, candidate invariants, model fidelity, counterexample triage.
- [Value audit](references/value-audit.md): evidence of additional value, finding attribution, baseline comparison, and retention choice.
- [Evaluation](references/evaluation.md): new or materially changed models and bounded pilots.
- [Conformance and maintenance](references/conformance-and-maintenance.md): adapters, observed histories, CI, existing-model changes.
- [Toolchain](references/toolchain.md): checker/connector selection, command compatibility, primary sources.
- [TypeScript and Next.js](references/typescript-nextjs.md): stack-specific boundaries and implementation seams.
- [Assessment template](assets/assessment.template.md): larger standalone assessments only.
- [Model recovery record](assets/model-recovery.template.md): optional source map, property inventory, and reconstruction evidence.
- [Boundary manifest](assets/boundary-manifest.template.json): optional maintained mapping, not a new required registry.
