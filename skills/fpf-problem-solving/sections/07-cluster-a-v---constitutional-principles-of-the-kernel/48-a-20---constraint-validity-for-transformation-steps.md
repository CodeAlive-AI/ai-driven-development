## A.20 - Constraint Validity for Transformation Steps

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Internal-constraint check.

**Technical result name.** `ConstraintValidityResult`.

### A.20:0 - Use this when

Use A.20 when one transformation or one operation application is current in a transformation-flow structure and the question is whether that subject satisfies one named internal constraint for one stated case. It also applies when an A.6.4 bounded-use assertion q is current there and q's proposition is the named internal constraint. A.6.4 retains the separate current-case judgement.

**First useful move.** Recover the subject, constraint and case. Identify the rule that makes the constraint applicable here and the facts that decide whether it holds. Check separately whether a particular evaluation was called for and what evidence there is that it took place. A question about a past check can remain open even when its result was required. Give the supported outcome or the missing ground and its consequence for the receiving use.

Use the constraint to establish independently what would satisfy it. To check a particular run, trace what was observed back through any later changes (§4.3). Compare an expected value with an observed return in §5.1. A bound can settle a violation (§5.2).

Stop after that result unless a gate, assurance argument, publication, or another named task needs it. Path and crossing structure, refresh, gate decisions, evidence, assurance, Work, and semantic bridges keep their own patterns.
**What goes wrong if missed.** A class label or green status replaces the constraint and test. An unknown or unrun required check disappears inside `pass`. A failed local constraint makes unrelated gate-fit facts look inapplicable. Copying the surrounding flow architecture into this result obscures the local finding.

**What this buys.** A practitioner can see which constraint was tested, why it applied, what case was used, what the result means, and which later decision may consume it.

**Not this pattern when.**

- Use `A.21` for a gate decision or profile consequence.
- Use `E.18` for transformation-flow positions, paths, crossings, valuations, or `PathSlice` identity.
- Use `E.17` for publication forms and faces, `G.11` for refresh work, and `C.27` for temporal-claim adequacy.
- Use `A.6.4` for retargeting semantics and `F.9` only for a separately claimed semantic correspondence.
- A `Signature`, WorkPlan, dated Work, or gate check does not enter A.20 merely because it occupies an E.18 position; use the pattern that defines the claim.

### A.20:1 - Problem frame

An E.18 transformation-flow structure may place a transformation beside signatures, mechanism descriptions, work-planning material, Work, checks, and retargeting material. Those neighboring values do not all have the same internal constraints.

A.20 addresses a narrower question: one identified subject is tested against one identified constraint under stated assumptions and case facts. The result may later be used by a gate or assurance argument, but it is not itself a gate decision or policy consequence.

### A.20:2 - Problem

How can FPF report internal constraint validity without:

- inventing a world-side `FlowConstraintValidity` relation whose participants are unspecified;
- using one status value for not applicable, not run, unknown, policy degradation, and gate blocking;
- requiring every specialist constraint for every transformation;
- suppressing independently useful gate-fit results after one local failure;
- copying publication, path, refresh, gate, or retargeting architecture into A.20; or
- treating an entity reference as a semantic bridge or requiring every retargeting to be reversible?

### A.20:3 - Forces

| Need | Tension |
| --- | --- |
| Small local result | A user needs one check result, while later replay needs its constraint, case, and window. |
| Open constraint families | Different transformations carry different laws; a fixed universal checklist would create false requirements. |
| Truth and policy separation | Whether a constraint holds is not the same as what a gate does with the result. |
| Missing information | Not applicable, not run, unknown, and error lead to different next actions. |
| Reuse without fanout | A reusable result must be precise without copying every possible consumer's record and policy. |

### A.20:4 - Solution

#### A.20:4.1 - Result ontology

`ConstraintValidityResult` is a C.2.1 result episteme. It is not a new U-kind and not a world-side relation. Its EntityOfConcern is the constrained subject. Its ClaimGraph states one application of one named constraint to one case.

The constrained subject is normally:

1. one independently identified `U.Transformation` used at an E.18 transformation position;
2. one A.6.1 operation application whose internal law is being tested; or
3. the proposition carried by one A.6.4 bounded-use assertion q, only when that proposition is the named internal constraint. q remains a C.2.1 episteme about arrow r; its ClaimGraph and the separate current-case judgement remain under A.6.4, and any operation application remains separate.

Another subject is admissible only when its own pattern defines a named internal constraint and states why this result form applies. An E.18 locus label alone supplies neither the subject nor the constraint.

