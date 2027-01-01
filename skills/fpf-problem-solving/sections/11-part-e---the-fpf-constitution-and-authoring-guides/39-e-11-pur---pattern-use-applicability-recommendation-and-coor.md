## E.11.PUR - Pattern-Use Applicability, Recommendation, and Coordination

> **Type:** Pattern-language use pattern (E)
> **Status:** Stable
> **Normativity:** Normative for deciding applicability, recommendation, and coordination among candidate FPF pattern uses, with addressable support only when a later use relies on it.

### E.11.PUR:1 - Problem frame

#### E.11.PUR:1.1 - Use this when

Use `E.11.PUR` after inspecting candidate pattern uses when you need to judge their fit, recommend a way to obtain a result, coordinate their contributions or decide whether an earlier result already answers the question.

The candidates may remain conversational in ordinary bounded use; addressable `CandidatePatternUse@Context` values are required only when a named later reliance needs them.

**Primary EntityOfConcern.** One current applicability, recommendation, or coordination judgement over already inspected candidate pattern uses. When that judgement must remain addressable, it may be represented by `PatternUseApplicabilityFinding@Context`, `PatternUseRecommendation@Context`, or `PatternUseCoordination@Context`; a `PatternUseOrderingRelation@Context` exists only inside the coordination it qualifies.

The `@Context` suffix on these compatibility support names is retrieval wording only. It names no bounded-context entity, generic situation, project container, relation participant, or identity field; every episteme follows C.2.1 identity, and an ordering relation follows its own participant, condition, obtaining, and occurrence rules.

**What this buys.** A team distinguishes applicability from recommendation and presentation order from workflow order. A result that still answers the concern can end a repeated pattern use. A project can preserve exact reasons for a consequential recommendation without burdening ordinary bounded use with five separate forms or copying one result under another stage name.

**Not this pattern when.** Use `E.11` while public entries are still being compared. Use `E.11.PUA` to apply the selected pattern and use its contribution in the work that called for it. Use A.15 for work planning or performed work, A.21 for a gate decision, and the direct decision or authorization pattern when those claims are current.

In this pattern, *next move* is Plain shorthand for the currently recommended pattern use or conditional continuation. It is not a shared `Move` identity, `U.Method`, `U.WorkPlan`, performed `U.Work`, or actual `U.Transformation`.

### E.11.PUR:2 - Problem

Several claims are often compressed into “use this pattern next.” A candidate can fit the Problem frame while a condition of its `Solution` fails. Even an applicable use may give the team little reason to change what it does. Conversely, two uses that settle nothing on their own may together supply the decision the team owes. Judging each by its first answer can discard both.

Several candidate uses can belong together without forming a sequence, and displaying a sequence creates no WorkPlan, performed work, Transformation, or transformation-flow structure.

When these distinctions are missing, familiar PatternIDs become proxies for value. Teams recommend the pattern they know, copy one result description into several order relations, and treat a diagram or teaching order as execution order.

### E.11.PUR:3 - Forces

| Force | Pressure on the solution |
| --- | --- |
| Compact ordinary judgement | A local reversible use should permit one concise rationale. |
| Addressable reliance | Transfer, audit, automation, delayed feedback, or costly reversal can rely on separate fit findings. |
| Applicability versus recommendation | A fit finding does not select a candidate for current use. |
| Plural coordination | Several candidates may be alternatives, complements, or partially ordered. |
| Exact precedence | A prospective dependency names the exact required content and selected prerequisite use; current readiness separately needs the actual result and its basis. |
| Limits of coordination | Pattern-use coordination does not plan, authorize, or perform project work. |
| Proxy resistance | Pattern familiarity, score, and publication order are not evidence of expected practical gain. |

### E.11.PUR:4 - Solution

Before choosing new work, check what earlier results settle (§4.2.1). For each proposed use, judge its contribution under the five aspects below. Keep a reversible decision in one compact explanation when no later reliance needs separate findings.

Compare the value and full burden of serious continuations, including doing without a new use.

When coordinating several candidates, recover the result their use together must support. Specify order where one use requires something from another. Also identify any common condition or compatibility on which the result depends, including when either use can come first.

#### E.11.PUR:4.1 - Fit and applicability

In the optional forms below, `claimGraph` carries the episteme's complete asserted content, including the reasons and qualifications that change what it says. The scheme designation resolves under C.2.1:4.2.6 to the rules governing that account. It can select another episteme's effective scheme or exact content defining those rules; a reference to a document alone does not choose between them.

Preserve an unresolved interpretation rather than filling the field with a nearby name. These forms organize addressable writing when needed; ordinary conversation and partial notes remain sufficient under the entry conditions above.

```text
PatternUseFitCriterionValue =
  problemFrame | forces | solutionConditions | ordinaryBoundary | resultAndReceivingUse

PatternUseFitResultValue = fit | misfit | insufficientBasis
PatternUseApplicabilityResultValue = applicable | inapplicable | insufficientBasis

PatternUseFitFinding@Context <: U.Episteme:
  entityOfConcernRef: U.EntityRef, referencing one CandidatePatternUse@Context
  claimGraph: exact whole C.2.1 claim content, by value
  schemeDesignation: C.2.1 SchemeDesignation
  editionId
  fitCriterion: PatternUseFitCriterionValue
  fitResult: PatternUseFitResultValue
  fitRationaleRef: U.EpistemeRef, referencing one CandidatePatternUseRationale@Context

PatternUseApplicabilityFinding@Context <: U.Episteme:
  entityOfConcernRef: U.EntityRef, referencing one CandidatePatternUse@Context
  claimGraph: exact whole C.2.1 claim content, by value
  schemeDesignation: C.2.1 SchemeDesignation
  editionId
  fitFindingRefs[5]: U.EpistemeRef, each referencing one PatternUseFitFinding@Context
  applicabilityResult: PatternUseApplicabilityResultValue
  missingBasisBoundaryRef?: U.EpistemeRef, referencing one PatternUseBoundaryCondition@Context
```

