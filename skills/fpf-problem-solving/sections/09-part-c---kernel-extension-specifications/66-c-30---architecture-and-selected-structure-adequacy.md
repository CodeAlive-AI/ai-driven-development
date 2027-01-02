## C.30 - Architecture and Selected-Structure Adequacy

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.30:1 - Problem frame

Use this pattern to establish how a holon (`U.Holon`) is organized, explain what that organization makes possible, or identify what a design would change. A description may show an existing arrangement, propose a different one or specify constraints on its form or what it must enable or preserve. Check which provisions, if any, govern this use (§4.10).

Begin with the work the architecture account must support. Find the point where the recipient must rely on several things working together. In an existing system, take a result or a failure they want to explain and follow the work that produced it. For a design, work back from what the recipient needs to be able to do. Try that action with the proposed support, or sketch how it could proceed if one missing contribution were available. This can reveal a property to explain, a relationship to investigate or an effect to design for. For an actual arrangement, establish which subject relations hold and how the selected A.22 structure organizes the holon. A property may follow from the known topology even while the identity of a particular constituent remains open. For a proposal, show how its parts would work together under the stated conditions. Constitute a C.2.1 claim when its later use requires one.

Trace what one participant uses to another that supplies it. Look for shared limits and instructions too. Check what a proposed change in one place would force you to change elsewhere (§4.5). These dependencies suggest which structures to examine. Follow the constituent relation for each relevant kind of holon far enough to account for the property at issue. Where the result depends on several structures, trace the connections through which they contribute to the result under the same admissible conditions. Some connect constituents of one holon. Others connect independent holons through an exchange, a shared rule or an interaction. Establish composition where the explanation relies on it. Choose the detail of each model by asking what it would treat alike that the requested explanation or design needs to distinguish. A request to identify the next architecture action can end when that action and its grounds are clear.

