## C.32.ACE - Architecture Characteristic Eval Programs

> **Type:** Architecture eval-support subpattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.ACE:1 - Problem frame

Use this pattern when an architecture team has a criterion for an architecture characteristic, either in a project criteria set or in a declared C.25 Q-Bundle slot, and must evaluate the current architecture, compare candidate architectures, monitor evolution, or prepare a selection input.

Primary working reader: an architect or evaluator preparing readings over declared architecture-characteristic criteria without turning those readings into the criteria or the decision.

Typical entry phrases:

```text
"We have criteria rows; which eval reading shows how candidate A and candidate B compare under the same parity frame?"
"The monitor is useful, but is this a reading, a test failure, or a decision input?"
"Two methods, roles, system variants, or AI workflows need fair comparison against the same architecture characteristics."
```

**First-minute use slice.** A product-family team must compare two architectures for substitutability, evidence reuse and latency, while preserving a safety constraint. Recover the workload, latency quantity and operating conditions of the criterion. A warm-start observation covers the warm start it measures. If the design also has an applicable bound of at most 10 ms extra for a cold start and at most 70 ms for a warm start throughout the required workload, the team can use the resulting 80 ms upper bound for a 100 ms limit. Even if the 10 ms bound lapses, a justified upper bound of 20 ms extra would suffice. Seek evidence only for conditions still in doubt. Check the test package against each changed interface for the separate evidence-reuse question. Each result keeps its subject, conditions and grounds. The bound settles the latency limit for the covered design. To compare both designs, obtain the grounds needed for each remaining criterion. For a configuration the team can commit to, establish that the results for the required criteria hold together there. For performance promised across operating modes or choices left to others, establish the requirement throughout those conditions.

This pattern frames architecture evaluation over declared criteria rows, Q-Bundle slots, candidates, bearers or selected structures. Use a parity frame when the receiving inference depends on comparable conditions. The optional record below uses a C.32.ACE-local form and introduces no new U-kind. Its program label establishes neither Method or MethodDescription membership, a WorkPlan, dated Work, nor an evaluation result. When measurement validity, comparison policy, a selection result, G.5 result declaration, publication, or architecture decision is current, use the definition and test for that claim.

Ordinary working move: select the declared criteria rows or Q-Bundle slots and bind the claim scope, relevant context slices and reference scheme, adding a plane, evaluation window or input projection when the evaluation or receiving inference depends on it, and establish parity for the variants when comparison depends on it. To identify a particular evaluation as `U.Work`, establish who performed it at the scale of the claim. A laboratory can be the evaluating System. Ground each claimed performer under A.13 and admit the occurrence under A.15.1. For a claim about a particular operator, establish that operator's contribution. Add `evaluationWorkAttributionRefs` only when the program or receiving use represents precise assignment-bound attribution; missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds hold. Any A.6.1 operation application is an additional relation, not a substitute for the Method enacted by the Work. Return the typed results established through their result patterns as feedback for comparison or the next synthesis pass.

The first useful result explains how a bounded architecture evaluation will obtain the result needed by the receiving use. An ordinary account can suffice; use `ArchitectureCharacteristicEvalProgram@Project` when a record helps preserve that framing. When a reusable way of evaluating is current, identify that separate `U.Method` under A.3.1; when a claim-bearing episteme describes that exact Method, test the same episteme for `U.MethodDescription` under A.3.2. A planned evaluation belongs to A.15.2, an actual dated evaluation to A.15.1, and each result to its measurement, comparison, evaluation, or assertion pattern. Use the record to frame readings of characteristics through rows, slots, candidates, or structures; it is not any of those neighboring objects.

For a first pass, make the evaluated rows or Q-Bundle slots, candidates or structures, purpose, operation, result form, receiving use and necessary conditions recoverable. Bind the claim scope, relevant context slices and reference scheme, including every declared selector. Include a plane, temporal window, input projection, parity frame or refresh condition when the evaluation or its use depends on it. A performed measurement retains its C.16 time stance; a dated Work occurrence retains its own extent. Add project-use, Method, MethodDescription, Work, operation-application and typed-result references only for those current claims.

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

What goes wrong if C.32.ACE is missed: a project has architecture-characteristic rows but treats a test, monitor, dashboard, or source-side "fitness function" as the criterion or as the decision. The team may then reject useful losing variants as errors, optimize one indicator, or choose a candidate without fair comparison.