Judge one candidate in the work it must serve. For addressable grounds use PUA §4.4. Contradicting a premise differs from lacking evidence for it.

Compare the problem with the work at hand. Which pressures (*forces*) could defeat this use? Can the Solution’s conditions be met when needed? Distinguish a prerequisite you can obtain from one you cannot. Would the ordinary boundary direct you elsewhere? Finally, can the result do its part in the receiving work? A contribution can fit through its use with another even when it would accomplish little alone. Keep the same proposed use throughout the five judgements. If each judgement assumes a different way of meeting the conditions, can you meet them together? Include that question under `solutionConditions` (§4.3).

`PatternUseApplicabilityFinding@Context` is the reliance-bearing support episteme: when it exists, its five findings cover each criterion exactly once.

Use mutually exclusive branches: any `misfit` yields `inapplicable`, including when another aspect has `insufficientBasis`; with no `misfit`, one or more `insufficientBasis` values yield `insufficientBasis` and a missing-basis boundary; otherwise all five are `fit` and the result is `applicable`.

A known `misfit` settles this candidate's applicability under the inspected conditions. Do not obtain more information merely to fill the remaining aspects when it cannot change that answer. If changing the failed condition is a serious continuation, appraise that change separately and reconsider the affected fit under `4.6`. A different candidate may still be applicable and worth recommending.

`problemFrame` compares the candidate pattern's Problem frame with the current concern; it does not assert that an actual Problem obtains.

When an actual Problem is relied on, cite one current C.22.PFR `ProblematicForRelation` occurrence with its exact actual-condition and criterion-applicability participants and adverse-episode identity. A ProblemCard, fit finding, assessment, or recommendation may support a claim about that occurrence but neither creates nor splits it.

#### E.11.PUR:4.2 - Recommendation

Recover the result the recipient needs and the decision for which advice is due. Compare what the present work can already supply, a sufficient single use, and combinations that could meet that need. For a combination, establish that the contributions can be obtained and used together under the receiving conditions. Include shared work once and count demands that compete for the same time, evidence or performers. C.11.DUA helps when the worth of the advice or its interaction with other changes is unclear. C.11.CRC supports a comparison when the contribution of a use depends on what else is available.

Applicability can coexist with no worthwhile recommendation now. In that case, finish without selecting a pattern use or materializing a positive recommendation; give a short reason only when the current question or later reliance needs it.

Continuing without optional advice does not remove an existing obligation.

Match the scope of the reasons to the scope of the recommendation. For advice about a first inquiry, ask what its possible answers would settle or enable and what that inquiry costs. For advice to undertake the whole job, compare what each feasible way delivers by the time it is needed and what it takes to get there. Two ways can produce the same early answer and leave different prospects for finishing. Recommend the single use or combination that the comparison supports. A short explanation of the decisive grounds and any remaining conditions suffices for a reversible choice with no named later reliance.

When the recommendation must remain addressable, use the schema below. `ordinaryCompact` keeps one compact rationale and no five-finding dossier; `relianceBearing` adds the current applicability finding only because a named later use needs independent replay.

```text
PatternUseRecommendationSupportProfileValue = ordinaryCompact | relianceBearing

PatternUseRecommendation@Context <: U.Episteme:
  entityOfConcernRef: U.EntityRef, referencing the selected CandidatePatternUse@Context
  entityOfConcernKindRef: U.KindRef
  claimGraph: exact whole C.2.1 claim content, by value
  schemeDesignation: C.2.1 SchemeDesignation
  editionId
  recommendationSupportProfile: PatternUseRecommendationSupportProfileValue
  applicabilityResult: PatternUseApplicabilityResultValue
  compactApplicabilityAndSelectionRationaleRef: U.EpistemeRef, referencing one CandidatePatternUseRationale@Context
  applicabilityFindingRef?: U.EpistemeRef, referencing one PatternUseApplicabilityFinding@Context
  expectedResultExpectationRef: U.EpistemeRef, referencing one PatternUseResultExpectation@Context
  strongerNeighborPatternRef?: U.EntityRef, referencing the exact neighboring FPF pattern episteme only when its identity changes the recommendation
  recommendationBoundaryRef: U.EpistemeRef, referencing one PatternUseBoundaryCondition@Context
```

One addressable recommendation selects one applicable candidate. When its value depends on another use, include that dependency in the rationale and show how the contributions together warrant the advice. A joint recommendation can be given in ordinary prose. Use a coordination account under §4.3 when someone needs to refer back to the relation among the uses.

In an addressable `ordinaryCompact` recommendation, the applicability result and compact rationale are carried directly and `applicabilityFindingRef` is absent.

