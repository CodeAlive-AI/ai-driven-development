## C.32.ACE - Architecture Characteristic Eval Programs

> **Type:** Architecture eval-support subpattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.ACE:1 - Problem frame

Use this pattern to test an architectural characteristic, compare designs or detect deterioration. A system still gives the right answers. Why has its response time changed? Does the design still have room for the next change?

**First move.** Take a use the design must support and the question the assessment should answer. Trace what it takes to provide that use. Compare what could fail, vary in cost or take longer, including differences between two working designs or between past and present performance. Check the project criterion and any result that might settle the question. To detect deterioration, turn the criterion into a [fitness function](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) and see whether it would expose this loss.

Typical entry phrases:

```text
"How can we tell if a change has introduced a forbidden dependency when the number of violations stayed the same?"
"The monitor is useful, but is this a reading, a test failure, or a decision input?"
"Two methods, roles, system variants, or AI workflows need fair comparison against the same architecture characteristics."
```

**First useful result.** Explain which observation or argument will settle the question, what could escape the check and who could act on the result. A bound can settle a limit for one design. To compare two designs, check the remaining criteria for each under comparable conditions ([§5](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices)).

Start with the criterion from the project criteria set (C.32.ACS) or the relevant part of a quality claim (C.25). A reading under that criterion can support a comparison, a decision or the next design attempt. Establish what follows under the rule for that use.

Define the operation, what will trigger it, which configurations and conditions it covers and how to interpret its output. For a comparison, establish parity where the inference depends on it. Include the purpose, scope, selectors, scheme of reference and the result the recipient needs.

An ordinary account can suffice. Use `ArchitectureCharacteristicEvalProgram@Project` below when preserving the connections in one record helps. It is a local form. The reusable evaluation Method (A.3.1), its MethodDescription (A.3.2), a WorkPlan (A.15.2), actual Work (A.15.1) and a result each need their own grounds.

A laboratory may be the evaluating System. To credit a particular operator, establish the contribution of that operator. A performed measurement keeps its C.16 time stance. The Work has its own extent.

```text
ArchitectureCharacteristicEvalProgram@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureEvalProgramProjectUseRelationRef?: U.RelationRef governed by the exact eval-program-use or work-use pattern
  claimScopeRef: U.EntityRef referencing one U.ClaimScope
  selectedContextSliceRefs:
  effectiveReferenceScheme:
  referencePlane?: when interpretation depends on it
  evaluationWindow?: when the evaluation or receiving use depends on time
  inputProjectionRefs?: when selected projections are used
  evaluatedCriteriaSetRef?: when evaluating a row from this set
  evaluatedCriteriaRowRefs?: the evaluated rows from that set
  evaluatedQBundleSlotRefs?: the evaluated slots from C.25
  evaluatedCandidateRefs?:
  evaluatedBearerOrSelectedStructureRefs:
  evalPurpose: characterizeCurrentArchitecture | compareCandidates | monitorEvolution | prepareSelection | triggerNextSynthesis
  evalQuestion:
  parityFrameRef?: when the receiving inference depends on comparable conditions
  evalScope: singleCriterion | coupledCriteria | qBundleSlice | variantPortfolio | holisticUseSlice
  evalOperation: measurement | simulation | benchmark | scenarioWalkthrough | test | monitor | expertReview | evidenceAudit | analyticalDerivation
  triggerMode: onePass | batchComparison | continual | onChange | manualOnDemand
  resultForm: reading | band | rank | dominanceRelation | tradeoffFront | qualitativeState | evidenceFinding
  runContext: designTime | laboratory | pipeline | production | workReview | decisionPrep
  measurementOrObservationMethodRefs?: when the evaluation relies on measurement or observation
  methodDescriptionRefs?:
  evaluationWorkRefs?: FinSet(U.EntityRef constrained to U.Work)
  evaluationWorkAttributionRefs?: FinSet(U.RelationRef constrained to obtaining performedUnderAssignment relations)
  evaluationOperationApplicationRefs?: subject-pattern relation or A.6.1 application references
  evaluationResultRefs?: typed result references accepted under the definition and test for each result
  uncertaintyAndMissingDataPolicy:
  proxyRisk: material risk, unresolved risk, or reason no material proxy risk was identified
  protectedCounterCharacteristicRefs?: when a loss needs protection
  comparisonPolicyRef?:
  receivingUseRef:
  refreshOrRetireCondition:
```

