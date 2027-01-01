## C.32.P2S - Problem-to-Structure Architecturing Unfolding

> **Type:** Architectural process pattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.P2S:1 - Problem frame

Use this pattern to work out what the intended use of a product or another whole calls for in its design. You can also start with a complaint or a new means. Try the work as it stands or trace an effect the new means could have to a use worth pursuing (§4, step 1). Follow the need through proposals, a project decision and the work of putting it into effect. Use what you learn from the way the parts actually work together to decide what to do next. Start and stop at the contributions your assignment calls for (§4).

In a systemic product undertaking, recover the product SoI, the extended enterprise organized for it and the intended use or withdrawal from use that justifies the architecture. In work on its creator, keep the organization as the architectural subject and connect its needed capability to that product use. An independently warranted non-system result retains its own receiving question. When a needed use, boundary or functioning hypothesis remains unclear, recover that basis before relying on the dependent architecture choice.

Common starting situations include:

- A required function has no recoverable bearer.
- An architecture characteristic is failing.
- A cross-scope residual survives local repair.
- A modularity, reuse, interface, scale, or description-loss problem blocks action.
- Every proposal keeps the same interface. Could anyone propose another? Or have the designers found a change that the present arrangements for production, testing, delivery or use would rule out?
- Operation shows that expected structures and actual structures diverge.

Start with what has to happen in use or what the recipient wants to establish. Trace what that takes. For withdrawal, find who could still rely on the product and what must remain possible when it goes. A part that cannot be reached for replacement, for example, can make the service deadline impossible. Explain which connections the difficulty concerns, which may still have to be discovered or designed and what the user or designer needs next. An ordinary account can be sufficient. Use `ProblemToStructureArchitecturingFlowCard@Project` when a reusable record helps keep those connections recoverable. The card is a working `U.Episteme` about one project-local P2S architecturing transformation flow; the flow, Method, descriptions, decisions and Work remain independently identified objects.

For the first pass, make the following content recoverable, using the card only when needed:

- problem claim or pressure;
- described holon;
- architecture question and intended use;
- ClaimScope or qualification window when material;
- first pattern to use;
- one unknown or selected structure;
- selected transformation-flow structure when one is relied on;
- pattern for the next claim.

Add decision, work, eval, publication, and feedback refs only when the corresponding question becomes current.

```text
ProblemToStructureArchitecturingFlowCard@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to an individual admitted under U.Work
  architecturingFlowCardProjectUseRelationRef?: U.RelationRef whose predicate is stated in the cited architecturing-use or work-use pattern
  flowId:
  describedHolonRef:
  architectureQuestion:
  intendedArchitectureUse:
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?:
  transformationFlowStructureRef?: independently selected E.18 structure used by this flow
  architectingSystemRef?: U.EntityRef constrained to U.System
  architectingAssignmentSpeciesRef?: U.RelationKindRef constrained under U.SystemRoleAssignment
  architectingSystemRoleAssignmentRef?: U.RelationRef constrained to U.SystemRoleAssignment, naming the obtaining occurrence when an assignment claim is current

  firstPatternLocator:
  problemPressure:
    acceptedProblemCardRef?: U.EpistemeRef resolving to one C.22.2 ProblemCard
    actualProblematicForRelationRef?: U.RelationRef resolving to one C.22.PFR occurrence, only when an actual Problem is independently current

    pressureKind:
    problemPressureSignalRefs?:
    sourceUseRecordRefs?:
    architectureConcernRefs?:
    currentStopOrReturnReason?:
  architectureContent:
    architectureQuestionCardRef?: U.EpistemeRef resolving to one C.30 ArchitectureQuestionCard@Project
    architectureClaimRefs[]?: C.30 ArchitectureClaimRefs
    currentArchitectureRelationRefs[]?: obtaining C.30 ArchitectureRelation refs

    candidateStructureKindRefs?:
    selectedStructureRefs?:
    expectedStructureRefs?:
    actualStructureRefs?:
    architectureCharacteristicRefs?:
    architectureCharacteristicCriteriaSetRef?:
    qBundleRefs?:
    candidateSynthesisRef?:
  structuralInformation:
    unknownStructure?:
    selectedStructure?:
    expectedStructure?:
    actualStructure?:
    capturedInDescriptionsOrDecisions?:
    handedToMethodsOrWork?:
    latentOrHiddenStructure?:
    lostStructure?:
    strongerStructureInspectionReturnCondition?:
  decisionAndWorkDocking:
    candidateSetOrPaletteRef?:
    selectedSetRef?:
    architectureDecisionRef?:
    adrProjectionRef?:
    methodDescriptionRefs?:
    workPlanRefs?:
    readinessRefs?:
    performedWorkRefs?: refs to independently identified U.Work occurrences when performance is current
    performedWorkAttributionRefs?: refs to obtaining F.6 performedUnderAssignment relations only when the flow or receiving use expressly represents attribution

    actualTransformationRefs?:
    workToChangeRelationRefs?: Work-to-change relations that obtain
    workToChangeRuleRefs?: refs to applicable rules in the cited patterns, or to local claims selected under A.6.RCD disposition 2
    productionWorkClaimRefs?:
    entityIdentityInceptionClaimRefs?:
    productionCompletionClaimRefs?:
  architectureInfluenceCorrespondence?:
    changedReferentRef:
    actualTransformationRef?: U.EntityRef constrained to U.Transformation, only when independently grounded under A.3.4
    influenceSourceRows[]?: asserted influence facts only
      influenceSourceRef:
      influenceSourceKindRef:
      exactInfluenceRelationRef: U.RelationRef to a relation that obtains and has a declared predicate
      influencePatternLocator:
    influenceSourceArchitectureMaps[]?:
      influenceSourceHolonRef:
      influenceSourceArchitectureRelationRef?: obtaining C.30 ArchitectureRelation ref
      influenceSourceArchitectureClaimRef?: C.30 ArchitectureClaimRef for modal content
      influenceSourceSelectedStructureRefs:
    transformedHolonRef:
    transformedArchitectureRelationRef?: obtaining C.30 ArchitectureRelation ref
    transformedArchitectureClaimRef?: C.30 ArchitectureClaimRef for modal content
    transformedSelectedStructureRefs:
    correspondenceFrameOrPairRowRef: C.32.CONWAY synthesis-local frame or pair-row ref
  feedback:
    evalProgramRefs?:
    evalResultRefs?:
    actualStructureDescriptionRefs?:
    measurementRefs?:
    operationOrUseObservationRefs?:
    functionalCharacteristicImplications?:
    freshnessOrDecaySignalRefs?:
    returnOrRepairForNextQuestion:
      c32NextSynthesisExit?
      c32PadOrAdaDecisionRepairOrSupersessionExit?
      e23ImprovementCycleRef?
      g11CurrentnessRefreshRef?
      e18TransformationFlowRefreshRef?
      c18C19ArchiveFrontPoolUpdateRef?
      c30DescriptionOrViewLossRepairRef?
  patternForNextClaim:
```

For `ProblemToStructureArchitecturingFlowCard@Project`, `flowId` designates the project-local P2S architecturing transformation flow that is the card's C.2.1 EntityOfConcern. The claims carried by the filled card and the effective reference scheme for its designations remain recoverable; changed claim content, changed flow EntityOfConcern, or changed effective reference scheme identifies another card episteme.

`@Project` is a compatibility and retrieval cue only. It establishes no project entity, composite-work identity, context, authority, viewpoint, or parthood.

When the card is used in one project, `projectWorkOccurrenceRef` identifies the composite Work occurrence admitted under `U.Work` and `architecturingFlowCardProjectUseRelationRef` identifies the direct relation by which architecturing work uses the card. The card, the architecturing work it helps coordinate, and the larger project work remain distinct.

The problem, architecting-side, realization, and architecture refs point to independently established objects; they are not P2S relation kinds. `acceptedProblemCardRef` resolves to one C.22.2 C.2.1 episteme; the nested signal and pressure fields neither constitute that card nor make an actual Problem obtain.

An assignment claim uses `architectingAssignmentSpeciesRef` and `architectingSystemRoleAssignmentRef` for its separately declared species and obtaining occurrence; it supplies neither classification nor performance.