In `relianceBearing`, the same recommendation also cites one current applicability finding whose five fit findings can be replayed independently. The profile changes support cardinality, not the recommendation kind or authority.

When an addressable recommendation is materialized, `expectedResultExpectationRef` points to its exact E.11.PUA expectation. It identifies the expected result and only the pattern, relative-object, or category-correct basis distinctions that expectation uses; it does not assert that the result exists or that any relation, A.6.1 binding, or local claim is current.

A recommendation does not authorize work, establish a gate, prove evidence sufficiency, create the expected result, or supply its later closure.

When a stronger neighboring pattern better addresses the current question, name it and state the return condition. Populate `strongerNeighborPatternRef` only when the exact pattern identity matters to an addressable recommendation. The reference does not establish formal `U.MethodDescription` membership; such membership requires its own A.3.2 basis. Familiarity with the current candidate is not a recommendation reason.

##### E.11.PUR:4.2.1 - Reuse an earlier result when it still answers the concern

Before comparing continuations check what earlier results already establish, even if the original procedure can no longer run. Use the rule for the result to compare

- the result episteme's `EntityOfConcern` and edition;
- the question answered and declared use;
- the source and dependency conditions on which the answer relies; and
- its qualification and currentness boundary.

Where they still match, cite and use that contribution. Reconsider any proposed ordering that assumed a new performance was needed.

Use `A.10` when a named claim or bounded action relies on that result and the source-to-use account is still implicit. Add a dated `U.Work` occurrence only when that Work is itself a current claim. Use `G.11` when currentness or refresh changes the use.

A matching result can complete a commission for the answer. If the commission also specifies a fresh application, a particular performer or an independent judgement, establish whether that performance has taken place on those terms. The earlier result can still supply an input.