If applicability depends on a missing fact, state the question and the deciding rule. Once applicability is established, retain the constraint for this case. Use the result below for a supported evaluation state. If a past evaluation was required but its occurrence is unestablished, identify the check that was due and the evidence still missing without claiming a result from that occasion. A new assessment has its own occasion and can answer a question about the constraint now.

Minimum result content:

```text
ConstraintValidityResult:
  resultRef: C.2.1 episteme
  constrainedSubjectRef:
  constraintRef:
  constraintEdition:
  applicabilityValue: required | optional | notApplicable
  applicabilityBasis:
  caseFacts:
  referenceSchemeAndScope:
  evaluationWindow:
  evaluationState: evaluated | notRun
  outcome?: satisfied | violated | unknown | error
  witnessOrReason:
  effectiveUseWindow?:
  evaluationWorkRef?:
```

`outcome` belongs to an evaluated applicable constraint. For `notApplicable`, state the reason the constraint is outside the case. Use `notRun` when there is a basis for saying that the named evaluation did not take place. A missing report can leave both earlier performance and nonperformance possible. It then supplies no past evaluation state or outcome. An assessment that actually took place can itself return `unknown` under the constraint’s rule. The missing or inconclusive result does not support satisfaction.

If a dated evaluation Work occurrence is asserted, first establish its A.13 core: the performing System, local agential-role kind and membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits that performance; F.6 applies afterward only for assignment-bound attribution. The optional `evaluationWorkRef` cites that Work separately from the result episteme.

The legacy label `FlowConstraintValidity` may be retained only as a locator for this result family. It does not name a relation, gate status, publication record, or flow-wide property.

#### A.20:4.2 - Applicability, required set, and summary

For the current subject and use, distinguish `required`, `optional` and `notApplicable` constraints on stated grounds. Match each condition in the applicable specification to the actual inputs, operation and use. If facts are missing, check whether the same classification follows across all cases still possible together. A common bound may suffice. Where classifications differ, look for evidence that distinguishes the cases that matter. Leave the classification open until those differences are resolved. Keep the required set open until all dependencies are covered and no unresolved question could change it. Even before the set is complete, a violation of an established requirement rules out full satisfaction.

For one evaluated applicable constraint:

- `satisfied` means the test established the named constraint for the stated case and window;
- `violated` means the test established a counterexample or failed condition;
- `unknown` means the available grounds leave both satisfaction and violation possible, or lack a basis for deciding between them, after the constraint’s applicability has been established; unresolved applicability remains the preliminary question in section 4.1;
- `error` means the selected evaluation could not complete correctly.

When a consumer needs one local summary over the complete required set, use:

`ConstraintValiditySummary ∈ {satisfied, violated, unresolved, notApplicable}`.

The summary rule is:

1. `notApplicable` only when the declared required set is empty because no required A.20 internal constraint applies to this subject and use; any optional results remain separately available;
2. `violated` when at least one required result is `violated`;
3. `unresolved` when no required result is known to violate the constraint but a required result is missing, `notRun`, `unknown`, or `error`; and
4. `satisfied` only when the required set is nonempty and every member has an evaluated `satisfied` result.

Optional results do not change the summary unless a separately accepted use decision moves their constraints into the required set. A missing required result can therefore never disappear beside a satisfied result.

#### A.20:4.3 - Constraint families and outcome rules

Use these families as prompts. For each applicable constraint establish the edition, assumptions and case facts under its own rule. A counterexample gives `violated`. If the evaluation succeeds but the facts together leave the answer open, use `unknown`. Missing evidence counts as a violation only if the constraint makes it one. A bound may settle a threshold. If the evaluator cannot complete the test correctly, report `error` (§4.2).

Derive the required outcome from the constraint. To check what happened, look for independent evidence such as a recorded output or an observed effect. If it leaves alternatives open, work back from each observation to the inputs and outcomes that could have produced it. Combine these conditions with what is independently known about the operation. Use the same value for a shared unknown wherever it enters those conditions (for measurements, C.16.IR §§4.2–4.4). Retain the outcomes that fit all the conditions together, without assuming compliance with the constraint under test. Establish that at least one account fits. If none can fit, recheck the observations and assumptions. For a claim about the actual outcome, test whether any compatible account permits a violation and whether any permits satisfaction. A mix leaves the actual verdict open. For a guarantee over a declared domain, one established admissible violation defeats the guarantee even if it never occurred in this run. An outer bound that extends beyond a limit need not contain an attainable violation.