Here `@Project` is a compatibility and retrieval cue only. It supplies no project entity, composite-work identity, context, authority, viewpoint, or parthood. A program local to one project names both the composite `U.Work` in `projectWorkOccurrenceRef` and the obtaining program-use relation in `architectureEvalProgramProjectUseRelationRef`; either field alone is insufficient. `evalOperation` states the intended operation family in the program record, not a run or application. Each `evaluationWorkRef` names one independently identified `U.Work` occurrence whose performers have A.13 cores and which A.15.1 admits independently. `evaluationWorkAttributionRefs` are optional and appear only when the record or receiving use represents precise assignment-bound attribution; any present ref resolves through F.6 to the same obtaining A.13 assignment, and its absence or failure alone leaves independently admitted Work intact. If that same finding questions a premise consumed by Work admission, recheck the premise and dependent conclusions. Any A.6.1 application binding and each typed result remain under the applicable patterns. A program, Method, MethodDescription, Work occurrence, operation application, assignment, attribution, and result never substitute for one another.

An available measurement can displace the criterion it was meant to assess. The team may lose a useful alternative or keep improving an indicator while performance in use declines.

A comparison can tell you where a candidate loses and what to try next. For a suspected error, compare what was promised or predicted with what happened under the stated conditions. If they differ, use §4, step 9 to investigate why. A worse score alone can leave both the design and the prediction sound. Establish any resulting unplanned rework separately.

The result identifies the candidates, bearers or structures, the conditions of evaluation, the intended result form and its receiving use. A comparative inference retains its parity conditions. An actual result is established separately under the rule for its result kind.

If neither an applicable C.32.ACS criterion nor a declared C.25 slot supplies what is to be evaluated, establish that criterion first. For measurement validity, composite-quality modeling, explicit comparison, selection, publication, evidence, assurance or an architecture decision, use the pattern governing that result.

Common exits by claim kind:

- `C.32.HCS` and `C.32.ACS` when the evaluation still needs a criterion. A declared `C.25` Q-Bundle slot can already supply it.
- `C.16` for measurement validity, readings, units, uncertainty, or comparability claims.
- `C.25` for Q-Bundles and composite quality families.
- `E.13` when an eval result or dashboard starts replacing the declared architecture concern.
- `C.32` for candidate synthesis, `C.32.MLAO` for residual input, and `E.23` for repeated improvement feedback.
- `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, and `G.5` for selected-set result declaration. For publication, use E.24.PUB for the occurrence and audience availability, and E.17 when a source-backed face and source return are needed.
- The subject rule for an evidence claim's required support; `A.10` when its source-to-use account needs recovery or replay, and `B.3` for a named assurance claim.
- `C.32.PAD` for project decision.

### C.32.ACE:2 - Problem

Which arrangement is proposed or prescribed? What effects, if any, are predicted for it, and under which conditions? Even if the implementation follows the decision and the new function works, the system may perform earlier work less well.

One evaluation can answer several questions. Does this design pass? How far is it from the limit? What did we gain or lose compared with another design? A test for a violation can settle the first and leave the others open. A design can lose a comparison without violating any expectation. Which feature of it could improve the next design?

A source may call a test, a monitor, a mathematical expression or an evaluation procedure a “fitness function”. Recover which operation it supplies and what its output establishes.

### C.32.ACE:3 - Forces

| Force | Tension |
|---|---|
| Variant learning | Candidate architectures may be valuable even when they lose the selection being made. |
| Fair comparison | Comparison needs the context, budgets, windows, scale-appropriate units and missing-data treatment on which its inference depends; other results retain their own use conditions. |
| Trade-off pressure | Improving one architecture characteristic can worsen another. |
| Automation value | Frequent automated evals reveal drift early, but their results can be overread. |
| Error prevention | Some eval operations are tests, yet error checking must not replace variant comparison. |
| Evolution | A useful eval can expire when the source-currentness relation, environment, identified constituent or encompassing whole, or the scale window changes. |

### C.32.ACE:4 - Solution

**How can we tell whether the architecture still serves its purpose?** Take the relevant [criterion](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs4---solution) or [contribution to a Q-Bundle](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading). Where both matter, keep their connection.

Use these steps for the question still open.

1. Cite each criterion in its set or bundle. Recover the property, population and rule. Is success required in every case, on a particular fraction of occasions or for the aggregate?
2. What must the evaluation support? Characterise a design, compare candidates, locate a trade-off, detect a change or decide what to investigate next.
3. Identify the candidates, bearers and structures. Which claims concern the chosen arrangement and which concern what it achieves in use?
4. Identify the `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership and effective reference scheme. Preserve each declared selector. Include any plane, time stance, observation window, input projection, budget, units, admissible inputs and treatment of missing data that the answer depends on. Establish comparability for the inference required. For an atemporal structural judgement a window may be irrelevant. Actual work still has an extent in time.
5. **What has to work together?** For a configuration you can commit to, establish the [required combination](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading) there. For a guarantee across operating modes or choices left to others, cover the entire promised range. If the same readings permit both success and failure, establish the missing relation or use a sufficient result for the whole. For a required share with a known positive total, [bound the failures](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25193---roll-up-caution). The share falls short if failures must exceed the allowance. It meets the target if they cannot exceed it. Otherwise narrow the bounds.
6. **Derive the evaluation operation from the unresolved difference.** Account for any required test or independent assessment. Reuse sufficient results where allowed. For an unresolved question, work back from the criterion to something the evidence leaves open. Vary it within the conditions of use and work out the result again. Vary the workload as well as the arrangement where either can change. Look for two cases that fit the evidence so far but call for different judgements. Follow the two cases back to where they differ. Ask what trace each would leave, when you could still inspect it or which premise you could establish to rule one case out. If their traces can coincide, try a different input, an earlier observation or a bound that covers both cases. If failure could prevent recording, obtain the starting events from a source that would still register them.

   * For a consequence of the structure, trace the action through it. A walkthrough can reveal an obstruction. If the architecture must exclude an interaction, check whether any permitted configuration enables it, even if no run has used it. For a calculated bound give the derivation and premises. To transfer a model or simulation result to an installation, establish the correspondence the conclusion needs.
   * For actual performance, obtain evidence of that performance. For a comparison, exercise the alternatives under conditions that expose the difference and meet the parity conditions. If the scope of the evidence is doubtful, audit how it was obtained.
   * For a requirement on every admissible case, one established violation suffices to refute it. To affirm it, cover the range by evidence or argument. For a share, return to step 5 and [F.12 §6.2](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/17-f-12-evaluate-promise-fulfilment-from-work-evidence.md#f1262---which-unresolved-cases-could-change-the-verdict) if eligibility is uncertain.

   **Construct a fitness function.** Specify how to obtain the value of the characteristic on the chosen subject under the stated conditions and how to compare it with the criterion. For a proposed change, do this before implementation. If the system still performs the required operation while this quality deteriorates, [would the evaluation tell the difference?](144-c-41-qc---qualify-checklist-criteria-and-checking-means.md#c41qc42---construct-a-discriminating-challenge) For later comparisons keep the readings and their conditions even on a pass.

   **What counts as a new violation?** Identify the forbidden relations in the proposed structure. A strict rule admits none. To tolerate only existing exceptions, match each violation to an exception still in force. Removing one violation can hide a new one in the count. If a repair ends an exception, remove it from the allowed set before the next comparison. When parts move or change names, establish which relations correspond across versions ([§5](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices)).

   **When should it run?** Test the affected characteristics alongside [behaviour](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) on each relevant change. [Recheck which parts the result depends on](../../dpfs/engineering-dpf-suite/syse/58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3643---construct-and-exercise-the-observation-path). If the property can deteriorate between releases, [allow time for observation, reporting and response](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43451---coordinate-recurring-work-and-separately-timed-actions). If the loss can disappear between observations, capture the event or limit the claim.

   Use a test for a stated expectation or constraint. For an actual evaluation identify each evaluating System at the claimed scale (A.13) and establish the Work from its history, Method, extent and containing System (A.15.1). Establish any commissioned personal contribution or independent assessment on its own terms. Use `evaluationWorkAttributionRefs` for precise assignment attribution and an operation-application relation only when its predicate applies.
7. Specify what the recipient needs to establish or decide. Establish the reading, range or qualitative finding on its own scale. To rank designs or find a trade-off front, [compare them](../07-cluster-a-v---constitutional-principles-of-the-kernel/46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm4---solution) under the applicable preferences. Show where the comparison leaves alternatives incomparable. Compare the reading separately with the [operating limit and the prediction](../05-part-a---kernel-architecture-cluster/38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a44---solution---one-bounded-comparison) for this design. A pass can refute a predicted bound. Recheck its premises before relying on it again. For a proposed addition, work back from the limit. What margin must the existing design leave under the same conditions? Which interactions could invalidate simple addition?
8. Trace a proposed improvement to the parts, people and resources it would change. Follow those changes into their other uses. For each use at risk, check the effects under the same proposed design. Compare them with any prediction and check each applicable limit separately. Retain the grounds for any risk you set aside. Keep all binding conditions in force when ranking eligible designs.
9. **Which decision should we revisit?** First check whether a change in how we observe or compare could account for the difference. If performance fell short of the limit or prediction, test whether the implementation followed the architectural decision. Where it departed, compare with a conforming implementation under comparable conditions if you can. Account for any other differences that could explain a recovery. Where you cannot make the comparison, distinguish the departure you found from its possible effect. If a compliant implementation still falls short under the assumed conditions, revisit the prediction and the decision. A departure can also mask an inadequate design. If the circumstances have changed, reconsider the intended use and criterion. [Choose a repair](91-c-32-fail---architecture-failure-recognition-and-repair.md#c32fail4---solution) on the grounds that survive ([§5](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices)).
10. Specify the receiving use and give the result to those responsible for it (§12). Which changes in criterion, candidate, bearer, structure, environment, comparison conditions or source assumptions would affect it? Reuse what still applies. Revise or retire the operation where its grounds fail.

**Stop condition.** Stop C.32.ACE when the account makes the evaluated rows or slots, subject, purpose, operation, result form, receiving use and necessary conditions recoverable, including parity for a dependent comparison and material proxy risks or protected losses. Retain an adequate existing evaluation program; a changed premise identifies what to revisit.

**Lowering condition.** Use each result only for claims supported by its evaluated subject, criteria, operation and conditions. Missing data, uncontrolled proxy risk or failed parity blocks the inference that depends on it; retain independently usable readings and qualified reports. Publishing such a report does not itself claim the unavailable comparison or decision. Reuse a program for new candidates when its conditions apply, or revise the affected operation when they do not. Use ACS for a missing or wrong criterion, C.16 for measurement validity and C.25 for a composite quality; comparison, evidence, assurance and decisions retain their own rules.

### C.32.ACE:5 - Worked slices

**How much time is left for a cold start?** A team compares two designs for substitutability, evidence reuse and latency subject to a safety constraint. The latency test starts at receipt of a request and ends with delivery of the correct result. Include startup. The operating limit is 100 ms inclusive. On one design, under the specified workload, a warm request takes at most 70 ms and a cold start adds at most 10 ms. Together the bounds give 80 ms. Even if the second bound lapses, a bound of 20 ms extra would suffice. With the warm bound still in force, even 30 ms extra fits the limit. Check each changed interface for evidence reuse and establish the other criteria for the same design. Repeat for the other design. If the operator chooses the mode, include every mode left open.

**A change passes the functional test.** The reply is still correct. The architect predicts that both bounds will hold after this change if the design is followed. The team computes the margin as 100 ms less elapsed time and checks for a negative margin. A cold request takes 106 ms under the specified conditions. The margin is −6 ms. Which earlier ground has ceased to apply?

**Our response time passed the test. Can we add another step?** The design called for one lookup. A trace shows two. Restore the single lookup. Verify that the implementation now follows the design in every respect relevant to the prediction. Repeat the cold request under the specified conditions. At 96 ms the margin is 4 ms. That run passes the 100 ms test and contradicts the predicted bound of 80 ms. Check the two component bounds and whether they cover the entire path.

Suppose the new step adds exactly 6 ms in sequence and leaves the rest unchanged. We need at most 94 ms for the rest. Repeating the 96 ms performance would give 102 ms. With a measurement error of at most 2 ms either way, the same reading allows 94 to 98 ms. It still settles the present test and refutes the prediction. For the proposed change, 100 and 104 ms are both possible if both endpoints are attainable. Measure more precisely or test the changed design before relying on it.

Return to the single lookup without the extra step. If the request instead takes 103 ms end to end even with one lookup under the assumed conditions, enforcing the lookup rule alone will not repair this case. Reconsider the prediction behind that rule. To extend a pass to every request we need a bound or coverage of the full range ([§4](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution)).

**Changing the promise.** For a different promise that every applicable request finishes in under 100 ms, one verified 240 ms request in the required operating conditions violates the promise. A computed 240 ms case in the design model defeats that model’s guarantee if the case is admitted. A claim about the installation needs grounds connecting the case and the response to that installation. For a requirement that at least 95 percent of this period’s requests finish in under 100 ms, a complete period of 99 requests at 50 ms and one at 240 ms passes. With a known total below 20, a single slow request defeats the 95 percent requirement, since it accounts for more than five percent. With 20 or more requests and the remaining times unknown, it can leave the verdict open. Keep the operating requirement when exploring alternatives. A candidate that fails it can still help explain the resource or interface trade-off. A different requirement needs a decision by whoever can change the commitment.

**One forbidden dependency, again.** A structural rule forbids static references from billing to private catalogue tables. Count each distinct source–target pair once. One old reference to a private price table is tolerated until removed. A patch removes it and adds a reference to a private discount table. The total stays at one. Compare the source and target of each reference with the exception. The patch fails the check for new violations. Apply just the removal instead. The exception lapses. Restoring the price reference later would then fail too. A scan of static references alone leaves open which calls the running system can make ([§4](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution), step 6).

**BIM digital twin.** The operator must be able to withdraw a filter along its prescribed service path. Compare two proposed placements against the same as-maintained geometry and the same clearance requirement. Both show an access hatch. In one, a fixed beam crosses the filter’s required travel, so that placement fails the modelled access test. An unobstructed service path can settle the clearance row for the other placement. To rely on the result for the installed room, establish that the geometry used for the test still describes it.

**Method-family architecture.** A review-Method family has ACS rows for evidence reuse and change reach. If source wording also says “role substitutability,” use `E.10.ROLE` and `C.32.ACS` to bind the exact recovered subject and predicate—such as substitutability among local system-role kinds under A.2.7, not among holders or assignments—before ACE evaluates it. A separate C.25 bundle covers teachability. ACE defines a batch evaluation over three Method variants. One variant loses on teachability but reveals a reusable evidence relation; C.32 may use it as a stepping stone.

If the comparison asks whether a learner can design a review, determine which criteria, alternatives and checks the teaching material already supplied. For independent design, check what an earlier attempt and the record of help already establish. For a new assessment, give the learner the work and the commission, leaving the design choices under assessment open. Obtain the learner’s proposal before suggesting what to look for or showing others’ designs. Establish which choices the learner made and on what grounds. Choosing correctly among supplied alternatives can demonstrate their use. A design the learner developed and justified, with its available help recorded, provides evidence for that part of the design claim. The three Method variants in the evaluation alone establish no learning effect.

**AI-agent workflow.** A model-supported workflow has candidates with different function graphs and tool boundaries. ACE evaluates latency, evidence refresh, policy controllability, and rollback under the same task set and evidence window. A benchmark score is not the architecture decision; it supplies one eval reading inside the parity frame.

**Hospital escalation.** A hospital escalation team has ACS rows for decision latency, accountability clarity, and evidence custody. Any source “role continuity” or “role-boundary” criterion first goes through `E.10.ROLE` and `C.32.ACS`, which binds the exact subject and predicate—such as continuity of assignment occurrences and their holder Systems, or a boundary among exact participant relations. ACE evaluates two recovered architecture variants under the same incident scenarios and handoff evidence window. Test the required staffing coverage and safety constraints in both, including any shift change that could leave an escalation unattended. The result can feed comparison or the next synthesis pass; staffing choice remains with the receiving decision pattern.

### C.32.ACE:6 - Kind and Receiving-Claim Boundary

Use C.32.ACE to frame the architecture evaluation, using its local record when useful, and to keep criterion, reusable evaluation Method, MethodDescription episteme, intended operation family, planned evaluation, dated evaluation Work, operation application, typed result, comparison input, selection input, and decision input distinct. The local record admits no new U-kind. Use A.3.1, A.3.2, A.15.2, A.15.1, and A.6.1 for their respective objects and relations; use the pattern that defines and tests each result. C.32.ACE does not define starter characteristic selection, ACS scale-row construction, measurement validity, Q-Bundle normal form, candidate synthesis, comparison policy, final selection, local choice, G.5 selected-set result declaration, publication, or an architecture decision. When those claims are current, use `C.32.HCS`, `C.32.ACS`, `C.16`, `C.25`, `C.32`, `A.19.CPM`, `A.19.SelectorMechanism`, `C.11`, `G.5`, or `C.32.PAD` as applicable. For publication, use E.24.PUB for the occurrence, form, carrier, audience, bounded use and availability, and E.17 when a source-backed face and source return are needed.

### C.32.ACE:7 - Conformance requirements

| Requirement | Required result |
|---|---|
| `CC-ACE-1` | Every eval references declared ACS rows or C.25 Q-Bundle slots. |
| `CC-ACE-2` | Every eval names evaluated candidates, bearers, or selected structures. |
| `CC-ACE-3` | Purpose, scope, eval operation, trigger mode, result form and run conditions are recoverable; parity is established when the receiving inference depends on it. |
| `CC-ACE-4` | Measurement claims require `C.16`; composite quality claims require `C.25`. |
| `CC-ACE-5` | Before receiving work relies on an eval result, its missing-data treatment and material proxy risks are understood, with relevant constraints and counter-characteristics protected. |
| `CC-ACE-6` | Source-side "fitness function" wording retains its source meaning; any FPF object or claim is identified by the operation, expression or relation meant. |
| `CC-ACE-7` | A check or test is admitted only as one eval operation when an expectation or hard constraint is being inspected. |
| `CC-ACE-8` | The eval result does not select, decide, certify, or carry an architecture-adequacy claim by itself. |
| `CC-ACE-9` | A project-local program names both `projectWorkOccurrenceRef` and `architectureEvalProgramProjectUseRelationRef`; the suffix or either reference alone asserts no locality. |
| `CC-ACE-10` | The record separately identifies any reusable Method, MethodDescription, planned evaluation, dated evaluation Work, operation application, and typed result that the use needs; `evalOperation` or `resultForm` supplies none of those occurrences or identities. |
| `CC-ACE-11` | Each evaluation binds its exact claim scope, relevant context slices and reference scheme, with every declared selector and all interpretation, time, projection and parity conditions required by its operation or receiving inference. Labels such as `evalScope` and `runContext` do not supply those bindings. |

### C.32.ACE:8 - Common failures and repairs

| Failure | Symptom | Repair |
|---|---|---|
| `SourceFitnessTermAsFPFObject` | The source label "fitness function" hides which operation, rule or expression is meant. | Recover that source meaning. Frame the needed architecture evaluation through ACE while retaining the function, test or monitor as its own contribution; an ordinary source-local label may remain. |
| `EvalAsCriterion` | A benchmark, monitor, or test is named as the architecture characteristic. | Return to ACS; name the criterion, bearer, scale, proxy risk, and protected counter-characteristics before writing the eval. |
| `TestModeAsEvalWhole` | The team only asks whether one candidate passes while the work question is variant comparison. | Check whether that result settles the comparison with what is known about the other variants. Evaluate any remaining differences that matter. |
| `UnfairComparison` | Candidates are compared under different budgets, evidence windows, environments, or missing-data rules. | Establish the comparison's required parity or withhold the unsupported comparative inference. Retain readings that remain usable under their own conditions. |
| `ResultAsDecision` | A rank, score, pass, or dashboard reading selects the architecture. | Use the result only for a claim supported by its grounds and conditions. Use A.10 when a replayable evidence-provenance account is needed, or the result as comparison input when comparison is current. Use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, `G.5` for selected-set result declaration, and `C.32.PAD` for a project architecture decision. For publication, use E.24.PUB for the occurrence and audience availability, and E.17 when a source-backed face and source return are needed. |
| `SingleIndicatorGoodhart` | Work improves one optimized indicator while an unmeasured architecture concern worsens. | Check the effect on the protected outcome, retain the necessary guardrails and open `E.13` when proxy-to-value drift appears. |
| `LosingVariantAsError` | A candidate that lost a planned eval is recorded as a mistake. | Keep the comparison. Check separately for a violated expectation and for any resulting rework. Retain useful learning in the variant archive. |
| `ProgramAsRunOrResult` | The ACE record is said to execute, measure, evaluate, or produce the result, or one generic `resultRef` hides the result kind. | When reporting the evaluation `U.Work`, establish each claimed performer through A.13 at the scale of the Work, then admit that occurrence under A.15.1. Where the result alone is at issue, examine its grounds under the applicable result pattern. Add an attribution ref only when the record represents precise assignment-bound attribution; missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds hold. Add an operation application only when it independently obtains, and identify the typed result under the applicable pattern; keep the ACE record as the evaluation framing record. |

### C.32.ACE:9 - Consequences

| Consequence | Benefit | Cost |
|---|---|---|
| Evals are typed evaluations over declared criteria. | Variant comparison can proceed without collapsing criteria, readings, and decisions. | The receiving inference must have its required conditions; comparative use needs the applicable parity basis. |
| Expectation-failure tests remain one eval operation when their expectation is declared. | Error prevention remains available without replacing optimization. | Some pass-fail dashboards can no longer drive decisions by themselves. |
| Losing variants remain useful. | Architecture exploration keeps stepping stones and source-space learning. | The variant archive needs deliberate upkeep. |
| Proxy and counter-characteristic risks are explicit. | Goodhart pressure is visible before eval results drive work. | More rows may remain monitored as guardrails rather than optimized. |

### C.32.ACE:10 - Rationale

An architecture-characteristic eval program connects declared criteria to the evaluation result needed by receiving work. It explains what will be observed or derived, under which conditions, and how that answer can be used. A comparison adds the parity conditions on which its inference depends; every answer comes from its independently established result kind. It does not answer "what is the criterion?", "is the measurement valid outside this use?", or "which architecture must be chosen?"

The pattern is architecture-specific because it evaluates selected structures and architecture characteristics. The same eval form can be used in system, organization-as-system, built-asset, episteme, work-occurrence, discipline, AI-agent-setup, and C.36-recovered cultural-evolution cases once the admitted holon being described has been identified in each case. It can also evaluate Method-side, Work-side, evidence-side, local-kind, classification, or assignment structures after the described holon, the defining or constraining ClaimGraph located through the subject pattern, the bearer and predicate, and the scale rows are rebound. Unresolved “role” wording goes through `E.10.ROLE`; the pattern does not admit Methods, roles, practices, or cultures as holon kinds by label.

### C.32.ACE:11 - SoTA-Echoing

**How can a team notice a loss while it can still revise the design?** Compare checking the arrangement with observing the consequence it was meant to secure. Each can reveal a failure the other misses.

| Source to inspect | Why this source is load-bearing here | Transfer into ACE | Blocked overread |
|---|---|---|---|
| Anatoly Levenchuk, *A Mistake Is Not an Alternative!* (Russian seminar, 22 March 2026), slides 3–4 and 10 | Distinguish a variant, its prototype, admission to comparison, allocation of resources and the choice for implementation. Separate comparing alternatives from looking for errors. | Use §4 to state what the comparison should yield. Retain what a losing design taught us (§5). | One test can settle a stated question. Losing a comparison alone establishes neither a violation nor unplanned rework. |
| Ford, Parsons, Kua and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`), [fitness function-driven development](https://www.thoughtworks.com/en-gb/insights/articles/fitness-function-driven-development) and Levenchuk, *Systems Engineering* (R8), ch. 5 | Fitness functions let designers evaluate an architectural aim as the system changes. R8 considers a narrowing margin while performance is still acceptable, a departure from the design and a mistaken prediction. | Adopt evaluation alongside functional tests. In §4 steps 6–9, investigate a threatened loss in time and distinguish its possible causes before choosing a repair. | A loss need not identify a unique cause. Recheck the use and the measurement. |
| [Shopify’s app rewrite](https://shopify.engineering/shopify-app-rebuild) | The team checks its rules for cross-platform consistency in continuous integration and can test the same merchant activity on both platforms. | Adapt the two questions in §§4–5. A check on structure can expose a departure early. Exercise the operation too where the expected performance remains uncertain. | Matching implementations can share a defect. |
| [Shopify, enforcing modularity with Packwerk](https://shopify.engineering/enforcing-modularity-rails-apps-packwerk), [Packwerk limitations](https://github.com/Shopify/packwerk#limitations) and [ArchUnit §8.6](https://www.archunit.org/userguide/html/000_Index.html#_freezing_arch_rules) | Shopify records existing exceptions and checks new references. ArchUnit can forget repaired violations so a recurrence is reported. | In §§4–5 compare each violation with the exceptions that still cover it. | Check what the analyser recognises. Packwerk follows static constant references. That leaves method calls through objects passed at runtime outside its check. |
| [Netflix, Safe Updates of Client Applications](https://netflixtechblog.com/safe-updates-of-client-applications-at-netflix-1d01c71a930c) | During a staged app store rollout Netflix matched comparison devices to profiles of devices receiving the update. | In §4 steps 4 and 6 check which devices entered each group, when and under what conditions. Live comparisons take time and expose users to change. | Concurrent observation and matching on selected features can leave other consequential differences. |
| `Software Architecture Metrics` (`https://www.oreilly.com/library/view/software-architecture-metrics/9781098112226/`) | Practitioner source for metric categories and governance practice after quality goals are named. | Carry metric-cadence distinctions as eval-program fields, not as criteria rows. | A metric, dashboard, rank, or score is not a project criterion, selected architecture, or architecture decision. |
| Ford, Richards, Sadalage, and Dehghani, `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Mature practitioner source for objective definitions, trade-off analysis, and least-worst choices under competing characteristics. | Require declared criteria and the protection needed for material counter-losses before synthesis, comparison or selection relies on eval results. | A better reading or rank does not authorize comparison, selection, choice, G.5 selected-set result declaration, actual publication, or decision by itself. |
| Goodhart and proxy-risk line, plus current FPF `E.13` | Optimized proxies can detach from the declared architecture concern. | Keep proxy repair in E.13 while ACE records the risk before result use. | An eval result cannot replace the declared architecture concern. |
| Current FPF `C.16`, `C.25`, `E.23`, `A.19.CPM`, `A.19.SelectorMechanism`, `G.5`, `E.17`, `E.24.PUB`, and `C.11` | Existing patterns for the next questions for measurement, Q-Bundles, repeated improvement, comparison, selection, selected-set result declaration, publication, and local choice. | Keep ACE as the eval-program framing and typed-result dispatch boundary. | ACE does not validate measurement, define every eval result, define Q-Bundles, compare, select, declare a selected-set result under G.5, publish it to an audience, choose, or decide. |

**Reopen the comparison** if a new use, change in traffic or way of observing can invalidate the inference, or if a source revision changes the practice relied on. An earlier, cheaper check can replace a later one if it warrants the same conclusion under the conditions that matter and the later check is not itself required.

### C.32.ACE:12 - Relations

- **Builds on:** `C.32.HCS`, `C.32.ACS`, `C.16`, `C.16.P`, `C.25`, `A.2.6`, `A.19`, `E.13`, `E.22`, `E.23`, and `A.19.CPM`; coordinates with A.3.1, A.3.2, A.15.2, A.15.1, and A.6.1 only for separately current Method, MethodDescription, planned Work, dated Work, or operation-application claims.
- **Receiving uses:** `C.32.P2S` actual-structure feedback and next-synthesis repair, `C.32` candidate synthesis, `C.32.MLAO` residual optimization, `C.32.CONWAY` correspondence frames, `C.32.FAIL` repair, `A.19.CPM` comparison, `A.19.SelectorMechanism` selection, `C.11` local choice, selected-set result declaration under `G.5`, source-backed publication-face and source-return work under `E.17`, publication-occurrence and audience-availability work under `E.24.PUB`, and architecture-decision work for `C.32.PAD`.
- **Measurement boundary:** Use `C.16` for measured values, units, uncertainty and direct comparability, `C.16` §5.5.1 for the meaning of a reading. Return to `C.32.ACS` for the criterion and `A.19.USCM` for scoring.
- **Structural-information boundary:** Define the criterion with `C.32.ACS` or the relevant Q-Bundle before selecting measurements under `C.16`. Use `C.33` and `C.34` to find what a record or correspondence lets you infer about the parts and connections you need, and `C.35` for recovering the kind of a generated or discovered result and assessing its adequacy for that architecture use. Use C.32.ACE for the eval-program frame, and accept each typed result under its own measurement, comparison, evaluation, or assertion definition and test. `C.33`, `C.34`, and `C.35` do not define eval programs.
- **Q-Bundle boundary:** Use `C.25` when the evaluated item is a composite quality family.
- **Test boundary:** Use `test` only as an eval operation for a declared expectation or hard constraint. Error recognition and architecture-synthesis repair use `C.32.FAIL`; non-architecture defects use the local defect-subject pattern.
- **Decision boundary:** An evaluation framed by an ACE record may reference separately admitted readings, ranks, dominance relations, trade-off-front descriptions, and other typed results. Establish the result under its measurement, comparison, evaluation or assertion rule. Add precise evaluation Work or operation-application identity when that claim or the receiving rule requires it. Such a result can support an evidence claim under its conditions; use A.10 when the source-to-use account needs recovery or replay. Use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, `G.5` for selected-set result declaration, and `C.32.PAD` for a project architecture decision. When audience availability is current, use E.24.PUB for the occurrence, form, carrier, audience, bounded use and availability, and E.17 when a source-backed face and source return are needed.

### C.32.ACE:End