Reopen the affected question when a condition changes. [What does the earlier evidence still establish under the new rule?](../09-part-c---kernel-extension-specifications/112-c-39-qr---return-results-to-the-original-question.md#c39qr45---perform-the-useful-continuation-and-settle-its-reach) Consider the different findings that could have led to the same report. Would they now support different answers? Look for the deciding distinction in the original grounds. If those grounds are missing and the comparison remains open, say `insufficient result-comparison basis`. Before repeating optional work, ask what a new result could settle and whether it would be worth the cost. A new assessment can settle the present question while leaving open what the first assessor noticed. Account for a separately required performance.

The candidate pattern use, the earlier result episteme, a later reliance relation, a currentness assertion, and later Work remain separate. This branch introduces no generic result-reuse relation.

#### E.11.PUR:4.3 - Coordination without forced order

For a question about sequence, state the candidates, whether they are unordered, partially ordered or totally ordered, the reason for any precedence, and the stop boundary. For a question about their joint use, follow each required contribution into the same decision or work and check that the contributions can serve together under its conditions. Match the subject, version, conditions and time of each result to the next use. Could producing one input consume a resource or alter the evidence needed for another? Work back from when each contribution is needed. Try fitting the operations into the participants’ available time together, counting any shared capacity only once. For a choice due before a reply, work back from each possible answer to the preparations that could still support it. Include silence where possible. For a guarantee, try eliminating preparations that fail under any of those possibilities. Find one that leaves a feasible continuation throughout. Check each later choice with the information available to whoever must make it (E.11.FIND §4.5). For a claim about completed work, check which contributions the participants actually used together. Two uses in the right order can still concern incompatible versions. Retain the rationale and any established ordering relations in an addressable account when a later use needs them.

```text
PatternUseOrderingModeValue = unordered | partialOrder | totalOrder

PatternUseCoordinationRationale@Context <: U.Episteme:
  entityOfConcernRef: U.EntityRef, referencing the coordination-question episteme
  claimGraph: exact whole C.2.1 claim content, by value
  schemeDesignation: C.2.1 SchemeDesignation
  editionId
  subjectCandidatePatternUseRefs[2..*]: U.EpistemeRef, each referencing one CandidatePatternUse@Context
  coordinationRationaleDescriptionRef: U.EpistemeRef
  rationaleBasisEpistemeRefs[]: U.EpistemeRef
  coordinationBoundaryRef: U.EpistemeRef, referencing one PatternUseBoundaryCondition@Context

PatternUseCoordination@Context <: U.Episteme:
  entityOfConcernRef: U.EntityRef, referencing the coordination-question episteme
  entityOfConcernKindRef: U.KindRef
  claimGraph: exact whole C.2.1 claim content, by value
  schemeDesignation: C.2.1 SchemeDesignation
  editionId
  memberCandidatePatternUseRefs[2..*]: U.EpistemeRef, each referencing one CandidatePatternUse@Context
  orderingMode: PatternUseOrderingModeValue
  orderingRelationRefs[]?: U.EntityRef, each referencing one PatternUseOrderingRelation@Context
  coordinationRationaleRef: U.EpistemeRef, referencing one PatternUseCoordinationRationale@Context
  stopBoundaryRef: U.EpistemeRef, referencing one PatternUseBoundaryCondition@Context
```

`unordered` has no ordering relations. `partialOrder` and `totalOrder` use explicit pairwise relations. A total order is the bounded `PatternUseSequence@Context` specialization under its named receiving use; it is not a universal route or project WorkPlan.

Treat the declared pairwise precedence as strict: its transitive closure must be irreflexive. For a `totalOrder`, that closure must compare every pair of distinct members. A chain through another use can settle their order.

A cycle or unresolved required pair blocks that ordering claim; preserve the known dependencies and state the unresolved coordination question.

#### E.11.PUR:4.4 - Pairwise precedence

A pairwise precedence relation is an applicable directed constraint between two exact candidate uses for the governed coordination question. It can obtain before either is performed. Establish its branch predicate:

* **prerequisiteResult:** the dependent use's direct rule requires exact content, and the coordination has a stated basis for selecting this prerequisite use to supply it. Cite that rule, content and selection basis together with the prerequisite candidate's exact expectation. Matching output kinds alone is insufficient. The result need not yet exist for the dependency to obtain.
* **methodPrecondition:** identify what one use must establish for the other or what condition it must leave intact until the other has used it. Which steps have to come in that order? Show why any other order allowed for consideration would leave a condition unmet when needed. If overlap is possible, check it too. Two steps may have to occur in order while the rest of the work can overlap. State which uses or which steps must be ordered (§5.4, E.18.NET §4). Where only steps must be ordered, keep that constraint in the coordination rationale. Enter an ordering between candidate uses only if it holds for those uses at the scope claimed (§4.3). Check also that the proposed order preserves the conditions both uses require. Fitting each separately cannot establish the order.
* **sharedConstraintResolution:** an applicable schedule or priority rule selects this direction to resolve the actual shared constraint. Shared-resource exclusion alone establishes conflict, not A-before-B. A rule selecting B-before-A defeats the proposed A-before-B claim.

```text
PatternUsePrecedenceBasisValue =
  prerequisiteResult | methodPrecondition | sharedConstraintResolution

PatternUseOrderingRelation@Context <: U.Relation:
  coordinationRef: U.EpistemeRef, describing the governed coordination question
  prerequisiteCandidatePatternUseRef: U.EpistemeRef
  dependentCandidatePatternUseRef: U.EpistemeRef
  precedenceBasis: PatternUsePrecedenceBasisValue
  precedenceBasisResultExpectationRef?: U.EpistemeRef  // prerequisiteResult only
  requiredContentAndSelectedSupplierBasis?: U.EpistemeRef  // prerequisiteResult only
  precedenceConditionRef: U.EpistemeRef, describing the applicable semantic condition
  constitutiveOrderingRuleRef?: exact schedule or priority rule when it constitutes this order
  orderingRationaleRef: U.EpistemeRef
  Direction: prerequisiteCandidatePatternUseRef -> dependentCandidatePatternUseRef
```

The candidates are distinct members of the coordination. The relation obtains while the applicable branch predicate holds for those candidates, the governed question and semantic condition. A known false branch condition establishes non-obtaining; a missing rule or needed case fact leaves it unresolved. An unmet prerequisite result is not a false dependency condition: it concerns readiness below.

**Identity and extent.** Keep the same dependency for the same exact candidates, governed coordination use, branch and meaning of its precedence condition, including any constitutive schedule/priority rule. A different rendering, witness or descriptive coordination episteme alone changes none of those values.

A changed candidate or meaning-changing condition/rule requires a new relation claim and identity assessment; the record reference is not itself the identity law.

Within a temporally qualified use, the occurrence lasts while that branch predicate holds; a gap where it ceases to hold ends the occurrence, and a later re-established occurrence has a new extent. Omit temporal machinery for an atemporal constraint.

**Readiness is a separate claim.** For prerequisite-result continuation, identify the actual result and category-correct basis that satisfy the required content and receiving conditions.

When a named later reliance needs addressable closure, cite a current E.11.PUA result-closure finding for the prerequisite use or an adequate earlier result reused under §4.2.1. State readiness/applicability for this continuation as its own ordinary C.2.1 claim.

A known unmet condition means not ready; missing information leaves readiness unresolved. An expectation, ordering edge or closure record's presence alone supplies no achieved result.

An adequate earlier result can satisfy a prerequisite for its content. If the receiving work also depends on a fresh inspection or on a particular performer’s judgement, establish that contribution before concluding readiness.

A changed closure can change readiness without changing the prospective dependency. No ordering or readiness claim authorizes Work. Page, seminar, identifier and display order do not establish a dependency.

#### E.11.PUR:4.5 - Procedure

1. Recover the concern and any earlier result (§4.2.1). Identify what remains open, including any fresh or independent work due. For each candidate recover the direct pattern, Solution, expectation and ordinary boundary.
2. Keep a local reversible applicability, recommendation, or coordination judgement conversational when no named later reliance needs it. When a recommendation must remain addressable, choose `ordinaryCompact` unless that reliance needs the fit aspects separately addressable; use `relianceBearing` only for that reliance.
3. Inspect all five fit aspects. In ordinary use, keep them in one compact rationale. Under `relianceBearing`, materialize five separate findings and one applicability finding.
4. Establish the aggregate applicability under `4.1`. A known `misfit` ends the applicability inquiry for that candidate under the inspected conditions.

   If the aggregate is `insufficientBasis`, make any required checks. For further inquiry, weigh what an attainable answer could add to the finding, its grounds or the decision against the full cost. State what remains unresolved.

   State the aggregate separately when the current question needs it. If step 5 supports a recommendation, include it there; when a reliance-bearing applicability finding exists, the two result values agree.
5. Compare continuing with the available results, a sufficient single use and any feasible combination that could make a difference to the required finding or decision. For advice about the whole undertaking, compare the value and burden of each complete way. Use C.11.DUA when the comparison is unclear. If continuing as at present serves best, finish without a positive recommendation. An expected result still has to be obtained.
6. Check whether each contribution is available or still to be obtained.
7. Establish the ordering the receiving work needs under §4.4. For a combined result, check that the contributions can be obtained and used together (§4.3). Explain how they fit that result, including any joint condition the ordering leaves open. Retain the rationale and ordering relations in addressable form where needed.

   For prerequisiteResult, name exact required content, the selected supplier-use basis and its expectation.

   Assess readiness separately from precedence. When a continuation depends on a prerequisite result, check whether an actual result and its basis satisfy the receiving conditions. Reuse an adequate earlier result where it suffices. Check separately any fresh or independent work owed (§4.2.1).
8. Return the applicability judgement, recommendation, reused result or coordination to its intended recipient in a form that recipient can use. When that is what the recipient asked for, the work can finish here. If a wider commission remains, apply the result in that work and obtain the remaining contributions. When a premise is missing, distinguish the work it prevents from work that can proceed.

   If proceeding without a new use serves best, existing obligations remain in force. A separate refusal document is unnecessary.

   A Plain *next move* names the recommended use or conditional continuation. Apply PUA, P2W, planning, gate or decision guidance where it supplies an outstanding part of the commission.

#### E.11.PUR:4.6 - Replay and currentness

Replay an ordinary conversational or addressable compact recommendation from the current concern, inspected candidate pattern and `Solution`, aggregate applicability, compact rationale over all five aspects, serious continuations considered, expected result and full burden, any current receiving use, and recommendation boundary.

Replay a reliance-bearing recommendation from those same positions plus the current applicability finding and its five fit findings.

Replay coordination from the receiving question, the inspected uses and the rationale for using them together. Recover the common conditions on which the conclusion relied, including compatibility of the subject, edition or time window where relevant. Recover the ordering mode, any pairwise precedence and its basis, and the stop boundary. For `prerequisiteResult`, include the exact expectation, required content and basis for selecting the supplier use.

Replay readiness separately from precedence, using the actual result, its category-correct basis, receiving conditions and any earlier-result reuse; recover an addressable closure finding only when that reliance needs it.

When a later use needs to replay a conclusion without a recommendation, recover the concern, the serious continuations, the value and burden that mattered, and the condition for reconsideration. No selected-candidate reference or five-finding dossier is required for that conclusion.

Replay a result-reuse stop from the earlier result episteme and edition, the question and declared use, relied source and dependency conditions, qualification and currentness boundary, and any separately current A.10 reliance or G.11 assertion.

Recheck the smallest affected finding, result question, or relation when a candidate `Solution`, result expectation, result entity or edition, relative object, direct basis or defining `ClaimGraph`, relied source or dependency condition, qualification or currentness boundary, fit basis, value or burden, alternative under consideration, dependent use, coordination member, precedence basis, condition, or boundary changes.

A changed candidate fit reopens its applicability and any recommendation that relied on it. A changed earlier result condition reopens only the affected result question and later uses unless the candidate or present concern also changed.

A changed prerequisite expectation or semantic precedence condition reopens the affected dependency and dependent use. A changed closure reopens readiness and only dependencies whose semantic basis also changed. A changed witness or rendering alone creates no new dependency.

Recheck a constitutive schedule or priority rule when it changes.

Separate G.11 assertions state edition, telemetry, currentness-window, and decay facts; PUR supplies the judgement-specific values and change conditions.

### E.11.PUR:5 - Archetypal Grounding

#### E.11.PUR:5.1 - Separate grounds for assessment, gate and permission

A team considering a high-cost pump test is asked whether its causal model gives it grounds to expect the proposed intervention to work. C.28 can supply that assessment. A separate decision concerns Friday's use of the rig. A.21 can assess the test against an applicable gate profile. Permission to use the rig depends on the governing rule, who is authorized and when the permission is effective. The causal question can arise before anyone has established an actual C.22.PFR Problem.

For advice on the model, recommend C.28 and give its qualified result. For a decision about running the test, even a favourable model assessment and a passed gate are compatible with the operator's permission taking effect on Thursday or only on Monday. Establish the assessment and permission required for the same test and whether each will apply when the test runs on Friday. A standing rule may already authorize the operator without a separate gate. If an authority must decide and can check the test arrangements while the model is being assessed, the inquiries can overlap. If the decision requires the assessment, allow time to act on it. If the rig must be booked before the answer, check what reservation would still allow the test on Friday if approved and what to do if approval is refused or delayed.

For a local, reversible recommendation with no later reliance, the team can explain the fit and its decision in the working conversation. A recommendation to obtain both results gives the team a way to proceed. The decision to run the test depends on the results it actually obtains.

If a later gate review needs to replay each aspect independently, that review may create current fit findings and a current applicability finding from the then-current basis.

Do not backdate the later findings. If the original readable rationale was retained, it remains the earlier recommendation's historical basis.

##### E.11.PUR:5.1.1 - An earlier result still answers the concern

The team already has a C.28 causal-use result for the same pump model, intervention question, declared use, sources, assumptions and qualification window. The result still answers the model question. Cite it and finish that inquiry. For the Friday decision, use the assessment wherever the governing test conditions require it and settle any outstanding question about permission to use the rig.

If the team uses the result as a premise in a project discussion and the source-to-use account is still implicit, it uses A.10 to make the source → result → claim connection explicit for that bounded use.

If later gate Work relies on that result, retain its required evidence and authority grounds; use A.10 when the source-to-use account remains implicit or the gate's replay needs require that account, naming the result and bounded use.

If new operating conditions change the causal-use assumptions or qualification window, the team reopens that affected C.28 question rather than treating the old result as current or restarting every coordinated pattern use.

##### E.11.PUR:5.1.2 - No new use is worth recommending

An optional check costs an hour and could save at most ten minutes of the same scarce time. It offers no other gain. The present work already meets the need.

The team establishes applicability, compares the hour with the possible saving, and continues without selecting a new use. It needs neither a recommendation episteme with a fictitious candidate nor a refusal document.

If asked why, it states the cost comparison in the conversation.

If new information makes that check capable of preventing a consequential loss, the team reopens this comparison. If the check becomes obligatory, the earlier optional-advice conclusion does not discharge the obligation. A less burdensome check with a worthwhile expected result can support the ordinary positive recommendation instead.

#### E.11.PUR:5.2 - Unordered complementary uses

A clinical team needs both terminology repair and evidence review before revising a protocol. Would changing a term alter which studies count? If so, revisit the search or align the scopes before combining results. Here both wordings select the same studies and observations and support the same use of the findings. Neither task needs the other’s result. Both retain their conditions of use in either order.

State an unordered coordination with respect to the two results. Neither is a prerequisite for the other. Available working hours may still determine which pattern can be used first. With a flexible calendar one practitioner can choose either sequence. To schedule the uses concurrently, check that the assignments, permissions and resources allow both tasks to proceed together in the available time. Would either occupy a performer or resource the other needs at the same time? The local judgement needs no coordination episteme or ordering relation.

If the later protocol revision becomes a named reliance that needs the coordination replayable, materialize one `PatternUseCoordination@Context` with `orderingMode=unordered` and no ordering relations. Coordinating these two uses establishes neither a lifecycle nor a WorkPlan.

#### E.11.PUR:5.3 - Result-based precedence

A design team's comparison rule requires the exact evaluation coordinates for candidates X and Y and their intended review question. The coordination selects its A.19.ECS candidate to supply that EvaluationCharacteristicSpaceSpec under a stated criterion for this task. The known rule, required content and supplier selection establish prerequisite-result precedence even while the spec is absent. Readiness is false when absence is known, or unresolved when its existence/applicability is unknown.

When the actual spec and its basis meet those receiving conditions, readiness can be supported. A named later reliance that needs addressable closure also requires the current PUA finding.

If an earlier ECS result already meets them under §4.2.1, use the spec and reconsider the need to put a new ECS use first. A separately commissioned new comparison is due even if the spec answers the technical question. A spec for a different question needs its own grounds.

If the comparison rule no longer requires this content, the dependency fails; if the rule itself is missing, the dependency is unresolved. Neither result changes candidate inspection or supplies Work authorization.

#### E.11.PUR:5.4 - When a method precondition establishes precedence

An already-current material-kind classification is a solutionConditions fit fact for one machining candidate; it supplies no second candidate and no ordering pair.

Candidate A inspects the intact surface of one specimen and candidate B destructively tests that specimen. If B destroys the surface condition A needs and A-before-B preserves both applicable uses, the methodPrecondition predicate supports that direction.

If B leaves A's required condition unaffected, this ground supplies no precedence. Two individually fitting candidates alone do not establish an edge.

#### E.11.PUR:5.5 - Shared resources and changes to support

Two candidate uses require the same exclusive instrument. Exclusion alone leaves their coordination conflict unresolved.

An applicable selected schedule S1 assigning A before B supplies the directional sharedConstraintResolution basis; an applicable S2 selecting B before A defeats that A-before-B claim.

An unknown priority rule leaves the direction unresolved. Adding both opposite edges would violate the strict-order cycle condition.

If a coordination description copied an old ECS expectation, replace the copy with the current exact expectation and required-content/supplier basis. Reassess the dependency only where that semantic content changed.

A new closure or witness can instead change readiness without changing the ordering relation.

A new rendering of S1 is descriptive; an actual change from S1 to S2 is constitutive and requires the changed order to be assessed. Candidate fit and unrelated dependencies remain usable.

#### E.11.PUR:5.6 - A higher recommendation score can reduce useful fit

An assistant ranks candidate pattern uses by historical recommendation acceptance. The familiar `A.21` gate candidate receives a higher score and is recommended first more often for causal-use uncertainty. For the same mix of requests, acceptance rises while extra detours delay the needed `C.28` assessment without compensating benefit.

The score rose while the time to a useful result worsened. Keep the historical score as telemetry, apply `E.13` to the substitution, and base the recommendation on current applicability, expected result, any current receiving use, and the other candidates still under consideration. A higher score is not another fit finding.

### E.11.PUR:6 - Bias-Annotation

- **Applicability-as-recommendation bias.** A fitting pattern is automatically selected. Compare its expected receiving value and full burden with the serious continuations, including no new use; the best of several unhelpful candidates need not be recommended.
- **Favorite-pattern proxy bias.** Familiar PatternID substitutes for current value. State the concern, expected result, and any current receiving use in the rationale.
- **Five-form bias.** Every ordinary use creates five findings. Keep them in one compact rationale unless their separate identity is relied on.
- **Sequence bias.** Presentation order becomes precedence. Repair by naming the pairwise basis.
- **Result-copy or expectation-as-result bias.** A prerequisite result kind is duplicated in ordering fields, or its expectation is treated as achieved. Reuse the prerequisite candidate's exact expectation. Assess readiness from the actual result and basis; cite a current E.11.PUA closure finding when named later reliance needs it. The finding reports those facts rather than creating them.
- **Stage-name repetition bias.** The same result question is answered again because a later review or phase uses another label. Compare the earlier result through its direct pattern, reuse it when the relevant values still match, and reopen only the changed result question.

### E.11.PUR:7 - Conformance Checklist

| ID | Check | Passing condition |
| --- | --- | --- |
| `PUR-1` | Candidate basis | Every evaluated candidate has an inspected `Solution` and a recoverable expected first result or honest blocker; an exact PUA expectation is required only for an addressable recommendation or result-based precedence. |
| `PUR-2` | Five aspects | Ordinary judgement considers all five fit aspects in one rationale; reliance-bearing applicability has exactly one finding for each aspect. |
| `PUR-3` | Aggregate | A recommendation follows the aggregate applicability judgement under `4.1`. If an addressable applicability finding exists, its result agrees and carries a missing-basis boundary when needed. |
| `PUR-4` | Recommendation | The advice compares serious continuations on the result for which the decision is due. The available result may suffice. Where several uses together warrant the effort, the rationale identifies their contributions, the conditions for obtaining the joint result and its full burden. If none warrants a change, existing obligations remain in force. An addressable `ordinaryCompact` recommendation has no applicability-finding ref. A `relianceBearing` recommendation has one current applicability finding with five fit findings. |
| `PUR-5` | Coordination | Members remain distinct uses. Their relations explain how they can support the same bounded receiving decision, including common conditions that timing or pairwise order alone leaves open. |
| `PUR-6` | Ordering mode | Unordered has no pairwise relations. Partial and total order contain only justified pairwise precedence, whose transitive closure is irreflexive; for total order that closure compares every pair of distinct members. A cycle or unresolved required pair blocks that ordering claim. |
| `PUR-7` | Precedence and readiness | Each directed relation satisfies its §4.4 branch predicate. prerequisiteResult cites the exact required content, selected supplier-use basis and expectation; readiness separately requires the actual result and its basis, including an adequate earlier result, with an addressable PUA closure finding only when named later reliance needs it. Description or witness changes alone do not change dependency identity. |
| `PUR-8` | Boundary | Recommendation or coordination asserts no plan, work, gate, decision, authorization, actual Problem, Transformation, or subject result. |
| `PUR-9` | Problem actuality | A Problem-frame fit or ProblemCard is not an actual Problem; a relied-on actual Problem resolves to one C.22.PFR occurrence, while any supporting episteme and the adverse episode keep separate identities. |
| `PUR-10` | Plain move | *Next move* names only a recommendation or conditional continuation, without asserting a Move identity, performed Work, or actual Transformation. |
| `PUR-11` | Earlier-result reuse | An earlier result is reused only after the pattern that defines or tests it establishes that its EntityOfConcern and edition, question and use, relied source and dependency conditions, and qualification or currentness boundary still answer the present concern. Any separately commissioned application or independent judgement is accounted for on its own terms. Any later A.10 reliance and G.11 currentness assertion remain separate. |

### E.11.PUR:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Why it fails | Repair |
| --- | --- | --- |
| Recommend before aggregating fit | A partial match is overread as selection. | Apply the aggregate rule in `4.1`: a known `misfit` settles inapplicability even when another aspect is unresolved. Complete any checks still due. For optional inquiry, try using what you have. Where would you have to guess? Compare what one check or several together could establish with what they would cost. If you cannot yet say what to check, consider a short investigation of that gap (C.11.DUA §4.2). |
| Rank every candidate | A scalar order hides complements and incomparable results. | Use unordered or partial coordination when that matches the current relation. |
| Use sequence as WorkPlan | Pattern-use relations acquire dates, resources, and work authority that no such relation establishes. | Create an A.15.2 WorkPlan only when intended work is current. |
| Confuse dependency with readiness | A known unmet prerequisite is denied as a dependency, or an expectation is treated as achieved. | Establish the prospective directed constraint under §4.4. For the separate readiness claim, identify the actual result and its basis. Reuse an adequate earlier result before repeating work. |
| Treat a context label as identity | A project, domain, or context label is made a participant or identity field for recommendation or coordination. | Identify the C.2.1 episteme from its claim content, EntityOfConcern, and effective reference scheme; keep every neighboring scope, model-use, work, and qualification relation separate. |
| Treat recommendation as authorization | Guidance bypasses evidence, gate, commitment, or work governance. | Continue to the direct evidence, gate, decision, authorization, or work pattern for that stronger claim. |
| Repeat a result under another stage name | The same question is answered again and the two result descriptions can drift. | Compare the earlier result under the pattern that defines or tests it; cite a matching result or reopen the smallest changed result question. |

### E.11.PUR:9 - Consequences

**Benefits.** A team can explain why a pattern fits, why another is recommended, how several uses relate, and when an earlier answer remains usable without creating a false workflow. Ordinary reversible judgement remains light; reliance-bearing recommendations remain replayable. Prospective precedence retains its exact required content and supplier basis; readiness is judged from the actual result and its basis, with earlier-result reuse and addressable PUA closure when needed.

**Costs.** A consequential or delayed-use recommendation needs an explicit rationale and may need five addressable fit findings. Partial orders need justified pairwise relations. Ordinary local judgement pays no record cost merely for symmetry, and candidates that answer different questions are not forced into a scalar ranking.

### E.11.PUR:10 - Rationale

Applicability, recommendation, and coordination answer different questions. Applicability asks whether a candidate can do its part under the conditions of the work (§4.1). Recommendation compares the gains and burdens of applying one pattern, combining uses or continuing without a new use (§4.2). Coordination asks how several candidate uses belong together. Keeping the questions separate prevents a familiar label or score from becoming an unexamined decision.

A set of candidate pattern uses can be unordered, partially ordered, or totally ordered. Only an applicable directed constraint justifies an edge.

A prerequisite-result edge can be established from the required content and selected supplier basis before the result exists. The actual result and its category-correct basis are required for current readiness, including through a reusable earlier result. A PUA closure finding makes that basis addressable when a named later reliance needs it.

When one use requires a result from another, show that dependency as soon as you can justify it under §4.4. Waiting until the dependent work could start would hide the need to arrange the first contribution. For instance, planners can allow time for the test that must supply a finding, even while the result is unknown. Uses with no such order can remain unordered.

Result reuse answers another question: whether an already obtained answer still serves the present concern. The direct result pattern supplies that comparison; A.10 supplies any later reliance account; and G.11 supplies currentness when it matters. Keeping those contributions separate avoids both duplicate work and a generic reuse relation that would hide why the result remains applicable.

### E.11.PUR:11 - SoTA-Echoing

| Source or practice line | Problem-solving move taken here | Adoption and boundary |
| --- | --- | --- |
| Que et al., *LLM-as-a-Judge for Reliable and Explainable Offline Evaluation in Top-K Recommendation*, KDD 2026, arXiv:2606.22961 | Observed feedback and Top-K scores can be biased proxies; pair a judgement with explicit rationale rather than treating the score as self-explanatory. | Adapt the proxy warning and rationale pressure to current candidate fit and expected-result reasoning. Reject the recommender, Top-K, user-profile, and LLM-judge ontology as a model of FPF recommendation authority. |
| Nunes and Jannach, *A Systematic Review and Taxonomy of Explanations in Decision Support and Recommender Systems*, User Modeling and User-Adapted Interaction 27 (2017) | Lineage for separating recommendation explanation functions and making reasons addressable to a receiving decision. | Retain as lineage, not current-best evidence. Candidate and coordination rationales do not prove applicability or authorize action. |
| Jin, Bai, and Oulasvirta, *Modeling Trial-and-Error Navigation With a Sequential Decision Model of Information Scent*, arXiv:2603.11759 (2026) | Preserve bounded search, wrong-turn recovery, and reconsideration under limited attention. | Adapt to candidate reconsideration and return boundaries. The preprint does not decide recommendation authority or record cardinality. |
| Current FPF NQD and OEE lines together with A.19 comparison practice | Preserve plural candidates, non-dominated alternatives, explicit comparison spaces, and dynamic reconsideration. | Adopt the plurality discipline. PUR coordinates pattern uses but does not replace subject-domain candidate evaluation. |
| Current FPF `C.2.1`, `A.10`, and `G.11` result-identity, reliance, and currentness line | Compare the earlier result under its direct subject pattern, then state later reliance and currentness separately. | Adopt the separation. Reuse ends repeated work only when the result's relevant values still match; the branch creates no generic result-reuse relation. |

Que et al. is the current decision-bearing recommender source in this narrow use; Nunes and Jannach supplies lineage. The 2026 navigation preprint supplies bounded reconsideration, while current FPF NQD, OEE, A.19, C.2.1, A.10, and G.11 supply the transdisciplinary candidate, comparison, result-identity, reliance, and currentness basis.

Reopen the score-proxy adaptation when stronger evaluation evidence shows that the relied-on score tracks current expected-result and receiving-use fit without the identified exposure or rationale loss.

Reopen the wrong-turn adaptation when peer review, replication, or use evidence changes the value of reconsideration.

Use `G.11` to manage source and telemetry currentness, then revise the affected PUR fit, rationale, recommendation, or return relation.

### E.11.PUR:12 - Relations

- **Builds on:** `E.11.PUA` for candidate uses, expectations, rationales, and boundaries; `A.6.5` for slot discipline; and `E.18` for coupled-flow relations when results cross flows.
- **Coordinates with:** `E.11` for public discovery; `C.22.PFR` for an actual Problem; `A.19`, `A.19.ECS`, and `A.19.CPM` for characteristic-space construction and comparison; `E.18.1` for P2W; the pattern that defines or tests an earlier result for result reuse; `A.10` for later reliance on that result; `G.11` for currentness; and the direct pattern that defines, constrains, or tests any stronger plan, work, transformation, gate, evidence, decision, authorization, result, or basis claim.
- **Leads to:** `E.11.PUA` for using the recommended pattern, or to the exact neighboring pattern when the stronger claim becomes current.

### E.11.PUR:End