| Constraint family | When to ask | What establishes satisfaction here? |
| --- | --- | --- |
| Type, domain, range | The subject consumes or produces typed values. | Each input and result used in the claim belongs to its declared type, domain and range. |
| Admissibility | The operation or transformation declares guards or conditions on admissible cases. | Every required guard holds for this case and window. |
| Law or invariant | The claim relies on one. | It holds for this case under the stated assumptions. |
| Quantities and units | The operation combines quantities or units. | The case meets the declared quantity, unit and reference-scheme rules. Use the applicable domain rules for any translation. |
| Sensitivity or stability | A robustness, continuity, perturbation, safety-envelope or stability claim needs a bound. | The bound covers the stated domain, assumptions, distance or norm and case. |
| Return shape | The use needs a set, archive, order or other non-scalar shape. | The transformation preserves the required structure here. Substituting a single score for a required set violates it. |
| A.6.4 retargeting | The proposition in bounded-use assertion q is itself the constraint. | Case facts establish that proposition for the indicated use of arrow r, with its invariant, visible loss, conditions and polarity (§4.5). |

An outcome here can support ranking, selection or a current-case judgement. Each still calls for its own method.

#### A.20:4.4 - Gate and policy boundary

An A.21 gate may consume an A.20 result or summary as one declared input. A.20 does not translate `satisfied`, `violated`, or `unresolved` into `pass`, `degrade`, `block`, or `abstain`; A.21 applies the current gate rule to its complete check set.

Every other applicable gate-fit check keeps its own result. A failed or unresolved internal constraint may prevent the aggregate gate decision from passing, but it does not make freshness, system-role fit, channel fit, regulatory conformance, reference-plane crossing, or another independent fact undefined or not applicable.

A performer may defer an expensive required check after a blocking result if the evaluation policy permits. The deferred check remains required and `notRun`. Before deferring a check or losing access to the evidence, identify the checks and reports still owed. Include what the recipient will need to establish a fact later or to make a decision (A.21 §4.6). Check when qualified performers can obtain the evidence while they have access, complete the checks and deliver the reports in time (A.21 §4.4).

#### A.20:4.5 - Retargeting boundary

For a `StructuralReinterpretation` use, receive the A.6.4 arrow r and q, a C.2.1 bounded-use assertion about r. q's ClaimGraph states the invariant, visible loss, named receiving use, conditions, and affirmative or negative polarity. A.20 opens only when that proposition is the named internal constraint. The separate A.6.4 current-case judgement compares current facts with q and returns `satisfies`, `fails`, or `cannot decide`; it is not the A.20 result. If an operation application is also current, identify and test it separately.

A.20 returns only a `ConstraintValidityResult` for that named internal constraint. That result may enter the case basis for the separate A.6.4 current-case judgement; the current facts remain separate, and the result reidentifies neither r nor q and records no application. It leaves `EntityOfConcernRef` as an entity reference and adds no `KindBridge` or UTS row. An isomorphism or lens, including reverse `put` and Put-Get or Get-Put laws, enters only as a separately current reversibility claim under its own governor.

When several inputs receive one description, first find the answers each input allows. For a choice of action, an input with no acceptable action defeats a guarantee over the range. If you can identify that input as the actual one, you have established infeasibility here. Even without identifying it, you can conclude infeasibility here if at least one case still fits the evidence and none of the cases that fit admits an acceptable action. More detail alone cannot then supply an action. If you must act, resolve the conflict or supply the missing means. If each admits an answer but none works throughout the group, the description alone loses a distinction the use requires. If an answer is common to the group, can the recipient obtain it in time? For a guarantee based on the description alone, find a way of using the receiving operation that returns an answer in the common set on every required occasion. A possible correct return still allows failure. If the recipient can choose a reliable way already, correct the use of the operation. Otherwise reconsider the operation, the available means or the information it can use. For a finding about one actual return, compare it with what that case requires, applying §4.3 if the case is uncertain. If the job also calls for reconstructing the source, check which further distinctions that takes.

Use F.9 separately only when the current claim also needs an obtaining semantic correspondence between two F.17 local senses. Keep its bounded-use claim, optional `CL`, evidence, and reliance separate; A.20 creates none of them.

#### A.20:4.6 - Neighboring claims

A.20 keeps only the result content needed to reuse the internal-constraint finding. When another claim is current:

- `E.17` defines publication relations and faces;
- `E.18` defines structure positions, transfers, paths, crossings, and `PathSlice` identity;
- `G.11` defines refresh planning and performed refresh work;
- `C.27` defines temporal-claim adequacy;
- `A.21` defines check applications, profile use, gate aggregation, and decision consequences;
- `A.10` recovers provenance and bounded reliance; the support pattern defines each evidence relation and `B.3` governs assurance; and
- `A.15.2` defines WorkPlans; an asserted dated Work uses the admission grounds in §4.1.

Citing an A.20 result in one of those claims does not copy that consumer's identity, scheduling, publication, or policy fields into A.20.

### A.20:5 - Worked cases

#### A.20:5.1 - Satisfied unit-conversion constraint

For the numerical Celsius input `c` and numerical kelvin output `k`, the only required constraint here is `k = c + 273.15` and `k >= 0`. The temperature is `k K`. For an input of 25 °C, this rule requires 298.15 K. Suppose a tester reads that output from `TemperatureConversion-7` and checks both the formula and non-negativity. The combined constraint is `satisfied` for this case and window. Now suppose the tester copied 298.15 K from the formula. That gives the expected value. To learn what the converter returned, look for the output of this run. If you can observe only what the recipient received, trace any intervening changes and check what converter outputs could have produced that observation (§4.3). In the observed run the tester records the input, formula edition, observed output and finding for the evaluation window. The local summary is `satisfied`. To use it again, check the input, edition, assumptions and window against the receiving case. A gate decision requires its own rule. To attribute the work, establish separately which system performed the conversion, which checked it and which acted on the finding (§4.1).

#### A.20:5.2 - Violation and missing-witness variants

If the implementation returns 297.15 K for 25 °C, that output violates the formula constraint. The exact output may be unavailable while an applicable bound still settles the question. An output in the interval [296, 297] K cannot equal 298.15 K, so that bound also establishes a violation. An interval [298, 299] K establishes non-negativity but leaves exact equality open. With that evidence the combined constraint has outcome `unknown`. If the evaluation was never performed, its state is `notRun`. A separately commissioned execution is still due. A lost report alone leaves even the occurrence of the test open.

#### A.20:5.3 - Lossy retargeting

A.6.4 arrow r relates an episteme about a detailed equipment classification to one about three maintenance classes. Claim q states that under the specified conditions each source case retains its prescribed maintenance action and loss of manufacturer distinctions is acceptable for this use. To test q as an internal constraint, compare the action each case requires with the one recovered in its class. Match each unit and its operating circumstances to the applicable equipment instructions to recover the prescribed action or permitted alternatives. If the required action is unique, two different prescriptions in one class defeat a single class answer. For a different claim allowing any prescribed alternative, test for a common permitted action throughout each class and check that the class instruction actually gives one (§4.5). Even when all units call for the same action, the class instruction can prescribe the wrong one. One mismatch gives `violated`. Establish agreement across the claimed range and permitted loss for `satisfied`. A sample alone leaves unexamined cases open. Return `unknown` if deciding facts are missing. No reverse mapping is required. Judge the current case separately under A.6.4 (`satisfies`, `fails`, `cannot decide`), including q’s conditions. Production of the receiving episteme is a separate operation.

### A.20:6 - Bias annotation

- **Status bias.** A green field or class label can look like a result. Recover the constraint application and case.
- **Gate bias.** A local constraint result can look like permission or release. Keep the gate decision separate.
- **Checklist bias.** A familiar list can look universally required. Select only the constraints triggered by the subject and use.
- **Formalism bias.** A reversible optic can look more rigorous than a lossy but adequate case. When q's proposition is the named internal constraint, test that proposition under its stated invariant and loss boundary; keep any separately claimed reversibility relation under its own governor.

### A.20:7 - Check the ordinary local result

For an ordinary A.20 use, check only these five points:

1. **Subject and constraint (`CC-A20-1`).** Name the subject and the constraint and edition being applied.
2. **Case and applicability (`CC-A20-2`).** State the assumptions, case facts, scope, evaluation window, and why the constraint is `required`, `optional`, or `notApplicable`.
3. **Evaluation and outcome (`CC-A20-2`).** Report `evaluated` or `notRun` for an established evaluation state. Keep a required check whose performance or result is unestablished visible as a missing ground. Give `satisfied`, `violated`, `unknown` or `error` for an evaluated applicable constraint according to its own outcome rule.
4. **Support (`CC-A20-1`).** Give the witness, counterexample, missing-information reason, or error reason that supports that result.
5. **Complete summary (`CC-A20-3`).** Use `ConstraintValiditySummary=satisfied` only when the complete declared required set is nonempty and every member was evaluated and satisfied.