When performance is current, each performer first has its A.13 core and each `performedWorkRef` names Work independently admitted through A.15.1. `performedWorkAttributionRefs` are optional and appear only when the flow or receiving use expressly represents precise assignment-bound attribution through the same obtaining A.13 assignment; missing or failed F.6 attribution alone leaves the Work refs intact while the independent A.13/A.15.1 grounds for each referenced Work still hold. Authority, responsibility, capability, Work, assignment, attribution, and result remain separate.

`actualTransformationRefs` name independently identified actual changes under `A.3.4`. The Work-to-change fields pair each relation that obtains with the cited pattern or local claim used to check it. The three production refs resolve to separate local `A.15.PROD` claims and remain absent when their question is not current.

`actualStructureRefs` name subject-side `U.Structure` values whose declared substrate and selected relation organization are recovered under `A.22` from direct facts that obtain; they introduce neither an `ActualStructure` kind nor an actualization relation.

Use C.30 to keep the described holon, obtaining `ArchitectureRelation` occurrences, selected structures, and any affirmative, negative, unresolved, candidate, required, desired, or expected `ArchitectureClaim` content separate. `actualStructureDescriptionRefs` name later descriptions of those structures and do not make them actual.

For work limited to a problem card, a grounded architecture claim, a structural view, a candidate palette, a project architecture decision, an ADR-like publication, work planning, performed work, measurement, a mathematical lens, or `G.11` currentness, freshness, telemetry, edition, or decay orchestration, use the pattern named in `Relations` for that narrower claim.

### C.32.P2S:2 - Problem

FPF has patterns for problem records, grounded architecture, structural views, candidate palettes, architecture characteristics, eval programs, decisions, ADR-like projections, methods, Work occurrences, separate method descriptions and work-record epistemes, measurements, mathematical lenses, improvement loops, and currentness or decay orchestration. A practitioner still needs one readable pattern for the architecture work that connects them.

Architecture work can fail in two opposite ways.

First, the flow collapses into a description or decision artifact: a diagram, view set, ADR, memo, dashboard, score, or publication record is treated as if it carried the architecture, the decision, and the realized structure. The project then loses the distinction between selected structure, description, decision, method expectation, performed work, and actual structure.

Second, the flow starts inside the boundary or disappears into relation rows. An architect selects modules, interfaces, or an attractive configuration before stating the external change, relying use, project system-of-interest, and functioning hypothesis that would justify them; or every local pattern is correct but no readable flow carries the pressure through Work and feedback. In either branch, the user can name patterns but cannot explain why this internal structure serves the outside use.

### C.32.P2S:3 - Forces

| Force | Tension |
|---|---|
| Structure-first architecture | Architecture uses obtaining relations between a described holon and selected structures for a named architecture question and use; the flow is not reducible to documents, labels, stages, tools, or a generic context participant. |
| Structural uncertainty | Architecturing often starts before structure kinds, bearers, interfaces, allocations, or variation points are known. |
| Characteristic trade-off | Architecture characteristics compete; optimizing one can damage another or hide Goodhart pressure behind a metric. |
| Candidate plurality | Keep structurally different alternatives alive until comparison, selected-set, local choice, or architecture decision becomes the current question. |
| Realization gap | Selected and expected structures do not become actual structures by decision, model, description, or matching labels. When claiming that work realized a structure, establish the domain work, actual changes, work-to-change facts, and the facts that make the subject-side structure obtain. |
| Architecture-influence constraint | The way designers communicate can limit which proposals they develop. Work, a tool, method, deployment arrangement, evidence rule, selected structure or another architecture can limit what they can realise. Establish how each affects the choice and separately who did the work. |
| Description loss | Views, descriptions, decision records, method descriptions, and eval reports capture only part of the structural content needed for later use. |
| Evolution and feedback | Operation, use, telemetry, inspection, evaluation, decay, and new sources can reveal the next question. The practitioner then uses the matching pattern: `C.32` for synthesis, `C.32.PAD` or `C.32.ADA` for repair or supersession, `E.23` for improvement, `G.11` for currentness refresh, `E.18` for transformation-flow slice-local refresh, `C.18` or `C.19` for archive, front, and pool update, or `C.30.AD` or `C.30.ASV` for architecture-description or structural-view loss. |

### C.32.P2S:4 - Solution

Apply the smallest useful part of the action sequence below. Create or update `ProblemToStructureArchitecturingFlowCard@Project` only when its record is useful for that work. The numbered presentation guides attention; it is not by itself a claim about the order, identity, or occurrence of project Work or actual transformations. When the applicable rule in another pattern fully answers the current question, use that pattern and stop there. Continue P2S only while the connected project-local architecturing flow remains the object of the question.

Before selecting internal structure, state the expected receiving change, the beneficiary or relying use, its operating time and relevant encompassing functioning, and the hypothesis by which the proposed result could support that use. In a systemic product account, recover the SoI, its extended enterprise and agreements under A.1.STM:4.1, and its actual or intended boundary. Trace the system's contribution to use through the functioning wholes of which it is a part. Explain how the parts of the encompassing whole function together and derive the system's required contribution before moving inward to construction or backward to creation.

A creator, owner or larger project is not a containing System by that fact. A merely intended system stays in plan or description content. A.1 and A.1.SCR govern actual-system recognition; A.15.6 recovers the project Work, designation and local subject.

The architectural subject can be the product, a component or a creator being developed. For the creator, state the product uses that justify its capability, then investigate the organization's own structures and the finite local result to be accepted under A.1.STM:4.1.1. Here the organization is the system-in-hand; the product remains the SoI.

A distinct usable machine or component supply can have its own product SoI under A.1.STM:4.1; changing a contract or assigning the same organizational work to an external provider leaves its product-use basis in place.

Several products can constrain one creator decision. For each product, follow an intended use back to what the product must do, then to the work, performers and facilities needed from the creator. Distinguish demands that would arise if a proposal were adopted from those the creator must already meet. Compare the work that can overlap, including preparation for later deliveries, with the capacity available at each time. Check who can allocate it, for which work and up to what limits.

Compare creator-architecture alternatives by the capability they can provide under those conditions, including the Methods, performers, equipment, access, cooperation and authority each alternative requires. Carry material gains and losses through to C.32.PAD and to the acceptance of any local result the creator has undertaken to deliver.