A choice of what to investigate can settle the first move. An explanation of the existing organization also needs the result of that inquiry and what it establishes about the behavior of the whole (§§4.5, 4.10, illustrated in [§5.1](66-c-30---architecture-and-selected-structure-adequacy.md#c3051---what-does-the-payment-system-actually-use)). Use the card below when its fields help the recipient keep these facts together.

```text
ArchitectureQuestionCard@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureQuestionProjectUseRelationRef?: U.RelationRef, only when a named pattern defines this project-use relation and the occurrence obtains
  architectureClaimRef?: ArchitectureClaimRef
  describedHolonRef?:
  architectureRelationDisposition?:
    actualRelationNamed | actualRelationStillToRecover | doesNotObtain | unresolved |
    candidateOrExpectedOnly | nonArchitectureQuestion
  architectureRelationRefs?: FinSet(U.RelationRef)
  claimScope?:
  effectiveReferenceScheme?:
  modelUseStructureRef?: only when one selected bounded model-use structure changes this architecture use
  architectureConcernCue:
  architectureConcernClaimRefs?: FinSet(U.EpistemeRef)
  sourcePhrase?, if useful:
  questionDisposition:
    concernCueOnly | problemCardReady | architectureClaimReady | nonArchitectureClaimReady
  selectedStructureRefs?: FinSet(SelectedStructureReference)
  candidateOrExpectedStructureClaimRefs?: FinSet(U.EpistemeRef)
  selectedStructureKindRefs? or candidateStructureKindRefs?:
  inspectedMaterialUse, if current: claim content | description | view | representation | publication form | source | decision | mathematical lens | other use
  inspectedMaterialUseRelationRefs?: references to obtaining relations that establish the inspected-material use
  firstArchitectureMove?:
  architectureDescriptionBridge, if durable description use is current:
  claimPatternRefs?: FinSet(PatternRef), if another claim is being made:
  non-admissible overread?:
```

If triage stops at a cue, leave unrecovered fields open. Distinguish a relation still to examine from a negative result (`doesNotObtain`) and an inconclusive examination (`unresolved`). An `actualRelationNamed` result requires obtaining `ArchitectureRelation` occurrences and their A.22 structure participants. Candidate, planned, required, desired, expected, modeled, or diagrammed organization remains claim content. When that content is carried by a separate identified episteme, `candidateOrExpectedStructureClaimRefs` refers to it. Use `selectedStructureRefs` only for independently identified A.22 structures; neither designation makes an architecture relation obtain.
`architectureConcernCue` briefly describes the concern and helps identify the structures on which the question depends. When a controlled cue is useful, use `changeLocalization`, `substitutionOrReplacement`, `flowBottleneck`, `controlOrRateMismatch`, `dataCustodyOrStateResidence`, `physicalSeparationOrPlacement`, `evidenceReuseOrAssuranceReuse`, `scaleWindowOrCoarseningLoss`, `runtimeFailureMode`, `crossScopeResidual`, `descriptionViewLoss`, or `otherDeclared`. Local phrases such as change localization failure, hidden crossing, source return, generated-view loss, or state-residence uncertainty may remain in `sourcePhrase?` or Plain prose. If the described holon, distinction between actual and candidate structure, architecture concern, and first move cannot yet be named, set `questionDisposition` to `concernCueOnly` or `problemCardReady`.

`ArchitectureQuestionCard@Project` is a triage aid for choosing one architecture move. `questionDisposition` records whether to keep a concern cue, prepare a separate `ProblemCard`, constitute an `ArchitectureClaim`, or name the pattern for a non-architecture claim. `architectureRelationDisposition` gives the result for the relation itself when applicable. `claimPatternRefs` contains PatternIDs whose content defines, constrains, or tests any separate claim; it does not identify a pattern-application occurrence. The card is not an evidence record, gate or decision. Include `non-admissible overread?` or a `nonAdmissibleUse?` field only for a supported limitation that changes the receiving use; an unused field needs no invented exclusion.

Across C.30, `@Project` in a record name is a compatibility and retrieval cue only. It identifies neither a project entity nor a composite project `U.Work`, and it establishes no context, authority, viewpoint, or parthood. When the card is local to one actual project, `projectWorkOccurrenceRef` identifies the composite `U.Work` recovered under A.15.6. Include `architectureQuestionProjectUseRelationRef` only when a named pattern defines the relation by which this card use concerns that Work and an occurrence of that relation obtains. A Work reference alone does not establish project locality. If that locality matters but the relation is not yet defined, record `missing-governor`; if locality does not matter, omit both project-local fields. Description publication and other project-local uses follow the same rule.

Use the `ArchitectureDescription` bridge when the next architecture move depends on a description whose subject, correspondence or use conditions need recovery. Cross-team reuse or a regulated use can create that need; retaining an already sufficient explanation does not. Ordinary prose or a question card can finish the question. Use `C.30.AD` when the description itself needs construction or repair.

What goes wrong if the account stops at a document, module diagram, transformation-flow graph description, mathematical lens, benchmark, maturity score or decision record? It can leave open how the holon is organized and what that organization makes possible. Use the material to identify a connection to investigate. Establish what it supports about the selected structures and which other claims need their own grounds (§§4.1, 4.9).

**What C.30 buys in practice.** Trace a result to the contributions that have to work together. Establish which links hold, what a proposed change would affect, or what the description leaves open (§§4.5–4.6, 4.10). This can explain a property of the whole or identify the next architecture action and its grounds.

Do not use C.30 when the question does not concern the architecture of one holon, an obtaining `ArchitectureRelation`, a selected architecture-relevant structure, an `ArchitectureClaim`, or the thin architecture-description bridge needed for one architecture move. Use the pattern that defines or tests the source, description, view, publication-use, or other non-architecture relation. If one piece remains an architecture claim, use C.30 only for that piece. Common non-architecture claim boundaries are summarized in `C.30:12`.

Precision-restoration pointer: if the issue under repair is whether *architecture*, *architecture description*, *structural view*, *module diagram*, *model*, *source material*, *functional architecture*, or a source label such as *layer*, *level*, *tier*, *stack*, *block*, *expert*, *cache*, *router*, or *gate* names an architecture claim, description, view, representation, publication form, source relation, structure, or claim defined or tested by another pattern, use `C.30.P` or `C.30.STRAT` as triggered before applying C.30 to the recovered architecture portion. Use `C.29` for an unresolved mathematical formulation, transfer or reliance question that changes the architecture work. An adequate domain calculation or ordinary explanation can finish without a separate lens-use note. For those uses, recover the `ArchitectureClaim`, selected architecture-relevant structure, conditional `ArchitectureDescription` bridge use, `C.30.AD` application or other claim at issue. If the work itself is still unclear, start from the result or difficulty in §2 and use §4 to find the relevant structure.

### C.30:2 - Problem

Engineering teams use "architecture" for several different things:

- the selected structure of a holon;
- a diagram, model, table, dashboard, generated relation graph, or document;
- a module layout;
- a selected transformation-flow structure, flow description, or mathematical graph description;
- a functional, control, information, deployment, logical, or physical structure view;
- an ADR-like publication;
- a project-side claim defined or tested by another FPF pattern.

These uses are all useful in ordinary engineering speech, but they cannot carry the same FPF claim. The core distinction is the one used across FPF: actual subject-relation occurrences; the A.22 structure selected from them; the `ArchitectureRelation` that may obtain between that structure and one holon; a C.2.1 claim about the holon, relation, or structure; the Description episteme or view; the representation and publication objects; and any project decision about changing architecture are different objects.

**Start with the work behind the names.** If you have a diagram, take one link. Read its legend or check the convention against a documented connection. If you have only a difficulty with the work, find where the job stalled or the outcome fell short. Trace what was needed there and how it could have been supplied. For a proposed service with no attempt yet, start from what it must provide. If the diagram or the work suggests an exchange, look for what the parties send, receive and use. For a proposal, try arranging that exchange. For a claim about existing work, first derive what the established configuration and evidence imply (§4.1). If the question remains open, what record or observation could distinguish the arrangements? The four questions below can then remind you which claims you can make.

1. Are we recovering an actual architecture relation, considering a candidate structure, or only reading a representation?
2. For an actual architecture claim, which subject relations obtain and which A.22 structure is selected from them?
3. Which structure kind is in view—function, flow, control, module, Work, system-role-kind or assignment, enactor, information, data, placement, deployment, scale, or a declared logical structure—and which adjacent interface, evidence, or assurance relations matter?
4. How is the inspected material being used: as claim content, description, view, representation, publication form, decision, source relation, or mathematical lens?

Compare what the recipient could do on the strength of the diagram with what the work requires. A module diagram may omit a control or flow relation that changes the next action. Conversely, a candidate statement may settle the question before an actual relation or full description is available.

### C.30:3 - Forces

| Force | Tension |
| --- | --- |
| Everyday architecture speech vs FPF kind precision | Engineers need familiar phrases such as functional architecture, physical architecture, and control architecture; a precise FPF use recovers the described holon, selected structure, structure kind, architecture concern, admissible-use frame, and the use of inspected material as source, description, view, or publication form. |
| Direct architecture relation vs claim vs description | An obtaining `ArchitectureRelation`, a C.2.1 claim about it or about candidate or expected structure, and a useful architecture description are easy to collapse into one word even though only the relation is subject-side architecture. |
| Multi-view adequacy vs module reduction | Architecture includes functional, flow, control, module structure, interface relation, Work, system-role-kind or assignment structure, evidence relation, information structure, placement structure, scale, and declared logical structures; module structure and interface relations form only one structure family. |
| Small first architecture move vs full record | A short account can support the next move; additional description is useful when its information changes that move. |
| Multi-view architecture discipline vs tool lock-in | FPF separates holons, selected structures, descriptions, viewpoints, views, correspondences, publications, source return, and the patterns used for separate claims without importing a tool-specific lifecycle. |
| Structure source relation vs overread | A structure, graph, lens, measurement, or model can supply a source relation for an architecture description without proving evidence, assurance, causality, gate passage, or release. |

### C.30:4 - Solution

To find the subject of an architecture question, trace the result at issue to the work or arrangement that could supply it. Where a handover matters, identify who supplies what to whom. If several operations need the same resource, check how they share it, even where nothing passes between them. To distinguish a constituent from an outside supplier, look for the connection required for inclusion under the construction rule for that whole ([A.1 §4.2.1](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole)). For a new design, work back from the required result to what each operation would need and try assigning it to a participant able to supply it. [A.22 §4.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md#a2241---base-ustructure-identity-and-selection) explains how to select a structure once the relations are known. For a claim about actual organization use §4.1 to determine what is known about whether the relation obtains. A candidate or expected arrangement can support a conditional explanation or a design. When the open question is what a description represents, use :4.2 or C.30.AD. For a question about what happened, use what is established about the operation and its actual configuration. Which arrangements fit the evidence? Establish that at least one fits and that the possibilities cover the actual configuration. A conclusion common to all follows even if the configuration itself remains open. Where they disagree, work back to the connection on which the answers depend. What could it have changed in the work or the records? If no accessible difference survives, leave the disputed fact open. To act while the fact remains open, look for a move that works across the arrangements the decision maker cannot distinguish in time ([C.29 §4.1.2](60-c-29---mathematical-lens-use.md#c29412---construct-a-computation-for-the-question)). Using the restrictions of a design to narrow that search requires grounds that the actual operation respected them ([§5.1](66-c-30---architecture-and-selected-structure-adequacy.md#c3051---what-does-the-payment-system-actually-use)). For an explanation, follow the relations that account for the required property. When the recipient needs a design, take the intended use, what it depends on and any binding limits to C.32.P2S. Use them to propose and test how the parts could work together. The account can end when it supplies the finding, explanation, design contribution or next action that the recipient asked for.

In C.30, the EntityOfConcern is one identified subject of the current claim: the described holon, an `ArchitectureRelation` occurrence, a selected structure, or another subject object. A claim episteme, description, diagram, or publication is not a proxy EntityOfConcern for a world-side relation or structure. Description hygiene supports this boundary but is not the center of C.30.

C.30 provides a bridge from the holon, architecture relation, or selected structure to a separately constituted architecture-description episteme only when durable description use changes the architecture move. `C.30.AD` carries the full general architecture-description EntityOfConcern: multi-view description sets, viewpoint-based views, correspondences, source return, freshness, specification use, and publication boundary. `C.30.AD.BA` carries built-asset architecture-description, asset-information, digital-twin, and reference-designation specialization. Generic episteme, view, viewpoint, publication, form, representation, and carrier machinery remains with C.2.1, E.17.0, E.17.1, E.17.2, E.17, E.24.PUB, and C.29. C.30.ASV carries the selected-structure-to-view branch; C.30.TFS-REL, C.30.LCA, and other named subpatterns carry their direct structure relations and claims.

C.30 does not mint `U.Architecture` and does not redefine `U.Viewpoint`. It defines `ArchitectureRelation` and the architecture claim form. It also supplies the question card and rules for using selected architecture-relevant A.22 structures in one architecture question, recovering structure kind, concern, admissible use, and inspected-material use, choosing the first move, routing characteristic claims, using small boundary notes, and opening the thin description bridge. It does not make descriptions or views conform merely by form and does not test every structure-specific view. Generic rules about publication, deontic permission, promise, evidence sufficiency, assurance, decision, gate passage, Work authorization, or release authorization remain in the patterns that define or test those claims.

#### C.30:4.1 - Direct architecture relation and architecture claim

C.30 keeps one subject-side relation and one claim-bearing episteme distinct.

**Direct relation kind.** `ArchitectureRelation` is the direct dependent `U.Relation` defined here between exactly two actual participants:

1. `architectureBearingHolonRef` — the `U.Holon` whose realized organization is at issue; and
2. `selectedArchitectureStructureRef` — one `U.Structure` selected under A.22 from declared constituents, obtaining subject-relation occurrences, applied constraints and invariants, and an admissible-use frame.

The relation is applicable only when the structure's constituents and selected subject-relation occurrences are recoverable for that holon or its admitted constituents and the structure is being used as architecture-relevant organization of that holon. Within that scope the relation obtains exactly when the selected structure is constituted under A.22, every selected subject relation required by that structure passes the obtaining test defined for it, and those constituents and relations organize that holon in the declared way. A design or a diagram can identify the structure to examine. So can a stated constraint on the arrangement or its use. An affirmative claim about the holon needs grounds that this structure actually organizes it.

Count one occurrence for as long as the same structure continuously organizes the same holon in that way. A different holon, a differently identified A.22 structure, or cessation followed by later renewed obtaining yields another occurrence. A changed concern, claim scope, effective reference scheme, description, viewpoint, view, representation, publication, or carrier does not by itself reidentify or create the relation. For a statement that the structure organized this holon, the relation and its grounds can suffice. For a count or a reference to a particular occurrence use [A.6.REL §4.2](../06-cluster-a-iv-a---signature-stack-boundary-discipline/12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel42---apply-the-receiving-use-test). A gap in the observations alone leaves continuity open.

**Architecture claim episteme.** `ArchitectureClaim` is an ordinary C.2.1 `U.Episteme`, not the direct relation and not a new architecture kind:

```text
ArchitectureClaim ::= {
  claimEpistemeRef: U.EpistemeRef,
  entityOfConcernRef:
    describedHolonRef | architectureRelationRef | selectedStructureRef,
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue,
  claimScope?: U.ClaimScope, byValue,
  content: {
    describedHolonRef: U.HolonRef,
    architectureRelationAssertion:
      obtains | doesNotObtain | unresolved | candidateOrExpectedOnly,
    architectureRelationRefs?: FinSet(U.RelationRef),
    selectedStructureRefs?: FinSet(SelectedStructureReference),
    candidateOrExpectedStructureClaimRefs?: FinSet(U.EpistemeRef),
    structureKindRefs: FinSet(ArchitectureStructureKindRef),
    architectureConcernClaimRefs?: FinSet(U.EpistemeRef),
    architectureConcernCue?: Plain recognition wording,
    admissibleUse,
    nonAdmissibleUse?
  },
  modelUseStructureRef?: SelectedStructureReference,
  empiricalGroundingRelationRef?: U.RelationRef
}
```

The C.2.1 identity basis is the exact content, one `entityOfConcernRef`, and effective reference scheme. Each by-value scheme in this pattern uses the C.2.1:4.1.2 range `EpistemeInterpretationScheme` and must supply the rules for reading the episteme or claim content named by that form, including its designations, predicate meanings and polarity. `claimScope` qualifies what the claim covers. `modelUseStructureRef` appears only when one independently selected bounded-model-use structure changes structure interpretation or selection for this receiving use. `empiricalGroundingRelationRef` names a separately obtaining grounding relation; neither grounding nor the optional model-use structure is an `ArchitectureRelation` participant.

For an affirmative actual claim, every `architectureRelationRef` resolves to an obtaining occurrence whose participants and predicate satisfy the settlement above, and every `selectedStructureRef` is the structure participant of one of those occurrences. A negative, unresolved, candidate, required, desired, or expected claim can remain truthful claim content without an obtaining occurrence; it uses no invented positive reference. A description, diagram or decision record can carry that claim. A decision can itself establish a relation if a rule gives the act that effect. Identify the act, the operative rule and when the relation takes effect. Where the rule requires further action, establish its completion and what then holds ([§5.1](66-c-30---architecture-and-selected-structure-adequacy.md#c3051---what-does-the-payment-system-actually-use)).

Earlier consumers may still say “open the `ArchitectureOf@Context` form in the current C.30 edition.” In this edition that legacy retrieval instruction resolves to the `ArchitectureClaim` form plus the separate `ArchitectureRelation` settlement above. The suffix supplies no field, participant, scope, scheme, grounding, project identity, or relation fact, and new records use the current names.

**EntityOfConcern bridge.** C.30 may make the described holon, one `ArchitectureRelation` occurrence, or one selected structure the EntityOfConcern of a claim. A later architecture description independently chooses the holon, relation occurrence, or structure it describes under C.2.1; it does not use a claim record as a world-side proxy. Publication occurrences, forms, representations, and carriers remain separate.

#### C.30:4.1a - Holonic architecture modes

Recover the holonic architecture mode before applying MHT, structure, description, or mathematical-lens language:

| Mode | EntityOfConcern | Admissible C.30 use | Boundary |
| --- | --- | --- | --- |
| Direct holonic architecture mode | One `ArchitectureRelation` between a described holon and an actual selected structure, plus any C.2.1 claim about it. | Recover the actual subject relations, selected structure, architecture relation, structure kind, concern, admissible-use frame, and first move. | Do not apply MHT merely because the architecture has levels, scopes, parts, modules, or views. |
| Architecture-bound holon mode | An architecture residual raises a whole-reidentification question for a candidate result holon. | Use C.30 only for the actual-relation or modal-claim architecture residual; use `B.2` or `B.2.P` when whole reidentification is current. | `MHTTriggerProfile` is not a general architecture heuristic. |
| Description, record, or mathematical-use question | A description, view, diagram, dashboard, model, source relation, publication form, or mathematical result is under examination. | Use `C.30.AD`, `C.30.AD.BA`, `C.30.ASV`, `E.17`, `A.10`, or `C.29` for the question, under that pattern's entry conditions. A claim-bearing description or view may itself be an episteme holon. To study its own architecture, identify which claims belong to it and how their relations organise its content. In an argument, distinguish a stated premise from an outside source it draws on. Apply the holon and structure tests to that content (A.1 §4.3, A.22, C.2.1). | Its identity and adequacy do not establish the described subject's architecture or an MHT. |

#### C.30:4.1b - Evolutionary-engineering architecture candidate bridge

Use this bridge when an open-ended search, quality-diversity archive, current pool, front, or selected set contains possible architecture moves. The archive or front is not an actual architecture relation. It becomes C.30 material only when the claim names the described holon, the existing or candidate structure and structure kind, the affected architecture characteristic, and the next architecture move.

```text
ArchitectureCandidateMove:
  candidateMoveClaimEpistemeRef: U.EpistemeRef
  architectureClaimRef?: ArchitectureClaimRef
  describedHolonRef:
  currentArchitectureRelationRefs?: FinSet(U.RelationRef)
  currentSelectedStructureRefs?: FinSet(SelectedStructureReference)
  candidateStructureRefs?: FinSet(SelectedStructureReference), for independently identified structures
  candidateStructureProposalRefs?: FinSet(U.EpistemeRef), when separate proposal epistemes are used
  candidateStructureKindRefs:
  affectedArchitectureCharacteristicRef:
  candidateMoveClaim:
  candidateSetOrArchiveRef:
  selectedSetResultRef?:
  localChoiceRef?:
  patternUseRecommendationRef?:
  workPlanRef?:
  workEntryReadinessRef?:
  gateDecisionRef?:
  performedWorkRef?:
  stopCondition:
```

`ArchitectureCandidateMove` is a claim note about a possible structural change. It records why a generated, retained, front-member, or selected-set variant can be considered as architecture material; it is not an obtaining `ArchitectureRelation`, work plan, local choice result, declared selected-set result, publication occurrence, decision, performed Work, or new kind. Candidate structure content remains modal until the structure is constituted and the architecture predicate obtains. Recover the proposed organization from `candidateMoveClaim` or a named proposal episteme even when no selected structure can yet be identified. References to identified structures can supply comparison targets without establishing the proposed architecture.

To develop another architecture candidate, follow one dependency from the current proposal to something a participant needs. Try supplying it elsewhere, removing the need for it or changing when it becomes available. Compare the effect on the characteristic the recipient cares about under the same operating conditions (`C.40` §4.1). Use `C.18` for an account of the candidates produced, the archive or the current front. Use `C.19` to decide how to treat the live pool, `G.5` to declare a selected set and `C.11` for a local choice. If you make an architecture result available to an audience, use `E.17` for a source-backed publication face and return to source, and `E.24.PUB` for the publication occurrence, particular expression, carrier, audience, bounded use, and availability. Identify a reusable form separately when its rules are needed. Cite `E.11.PUR` for a recommended FPF pattern use. Use `A.15.2`, `A.15.5`, `A.21`, or `A.15.1` when the move enters planning, work-entry readiness, a gate decision, or performed Work. For the architecture claim, establish which holon and current relation are at issue, which candidate structure matters, which characteristic may change and which next use is admissible.

Architecture-move wording creates no root `U.Move`, structure, relation, WorkPlan, readiness relation, gate decision, performed work, decision, or source-use claim by itself. When source wording uses “move” outside this architecture-candidate use, restore the concern through `E.10.MOVE` and name the pattern that defines or tests the recovered claim.

When the useful next work is synthesizing candidate architecture variants rather than judging or repairing one actual relation, stop the C.30 question card after naming the described holon, the distinction between current and candidate structure, the structure kind, the concern, the admissible-use frame, and the next admissible use. Use `C.32` only to build the candidate architecture palette. When another claim becomes current, use the pattern that defines and tests it. Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for selector-policy use, `G.5` for selected-set result declaration, `C.11` for final local choice, `C.32.PAD` for a project architecture decision, `A.10` for evidence, `B.3` for assurance, `A.20` for an internal-constraint result, `A.21` for a named gate decision, the direct domain pattern for the release claim, and `A.15` for Work. For audience publication, use `E.17` for the source-backed face and source return and `E.24.PUB` for the publication occurrence and audience availability.

#### C.30:4.2 - Conditional architecture-description bridge

C.30 does not define a second local `ArchitectureDescription` record shape. `C.30.AD:4.1` defines the architecture-use specialization of the canonical C.2.1 episteme. C.30 admits only a bridge when durable description use changes the first architecture move.

The minimum bridge recoverable in C.30 is:

```text
C30ArchitectureDescriptionBridge minimum:
  architectureDescriptionRef: U.EpistemeRef
  entityOfConcernRef: exactly one described holon,
    obtaining ArchitectureRelation occurrence, or selected U.Structure
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue
  architectureClaimRefs?: bounded claim content or trace
  selectedStructureRefs or structureKindRefs:
  architectureStructuralViewRefs?: only for description epistemes
    with independently obtaining E.17.0 viewpoint conformance
  viewpointConformanceRelationRefs?:
  admissibleUse:
  nonAdmissibleUse?:
  correspondenceClaimOrRelationRefs or sourceReturnCondition?:
    only when reuse, cross-view use, or source return is needed
  freshnessClaimRefs?: only when currentness bounds admissible use
```

This bridge does not mint another description definition, local view-membership relation, subject-side architecture relation, selected structure, or truth fact. It lets the C.30 reader say why a description episteme matters for the next architecture move. Apply `C.30.AD` whenever the description itself becomes the EntityOfConcern under repair or the full mechanism is needed: multi-view description-set use, viewpoint conformance, correspondence, source return, freshness, specification-use boundary, representation and publication boundaries, or reusable architecture-description use.

An architecture-description freshness claim is canonical in `C.30.AD:4.4`. C.30 may point to it only to bound admissible use of the first architecture move; it is not empirical grounding, publication currentness, evidence sufficiency, or assurance.

#### C.30:4.3 - Publication-use boundary

An architecture description or its publication does not by itself establish deontic permission, promise, prescription, evidence sufficiency, assurance, decision, gate passage, work authorization, release authorization, source authority, or publication-use authority. Use `C.30.AD` for the description boundary and the pattern that defines or tests each separate claim.

```text
ArchitectureDescriptionPublication@Project ::= {
  sourceEpistemeRef | sourceViewRef,
  publicationViewpointRef?,
  publicationScopeId,
  claimScope?,
  effectiveReferenceScheme?,
  modelUseStructureRef?,
  mvpkFaceRef,
  publicationFormRef?,
  sourcePinSetRef,
  audience,
  admissiblePublicationUse,
  nonAdmissiblePublicationUse?
}
```

`ArchitectureDescriptionPublication@Project` is subordinate to E.17 and MVPK machinery. It records the publication of one source episteme or episteme-lane view. `publicationViewpointRef?` names the publication-side viewpoint only when MVPK needs one; it is not an architecture viewpoint and not a TEVB viewpoint. `mvpkFaceRef` is a publication-lane face reference, not an alternative source episteme, source view, or source relation.

Model cards, system cards, and evaluation harness reports enter C.30 through the same publication boundary or source-relation boundary. They may describe a model, deployed AI system, architecture claim, evaluation harness, or policy, but the architecture move needs the actual or candidate structure distinction, an obtaining `ArchitectureRelation` only when its predicate is satisfied, a bounded `ArchitectureClaim` when claim content is needed, and the pattern for any proof, release, or gate claim.

```text
ModelCardOrSystemCardBoundaryNote@Project ::= {
  sourcePublicationRef,
  entityOfConcernRef,
  entityOfConcernKind:
    model | deployedAISystem | architectureClaim |
    evaluationHarness | policy | otherDeclared,
  architectureStructureKindRefs?,
  intendedUseScope,
  evaluationScopeAndKnownLoss?,
  deploymentInterpretationOrUseMismatch?,
  evidenceOrAssurancePatternLocator?,
  nonAdmissibleUse?:
    notArchitectureAdequacy | notSafetyProof |
    notReleaseAuthorityByPublicationAlone
}
```

For an architecture use of the card or harness, recover the structure kind at issue. For a separate evidence, measurement, causal, assurance or decision claim, use its governing pattern; that question may need no architecture claim.

#### C.30:4.4 - Architecture name formation

The word `architecture` is shorthand only after the described holon, selected structures or the structure content under examination, structure kind, architecture concern and admissible-use frame, and use of inspected material as source, description, view, representation, or publication form are recoverable. Without those qualifiers, it is a recovery trigger, not a stable FPF term.

```text
ArchitectureNameFormationRule:

If a text says "<X> architecture", the phrase is precise only when the following are recoverable:
  describedHolonRef,
  actual subject relations or the basis for a negative, unresolved, candidate or expected claim,
  architectureRelationRefs only when those relations obtain,
  claimScope? when claim coverage changes use,
  effectiveReferenceScheme for any claim episteme,
  modelUseStructureRef? only when that structure changes interpretation or selection,
  structureKindRef = <X>StructureKind or a declared local classifier,
  selectedStructureRefs for an actual affirmative claim or the supported content for the stated alternative,
  architectureStructuralViewRefs only when a conforming view episteme is being used,
  admissibleUse,
  nonAdmissibleUse?.
If <X> is not a declared structure kind, the phrase is plain recognition wording only.
```

| Phrase | Required recovery |
| --- | --- |
| functional architecture | `structureKindRef = FunctionalStructure`; functions, effects, capabilities, and functional dependencies named as structure content; transformation-flow structures, paths, and flow valuations are assigned to `TransformationFlowStructure` or `C.30.TFS-REL`. |
| modular architecture | `structureKindRef = ModuleInterfaceStructure`; A.6.M `ModuleInterfaceClaim` content, selected dependency structure, independently identified interface specifications, substitutability rule, and change policy. Cite a direct module relation only after its predicate is defined and current facts make it obtain; the claim record is not that relation. |
| logical architecture | `structureKindRef = DeclaredLogicalStructure`; local definition says whether `logical` means information relation, functional relation, runtime relation, responsibility relation, allocation relation, or another relation class. |
| physical architecture | `structureKindRef` in `{MaterialSpatialStructure, PlacementDeploymentStructure}` or a locally declared physical structure kind. |
| control architecture | `structureKindRef = ControlStructure`; an LCA record may describe the control structure, but use the dynamics, temporal, causal, evidence, safety, or assurance patterns for any separate proof claim. |
| information architecture | `structureKindRef = InformationDataStructure`; recover the information-bearing entities and selected relations. Include residence, schema, meaning, persistence, provenance, custody or source-return conditions where they determine that structure or its receiving use. |
| security architecture | `structureKindRef = SecurityTrustBoundaryStructure`; recover protected asset or effect, trust boundary, adversarial path, authority or privilege relation, secure-default or hardening boundary, and the pattern for any evidence, assurance, or gate claim. |

#### C.30:4.5 - Architecture characteristic assignment

C.30 identifies the bearer before any `quality`, `fitness`, `measure`, `metric`, `score`, `modularity`, or `ility` wording carries an architecture-adequacy claim. Those words cue recovery of the bearer and the characteristic being claimed.

```text
ArchitectureCharacteristicAssignment:

A. SystemQualityAffectedByArchitecture
   Bearer: described U.Holon, named product holon, or named system holon
   Applicable pattern: C.25 Q-Bundle or C.16
   Trace the effect of the arrangement on what this whole can do or sustain.

B. ArchitectureStructuralCharacteristic
   Bearer: one selected U.Structure, obtaining ArchitectureRelation,
           actual subject relation or constraint, or separately admitted
           module or interface relation
   Applicable pattern: C.16, A.17-A.19, C.25, or the direct
                      characteristic-space or Q-bundle pattern
   State which connections or constraints have the property in question.

C. ArchitectureDescriptionOrViewAdequacy
   Bearer: one architecture-description episteme, one view episteme,
           one correspondence model, or one publication-use object
   Applicable pattern: C.30.AD, C.30.ASV, E.17.0, E.17, C.16.Q, or C.16
   Ask which uses that account supports and which distinctions it loses.
```

An `ArchitectureClaim` may state a characteristic claim, but the claim episteme is not automatically the characteristic bearer when its content names the holon, direct architecture relation, or selected structure. Select the bearer using the pattern that defines or tests that characteristic claim. Likewise, a diagram or publication cannot inherit the subject's quality by describing it.

C.30 keeps only a bridge from structural characteristics to Q-Bundle relevance. If the claim says architecture causes an outcome improvement, assign causal use to `C.28`. If a structural characteristic is used as a mechanism, constraint, predictor, proxy, evidence relation or causal hypothesis for a Q-Bundle slot, state that connection and its basis. An ordinary sentence may suffice; `ArchitectureStructuralCharacteristicQBundleClaimLine` organizes the needed distinctions.

**How do I find the connection?** Start with an action the intended use requires. Who supplies each input, draws on a shared resource or must agree before that action can succeed? Can one participant do several of these jobs? Trace any limit to what the work depends on, an applicable rule or commitment, or an assumption made for the comparison. Vary the relation while holding the intended use, binding limits and independent operating circumstances fixed. Follow what changes for the recipient and anyone else affected, including any alternative way to obtain the same contribution. For [independent design choices](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent), ask which changes force another choice to be reopened. When several characteristics matter, follow the same proposed change into all of them. Combine estimates for the same arrangement under conditions that can occur together. For example, check that reducing delay by adding a server would still fit the power budget. Use [C.32](79-c-32---architecture-candidate-synthesis.md#c324---solution) to construct alternatives and trace the consequences of each under the same conditions. For a preference between them, establish whose criteria apply and [how to compare the results](../07-cluster-a-v---constitutional-principles-of-the-kernel/46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm4---solution).

`ArchitectureStructuralCharacteristicQBundleClaimLine` is claim content for first contact, not a `U.Relation` occurrence or reusable relation declaration:

```text
ArchitectureStructuralCharacteristicQBundleClaimLine ::= {
  architectureClaimRef?: ArchitectureClaimRef,
  entityOfConcernRef:
    architectureBearingHolonRef | architectureRelationRef |
    selectedStructureRef | directStructuralRelationRef |
    structuralCharacteristicRef,
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue,
  claimScope?: U.ClaimScope, byValue,
  structuralCharacteristicCueOrRef,
  affectedQBundleSlotRef,
  relationClaimKind:
    structuralCharacteristicRelevantToQBundleSlot |
    structuralCharacteristicConstrainsQBundleSlot |
    structuralCharacteristicPredictsQBundleSlot |
    structuralCharacteristicProxiesQBundleSlot |
    structuralCharacteristicCausalHypothesisForQBundleSlot |
    structuralCharacteristicEvidenceRelationForQBundleSlot,
  relationGroundingKind:
    modelBased | empirical | causalModelBased | expertJudgement |
    sourceLineageOnly | SoTAActionLineage | reportOnly,
  directRelationDisposition:
    noDirectRelationClaimed | admittedRelationAndOccurrence |
    missingGovernor,
  admittedRelationKindOrDeclarationRef?,
  obtainingRelationOccurrenceRefs?: FinSet(U.RelationRef),
  missingRelationParticipantRefs?,
  proposedPredicate?,
  affectedUse?,
  futureDefinitionNeed?,
  evidenceOrCausalPatternLocator?,
  nonAdmissibleUse?
}
```

The line supports an inspectable next question without claiming measurement, modularity score, evidence sufficiency, assurance, or causal proof. `admittedRelationAndOccurrence` is available only when the direct characteristic, evidence, or causal rule defines the relation kind or declaration, participant meanings, obtaining predicate, applicability, and occurrence identity and the referenced occurrences obtain. `missingGovernor` instead names the actual participants, proposed predicate, affected use, and missing definition need. If no defining rule exists for a needed reusable relation, use A.6.RCD; neither a local token, PatternID locator, nor this line admits one.

**Which way does the inference run?** A structural constraint can rule out every arrangement that would achieve the target. To use it that way, show why all such arrangements need the missing condition. If it constrains only one way to achieve the target, look for another. To support a positive claim, establish what else must hold for the arrangement to supply the result. Check which contributions must come from the same participant, use the same resource or be available in the same period. Establish that one arrangement can meet those limits together ([§5.2](66-c-30---architecture-and-selected-structure-adequacy.md#c3052---what-could-the-structure-change-for-the-user)).

`ArchitectureCharacteristicQBundleClaim` is the triggered full claim episteme. Use it only when publication, comparison, causal use, evidence reliance, assurance, gate, decision, or reusable cross-case reliance needs a durable bounded claim and the thin line cannot keep the content inspectable.

```text
ArchitectureCharacteristicQBundleClaim ::= {
  claimEpistemeRef: U.EpistemeRef,
  entityOfConcernRef:
    architectureBearingHolonRef | architectureRelationRef |
    selectedStructureRef | directStructuralRelationRef |
    structuralCharacteristicRef,
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue,
  claimScope?: U.ClaimScope, byValue,
  architectureClaimRef?: ArchitectureClaimRef,
  architectureStructuralViewRef?,
  architectureDescriptionRef?,
  structuralCHRRefs,
  affectedQBundleRefs,
  assertedParticipantRefs: {
    structuralCharacteristicRef,
    qBundleSlotRef
  },
  relationClaimPolarity:
    positive | negative | unresolved | candidateOnly,
  relationClaimKind:
    structuralCharacteristicRelevantToQBundleSlot |
    structuralCharacteristicConstrainsQBundleSlot |
    structuralCharacteristicPredictsQBundleSlot |
    structuralCharacteristicProxiesQBundleSlot |
    structuralCharacteristicCausalHypothesisForQBundleSlot |
    structuralCharacteristicEvidenceRelationForQBundleSlot,
  relationGroundingKind:
    modelBased | empirical | expertJudgement |
    sourceLineageOnly | SoTAActionLineage | causalModelBased | reportOnly,
  directRelationDisposition:
    noDirectRelationClaimed | admittedRelationAndOccurrence |
    missingGovernor,
  admittedRelationKindOrDeclarationRef?,
  obtainingRelationOccurrenceRefs?: FinSet(U.RelationRef),
  missingRelationParticipantRefs?,
  proposedPredicate?,
  affectedUse?,
  futureDefinitionNeed?,
  scopeOrScaleWindow?,
  viewpointRef?,
  qualifiers?,
  witnessExpectations?,
  admissibleSemanticChangeClasses?,
  bridgeOrLossBoundary?,
  admissibleUse,
  nonAdmissibleUse?,
  evidenceOrCausalPatternLocator?
}
```

The full claim keeps the proposal inspectable through assertion polarity, the structural-characteristic and Q-Bundle-slot referents, scope or scale window, viewpoint when it changes interpretation, qualifiers, witness expectations, admissible semantic change classes, and bridge or loss boundary. These are claim-content fields. They neither declare a reusable relation kind nor make an occurrence obtain; a direct relation needs an admitted kind, participants, a defining predicate and applicability rule, and occurrence identity.

Reusable product-quality vocabularies may supply candidate characteristic names. Claim content may connect bearers and Q-Bundle slots. A direct relation obtains only when its participants and predicate pass the test defined for it. Use the applicable patterns for measurement, modularity scoring, reusable-structure accounting, bespoke-residue accounting, evidence, assurance, gate, causal, and scale-audit claims.

#### C.30:4.6 - Relation to structural views

Use `C.30.ASV` to test structural-view adequacy for an architecture-description episteme about one selected structure. E.17.0 separately admits that same episteme as `U.View` through independently obtaining conformance to a viewpoint. C.30 defines `ArchitectureRelation` occurrences, bounded `ArchitectureClaim` content, and, only for durable description use, how its `ArchitectureDescription` bridge cites structural views. Hidden or lost structure, correspondence, source or reliance relations, and source-return boundaries stay explicit when a conclusion, its grounds or an action depends on them. `C.30.AD` defines the full description mechanism.

A diagram, model, table, selected transformation-flow diagram, mathematical graph description, LCA diagram, C.29 lens output, ADR, dashboard, generated explanation, or other publication face may carry an architecture description or an architecture structural view. It does not become the architecture, and it does not become a conforming view only because it looks like a view.

To find out what a view may hide, start from a fact the recipient needs to establish or an operation to plan or explain. For a fact, try changing it while keeping the view unchanged. For an operation, trace its inputs, control and timing as in §4.5. Compare those dependencies with what the view shows. Report any missing connection or difference that would affect the work. An ordinary account can suffice; this note organizes that content when needed:

```text
AffectedArchitectureStructureNote:
  architectureClaimRef:
  affectedStructureKindRefs:
  affectedStructureRefs?:
  affectedArchitectureStructuralViewRefs?:
  acceptedOrSuspectedViewLoss?:
  sourceReturnCondition?:
  nextAdmissibleUse:
```

This note only names affected architecture structure for the next architecture use. For a separate decision, ADR-publication, gate-passage, evidence-sufficiency, or release-authorization question, use the pattern that defines or tests that object or claim.

#### C.30:4.7 - Minimal boundary notes

Use these notes when a common architecture phrase is close to a claim defined or tested by another pattern but full use of that pattern is not yet needed.

Explain enough for the recipient to identify, justify and take the next step in the architecture work. Use a fuller claim or relation record only when its content or independently admitted relation cannot otherwise be inspected, compared, refreshed or bounded. These notes can carry a mathematical-use limit, affected structure or characteristic connection. They are not mandatory preliminary records before using the pattern for a separate decision, measurement or causal question.

```text
InterfaceSignatureBoundaryNote ::= {
  phraseOrArtifactRef,
  apparentClaim:
    interface | signature | port | endpoint | connector | link |
    API | protocol | E.18 transformation-flow relation | E.18 transformation-flow path | mechanism reference,
  recoveredKind,
  claimPatternRefs,
  admissibleUse,
  nonAdmissibleUse?
}

ModuleRelationBoundaryNote ::= {
  phraseOrArtifactRef,
  apparentClaim:
    module | component | package | platform | open architecture |
    recoveredModuleInterfaceSourceLabel |
    typed control-structure relation,
  moduleInterfaceRepairClaimCurrent?: yes | no,
  openOrPlatformClaimCurrent?: yes | no,
  selectedModuleInterfaceRelationRefs?,
  variationPointRef?,
  substitutabilityPolicyRef?,
  interfaceConformanceEvidencePatternRef?,
  changePolicyOrRelationRef?,
  consumerMigrationBoundary?,
  versionOrUpdateChannelRef?,
  secureDefaultOrHardeningBoundary?,
  claimPatternRefs,
  admissibleUse,
  nonAdmissibleUse?
}
```

These notes are not substitutes for the module-and-interface repair pattern named by value, interface specifications, signature records, conformance evidence, or module-and-interface repair. An open or platform label is not substitutability proof, security proof, or assurance. A source label such as `layer`, `stack`, `block`, `expert`, `cache`, `router`, or `gate` enters this note only after `C.30.STRAT` recovers a module-interface or adjacent architecture-relevant item. It becomes architecture-relevant only through local structure, interface, variation, substitution, migration, update, and hardening boundaries. Relation-heavy wording inside these notes remains a Plain cue until the module or interface relation is identified, the relation establishing the asserted use is identified, or the pattern that defines or tests the non-architecture claim is named.

#### C.30:4.8 - Architecture mathematical-lens boundary

Start with what someone needs to find out about the organization, whether or not they have a decision to make. Try the dependency from §4.5 in the proposed representation. Trace how the participants, their interaction and any limits on it enter the calculation. Check how its answer bears on the original question. A proof that every behavior of a feasible candidate satisfies a criterion can settle that part of a design choice. To rely on that proof for an installed system, establish that the relevant behaviors of the identified configuration, under the intended operating conditions, are covered by the proof. A behavior permitted by a simplified model may be unreachable in the installation. Check its realizability before using it to reject the installed design. C.29.1 supplies the transfer test.

```text
ArchitectureMathLensUseBoundary:
  noMLUNeeded?: yes | no
  lensOneLine?:
    lensRef,
    structureClaimRef,
    preservedStructure,
    lostStructure,
    lensRelationKind,
    stopCondition,
    claimPatternRefs?
```

For `preservedStructure`, say which relation in the work you can still use in the model, how the model expresses it and why the inference applies. For `lostStructure`, look for a difference the model hides or an operation that no longer works in the model. Specify what you can still establish about the work and what you would have to check another way. The table gives possibilities to check in each design. An ordinary sentence or the brief note above can suffice. Apply C.29 when a representation or transfer question remains unresolved. Its :4.4 reliance rule selects the sufficient account; a changed architecture action alone does not require a Mini or Full card.

**From a question about the work to a mathematical representation**

| Architecture problem | Mathematical representation to try | What the representation can tell you about the work | Where you may need more |
| --- | --- | --- | --- |
| Hidden dependency or modularity. | Draw a graph, a design structure matrix (DSM) or a hypergraph. Specify how you mark dependence. | For a proposed change, trace which other parts may need revision. A hyperedge can record a dependency involving several parts together. | Check what the marks mean against the interface agreements and actual use. Grouping parts by the marks alone can miss work needed for substitution. |
| Flow bottleneck. | Follow the work from one transformation to the next and represent the flow as a network or a queueing model. | Match arrivals and departures to the work passing each point. Calculate the load on a shared resource and compare it with the capacity available over the same period. | A total within capacity can hide arrivals too close together to meet a deadline. Check timing, the value assigned to the flow and the purpose of the work. Claims about causes or safety need their own grounds. |
| Control-rate mismatch. | Feedback equations, hybrid systems or assumption-guarantee reasoning. | Which measurements drive which commands and how the modeled response evolves at the stated rates. | A stability proof applies to the behaviors its assumptions admit. Compare the installed feedback path, response and timing with those assumptions before relying on it for that loop. |
| A choice at one scale can change a result at another. | Model the coupling or common constraint (C.39.SA:4.1). A coarse-graining or renormalization-group description can apply where a transformation between models is specified (C.29:4.2d). | For instance, trace how individual uses of a resource contribute to the demand on the whole supply. Compare the limit or long-distance prediction obtained at each scale under the same conditions. | If the coarser model merges arrangements requiring different choices, recover the distinction or bound its effect. Scale invariance needs a separate physical argument in the claimed regime. |
| Extracted structure from traces. | Epiplexity or MDL-style bounded-observer lens. | Name the dependency you want to recover. From the traces, prior knowledge and allowed operations, derive how to identify it within the available resources, or show how different dependencies could produce the same available data. When using a coding model, check what its model term measures (C.2.8 §4.6). Keep the cost of finding the model separate from the cost of running it. Check what generated the traces before attributing a regularity to the work. | Task relevance, assurance, and causal proof remain non-architecture claims. |
| Physical separation or spatial arrangement. | Topology, geometry, or spatial graph lens. | Find which spaces adjoin or contain others and how far apart the parts are where the geometry gives distances. Trace routes for access and paths along which material or energy can pass where the model describes those transfers. | Safety proof, accessibility, regulatory acceptance, and causal-use claims remain outside unless separately grounded. |
| Composition relation. | Try a model of open systems or a category with a specified composition rule. | Match the output of one part to what the next can accept. Use the rule to derive what the connected parts can do. Where groupings must agree, establish the required agreement. | Check how the parts connect in the design or installation. Matching the types in a model can leave timing and physical fit open. |

**What would test the transfer?** Trace the calculation to an assumption the known connections leave open, such as which way a controller acts. Try a different setting the connections allow. Work out both responses under the same input. If they agree, vary the input within the intended range to look for a difference that matters to the question. Compare any predicted difference with what the measurement can resolve. If every allowed behavior provably gives the same answer, that proof can settle the question. For a test that depends on a difference, specify how to produce it and observe it. Check that those conditions and observations are attainable. An observation they predict in common leaves the difference open. To establish a guarantee, combine the result with other grounds to exclude every remaining way it could fail. To refute it, one failure that can occur within its promised conditions suffices ([§5.3](66-c-30---architecture-and-selected-structure-adequacy.md#c3053---could-this-model-miss-a-different-response)).

An epiplexity estimate uses the size of a model of the traces. The resource limit in C.2.8 §4.6 applies to running a model. Finding it can take much longer. To use a regularity in an architecture decision, follow it back to the work. Establish separately what it tells you about the property the decision depends on, what caused it if that matters, what assurance the decision calls for and who may choose.

#### C.30:4.9 - Boundary and repair table

| Tempting collapse | C.30 repair |
| --- | --- |
| Bare architecture as free-floating selected claim | Name the holon, structure kind, concern, intended use and contribution of the inspected material. For an actual architecture claim, recover its subject relations and selected A.22 structure before testing `ArchitectureRelation`. Otherwise retain the supported candidate, expected, negative or unresolved claim. |
| Architecture description as architecture | Keep `ArchitectureDescription` as a C.2.1 episteme about one holon, obtaining `ArchitectureRelation`, or selected structure; keep specification use, representation, and publication separate. |
| Diagram, model, table, dashboard, or generated relation graph as architecture | Treat it as publication form, description, view, source relation, or source-finding aid only when that relation is explicit. |
| Module diagram as all architecture | Use `C.30.ASV` to recover structure kind; module structure and interface relation are only one structure family. |
| Transformation-flow structure or graph description as architecture | Use E.18 for selected transformation-flow structure, path, and crossing records; use E.18.2 and C.29 for mathematical graph descriptions; use C.30.TFS-REL for the architecture-to-transformation-flow relation. |
| LCA diagram or control diagram as proof | Use `C.30.LCA` for the control-structure view; use the dynamics, temporal, causal, evidence, gate, safety, or assurance pattern for each separate claim. |
| Mathematical lens as architecture ontology | Trace a connection the calculation assumes to the parts, operations or commitments it concerns. Check where that assumption holds (§4.8). Cite an adequate C.29 result when available; use :4.8 only for the architecture question that still needs its contribution. |
| ADR as architecture decision | Use the project-side architecture decision pattern when a decision claim is being made; ADR is a publication form, not the decision. |
| Quality, score, or measurement term as architecture adequacy | Recover the bearer through `ArchitectureCharacteristicAssignment`; then use C.25, C.16, A.17-A.19, or the characteristic or Q-Bundle pattern that defines or tests the claim. Use C.30 only for architecture, selected-structure, or conditional description-use scope. |
| Architecture record as evidence, assurance, gate, work, or release | Assign evidence, assurance, gate, work, or release claims to A.10, G.6, B.3, A.20, A.21, A.15, or the release locus named by value when a release claim is being made. |
| Architecture as agent, worker, controller, gate, or proof | Split the claim. If a performed Work occurrence is meant, establish who performed it at the scale the architecture account claims. Use A.13 for each System credited with performance and A.15.1 for admission of the dated Work, including the Method actually followed. The A.13 basis includes an assignment of a declared species. If the architecture account or its user needs precise attribution, identify that occurrence and apply F.6. F.6 establishes neither the assignment nor the performer. Failure to establish attribution alone leaves the Work intact while its independent A.13 and A.15.1 grounds hold. Recover mechanism or control relations, permission, authority, responsibility, gate results, evidence, assurance, proof, and guarantees only through their own predicates or results. Keep any neighboring local system-role-kind or assignment fact distinct from those claims. |

**After a change.** Trace the amended part of a claim back to its grounds and forward to the uses that depend on it. If the whole or one of its actual connections changes, establish the affected structure again and repeat the `ArchitectureRelation` test where you used it. A change to the structure or the test result calls for checking the claim and each use of the previous finding. Include choices based on a negative or inconclusive finding. If the claim scheme or `ClaimScope` changes, check what you can now assert and which earlier conclusions still follow. For a revised description, view, source edition, limit on use or definition of a relation you used, check what the reference now supports and how that affects the answer you relied on, including any `ArchitectureQuestionCard@Project` you used. Update the reference or the kind of claim you can make, restrict its use or repeat the test as needed. Return to the original architecture question if the next step now lacks grounds. Leave conclusions with unaffected grounds in place.

#### C.30:4.10 - Which finding can the next decision use?

Trace each use the recipient needs to the work or connection it depends on (§4.5). For a finding about the arrangement itself, start with the relation in question. For an actual arrangement, establish the participants and recover the links that hold at the time of use ([§5.1](66-c-30---architecture-and-selected-structure-adequacy.md#c3051---what-does-the-payment-system-actually-use)). For a proposed change, follow it through each selected structure. Which old links and conditions would survive? Which would need establishing anew? Return to [§4.5](66-c-30---architecture-and-selected-structure-adequacy.md#c3045---architecture-characteristic-assignment) to compare the consequences on the same basis. For any remaining uncertainty, vary what the evidence leaves open. Look for a difference that would change the finding, the grounds needed or a decision that relies on it. Compare what each remaining arrangement predicts you could observe and what you can actually distinguish (§4.8, illustrated in [§5.3](66-c-30---architecture-and-selected-structure-adequacy.md#c3053---could-this-model-miss-a-different-response)).

A change to an account can repair a misunderstanding while leaving the arrangement unchanged. If adopting a description could change what anyone must do or refrain from doing, look up the rule for adoption. Establish who could adopt it, whether they followed that rule and which provisions took effect for whom and when. To check implementation, identify the work still needed at adoption and look for its effects in the installation or service. When constraints on the work of making the change also restrict which designs are available, [follow the dependency in both directions](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives).

### C.30:5 - Archetypal Grounding

| Tell-Show-Show row | Grounding |
| --- | --- |
| Tell | Trace a property of the whole to the contributions it needs. Establish which relations among the constituents organize it in the selected A.22 structure, or show how a proposed arrangement would supply those contributions. Check what the inspected material supports, what remains open and what you can do on those grounds. |
| Show: `U.System` | In §5.1 the payment system’s actual invocation under K establishes the dependency. The proposed replacement still needs its own examination. A maintenance lead can use the station’s module layout to locate the pump to be changed. To decide whether production can continue during that change, the lead establishes how the required supply can be maintained for the duration of the change. A functioning bypass or standby unit might carry the duty. With enough usable stock for a bounded outage, production can also continue while the pump is isolated. |
| Show: `U.Episteme` | Take the argument in §5.1 itself as the subject. Why does it conclude that checkout depends on the reply? An early reply is compatible with independent checkout. The argument states that the installed code and traces establish that Orchestrator1 calls Scorer1 under K and waits for its reply. Withhold that finding. The timing alone cannot establish the claimed dependency in PaymentStructure1. The finding belongs to the argument. The code and traces it draws on remain outside it. This dependence helps explain how the argument is organised. To establish the operation of the payment system, examine the system itself. An `ArchitectureClaim`, architecture description, model, view, generated relation graph, ADR-like note, safety-case view, or dashboard is an episteme or publication-side object. It can state or describe actual, negative, unresolved, candidate, or expected content and can participate in source or grounding relations, but it does not by itself create the selected structure, `ArchitectureRelation`, evidence sufficiency, gate result, assurance case, or project decision. Check for an act that takes effect under a rule (§4.1). |

#### C.30:5.1 - What does the payment system actually use?

A team wants to know what to investigate before replacing a module. Its diagram proposes a payment-system interface. Does the running payment service actually depend on it? Locating that question can finish the first inquiry. To explain the service, the team must also establish the answer and its effect on the work ([§4.10](66-c-30---architecture-and-selected-structure-adequacy.md#c30410---which-finding-can-the-next-decision-use)).

**"We have the architecture in this diagram."** The diagram is a representation or publication form. It creates neither architecture nor `U.View`; recover an `ArchitectureDescription` episteme and, when view use is claimed, its independently obtaining E.17.0 conformance relation.

```text
ArchitectureQuestionCard@Project:
  describedHolonRef: payment system
  claimScope: checkout-platform architecture use
  effectiveReferenceScheme: checkout-platform architecture terms
  architectureConcernCue: descriptionViewLoss or flowBottleneck
  sourcePhrase?: "architecture in this diagram"; unclear dependency between payment orchestration and fraud scoring
  questionDisposition: architectureClaimReady
  architectureRelationDisposition: actualRelationStillToRecover
  inspectedMaterialUse: publication form carrying possible architecture structural-view material
  inspectedMaterialUseRelationRefs: publication occurrence or representation relation when independently current
  selectedStructureKindRefs: FunctionalStructure, ModuleInterfaceStructure, TransformationFlowStructure
  firstArchitectureMove: establish whether payment orchestration calls fraud scoring in the current configuration. If so, identify the interface, the changes it allows and the exchanges that must still work after a change
  claimPatternRefs: C.30.ASV
  non-admissible overread: treating the depicted dependency as an established actual relation
```

**Continue the payment question.** In a constructed case, take an independently identified payment-system holon, `PaymentSystem1`, and an A.22 module-interface structure, `PaymentStructure1`, selected for its latency and replacement concern. Its constituents are `Orchestrator1` and `Scorer1`. To establish a call, match a checkout request in the running configuration with the request received by Scorer1. Check how Orchestrator1 uses the reply. A reply logged before checkout ends could have arrived while checkout proceeded independently. In this case the installed code and traces establish that Orchestrator1 invokes Scorer1 under interface contract K and waits for the reply before proceeding. The selected structure's constraints and invariants hold, and this dependency organizes PaymentSystem1 in the declared way. These premises establish the ArchitectureRelation between that holon and that selected structure. A diagram showing a direct bypass is only a candidate until its subject relations obtain.

A code optimization inside Scorer1 can reduce its response time while leaving these participants, selected relations and invariants unchanged. If the architecture predicate continues to hold, retain that relation occurrence; assess the latency change on its own measurement basis.

What if the records leave the host open? Suppose every possible placement during a particular call puts two active services on the same host, with at least one placement possible and the actual placement covered. Co-location follows. Naming the host still requires evidence that distinguishes the remaining placements ([§4](66-c-30---architecture-and-selected-structure-adequacy.md#c304---solution), [C.30.AD §5](67-c-30-ad---architecture-description-adequacy.md#c30ad5---archetypal-grounding-worked-cases)).

A proposal to replace Scorer1 by a distinct Scorer2 has different candidate constituents. Describe that candidate structure and work out the intended invocation and compatibility with K. A test service can check compatibility while the design team chooses the replacement. If the operator controls placement, the team can deliver its design and the test result to the operator. To establish a commitment to install, recover the undertaking that took effect under the applicable terms. To judge whether it can be met, establish who can perform the installation with the required authority, access, equipment and time when the work is due. An operator can already be bound even if the installation team cannot meet the deadline. An account of a completed change needs grounds that Scorer2 actually took the specified place. A successful isolated Scorer2 benchmark supplies neither an actual invocation relation nor end-to-end latency. After a replacement, an affirmative architecture claim requires the resulting structure's A.22 identity, actual subject relations and architecture predicate; until those are established, retain the supported candidate or unresolved claim.

Suppose the decision also delegates control of placement to the operator, effective on adoption. Establishing that it was duly adopted can then establish the delegation. It still takes evidence of installation and use to show which service ran ([§4.1](66-c-30---architecture-and-selected-structure-adequacy.md#c3041---direct-architecture-relation-and-architecture-claim)).

**“Low coupling gives maintainability.”** For Scorer2, take the changes the maintainer expects to make. Which cross the interface? If the scoring algorithm changes within K, check what clients actually rely on, including response time. If K covers all client dependencies and still holds, the clients need no adaptation on those grounds. Check whether the change policy permits an independent update (A.6.M). An added mandatory input could force a change to Orchestrator1. Compare the work, including retesting and joint releases, with what the same changes require under the alternative arrangement ([§4.5](66-c-30---architecture-and-selected-structure-adequacy.md#c3045---architecture-characteristic-assignment)).
Use `ArchitectureCharacteristicQBundleClaim` only when publication, comparison, causal use, evidence reliance, assurance, gate, decision, or reusable cross-case claim reliance needs the fuller bounded claim. If repeated use needs an independently admitted direct characteristic, evidence, or causal relation, apply the relation's defining pattern to identify its participants, obtaining predicate, applicability, and occurrence identity and to verify that the occurrence obtains. Do not accept the slogan as architecture truth.

#### C.30:5.2 - What could the structure change for the user?

The plant’s maintenance lead asks about maintainability, evolvability, resilience, availability, safety and observability of the installation. To explain a change, investigate coupling, cohesion, the interface alphabet, substitutability, hidden coupling or the share of reusable structure. To judge what the description can establish, examine viewpoint coverage, correspondence adequacy, source return and the modularity of the description itself ([§4.5](66-c-30---architecture-and-selected-structure-adequacy.md#c3045---architecture-characteristic-assignment)).

| Structure kind | Structural characteristic cue or relation | Affected Q-Bundle slot | Candidate connection to investigate | Non-admissible use |
| --- | --- | --- | --- | --- |
| `ModuleInterfaceStructure` | Stable interface specification plus substitution policy. | Evolvability or replaceability. | Replacement without global retesting. | Open label as substitutability proof. |
| `PlacementDeploymentStructure` | Controller placed near plant or edge-node locality. | Latency, resilience, or jurisdictional compliance. | Reduced communication delay and bounded data custody. | Placement diagram as performance or regulatory acceptance proof. |
| `InformationDataStructure` | State bearer, residence, provenance, and custody boundary. | Observability, privacy, or auditability. | Recoverable state lineage and bounded custody. | Data schema as evidence sufficiency. |
| `MaterialSpatialStructure` | Physical separation, adjacency, or energy path. | Safety, maintainability, or energy efficiency. | Isolation, accessibility, or loss reduction. | Geometry as safety proof. |
| `ControlStructure` | Observer-controller-plant loop with rate envelope. | Stability, controllability, or safety. | Feedback and bounded actuation relation. | Control diagram as proof. |
| `TransformationFlowStructure` | Path crossing, bottleneck, buffer boundary, or waiting-line boundary. | Latency, throughput, or resilience. | Recoverable path, crossing, capacity, and valuation relation. | Flow diagram or mathematical graph description as performance or causal proof. |
| `SecurityTrustBoundaryStructure` | Trust boundary, privilege path, or untrusted-input crossing. | Security, abuse resistance, or privacy. | Reduced exposed authority and bounded trust crossing. | Risk color or compliance label as security proof. |
| `EvidenceAssuranceStructure` | Evidence package reused across variants. | Assurance maintainability or release readiness. | Explicit affected-structure and source-return boundary. | Evidence-structure view as assurance verdict. |
| `WorkMethodStructure` | Method description, work plan, or work enactment relation with explicit exception path. | Operability, auditability, or maintainability. | Bounded repeatability and recoverable exception handling. | Work-method diagram as work authorization or evidence sufficiency. |

**“The backup-pump architecture is safe because the loop is redundant.”** For the plant and operating conditions in question, follow the required supply through each outage. Trace the control, flow, placement, interface and maintenance dependencies. Trace each pump’s power supply to find any point whose loss would disable both. Allow for the time it takes to detect the outage and restore delivery. Check how fast the reserve can reach the user during the switch and whether enough remains at every required instant (C.29.BB §4.3). Use the findings in the safety assessment. Causal attribution, sufficiency of evidence, permission to work and gate passage each need their own grounds when claimed.

**"We replaced the neural-network block, so the architecture improved."** Recover what `block` names through C.30.STRAT when unclear. Then identify the changed structure or relation and the characteristic for which improvement is claimed. [The neural-network replacement in C.30.ASV §5.3](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views) shows how to check what passes between modules before and after a change, which dependencies a description reveals or hides and what grounds the sources give for a decision. A modification need not assert all those claims; the claimed improvement needs its comparison basis.

#### C.30:5.3 - Could this model miss a different response?

A proposed controller halves the deviation at each update in a model with a fixed reference and no disturbance. Repeated halving proves convergence for every initial deviation admitted by that model. A wiring diagram with the same arrows also permits a controller with the correction sign reversed. Both give zero deviation when started exactly at the reference. A run at the reference therefore leaves the sign open. The installed correction law, its timing and the plant response over the intended range determine whether the convergence proof applies. Use C.29 when the model or this inference still needs work.

For a nonzero deviation, the same model with the sign reversed adds half the deviation instead of subtracting it. The first update then multiplies the deviation by 1.5 instead of 0.5. For a known starting deviation of magnitude d, the predicted readings after the first update differ by d. If each reading can be in error by at most e and d > 2e, the two ranges cannot overlap. With d = 2e they meet at one reading. Check the allowed starting range, the accuracy of the initial setting and when the measurement can be made. If the initial value is uncertain, include its possible variation in both ranges. This comparison distinguishes the two laws under the assumed conditions when the ranges are disjoint. Return to [§4.8](66-c-30---architecture-and-selected-structure-adequacy.md#c3048---architecture-mathematical-lens-boundary) before relying on the model over a wider range.

### C.30:6 - Bias-Annotation

Lenses: **Arch**, **Onto**, **Epist**, **Prag**, **Did**, **Gov**. Scope: the organization of a holon, proposed changes and the descriptions used to examine them.

| Bias risk | Mitigation |
| --- | --- |
| Module-diagram bias | Keep module structure and interface relation as one structure family among several; use `C.30.ASV` and the module-and-interface repair pattern when a module or interface claim is being made. |
| Tool-model bias | Treat notation, tool model, generated relation graph, diagram, and dashboard as description, specification-use, or publication forms unless a direct relation gives the source material a more specific use. |
| Check-only bias | Use the findings to explain the organization, trace a proposed change or identify the next useful action and its grounds, as the question requires (§4.10). Ordinary prose can suffice. |
| Assurance or gate bias | Architecture descriptions do not certify safety, evidence sufficiency, release, or gate passage; use the applicable pattern for each such claim. |
| Didactic-thinning risk | Follow the dependency to the result the practitioner needs (§4.5). Could arrangements that look alike require different findings, grounds or choices? If any suitable action will do, [find one the practitioner can justify across all arrangements still possible when choosing](../07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md#a221---problem-frame) or show where each action fails. Stop when the explanation supports that use. |

Use the following checklist for the architecture claim or action being considered. Its conditions may already be established in the working account; completing a separate form adds no missing relation or argument.

### C.30:7 - Conformance Checklist

| ID | Requirement | Failed-check repair |
| --- | --- | --- |
| **CC-C30-1 Architecture name.** | A conforming use distinguishes actual subject relations and selected A.22 structure from candidate or expected content, identifies an obtaining `ArchitectureRelation` only when its predicate is satisfied, and gives every `ArchitectureClaim` one EntityOfConcern and effective reference scheme. It also names concern, admissible-use frame, and the source, description, view, representation, publication form, or other use of inspected material. | Recover the direct relation for an actual claim, retain modal content at its supported scope, or keep a recognition cue. Ordinary prose can suffice; use the question card when its organization helps. |
| **CC-C30-2 No `U.Architecture`.** | The pattern use does not mint or rely on a root `U.Architecture`. | Recover the A.22 structure and `ArchitectureRelation`, or keep candidate or expected content in a claim and use the pattern that defines or tests any other claim. |
| **CC-C30-3 EntityOfConcern and Description-episteme boundary plus specification-use separation.** | Actual subject relation, selected structure, `ArchitectureRelation`, claim, description, view, representation, publication occurrence, publication form, carrier, decision, evidence, and Work stay distinct. | Recover the object doing each job; when a declaration or its publication institutes a relation, establish the operative rule and the act that took effect. For installed relations, establish the relevant configuration. |
| **CC-C30-4 Description subject.** | Every architecture description has one C.2.1 EntityOfConcern—holon, obtaining `ArchitectureRelation`, or selected structure—and effective reference scheme; architecture-claim refs remain optional content or trace. | Recover the subject and scheme, or split the description from the bounded architecture claim. |
| **CC-C30-5 View and publication boundary.** | The same description episteme is `U.View` only through an independently obtaining E.17.0 conformance relation to one viewpoint; representation, publication occurrence, form, carrier, and publication currentness remain separate. | Apply C.30.AD, E.17.0 or E.24.PUB to the respective description, view or publication question; use C.29 only for a remaining mathematical representation issue. Remove view membership inferred solely from authoring or presentation. |
| **CC-C30-6 Fit the account to the commission.** | An ordinary account can establish an actual relation, explain a structural consequence, or name the next investigation. Check which of these the reader needs and whether the grounds for it are present. | Supply the missing relation or contribution. Use the question card when its organization helps the reader. |
| **CC-C30-7 Structure-kind boundary.** | Structural-view claims apply `C.30.ASV`; module, function, flow, control, work, evidence, scale, and decision claims do not collapse into C.30. | Name the structure kind, state the structural view if needed, or use the pattern that defines or tests the separate claim. |
| **CC-C30-8 Characteristic assignment.** | Quality, measure, score, metric, modularity, and `ility` wording recovers its bearer and the applicable characteristic pattern before use. | Identify the bearer and characteristic under :4.5 in the working account; retain only a recognition cue if the needed meaning remains unresolved. |
| **CC-C30-9 Non-architecture claim kind.** | For each evidence, assurance, causal, gate, work, decision, publication-use authority, mathematical-lens, measurement, or release claim, name its kind and the FPF pattern that defines or tests it. | Keep the C.30 record limited to architecture and selected-structure adequacy. |
| **CC-C30-10 Useful action.** | The repaired wording lets the reader recover the result needed in the work (§4.10). The reader may need to establish a dependency, explain a property or trace a proposed change. To support that work the reader may need to name the architecture claim, recover the use of inspected material, state an architecture structural view, add a source or reliance relation, add a `SourceReturnCondition`, or apply the FPF pattern that defines or constrains the claim kind being made. | Restore the missing inference or action, or classify the phrase as reduced-use cue, quote-only wording, blocked transfer, or incomplete rewrite. |

### C.30:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| **Architecture-as-document** | A document, diagram, table, generated relation graph, or dashboard is treated as the architecture or as what makes `ArchitectureRelation` obtain. | Recover the representation and publication objects, claim episteme, selected structure, and actual direct relation separately; a carrier by itself establishes none of their subject-side facts. Check any constitutive act (§4.1). |
| **Publication-unit architecture drift** | One publication unit mixes architecture description, evidence claim, gate decision state, decision note, and work authorization under one architecture heading. | Name the `ArchitectureRelation` or modal `ArchitectureClaim` content, keep description, view, and publication objects separate, and use the applicable patterns for evidence, gate, decision, and work claims. |
| **Module-diagram takeover** | Architecture is reduced to module structure or interface relation. | Recover the structure kind, use `C.30.ASV`, and use the module-and-interface repair pattern when the full module claim is current. |
| **Tool-model lock-in** | A notation or tool model becomes the source of architecture truth. | Recover FPF architecture claim, structures, views, correspondence, and source-return condition. |
| **Evidence laundering** | A published architecture description is used as evidence sufficiency. | Use `A.10` for source recovery and bounded reliance, and `G.6` for a citable evidence-provenance path; identify each represented relation through its defining pattern. C.30 keeps only the architecture claim, selected-structure, and conditional architecture-description-use boundary. |
| **Assurance or safety overread** | Architecture description or LCA diagram is used as assurance or safety case. | Use `B.3`, `A.10`, `G.6`, `C.30.LCA`, or the safety or gate pattern according to the claim being made. |
| **Risk color as architecture decision** | A risk color, matrix or maturity score decides the architecture move or resource priority by itself. | Recover the decision, affected structure and the rule connecting the color or score to that decision. Establish the hazard or loss, comparison basis and evidence; add assurance or a gate result only when the receiving decision requires it. |
| **Causal slogan** | Architecture property is said to cause a quality without a bounded claim or independently admitted relation grounding. | Trace how the proposed change could affect the outcome and what else could supply it (§4.5). Use `ArchitectureStructuralCharacteristicQBundleClaimLine` if it helps express the hypothesis. Apply C.28 or the applicable evidence, causal-use, or assurance pattern, or use `ArchitectureCharacteristicQBundleClaim` when a durable bounded claim is needed. Name a direct relation only after its defining pattern identifies the participants and its predicate is satisfied. |
| **Architecture-operation overread** | Replacing a block, module, layer, protocol, cache, memory path or flow relation is treated as improvement by label alone. | Recover unclear source labels through C.30.STRAT, then establish the changed structure or relation and the characteristic comparison claimed. Trace what still works and what fails after the change. Include the source and the reasons for the choice where the user relies on them. |
| **Sterile compliance rewrite** | The text becomes well typed but no longer helps the practitioner act. | Trace the result back to what has to work together (§4). Restore how to establish the connection or choose the next move. Use `ArchitectureQuestionCard@Project` when it helps or the relevant pattern for a separate claim. |

### C.30:9 - Consequences

| Benefit | Cost or trade-off |
| --- | --- |
| Actual architecture relations and modal architecture claims become separable from diagrams, publications, generated relation graphs, ADRs, module lists, and decisions. | A conforming use recovers actual subject relations, selected A.22 structure, direct-relation disposition, claim EntityOfConcern and effective reference scheme, and the inspected-material use when relevant. |
| By tracing a result to the connections it needs, you can explain what the organization permits and which changes could affect it. A finding can suffice without a full measurement, synthesis, assurance assessment or decision. | Some familiar architecture phrases become triggers for quick recovery rather than accepted claims. |
| Functional, flow, control, module structure, interface relation, information structure, placement structure, scale structure, work structure, evidence relation, and declared logical structures can coexist without one structure kind swallowing the rest. | Use `C.30.ASV` to test structural-view adequacy when an explicit view application is needed. |
| C.29, E.18, LCA, module-and-interface repair, evidence, assurance, and gate patterns can define or test source and reliance claims used in architecture work without adding them to architecture ontology. | Name the applicable pattern and the source or reliance relation whenever the use goes beyond C.30 architecture-claim, selected-structure, or conditional description-use scope. |

### C.30:10 - Rationale

An architecture question concerns how a holon is organized and what a proposed change would affect. `ArchitectureRelation` connects the holon to a selected structure; `ArchitectureClaim` can assert, deny, leave unresolved or propose that organization. Keeping these separate lets a candidate guide work before realization, and lets an actual change be distinguished from a new description of the same organization.

C.30 and C.30.ASV establish an FPF architecture kernel: actual subject relations first; selected A.22 structure; `ArchitectureRelation` to the described holon; separately constituted claim, description, viewpoint, and view epistemes; structure-kind discipline; correspondence and source-return boundaries; and characteristic-claim applications. They do not by themselves provide full measurement, synthesis, decision, causal proof, safety proof, or assurance.

A short account can explain a structural relation or settle a specific architecture question. Its length follows from what the reader needs to recover. A question about the organization of a whole can require showing how several selected structures interact. A request to name the next useful action can be met by identifying that action and why it matters.

Episteme identity and direct view conformance also preserve plurality. The same holon, architecture-relation occurrence, or selected structure may be described by several independently identified epistemes; one episteme may conform to several viewpoints through distinct occurrences; several publications may render one description. C.30 keeps those variants usable without turning any publication form into architecture or any bundle or list into view membership.

### C.30:11 - SoTA-Echoing

| Practice or source line | C.30 adoption | Action consequence | Boundary |
| --- | --- | --- | --- |
| FPF `C.2.1`, `A.22`, `C.30.AD`, and `C.30.ASV` multi-view architecture discipline | FPF separates actual subject relations, selected A.22 structure, `ArchitectureRelation`, bounded claim content, Description episteme, viewpoint, structural view, representation, publication, correspondence, grounding, and source return. | Ask whether the actual relation obtains or the content is modal, then choose the next architecture move before opening heavier description and view records. When architecture-description or traceability use is current, recover correspondence, source pins, description-reliance relations, and source-return conditions. | A tool, notation, model-use structure, view, description, file, list, or publication creates none of the subject-side relation, structure, or truth facts by form. |
| SEI views-and-beyond lineage and multi-view practice | Keep module, component-and-connector, runtime interaction, allocation, and placement as separate view pressures. | Do not reduce architecture to module structure or interface relation; use `C.30.ASV` to test structural-view claims. | View taxonomies are lineage and comparison support, not a second FPF ontology. |
| [Sapunov, *Theory of Code Space*, arXiv:2603.00601v4](https://arxiv.org/abs/2603.00601v4) | The benchmark studies architectural belief maps during budgeted codebase exploration under partial observability; reported benefits of active exploration and retained maps vary by model. | Use a generated map as a bounded source for inspecting architecture. Recover the actual relation meanings, supporting material and any unknown region that matters to the intended use. | The benchmark does not establish the adequacy of an architecture or authorize a code change. |
| Holon-architecture law-like constraint set from the architecture source | Use [C.32.CONWAY §4.1.1](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) to examine how the organization of design shapes the alternatives. Use other law-like architecture lines only as recognition pressure for selected structures and architecture characteristics. | Trace a design decision through the actual exchanges among designers. Which alternative could they have overlooked? For a proposed change, identify the structures, affected characteristics, gains and losses. For an actual transformation, establish what changed in the continuing subject and across which boundary ([A.3.4 §4](../05-part-a---kernel-architecture-cluster/36-a-3-4---u-transformation-actual-bounded-change-under-conditi.md#a344---solution)). Establish who brought it about separately when making that claim. For other law-like pressure, identify the selected structure and characteristic, then use the pattern that defines or tests the architecture, relation, measurement, selected-set, or decision claim. | A law-like slogan does not by itself establish architecture adequacy, a decision, evidence sufficiency, assurance, or gate passage. |
| GonzoML neural-network architecture corpus as source example for general architecture-operation language | Adopt practitioner architecture-operation language as general architecture material: structural substitution, relation retargeting, dataflow change, path-selection and gating, memory and cache placement, block and layer substitutions, MoE expert-selection, pruning, distillation, NAS, ablation, and compute, memory, and latency tradeoffs. | Keep source labels as source labels through `C.30.STRAT`; after recovery, use the language for architecture-description and architecture-view recognition, transformation-flow-structure source relation, module-and-interface repair, scale characterization, candidate move guidance, and decision-context fields. | Neural-network labels, benchmarks, ablations, pruning masks, search outputs, or distillation success do not become FPF ontology, architecture decision, evidence sufficiency, gate passage, assurance, or architecture adequacy by themselves. |
| Platform-engineering, MOSA, and open-systems practice | Adapt open-interface, platform extension-rule, substitution-policy, and conformance-expectation pressure as local architecture boundary discipline. | For an open-interface or platform claim, name the local structure, interface, variation point, substitution policy, pattern for any conformance-evidence claim, migration boundary, update channel, and hardening boundary that change action. | Platform design depends on project, organization, time, and place; there is no universal platform maturity scale, and an open label is not proof. |
| ADR and architecture-knowledge-management practice | Adopt decision-memory pressure only as a project-side decision concern handled outside C.30. | Treat ADR-like material as a publication or decision-description source relation until an architecture decision claim is being made. | ADR is not the project decision itself and not a source of release authorization. |

### C.30:12 - Relations

Builds on: `A.1`, `A.22`, `E.24.PUB`, `C.30.P`, `C.2.1`, `A.6.3`, `A.7`, `E.10.D2`, `E.17.0`, `E.17.1`, `E.17`, `E.17.2`, `A.6.P`, `F.18`, `E.10`, and `C.2.P`.

Coordinates with: `C.30.STRAT`, `C.30.ASV`, `A.6.F`, `C.30.TFS-REL`, `C.30.LCA`, `C.30.ILC`, `E.18`, `C.29`, `C.16`, `C.25`, `C.28`, `A.10`, `G.6`, `B.3`, `A.20`, `A.21`, `A.15`, `C.11`, `G.5`, `E.17`, `C.32.P2S`, `C.32`, `C.32.PAD`, `C.32.ADR`, `C.32.ADA`, `C.33`, `C.34`, and `C.35` when problem-to-structure carry-through, candidate-set, architecture-decision, ADR-projection, decision-adequacy, structure-capture, preservation, or discovery-adequacy claim kinds are being made.

For neighboring claims, use `A.1` for the described holon, `A.22` for a selected-structure EntityOfConcern, `C.30.STRAT` for stratification-wording and source-label repair, `C.30.ASV` for structural-view adequacy, `C.33` for captured and lost selected-structure adequacy plus source return, `C.34` for preservation or correspondence adequacy, `C.35` for generated or discovered carrier adequacy before C.32 admission, `E.18` for selected transformation-flow structure, path, and crossing discipline, `E.18.2` and `C.29` for mathematical graph descriptions and mathematical-lens use, `C.16` for characterization, `C.25` for Q-Bundles, `C.28` for causal use, `A.10` and `G.6` for evidence, `B.3` for assurance, `A.20` for an internal-constraint result, `A.21` for a named gate decision, the direct domain pattern for the release, admissibility, or approval claim, `A.15.2` for a WorkPlan, `A.15.5` for work-entry readiness, `A.15.1` for performed Work, `C.11` for decisions, `E.11.PUR` for pattern-use recommendation, `E.10.MOVE` for move-like wording outside C.30 architecture-candidate use, and `C.32.P2S` for the connected problem-to-structure architecturing flow. For publication, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability. Use `C.30` to state and test actual `ArchitectureRelation` occurrences, bounded `ArchitectureClaim` content, selected structures, and the next admissible architecture candidate use.

### C.30:End