A specialist constraint such as a stability bound, return-shape condition, or retargeting invariant is present only when its trigger in section 4.3 applies (`CC-A20-4`).

#### A.20:7.1 - Extensions only when another use is current

| Trigger | Additional check | Pattern |
| --- | --- | --- |
| A gate consumes the result | Keep every applicable GateFit result independently recoverable; an A.20 failure changes only the A.21 aggregate under its current rule (`CC-A20-5`). A deferred required check remains `notRun` (`CC-A20-6`). | `A.21` |
| The proposition in an A.6.4 bounded-use assertion q is the named internal constraint | Apply A.20 to that proposition for the stated case and return only its `ConstraintValidityResult`; keep r, q, any operation application, and the A.6.4 current-case judgement separate. A Bridge or reversibility claim enters only when separately current (`CC-A20-8`). | `A.6.4`; add `F.9` only for a separate semantic-correspondence claim |
| Publication, structure, time, refresh, evidence, assurance, or Work is current | Keep those claims in their own result or relation and follow the pattern (`CC-A20-9`). A.20 adds no publication-face, path, slice, scheduler, gate-profile, or gate-algebra fields (`CC-A20-7`). | `E.17`, `E.18`, `C.27`, `G.11`, `A.10`, `B.3`, or `A.15`, as applicable |

### A.20:8 - Common mistakes

| Mistake | Why it fails | Repair |
| --- | --- | --- |
| Class label as truth | `LipschitzBounds` or `TypeDomainRange` does not identify the constraint application. | Name the constraint, edition, case, test, and result. |
| `abstain` for everything missing | Not applicable, not run, unknown, and policy consequence require different actions. | Keep applicability, evaluation state, outcome, and gate consequence separate. |
| Missing required result joins to pass | A neutral element erases incompleteness. | Use the complete required-set summary rule. |
| Constraint failure suppresses GateFit | Independent repair information disappears and results depend on evaluation order. | Preserve each applicable result; let A.21 combine them. |
| A.20 becomes a package architecture | Publication, paths, refresh, and gate fields are copied into a local result. | Keep only the result and cite the consumer's pattern. |
| Entity reference becomes bridge | Retargeting and semantic correspondence are confused. | Use A.6.4; add F.9 only for a separate cross-semantic claim. |

### A.20:9 - Consequences

The result retains the local finding and its reuse conditions. The summary rule prevents a missing required check from counting as success; a gate can retain useful independent findings even after one internal failure. The cost is that a consequence-bearing use must name its required constraint set and cannot hide policy inside A.20 status words.

### A.20:10 - Rationale

Constraint truth, knowledge about that truth, and a policy response are different. A.20 records the evaluation result. The constraint's own pattern defines the truth condition. A.21 or another consumer decides what follows. Keeping those steps separate preserves independent findings across evaluation order and leaves policy consequences with the receiving decision.

### A.20:11 - SoTA echo

| Practice comparison | Adopted move | Limit |
| --- | --- | --- |
| Refinement-type, property-based, and proof-carrying validation | Name the property, case, outcome, and witness rather than publishing an unqualified validation label. | A witness supports only the stated property and case. |
| Dimensional analysis and assumption-bound numerical validation | Keep quantity, unit, domain, assumptions, and validity region with the result. | The check does not define unit conversion or comparison policy. |
| Safety and assurance practice | Keep technical finding, evidence use, assurance, and decision consequence separate. | A complete record does not make the tested constraint true. |
| Current FPF A.6.4 retargeting | Use the proposition in q as A.20's constrained subject only when it is a named internal constraint; keep r, q, any application, and the separate tri-state current-case judgement distinct. | A semantic Bridge is a separate F.9 relation and use claim. |

### A.20:12 - Relations

- `E.18` places independently defined transformation and adjacent values in a selected transformation-flow structure.
- `A.6.1` and `E.20` define operation and mechanism content whose named constraints may be tested.
- `A.6.4` defines the retargeting arrow r, the separate bounded-use assertion q, and the separate current-case judgement. A.20 may test q's proposition only when it is a named internal constraint; any operation application remains separate.
- `A.21` consumes check results and defines gate-policy consequences without suppressing independent applicable results.
- `E.17`, `G.11`, `C.27`, `B.3`, and `A.15` govern publication, refresh, temporal, assurance and Work claims. `A.10` recovers provenance and bounded reliance on independently established support.
- `F.9` applies only when an additional semantic correspondence is current.
- `C.2.1` supplies result-episteme identity.

### A.20:End