Distinguish acquiring the means, preparing those who will use them and establishing what they can do together. Derive the range of work the participants must handle from the product uses and workloads above. Identify what would establish each result over that range and what any acceptance agreement calls for. A trial can establish a bounded capability while the effect of a future product in use remains open. Research may instead finish with a supported answer or a reason to stop the proposed development. [Compare the acceptance decisions in a workshop](81-c-32-p2s---problem-to-structure-architecturing-unfolding.md#c32p2s5---archetypal-grounding).

Use A.1.STM:4.1–4.3 when the common use basis or the local subject's contribution remains unclear. Preserve an adequate shared account and independently useful local answers. When only a dependency is unsupported, A.1.STM:4.4 locates that gap. A known local architecture question does not require repeating the whole account; a missing purpose prevents only a choice that depends on that purpose from being justified.

Use the analogy with `E.18.1` P2W narrowly. A P2W use carries an accepted problem-side record or accepted C.22.2 `ProblemCard` episteme plus the carried distinction into the next FPF use. A C.32.P2S use carries architecture-relevant pressure and structural uncertainty into candidate structures, selected structures, project architecture decision, realization work, and actual-structure feedback. The practitioner then uses the pattern for the next question. The analogy ends when that question is method, work, telemetry, publication, or improvement-loop use; use its pattern rather than stretching P2S into generic process management.

1. Recover the problem pressure or architecture concern together with its receiving-use basis. B.5.PI can expose it before a complaint or actual Problem. Name the expected environmental or relying-use change, beneficiary or user, operating time and relevant encompassing relations, product SoI, extended enterprise, agreement basis and boundary hypothesis where a systemic product account is current, required functioning, pressure signals, source-use records, affected holon, and first pattern to use. For the systemic product account, derive required functioning from how the system contributes with the other parts of its encompassing whole.

   If all you have is a complaint, inconsistency or opportunity, try the intended use against what is available or proposed. If you have only a new means, trace one effect it could have and look for work that could benefit (A.3.1 §4.1). Locate a difficulty in doing or justifying the work, or a possibility worth pursuing even after success. State what would demonstrate the gain. Use C.22.2 and cite the resulting `ProblemCard` episteme when it becomes the accepted input. If an actual Problem is claimed, cite an independently obtaining C.22.PFR `ProblematicForRelation`; the card and its fields create no such occurrence.

   If a choice depends on an outside use or a system account you still lack, recover the missing contribution before relying on that choice: use A.1.STM:4.1–4.3 for an unsettled common SoI and the local subject's connection to its use, and the applicable recognition or problem pattern for its own question. Preserve an adequate shared basis and the independently useful local answers.
2. Recover the described holon after the outside-use and boundary hypotheses are visible. State the architecture question and intended use, plus ClaimScope or qualification window when either changes the answer. Then recover candidate or selected structure kinds, selected structures when available, and architecture characteristics. Use C.30 for the grounded architecture claim, C.32.HCS for starter characteristic heads, C.32.ACS for project criteria rows, and C.25 when a composite quality family is current.
3. What remains uncertain about the arrangement? How could it affect the finding, the proposal, their grounds or the next action? Identify the unknown structure kinds, internal composition, bearers, interfaces, allocations, variation points or constraints, and distinguish them from expected structures. Take a conclusion or action the recipient needs. Work back to a connection, allocation or operating condition it depends on. Try a different one that still fits the account and the other facts available to the recipient in time (C.30.AD §4.3). Would it change the answer or the grounds they must report? For a decision, try one course they can follow across all the arrangements they still have to allow for. It may start with a check that lets them choose later. Preserve any alternatives others are free to choose too ([C.32 §4](79-c-32---architecture-candidate-synthesis.md#c324---solution)). If a needed distinction is missing, was it left out of the account or has it yet to be established? Find where to recover or investigate it before the decision that depends on it.
4. For each required operation trace what has to be available, where, when and under what conditions. Compare those needs together with the contributions the participants, their equipment and earlier operations can supply. Where a gap appears, try another path, capacity, placement or handoff. If there is no path yet, use C.32 §4, step 4 to propose one. Where the current design works, try the changes in use the project asks it to support. Use the differences to propose designs, principles to try and constraints to check. The problem or a source can reveal a missing connection as well as suggest a change to an existing one. Name the structure affected or still unknown, the characteristic at stake, intended gain, known loss and claim to support. Use construction and comparison to settle what you can. Identify what still needs investigation.

   **Could the way we design be limiting what we consider?** Before comparing proposals, try moving a function across a boundary or changing what passes through it. [Who could develop that proposal and get the interface reconsidered](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) while both sides could still change? If the division of work rules out that step, include a way to bring the decisions together. Separate releases can leave this difficulty untouched.

   **What really has to change together?** Take a change that users want to make to one part. Trace it through construction, testing and release. Where would keeping the other part unchanged defeat the intended use? At each shared step establish what must work across the boundary and what evidence is required. Could we supply it another way? A joint test may require the other part to be present but allow it to remain unchanged. If the order matters, [check the combinations that can occur in use](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order) and [what must be ready before the first choice](79-c-32---architecture-candidate-synthesis.md#c324---solution).
5. Synthesize candidate architecture configurations and candidate sets through `C.32`. Keep function-bearing feasibility, ordinary work organization or actual Work, and candidate-relevant selected structures visible when they change the candidate. Such structures include constructive-module, placement, control, transformation-flow, information, evidence, and scale structures. Route every unresolved claim-bearing *role* cue through `E.10.ROLE`; carry the recovered local system-role kind, separate System-classification judgment, assignment, direct-relation position, function claim, organization or representation position, or ordinary wording rather than a generic role structure.
6. Match the request to the work it calls for. Returning alternatives may require explaining each one, comparing them, recommending a set or making it available to an audience. Apply the rule for each act or claim you undertake. Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for set-returning selection, `C.18` and `C.19` for archive, front, and pool policy, `G.5` for selected-set result declaration, and `C.11` for a fixed local choice. For publication, use `E.24.PUB` for the publication occurrence and audience availability, and `E.17` when a source-backed face and source return are needed.
7. Make a project architecture decision through `C.32.PAD` when implementation commitment is current. The decision relation names the selected architecture option, affected structures, trade-off, accepted losses, method and work consequences, return for action-changing structural loss, and decision repair or supersession condition. For a shared creator, carry the product demands affected by the choice and the actual provision and decision rights on which the capability depends.
8. Publish descriptions, views, ADR-like records, narrative renderings, or other records only as descriptions, structure-to-narrative renderings, or publication forms of claims. Those claims concern structures, decision relations, method expectations, description or view loss repair, and reader use. Use `C.30.AD`, `C.30.ASV`, `C.32.ADR`, `A.6.3.NAR`, `E.17`, and `E.24.PUB` as applicable.
9. Name the intended architecting or realizing Systems first, then make the needed Method descriptions, constraints, readiness expectations, work expectations, and structure-use return conditions available to them under their own access or use relations. If the claim is that a System holds an assignment, identify that separately obtaining assignment; assignment does not establish classification. Assess the System's capability and fit through A.2.2 independently. Keep availability or access, local kind, separate classification, assignment, readiness, permission, authority, responsibility, and plan or commitment independent.

   When performance is claimed, recover each performer through A.13 and let A.15.1 independently admit the `U.Work`. Add `performedWorkAttributionRefs` only when the flow or receiving use expressly represents precise assignment-bound attribution. Add a Work-to-change relation only when that direct predicate obtains. Separate a missing rule from missing grounds for its application.
10. Follow the outside need through to the result the recipient commissioned. An explanation may establish how existing relations produce the relevant property. A design shows how the proposed relations would do so. When the recipient needs a change in practice, first ask whether the existing arrangement can already supply the means. For installation, establish that the agreed work took place, including qualification when it belongs to acceptance. For a capability, establish what the participants can now do together across the range of work in question. Check any agreed acceptance criteria separately. When the commission calls for use to start, continue or cease, establish the required start, continuation or cessation in practice. Check the promised effect in use when it falls due. An actual transformation has its own `A.3.4` basis. For retention or withdrawal, identify which connections must remain, change or end and by when. Use `A.15.1` for dated work.

    If work is said to cause or realize a change, name the Work-to-change relation and use the cited pattern to check the applicable rule. If no reusable relation is available, cite a local claim selected under `A.6.RCD` disposition 2.

    Use separate local `A.15.PROD` claims only when production-work participation, entity-identity inception, or historically indexed production completion is current. The P2S card records refs to the independently established Work occurrences, transformations, Work-to-change relations, and local production claims.
11. Take a connection the design relies on or work back from an observed result to the contributions that could have produced it. Identify the parts or participants in the working arrangement. For a handover, trace what one actually supplies to another. For a placement, inspect where the parts are and what can move between them. For an argument, trace the conclusion through the inferences the account actually uses. Check which premises it invokes, which it establishes and whether the reasoning warrants the conclusion. Another valid derivation could support that conclusion without being part of the argument. Check which constraints apply and which properties hold throughout the required changes. Use the relevant observations, inspections, measurements and evaluations to establish the actual arrangement. Under `A.22`, state the substrate, the relations you selected and the facts warranting this `U.Structure`. Include architecture-characteristic results and functional-characteristic or capability implications in operation or use. Ask whether those actual structures enable or block the functions and effects they were meant to bear, and check whether an improvement in one measure impairs any other required use, structure or characteristic.

    Identify any promised value and any prediction for this design. Check the observed population and operating conditions. Even on a pass, [does the result support the prediction or leave the margin needed for the next change](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution)? To establish a structural discrepancy, compare the intended connection with the one in place. The same layout can deliver less under a different input mix or with an operator absent. A verified departure from a binding design can warrant correction while its contribution to a performance shortfall remains open.

    To predict what correction would restore, identify the actions the discrepancy limited. Which of those limits would the proposed change remove? Recalculate what the remaining constraints permit, including any new demand created by freeing those actions. If their joint limit is still below the target, that correction alone cannot suffice. To support a positive prediction, show how the revised arrangement can attain the target under the required conditions.

    A description, measurement, evaluation result, publication, or resemblance to the selected structure does not itself make a structure actual or establish conformance. Use `C.30` to name an obtaining `ArchitectureRelation` only when its holon, selected-structure participant, and predicate are satisfied; keep candidate, required, desired, expected, negative, or unresolved architecture content in an `ArchitectureClaim`.

    Use `C.30.AD` or `C.30.ASV` for actual-structure descriptions or views, `C.32.ACE` for eval programs and eval results, `C.16` for measurement, and `C.25` for Q-bundles.

    Use `E.23` when repeated improvement method is current, `G.11` when currentness, telemetry, edition, freshness, or decay orchestration is current, `E.18` for transformation-flow slice-local refresh, `C.18` or `C.19` for archive, front, and pool updates, `C.32.PAD` or `C.32.ADA` for decision repair or supersession, `C.32` for new synthesis, and `C.30.AD` or `C.30.ASV` for architecture-description or structural-view loss repair. Use the pattern for the next question to select the return or repair action from actual-structure divergence, eval results, functional implications, freshness loss, description or view loss, and new constraints.

At the realization boundary, keep selected structure, expected structure, actual subject-side structure, dated work, independently identified actual transformations, local production claims, actual-structure description, and evaluation result as different objects. Shared assembly work, temporal adjacency, common affected referents, one flow, or one selected configuration establishes neither one composite transformation nor absence of finer transformation parts. If a receiving claim requires transformation composition, return the missing-governor blocker; do not use that blocker to stop independent work, inception, completion, actual-structure, description, evaluation, or return claims.

What limited the alternatives in steps 4 and 5? When the division of design work may have restricted the search, [trace which alternatives the designers could pursue](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). If a shared step limits the change, could the designers alter the connection that made that step necessary? Compare the cost of doing so with that of retaining the step. [Follow a change from proposal to use](81-c-32-p2s---problem-to-structure-architecturing-unfolding.md#c32p2s5---archetypal-grounding).

To explain the search, identify the design question and what was open to the designers at the time. For a proposed or actual change or an exact correspondence record, identify what would change or did change. Establish any actual transformation independently under A.3.4. Keep each source of influence in its own kind. Identify what a rule requires even if you have no account of the architecture of the organization applying it. In `influenceSourceRows[]` include only asserted influence facts with an obtaining direct relation. Otherwise keep the pressure in the C.32.CONWAY synthesis frame and distinguish the absence of a governing relation kind or predicate (`missing-governor`), unresolved grounds and a predicate that fails.

For each actual architecture involved, name the C.30 holon, obtaining `ArchitectureRelation` and selected `U.Structure`. Use an `ArchitectureClaim` for modal content. A claim relating two architectures requires both accounts. When seeking a remedy, consider changing the source of the constraint, the architecture it constrains or both. Where the intended use permits a mismatch, state its limit and what would reopen the correspondence question or the decision.

#### C.32.P2S:4.1 - Which choices remain open as the design develops? The P2S Unfolding Structure Block

Use this local block to explain which designs and later actions are still possible and what a new observation could change. Start with the change someone wants to make. Test each proposal against the intended use and the limits already in force. Trace what adopting it would commit the participants to and which choices each could still make later. Show what would still be possible given the evidence and authority available then (A.22.CGUS §4.1). Represent these dependencies as one constraint-governed unfolding structure when the question calls for it. `P2SUnfoldingStructureBlock` is an architecture-facing local `A.22.CGUS` `U.Structure` specialization block defined here for problem-to-structure architecturing use. That `U.Structure`, the project-local P2S architecturing transformation flow, the P2S method, and the flow-card episteme remain distinct.

A pre-admission `ProvisionalUnfoldingDemonstrationDescription` or post-admission `DemonstrativeUnfoldingSlice` is a separate episteme whose displayed order is not the CGUS, flow, method, or Work. The block is not a root U-kind, not an architecture decision, not an ADR, not an architecture description, and not a work plan by itself.

```text
P2SUnfoldingStructureBlock:
  unfoldingStructureRef: SelectedStructureReference resolving to the selected CGUS or local architecture-facing structure block
  problemPressureRef: U.EpistemeRef resolving to a C.22.2 ProblemCard or another architecture-pressure episteme whose claim has been checked with the cited pattern
  selectedOrUnknownStructureRefs[]:
  architectureContentLoci[]:
  structuralUncertaintyLoci[]:
  candidateSynthesisLoci[]:
  decisionLinkageRef?:
  realizationWorkLinkageRef?:
  actualTransformationRefs[]?:
  workToChangeRelationRefs[]?: Work-to-change relations that obtain
  workToChangeRuleRefs[]?: refs to applicable rules in the cited patterns, or to local claims selected under A.6.RCD disposition 2
  productionWorkClaimRefs[]?:
  entityIdentityInceptionClaimRefs[]?:
  productionCompletionClaimRefs[]?:
  actualStructureFeedbackRef?:
  e18TransformationFlowUnfoldingRefs[]?:
  descriptionRefs[]?:
  nextReceivingAction: next action supported by the problem-to-structure result; apply a decision, description, Work, transformation, production, or feedback pattern when its claim is current
  stopOrReturnCondition: say what settles the question and which changes to the problem, constraints, candidate structure or feedback could affect the answer, its grounds or the next action
  blockedOverread?: include only when F.19's plausible-reader test justifies this blocked reading
```

The block is useful when the architecture work has to show how problem pressure constrains candidate, selected, expected, or actual structures without hiding the rule for the next claim or the pattern that contains it. `unfoldingStructureRef` names the selected CGUS or local architecture-facing `U.Structure` block. When a narrower-specialization relation is needed, name and test it under the pattern that defines its predicate; use A.6.RCD if that predicate is missing.

`decisionLinkageRef` names the project architecture decision relation defined in `C.32.PAD` only when that decision is current. For the claims associated with `descriptionRefs[]`, use `C.30.AD`, `C.30.ASV`, `C.32.ADR`, `A.6.3.NAR`, or publication patterns only when a description, view, ADR projection, narrative rendering, or publication claim is current.

`realizationWorkLinkageRef` points to the A.15-family work relation; use `A.3.4` for actual transformations. The Work-to-change fields keep the obtaining relation separate from the cited pattern or local claim used to check it. The three production-ref groups point only to separate local `A.15.PROD` claims.

Establish any Work-authorization, performed-Work, or selected/expected-to-actual claim through its direct pattern. Otherwise stop with the problem-to-structure result, next receiving action, and stop or return condition.

`groundedArtifactConfusion?` is an alias for the same optional `blockedOverread?` value.

Use `e18TransformationFlowUnfoldingRefs[]` only for slices whose substrate is transformation-flow structure. P2S itself is broader: it can carry, for example, module, functional, placement, control, method, evidence, scale, and information structures through architecture synthesis and feedback. Any role-like source wording first resolves to the independently relevant local kind, classification judgment, assignment occurrence, direct-relation or representation position, function claim, organization position, responsibility or authority relation, or ordinary label; P2S has no generic role-structure carrier.

#### C.32.P2S:4.2 - Architecture Unfolding Structure Use

Use `ArchitectureUnfoldingStructureUse@Project` when a named constraint-governed unfolding structure is being used as architecture-relevant structure inside problem-to-structure architecturing. This dependent architecture-use relation record is defined here; use it with the relevant C.30 or C.32 pattern. Record any architecture decision, description, ADR projection, or realization Work through its direct pattern when that claim is current.

```text
ArchitectureUnfoldingStructureUse@Project:
  kind: dependent architecture-use relation record under C.32.P2S, C.30, and adjacent architecture patterns
  projectWorkOccurrenceRef: U.EntityRef constrained to the composite U.Work that is a participant in this use relation
  architectureQuestionCardRef?: U.EpistemeRef resolving to one C.30 ArchitectureQuestionCard@Project
  architectureBearingHolonRef: U.EntityRef resolving to the described holon
  architectureRelationRefs[]?: obtaining C.30 ArchitectureRelation refs
  architectureClaimRefs[]?: C.30 ArchitectureClaimRefs for affirmative, negative, unresolved, candidate, required, desired, or expected content
  unfoldingStructureRef:
  architectureStructureUseKind:
    transformationFlow |
    methodWork |
    control |
    narrativePublication |
    evidenceAssurance |
    referenceCurrentnessRefresh |
    otherDeclared
  architectureViewpointRef?:
  affectedSelectedStructures[]:
  architectureCharacteristicRefs[]:
  acceptedLosses[]:
  methodOrWorkLinkageRefs[]?:
  architectureDecisionRef?:
  architectureDescriptionRefs[]?:
  architectureUseReturnCondition:
  repairOrSupersessionCondition:
```

For `ArchitectureUnfoldingStructureUse@Project`, the suffix remains a compatibility and retrieval cue until a use is asserted. Every asserted occurrence includes `projectWorkOccurrenceRef` as the composite `U.Work` participant; without that Work, keep only the retrieval cue and do not assert the use relation.

`architectureQuestionCardRef` may cite the C.30 triage episteme, while `architectureBearingHolonRef` names its independently identified subject. `architectureRelationRefs[]` contain only independently obtaining C.30 occurrences; modal architecture content stays in `architectureClaimRefs[]`. `unfoldingStructureRef` names the admitted CGUS or local block being used.

`affectedSelectedStructures[]`, `architectureCharacteristicRefs[]`, and `acceptedLosses[]` state why the unfolding structure matters for architecture rather than for a generic route. Method and work refs point to the A.15 family only as realization or feedback linkage.

For decisions, descriptions, ADR-like projections, measurements, evals, evidence, gates, publication, and performed work, use the subject predicates, consulting their pattern explanations when needed to interpret or apply them.

Stop conditions:

- stop at `C.22.2` when the signal still needs problem-side recovery;
- stop at `C.30` or `C.30.ASV` when the current need is only architecture claim or structural-view adequacy;
- return the candidate palette under `C.32` when that is the commissioned result. A later design, decision or realization has its own remaining work;
- return the adopted project architecture decision under `C.32.PAD` for a decision commission. When the project owes a change in use, carry that decision into the work and evidence the change requires;
- stop at `A.3.1` for Method identity or `A.3.2` for `MethodDescription` membership, or at the A.15 family when the current question is method-work alignment, work planning, readiness, or performed work;
- use `C.16`, `C.25`, `C.32.ACE`, `E.23` or `G.11` for a current measurement, quality-bundle, eval, improvement or currentness-refresh question; use `C.29` when mathematical representation choice, transfer or reliance remains unresolved;
- Reconsider the affected steps when a change in use, constraints, design or feedback could alter the conclusion, its grounds or what someone should do next. Check whether you need to change a structure, inspect it more closely or revise what you expect of it (§4, steps 3 and 11).

### C.32.P2S:5 - Archetypal Grounding

In the layout case, distinguish the grounds for correcting an installation from the grounds for predicting an improvement.

**A throughput shortfall after a layout change.** A plant architect finds that a production cell delivered fewer accepted units per shift than the layout design predicted. The count establishes the shortfall for the observed shifts. It leaves open whether a buffer was installed on a different route, the input mix changed or the cell spent longer waiting for release. Identify which of those differences would change the proposed action.

The approved layout requires output from station B to bypass the shared fixture. Inspection shows that B's conveyor actually feeds the fixture. This establishes a discrepancy in the installed connection. The architect can call for conformity to the approved layout where that decision is binding. To claim that rerouting will restore the missing output, trace which operations waited for the fixture and what would still limit accepted output after the change. If inspection instead confirms the bypass, keep the throughput shortfall and investigate the constraint that remains.

A short P2S account can therefore record a production-cell performance question first. Record `actualStructureDivergesFromExpectedStructure` for the inspected conveyor once its actual connection has been compared with the binding layout. Keep the shift data and any still unidentified bottleneck separately recoverable. Use C.32 to develop changes to the connections implicated in the shortfall. The output record alone supplies no particular buffer design.

**What could the plant learn from a model?** Suppose the team marks a design structure matrix (DSM) with each station, including the one at the shared fixture, in a row as receiver and a column as supplier. Mark a cell when a direct transfer route connects the two. Follow the row for the shared fixture to the stations that feed it. If the marks record only who supplies whom, the same marks allow arrivals together or hours apart. Consult the routing records and times before relying on a claim about the wait. Even the exact epiplexity of the record source gives the length of a program selected under a time bound. It tells us neither which stations the marks denote nor how they are connected. For the selection criterion and what a comparison of a few programs establishes, see [C.2.8 §4.6](12-c-2-8---extractablestructuralinformation-structure-this-read.md#c2846---relation-to-epiplexity-and-mdl) and Finzi et al., §3, Definitions 7–8, cited in §11. For discrete records, a model that gives zero probability to a record of positive source probability incurs infinite expected data length. That record has [infinite surprisal](../11-part-e---the-fpf-constitution-and-authoring-guides/28-e-10-int---recovering-what-interest-or-curiosity-means-here.md#e10int42---recover-the-model-behind-the-comparison) and contributes with positive weight. To tell whether B feeds the fixture, check the connection itself. State which proposed change the model helps assess, what can be inferred and which omitted differences still matter. Use C.29 for unresolved questions of choosing, transferring or relying on the representation. An adequate domain treatment can suffice. Establish architecture adequacy, evaluation results and decisions separately.

**Built asset and technical system.** A clinic needs shorter instrument turnaround while preserving separation of sterile and contaminated flows. Trace a tray from release to reuse. Where do the flows meet? Where does a tray wait? Which connections in the room layout, equipment, tray interfaces or maintenance arrangements could explain the delay? Check these across ordinary and peak demand.

If trays wait on transport, compare a centralized autoclave bay with distributed units. If changeovers cause the wait, consider a shared tray interface. For each design check the required separation and maintenance access. Compare turnaround and throughput under ordinary and peak demand. Use `C.32.PAD` for the decision selecting one configuration, `C.30.AD` and `C.32.ADR` for its descriptions and publication, and A.15-family patterns for construction and operating work.

If responsible for operation, monitor turnaround, contamination events and maintenance burden. For a shortfall, compare operating conditions and the actual connections with the design before choosing a repair (step 11).

**Method, organization and Work.** Reviewers notice only at release that an instruction treats a supplier’s offer as a delivery. This is an ontological error even if everything offered does arrive. To find how early they could have caught this kind of error, look back through the drafts for the first inference that an offer establishes delivery. Find when the reviewer could read that inference and test it. Could a supplier have made the offer without delivering? For the argument in the draft itself, inspect the step from offer to delivery. Does the justification use an independent observation of receipt or rely on the offer alone? To settle what happened on this occasion, check the offer and delivery records. Recover what the source's "review practice" names before choosing the described holon. When the question concerns how source recovery, judgement and repair connect, the bearer can be the Method itself under A.3.1; candidate alternatives can change that sequence or its feedback.

When staffing or coordination among performers is the problem, recover the review organization-as-system and its relevant structures.

If a performed review is the subject, recover each performer through A.13 and identify the `U.Work` occurrence independently through A.15.1.

Use `C.32.HCS` and `C.32.ACS` to bind characteristics to the bearer recovered for the question and the required result. Use `E.10.ROLE` to separate any local checker kind, classification, current assignment, direct review-relation position, function claim, organization position, and ordinary audience label. Candidate synthesis develops modal alternatives. Establish any claimed actual subject relations independently. For later actual inspection Work, add F.6 only when the flow or receiving use expressly represents precise assignment-bound attribution. Compare the phase at which the same kinds of errors become detectable under each arrangement. Records of detection can establish when particular errors were found. A rise in recorded early findings may also reflect more errors in the incoming material or a change in recording.

**Can we change an invoice layout without replacing the program?** A publisher wants to move existing fields between columns after installation. Today the build tools compile the layout editor’s output into the program that prints the invoices. The only way to change columns is to replace that executable. [Where could we break the dependency](81-c-32-p2s---problem-to-structure-architecturing-unfolding.md#c32p2s4---solution)?

The designers of the two programs discuss build failures daily. Their interface agreement requires the editor to supply the layout at build time and the printing program to use only the layout compiled into it. Reviewers must reject any departure. Neither team has a way to reopen the agreement. They might think of reading a layout file at run time, yet they cannot get the change approved. Let the two teams decide together whether to revise the agreement. They can now consider a change that previously had to be rejected, even if they keep building both programs together.

Suppose they implement that design but the installer still replaces the program with every layout update. Shipping a layout file alone to the old program would also fail because it cannot load the file. Let the new program load files and let the publisher install them separately. Once the new program is in place, try installing a second layout without replacing it. If each layout still needs a test with that version of the program, keep the test. Are the fields in the requested columns and the printed amounts still correct? Which rearrangements does the editor allow, and can the installed version handle every one the publisher needs?

Under a different agreement the editor might already produce a layout file the program can load. Then try changing delivery alone. If the publisher needs only a choice among known layouts, a selector in the product could suffice under the old release process. Keeping the original arrangement would require the publisher to accept a replacement with every layout change. State which changes the decision covers. Reopen it if a requested layout needs data the printing program cannot supply. Check what was actually built, delivered and used before attributing a result to the work.

**PumpSkid 7 realization and return.** Architecture pressure calls for a modular pump-skid with selected module and placement structures; use `C.32.PAD` for the project architecture decision.

Assembly work `W-PS7-ASSEMBLY` and later commissioning work `W-PS7-COMMISSION` are separate Work occurrences admitted under `U.Work` by `A.15.1`. Mounting change `T-PS7-MOUNT`, wiring change `T-PS7-WIRE`, fluid-connection change `T-PS7-CONNECT`, and commissioning-related change `T-PS7-COMMISSION` are each independently identified under `A.3.4`. Where the assembly or commissioning work is asserted to cause a change, cite the work-to-change relation and its declared predicate. Shared work, temporal adjacency, and one selected pump-skid configuration do not establish one composite transformation.

The local `A.15.PROD` entity-identity-inception claim uses the applicable PumpSkid 7 identity-specification edition, its applicability basis, work-to-change and change-to-identity facts, and `inceptionBoundary`; it need not assert a composite transformation. Later commissioning can remain production work until subject-state facts at `completionBoundary` satisfy the applicable production-completion-criterion edition; only then can a separate historically indexed completion claim be written.

A later `C.30.AD` or `C.30.ASV` record describes the actual structure. Suppose service access was promised for two lengths of filter. The fitted short filter comes out. Will the longer one clear the frame along the [required withdrawal path](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices)? Compare the installation with the specified placement. If restoring the specified placement still leaves the path obstructed, revisit the layout. Where the path is clear but servicing fails, check the operating conditions and whether a qualified operator can reach the skid. Correct a placement error or staffing gap where that suffices. Neither the description, evaluation, identity-inception claim, completion claim nor shared assembly work proves conformance to the selected architecture or transformation composition.

**Workshop capability with finite acceptance.** A workshop-development project must enable the delivery of machined components with an agreed surface finish under the expected order flow. The workshop and receiving organizations have agreed supply and acceptance obligations for those components. The components are the SoIs of their extended enterprise; the workshop is the architectural subject. One candidate adds a machine, another combines that machine with a revised production Method, qualified operators, suitable measurement and secured material access, and a third obtains suitable external machining. The architect compares their actual capacity, handovers, cost and provision conditions.

A machine-only candidate cannot establish the workshop capability while the measurement Method or skilled operator is absent. A bounded acquisition project may still deliver and accept the machine. For the capability project, choose a supported combination or a bounded investigation of the unresolved fit; carry that distinction to PAD.

Acceptance can demonstrate the agreed production capability under representative conditions without waiting for every future component to operate. Later use can reopen the product or capability hypothesis without erasing completed acquisition Work.

### C.32.P2S:6 - Bias-Annotation

Use these rows as repair cues for problem pressure, source-practice transfer, or observed signals.

| Pressure cue or source-practice row | Risk in P2S use | Repair |
|---|---|---|
| Description-first pressure cue | A view, model, diagram, ADR-like record, dashboard, or memo starts to carry architecture, decision, and work authority at once. | Recover selected structures and current use. Use `C.30.AD` or `C.30.ASV` for description adequacy, `C.32.PAD` for decisions, `C.32.ADR` for projections, and A.15-family patterns for work claims. |
| Single-winner pressure cue | A score, workshop favorite, generated candidate, or apparent best alternative hides structurally different candidates. | Recover alternatives through `C.32` where the comparison needs them. Keep archive, front, pool, selected-set, comparison, local-choice, or decision use with its applicable pattern. |
| Eval-shaped practice row or signal | A metric, benchmark, source-practice fitness-function term, eval result, or telemetry event is treated as the characteristic or the decision. | Recover characteristic, bearer, scale, eval program, measurement, and receiving use. Use `C.32.ACE`, `C.16`, `C.25`, and then the applicable comparison, selected-set, local-choice, or decision pattern. |
| Architecture-influence basis hidden | The proposals take a common boundary, build or test for granted. | Ask [who could reconsider the boundary](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) and which conditions would still apply. Identify what would change, any actual transformation and the grounds or provisional status of each distinct influence (§4). For a correspondence between architectures recover both C.30 accounts. Compare changes on either side, both together and any tolerable mismatch. |
| Work-shaped pressure cue | A schedule, task list, method recipe, performed-work record, shared assembly occurrence, or completion label is treated as the architecturing flow, an actual transformation, a composite transformation, or proof that selected structure is actual. | Keep the A.15-family distinctions intact. The P2S card may cite Work occurrences, independently grounded changes, Work-to-change relations and their rules, separate local `A.15.PROD` claims, and actual-structure facts only when they obtain; common work or chronology supplies none of the stronger claims. |

### C.32.P2S:7 - Conformance Checklist

| Check | Pass condition |
|---|---|
| `CC-C32P2S-1` | The account identifies the problem claim or pressure, described holon, architecture question and intended use, first pattern to use, and at least one architecture-relevant structure or unknown-structure slot; scope, window, and selected transformation-flow structure are named only when material. Organizational architecture connects the product use, creator capability and finite local acceptance under A.1.STM:4.1.1; affected products and provision conditions remain in the comparison. |
| `CC-C32P2S-2` | Each architecture use keeps the described holon, obtaining C.30 `ArchitectureRelation` occurrences and their selected-structure participants, and any affirmative, negative, unresolved, candidate, required, desired, or expected `ArchitectureClaim` content separate; no description or publication record carries the architecture by itself. |
| `CC-C32P2S-3` | Architecture characteristics are separate from functional demands, measurements, eval programs, eval results, Q-bundles, comparison rules, and decisions. |
| `CC-C32P2S-4` | The account distinguishes unknown, selected, expected and actual structure, and retained or lost information, wherever they change what the recipient can establish, justify or do. To check, vary an arrangement within what the account still permits and follow the effect through the intended use (§4, step 3). The corresponding card slots are optional means of recording them. |
| `CC-C32P2S-5` | Use `C.32` for candidate synthesis and the applicable patterns for comparison and selection. A score or prose preference alone does not establish a selection result. |
| `CC-C32P2S-6` | When a project architecture decision is current, use `C.32.PAD`; for an ADR-like publication, use `C.32.ADR` and the applicable publication patterns. |
| `CC-C32P2S-7` | Use `A.3.1` for Method identity, `A.3.2` for `MethodDescription` membership, and A.15-family patterns for alignment, work-plan, readiness, and performed-work claims. Identify every actual transformation under `A.3.4`. For every claimed Work-to-change link, cite the relation and the pattern or local `A.6.RCD` claim used to check it. Keep production-work, entity-identity-inception, and production-completion as separate local `A.15.PROD` claims. The P2S card carries refs and expected structure effects only. |
| `CC-C32P2S-8` | Apply the direct conditions for a current measurement, Q-bundle, eval, improvement, G.11 refresh or E.18 slice-local refresh claim. Use C.29 when mathematical representation choice, transfer or reliance remains unresolved. |
| `CC-C32P2S-9` | For each source of influence identify its kind and the direct relation or precise provisional status. Keep the changed referent, any actual A.3.4 transformation and the `C.32.CONWAY` synthesis frame or exact pair row distinct. For each architecture involved recover its C.30 relation or modal claim. To attribute an omission to the organization of design, show [which step in proposing, developing or agreeing on the design was out of reach and why](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). |
| `CC-C32P2S-10` | When actual-structure feedback is the current question, check subject-side `U.Structure` values recovered under `A.22` from obtaining relation occurrences, applied constraints, invariants, or other selected-organization facts, together with architecture-characteristic results and relevant functional-characteristic or capability implications. Use operation, use, inspection, measurement, eval result, telemetry, decay, stronger-structure inspection return, or a decision-repair trigger as applicable. An earlier P2S use may stop with its current result and next receiving action under §4 without adding a feedback claim. |
| `CC-C32P2S-11` | Selected and expected structures, methods, plans, models, decisions, descriptions, evaluation results, publications, and transfers remain distinct from actual structures and actual transformations. Resemblance does not establish conformance. Shared work, adjacency, common referents, or one flow establishes neither transformation composition nor partlessness. |

### C.32.P2S:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| Description stop | The project stops after producing a view set, diagram, ADR-like record, or architecture description although the assignment also calls for a candidate, decision, realization or feedback path still missing. | Resume at the missing contribution. Use steps 2–5 for structures and candidates, 6–7 for comparison and decision, 9–10 for realization and 11 for feedback. |
| Relation index P2S | The P2S artifact lists neighboring patterns but does not tell the architect what to do from pressure to subject-side actual structures recovered from facts that obtain. | Start with the action or answer the recipient needs. Follow its prerequisites back to the first missing connection. Use the P2S steps to explain how to supply it and follow its effects forward through the relevant links among pressure, structural uncertainty, candidates, retention or selection, decision, descriptions, method and work handoff, Work, actual changes, subject-side actual structures, feedback, and a return selected for the next question. |
| Eval-as-decision | An eval result, score, metric, telemetry event, or dashboard value selects the architecture. | Use `C.32.ACE` for the eval, `C.16` for measurement, and `C.25` for composite quality; check other required outcomes for losses and apply step 11 if performance falls short. Use comparison, selected-set, local-choice, or `C.32.PAD` if selection or decision is current. |
| Hidden architecture-influence basis | The transformed-side candidate is designed as if no typed Work, communication, tool, method, deployment, evidence, selected-structure, or architecture-side source constrains it. | Open the architecture-influence branch and `C.32.CONWAY`; recover every source's kind and obtaining direct relation or provisional disposition, then add candidate families that change the influence-source side, transformed side, both, or a bounded mismatch while keeping actor, Work, changed-referent, and transformation facts separate. |
| Lost structure left silent | The description, decision, method handoff, or eval report compresses away distinctions needed for later work. | Check the conclusions and grounds still possible for the recipient. For a decision, can they act across all the remaining arrangements and keep the promised choices open? Find the missing distinction if needed (§4, step 3). Explain what the current description retains and when stronger inspection of the selected or expected structure is needed; use the structural-information slots if a record helps. |
| Work-pattern takeover | P2S prose starts authorizing Work occurrences or replacing method, readiness, WorkPlan, or separate assertion or record epistemes about performed work. | Keep P2S as architecture carry-through. Use `A.3.1` for Method identity, `A.3.2` for `MethodDescription` membership, and A.15-family patterns for method-work alignment and work claims. Keep in the P2S card only references plus expected selected-structure effects. |
| Selected structure treated as actual | A decision, model, description, view, evaluation result, or matching label is used as proof that the selected structure obtains. | Recover the subject-side `U.Structure` under `A.22` from its declared substrate and obtaining relation occurrences, applied constraints, invariants, or other selected-organization facts. Use C.30 `ArchitectureRelation` only when its holon and selected-structure participants satisfy the obtaining predicate; keep modal content in `ArchitectureClaim`. Keep descriptions and evaluations separate, and use the relevant patterns to test conformance. |
| Common work treated as one composite transformation | Several changes are treated as one because the same work contributed to them, they concern the same configuration or they occurred together. | Identify every actual transformation independently under `A.3.4`; cite direct work-to-change facts; return the missing-governor blocker if the receiving claim needs transformation composition. |

### C.32.P2S:9 - Consequences

The project gains one replayable architecturing flow from pressure to actual-structure feedback. Practitioners can see where the Work currently stands and which assertion is next, with the relevant pattern as a locator, without treating descriptions, decisions, eval results, Work occurrences, or separate records about them as interchangeable.

The cost is maintaining the connections among structural uncertainty, alternatives, accepted losses, receiving work and needed inspection. Reuse an adequate account rather than creating another record. If one narrower pattern already answers the question, use it directly and do not open P2S.

The pattern improves cross-holon and adjacent-structure reuse. Practitioners may apply the same P2S method and Plain action sequence to different project-local flows in system, built-asset, product-family, organization-as-system, episteme, AI-agent-setup, discipline, and C.36-recovered cultural-evolution cases, after identifying the described holon in each case. Sharing that guidance does not give the flows one cross-holon identity or turn the examples into performed-work order.

When architecture pressure concerns source wording such as roles, methods, practices, cultures, traditions, or styles, name the described holon and locality separately. Keep each recovered local kind, classification judgment, assignment, direct-relation or representation position, Method, Method relation structure, MethodDescription, Work claim, canon or memory episteme, recognition or selection regime, and mediation-system claim with the pattern for that claim.

The pattern does not guarantee adequacy. It makes the architecturing flow inspectable. For candidate quality, decision adequacy, evidence, assurance, gate passage, release, measurement validity, and `G.11` currentness refresh, use the relevant patterns.

### C.32.P2S:10 - Rationale

The connected architecturing work includes recovering problem pressure and structural uncertainty, generating candidate selected-structure changes, preserving alternatives, making decision-ready content, and returning actual-structure feedback to the next synthesis question. During realization, identify and test every actual bounded change under `A.3.4`.

The next action depends on what is known about the structure and what the receiving use still needs. Candidate construction can propose a different arrangement or constrain choices a design left open. For a claim of strict model refinement, compare the admissible alternatives for the same inquiry under B.5.MR. A decision selects what to pursue, and domain work can make the selected structure obtain. Descriptions and records retain only part of that content. Explain which distinctions the receiving description, decision, Method or Work needs and whether its available information preserves them. If an omitted distinction can change that use, recover it through stronger inspection, description or view repair, decision repair, or a C.29 mathematical lens as appropriate. An adequate account can be retained without another inspection.

### C.32.P2S:11 - SoTA-Echoing

These rows document transfers from source practice into C.32.P2S. Software-system sources are used as source families and examples only; they do not narrow P2S to IT architecture.

| SoTA source to inspect | Why this source is load-bearing here | Adopt, adapt, or reject disposition | Blocked overread |
|---|---|---|---|
| ISO/IEC/IEEE 42010:2022 architecture-description standard (`https://www.iso.org/standard/74393.html`) | Architecture-description practice separates architecture, description, concern, viewpoint, view, model kind, and correspondence. | Adopt the separation of architecture and description; adapt it through the description, view, ADR, and publication predicates located in `C.30.AD`, `C.30.ASV`, `C.32.ADR`, `E.17`, and `E.24.PUB`; reject any takeover of FPF holon and selected-structure ontology. | A description, view, diagram, or publication carrier is not the architecture, the project architecture decision, or performed work. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`) | Practitioner treatment of guided incremental change over declared architecture characteristics with feedback from eval practice. | Identify the criterion in C.32.ACS or C.25. In §4 step 11, use the [fitness function](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) to test the expectation against the realised arrangement. Use C.16 for measurement. | A source-practice fitness-function name, metric, or passing eval result is not the architecture characteristic, decision, or proof of realized structure. |
| Richards and Ford, `Fundamentals of Software Architecture`, 2nd ed. (`https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/`) and Ford et al., `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Practitioner sources for architecture characteristics, trade-offs, risk, coupling, cohesion, and difficult architecture decisions. | Adopt characteristic and trade-off discipline; adapt software-system examples to holons and selected structures; reject software-only module reduction. | A list of qualities, trade-off discussion, or rationale text is not candidate synthesis or decision adequacy by itself. |
| Architecture synthesis and multi-objective quality-attribute optimization, including Di Pompeo and Tucci 2023 (`https://arxiv.org/abs/2301.07516`) and ATRAF 2025 (`https://arxiv.org/abs/2505.00688`) | Research on competing quality attributes, multi-objective trade-offs, and architecture candidate evaluation. | Adopt candidate plurality and trade-off front inspection. Use the FPF patterns that define comparison, selected-set result declaration, local choice, and decision; reject a scalar score or generated winner as sufficient grounds for selection. | A Pareto front, scalar score, optimization run, or generated winner does not select the architecture. |
| DSM, multiple-domain matrix, modularization, and dependency-structure practice; Jiang and Luo 2026 (`https://arxiv.org/abs/2604.28018`), epiplexity structural-information line (`https://arxiv.org/abs/2601.03220`), and `C.31.RSA` structure-accounting rows | Strong engineering-design line for inspecting dependency, coupling, modularity, learnable structural content, and structural loss; the comparison also distinguishes cases in which functional priors and structural modularization objectives can diverge. | Adopt DSM, MDM, and epiplexity as structure-inspection lenses; retain their representation, correspondence and structural-information grounds; use `C.29` for unresolved choice, transfer or reliance; reject matrix, cluster, compression, or epiplexity result as architecture adequacy. | A cluster, matrix, graph, compression, or epiplexity result is not architecture adequacy or a decision without recovered selected structures and a route to the next applicable pattern. |
| [Conway on the organization of design](https://melconway.com/research/committees.html), [mirroring research](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway11---sota-echoing) and [Team Topologies](https://teamtopologies.com/key-concepts) | Dividing the search can put a different interface beyond the remit of every group. Temporary collaboration can bring that decision back into reach. | In §4, step 4, [identify the contacts designers would need and check which they had](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). Compare changing the division of work with changing the product boundary. | A team chart cannot establish which proposal was heard or who did the work. Check earlier agreements and indirect channels too. |
| [DORA on loosely coupled teams](https://dora.dev/capabilities/loosely-coupled-teams/) and [Shopify’s experience isolating a package](https://shopify.engineering/a-packwerk-retrospective) | Even teams with separate services may need each other to test or deploy software. A package with no reported dependency violations can fail to start on its own. | In steps 4 and 11, try the promised change with the rest of the system as the user will have it. Find the dependency a successful check could miss. | One build can include separately changeable parts. An obstacle to deployment leaves open what the designers could explore. |
| NASA Systems Engineering Handbook decision and trade-study practice (`https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf`), Michael Nygard's ADR practice (`https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions`), MADR 4.x (`https://adr.github.io/madr/`), and `C.32.ADR` source-anchor rows | Non-software domains often publish architecture choices as trade studies, engineering memos, review records, or certification rationale rather than Markdown ADR files; ADR practice supplies compact status, context, decision, options, consequences, links, and update conditions. | Adopt record-function discipline; adapt carrier form to project domain through the predicates and publication forms defined in `C.32.ADR`, `E.17`, and `E.24.PUB`; reject ADR file form as mandatory or authoritative by itself. | ADR file form is not mandatory and does not create a second decision authority. |
| FPF `C.18`, `C.19`, `E.23`, and `G.11` with NQD, OEE, improvement, telemetry, freshness, and decay practice | Architectures can change during use; retained alternatives, stepping stones, feedback, and decay affect the next synthesis question. | Adopt archive, front, pool, improvement, telemetry, freshness, and decay distinctions; adapt them as exits to the next applicable pattern; reject `G.11` refresh state or archive state as architecture choice. | Archive membership, improvement-loop status, telemetry, or freshness signal does not decide architecture by itself. |

**SoTA-anchor currentness boundary.** Use each source contribution within its stated domain and assumptions. When a source result, receiving use or relied-on condition changes, reconsider the affected construction or inference; retain unrelated results whose grounds still hold.

### C.32.P2S:12 - Relations

**Builds on:**

| Pattern | Contribution |
| --- | --- |
| `A.1` and `A.1.SCR` | An existing system boundary. |
| `A.15.6` | Project system-of-interest designation and intended-system separation. |
| `A.1.STM:4.1–4.3` | The shared project SoI basis and the local architectural subject's contribution to it. |
| `A.1.STM:4.4` | A missing dependency when that basis is already sufficient. |
| `C.22.2` | Problem-side recovery. |
| `C.30`, `C.30.AD`, and `C.30.ASV` | Grounded architecture, architecture-description adequacy, and structural-view adequacy. |
| `C.33` and `C.34` | Which connections someone could recover from a record or still rely on after a change. |
| `C.35` | Recover the kind of a generated or discovered result and assess its adequacy for the next architecture use inside the flow. |
| `C.32` | Candidate architecture synthesis. |
| `C.32.HCS`, `C.32.ACS`, and `C.32.ACE` | Characteristic starter heads, project criteria rows, and eval programs. |
| `C.25` | Q-bundles. |
| `C.31` family patterns | Modularity, reusable structure, and scale preference. |
| `C.29` | Unresolved mathematical representation choice, transfer or reliance. |
| `E.17` | A source-backed publication face and source return. |
| `E.24.PUB` | The publication occurrence and audience availability. |


**Uses:**

| Pattern | Contribution |
| --- | --- |
| `A.22.CGUS` | The P2S unfolding-structure block when problem pressure, structure uncertainty, candidate synthesis, decision linkage, work linkage, and actual-structure feedback must remain inspectable as one constraint-governed unfolding structure. |
| `E.18.3`, `C.30.TFS-REL`, `E.18`, and `A.3.4` | When architecture pressure concerns transformation-flow or bounded change. |
| `C.30.ILC`, `C.32.MLAO`, and `B.2` family patterns | When a conflict between demands on a part and a whole, between control functions or between other uses changes which candidates to consider. Use the B.2 family for questions of emergence or recognition of a new whole. |
| [C.32.CONWAY](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) | Which designs could the organization overlook? What would still have to be built, tested or released together? Use the correspondence frame to develop alternatives and [§4.2](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway42---exact-reusable-architecture-pair-row) for a claim about an exact pair. |
| `C.32.FAIL` | When a recognizable architecture-synthesis failure becomes a repair action. |


**Patterns for the next questions:**

| Pattern | Contribution |
| --- | --- |
| `A.19.CPM`, `A.19.SelectorMechanism`, `C.18`, `C.19`, `G.5`, and `C.11` | Comparison, selection, archive, front, pool policy, selected-set result declaration, and local choice. |
| `C.32.PAD`, `C.32.ADR`, and `C.32.ADA` | Project architecture decision, ADR-like projection, and decision adequacy. |
| `C.30.AD` | Architecture descriptions. |
| `A.6.3.NAR` | Architecture-mediated narrative renderings. |
| `E.17` | Source-backed publication faces and source return. |
| `E.24.PUB` | Publication occurrences and audience availability. |
| `A.3.1` and `A.3.2` | Method identity and `MethodDescription` membership, respectively. |
| `A.15`, `A.15.1`, `A.15.2`, and `A.15.5` | Method-work alignment, performed work, work plan, and readiness. |
| `A.3.4` | Each actual bounded change. |
| The pattern for the predicate, or `A.6.RCD` | Work-to-change claims and blockers. |
| `A.15.PROD` | Separate local production-work, entity-identity-inception, and production-completion claims. |
| `C.16`, `C.25`, `C.29`, `C.32.ACE`, `E.23`, `G.11`, and `E.18` | Measurement, Q-bundle, mathematical lens, eval, improvement, currentness refresh, and transformation-flow slice-local refresh. |


**Boundary:** Use C.32.P2S for the connected project-local architecturing transformation flow from architecture-relevant pressure to subject-side actual structures recovered under `A.22` from obtaining facts, and then to feedback.

`C.33`, `C.34`, and `C.35` deepen the structural-information slot group already present in P2S; they do not move the whole connected flow out of P2S.

C.32.P2S does not define or test architecture claims, architecture descriptions, structural views, candidate palettes, comparison, selected-set result declarations, decisions, ADR-like publications, publication forms, publication-use claims, methods, Work, measurement, eval, evidence, assurance, gate, release, improvement, currentness refresh, or formal structural-information theory.

### C.32.P2S:End