A comparison can tell you where a candidate loses and what to try next. To diagnose an error, identify the applicable expectation, what violated it and why. Establish any resulting unplanned rework separately.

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

Architecture synthesis is an optimization and learning activity under competing characteristics. It needs evals: deliberate measurement, simulation, benchmark, scenario, review, or monitoring runs that say how a current architecture or candidate architecture reads against declared criteria.

Testing for errors is a neighboring use. A test asks whether an expectation is violated. An eval asks how variants compare, how a candidate changes the trade-off front, which constraint is hit, or whether the next synthesis pass should open. A candidate that loses the eval is not automatically an error; it may be a deliberate probe that improves the architecture team's knowledge of the solution space.

Evolutionary-architecture sources often say "fitness function". Recover the operation, rule or expression meant by that source term before identifying its FPF use. When an architecture evaluation needs framing over declared criteria or structures, use this pattern; an individual test, monitor or expression keeps its own meaning within that framing. Automation does not change the kind of the program record.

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

Identify at least one declared criterion for the evaluation. Use a C.32.ACS row, a C.25 Q-Bundle slot, or both when the evaluation needs both.

Work in this order:

1. Cite each evaluated criterion where it is defined. For an ACS row, include the set it belongs to. For a Q-Bundle slot, identify the bundle and slot. Recover the result it asks for, such as a bound for every request or the share of requests within a limit.
2. State the eval purpose: current characterization, candidate comparison, portfolio-frontier work, post-change impact measurement, monitoring, or trigger for the next synthesis pass.
3. Name the candidates, bearers, and selected structures being evaluated.
4. Establish the exact `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership and effective reference scheme. Retain every declared selector and the plane, time stance or window, input projection, resource budget, applicable units, admissible inputs and missing-data treatment required by the chosen operation and receiving inference. Establish parity when that inference depends on comparable conditions; `parityFrameRef` can retain it but does not replace the underlying facts. An atemporal structural judgement needs no invented temporal window; actual measurement and dated Work retain their own conditions.
5. Choose the evaluation scope that can answer the question. If the same separate readings could occur in a configuration that fails the joint requirement, identify and evaluate the relation that distinguishes it. An applicable result for the whole can already cover several criteria. Before repeating a measurement, check whether the available bounds settle the question. For a required share and a known positive total, fail if confirmed failures exceed the allowance. Pass if even counting all unresolved cases as failures stays within it. Otherwise narrow the bounds.
6. Choose eval operations. An evaluation can derive a consequence from qualified premises, measure performance or examine an existing result for applicability. Choose measurement, simulation, benchmark, walkthrough, monitoring, review or evidence audit according to what remains open. Name the derivation and its premises when relying on a calculated bound. An existing result can settle the criterion directly. Use `test` only when the intended operation checks an expectation or hard constraint. When claiming a dated evaluation Work, identify the evaluating System or Systems at the scale the claim requires. Establish the A.13 basis for each and admit the occurrence under A.15.1 from its history, Method, extent and containing-System relation. A commissioned personal test or independent series of assessments requires grounds for the particular contributions and conditions specified. Add `evaluationWorkAttributionRefs` only when the record or receiving use represents precise assignment-bound attribution. Add an operation-application relation only when that claim is needed and its predicate obtains. Establish the typed result separately; the program record does not run.
7. Declare the result form. Examples include a reading, band, rank, dominance relation, trade-off front, qualitative state, or evidence finding; use the definition and test for the result kind.
8. Examine material proxy risk before the eval result drives work, and protect the characteristics or constraints it could compromise. If no material risk is found, retain that basis. Optimize only the chosen indicators; keep binding constraints and other necessary safeguards visible.
9. State the receiving use: `C.32` synthesis input, `C.32.MLAO` residual input, `E.23` improvement feedback, `A.19.CPM` comparison input, `A.19.SelectorMechanism` selection input, `C.11` choice input, input for a selected-set result declared under `G.5`, or architecture-decision input for `C.32.PAD`. For publication input, distinguish `E.17` source-backed face and source return from the `E.24.PUB` publication occurrence and audience availability.
10. When a criterion, candidate, bearer, structure, environment, parity condition or source premise changes, identify which evaluation dependence is affected. Revise or retire the program if its operation or conditions no longer support the receiving use; retain it when its grounds apply.

**Stop condition.** Stop C.32.ACE when the account makes the evaluated rows or slots, subject, purpose, operation, result form, receiving use and necessary conditions recoverable, including parity for a dependent comparison and material proxy risks or protected losses. Retain an adequate existing evaluation program; a changed premise identifies what to revisit.

**Lowering condition.** Use each result only for claims supported by its evaluated subject, criteria, operation and conditions. Missing data, uncontrolled proxy risk or failed parity blocks the inference that depends on it; retain independently usable readings and qualified reports. Publishing such a report does not itself claim the unavailable comparison or decision. Reuse a program for new candidates when its conditions apply, or revise the affected operation when they do not. Use ACS for a missing or wrong criterion, C.16 for measurement validity and C.25 for a composite quality; comparison, evidence, assurance and decisions retain their own rules.

### C.32.ACE:5 - Worked slices

**Latency candidate.** For a promise that every applicable request finishes in under 100 ms, one verified 240 ms request in the required operating conditions violates the promise. A computed 240 ms case in the design model defeats that model’s guarantee if the case is admitted. A claim about the installation needs grounds connecting the case and the response to that installation. For a requirement that at least 95 percent of this period’s requests finish in under 100 ms, a complete period of 99 requests at 50 ms and one at 240 ms passes. With a known total below 20, a single slow request defeats the 95 percent requirement, since it accounts for more than five percent. With 20 or more requests and the remaining times unknown, it can leave the verdict open. Keep the operating requirement when exploring alternatives. A candidate that fails it can still help explain the resource or interface trade-off. A different requirement needs a decision by whoever can change the commitment.

**BIM digital twin.** The operator must be able to withdraw a filter along its prescribed service path. Compare two proposed placements against the same as-maintained geometry and the same clearance requirement. Both show an access hatch. In one, a fixed beam crosses the filter’s required travel, so that placement fails the modelled access test. An unobstructed service path can settle the clearance row for the other placement. To rely on the result for the installed room, establish that the geometry used for the test still describes it.

**Method-family architecture.** A review-Method family has ACS rows for evidence reuse and change reach. If source wording also says “role substitutability,” use `E.10.ROLE` and `C.32.ACS` to bind the exact recovered subject and predicate—such as substitutability among local system-role kinds under A.2.7, not among holders or assignments—before ACE evaluates it. A separate C.25 bundle covers teachability. ACE defines a batch evaluation over three Method variants. One variant loses on teachability but reveals a reusable evidence relation; C.32 may use it as a stepping stone.

If the comparison asks whether a learner can design a review, determine which criteria, alternatives and checks the teaching material already supplied. A correct choice among those alternatives can demonstrate their use. A design the learner developed and justified, with its available help recorded, provides evidence for that part of the design claim. The three Method variants in the evaluation alone establish no learning effect.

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

These rows document how source practice contributes to eval-program fields, result-use boundaries, and refresh conditions in C.32.ACE.

| Source to inspect | Why this source is load-bearing here | Transfer into ACE | Blocked overread |
|---|---|---|---|
| FPF presentation *Three Prototypes, Three Errors* (in Russian, 26 March 2022) | Separates variant, prototype, candidate, stake, solution, error, eval as variant comparison, and testing as error checking; also requires fair comparison and indicator selection. | Make eval a typed architecture evaluation over declared candidates and criteria. | A pass-fail result alone does not identify the evaluation question, criterion or receiving decision. One test can be sufficient when it answers the whole stated evaluation question. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`) | Practitioner source for incremental architecture governance and feedback under source-side fitness-function terminology. | Recover the source meaning, then frame the architecture evaluation over the relevant ACS rows, Q-Bundle slots or structures, with parity when the inference requires it. | The source term alone establishes neither an FPF object kind nor an architecture characteristic. |
| `Software Architecture Metrics` (`https://www.oreilly.com/library/view/software-architecture-metrics/9781098112226/`) | Practitioner source for metric categories and governance practice after quality goals are named. | Carry metric-cadence distinctions as eval-program fields, not as criteria rows. | A metric, dashboard, rank, or score is not a project criterion, selected architecture, or architecture decision. |
| Ford, Richards, Sadalage, and Dehghani, `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Mature practitioner source for objective definitions, trade-off analysis, and least-worst choices under competing characteristics. | Require declared criteria and the protection needed for material counter-losses before synthesis, comparison or selection relies on eval results. | A better reading or rank does not authorize comparison, selection, choice, G.5 selected-set result declaration, actual publication, or decision by itself. |
| Goodhart and proxy-risk line, plus current FPF `E.13` | Optimized proxies can detach from the declared architecture concern. | Keep proxy repair in E.13 while ACE records the risk before result use. | An eval result cannot replace the declared architecture concern. |
| Current FPF `C.16`, `C.25`, `E.23`, `A.19.CPM`, `A.19.SelectorMechanism`, `G.5`, `E.17`, `E.24.PUB`, and `C.11` | Existing patterns for the next questions for measurement, Q-Bundles, repeated improvement, comparison, selection, selected-set result declaration, publication, and local choice. | Keep ACE as the eval-program framing and typed-result dispatch boundary. | ACE does not validate measurement, define every eval result, define Q-Bundles, compare, select, declare a selected-set result under G.5, publish it to an audience, choose, or decide. |

**Source-currentness boundary.** Use each source row only for the ACE eval-program field, result-use boundary, or refresh condition named in that row. Recheck the row when a named book edition, source presentation, FPF pattern for the next question, metric practice, or evolutionary-architecture practice changes the transferred move. If the project wants criteria-row admission, measurement validity, Q-Bundle structure, explicit comparison, selection, selected-set result declaration, actual publication, local choice, evidence, assurance, or decision use, leave ACE and open the pattern for the next question.

### C.32.ACE:12 - Relations

- **Builds on:** `C.32.HCS`, `C.32.ACS`, `C.16`, `C.16.P`, `C.25`, `A.2.6`, `A.19`, `E.13`, `E.22`, `E.23`, and `A.19.CPM`; coordinates with A.3.1, A.3.2, A.15.2, A.15.1, and A.6.1 only for separately current Method, MethodDescription, planned Work, dated Work, or operation-application claims.
- **Receiving uses:** `C.32.P2S` actual-structure feedback and next-synthesis repair, `C.32` candidate synthesis, `C.32.MLAO` residual optimization, `C.32.CONWAY` correspondence frames, `C.32.FAIL` repair, `A.19.CPM` comparison, `A.19.SelectorMechanism` selection, `C.11` local choice, selected-set result declaration under `G.5`, source-backed publication-face and source-return work under `E.17`, publication-occurrence and audience-availability work under `E.24.PUB`, and architecture-decision work for `C.32.PAD`.
- **Measurement boundary:** Use `C.16` when a reading, coordinate, unit, threshold, score, uncertainty, or cross-case comparability claim is made.
- **Structural-information boundary:** Define the criterion with `C.32.ACS` or the relevant Q-Bundle before selecting measurements under `C.16`. Use `C.33` and `C.34` for captured structure, lost structure, and preservation adequacy, and `C.35` for recovering the kind of a generated or discovered result and assessing its adequacy for that architecture use. Use C.32.ACE for the eval-program frame, and accept each typed result under its own measurement, comparison, evaluation, or assertion definition and test. `C.33`, `C.34`, and `C.35` do not define eval programs.
- **Q-Bundle boundary:** Use `C.25` when the evaluated item is a composite quality family.
- **Test boundary:** Use `test` only as an eval operation for a declared expectation or hard constraint. Error recognition and architecture-synthesis repair use `C.32.FAIL`; non-architecture defects use the local defect-subject pattern.
- **Decision boundary:** An evaluation framed by an ACE record may reference separately admitted readings, ranks, dominance relations, trade-off-front descriptions, and other typed results. Establish the result under its measurement, comparison, evaluation or assertion rule. Add precise evaluation Work or operation-application identity when that claim or the receiving rule requires it. Such a result can support an evidence claim under its conditions; use A.10 when the source-to-use account needs recovery or replay. Use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, `G.5` for selected-set result declaration, and `C.32.PAD` for a project architecture decision. When audience availability is current, use E.24.PUB for the occurrence, form, carrier, audience, bounded use and availability, and E.17 when a source-backed face and source return are needed.

### C.32.ACE:End
