## C.30.ASV - Architecture Structural View Adequacy (ASV)

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.30.ASV:1 - Problem frame

Use this pattern to decide what a structural description must distinguish for an architecture decision, or to establish whether a description of one selected architecture-relevant `U.Structure` is a `U.View` under a particular viewpoint.

Try the work the audience would do with the description. Follow a result they need back to an operation and to the connections it uses. Match these to what the description shows. This gives you structures to examine (§4.2). Name the described holon or `ArchitectureRelation` when known. A question about information lost in a diagram can end with the consequential omission. A grounded dependency map can answer an architecture question even if its author is unknown. To assess a designer’s own work, recover which relations were supplied by the brief or the extraction tool and which the designer selected, discovered or justified. To establish that the description conforms to a particular viewpoint, apply its coverage and omission rules under §4.1 and report the outcome.

An adequate sentence can identify the missing relation and the inquiry that could settle it ([§5.3](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views)). Retain, compare or pass on that sentence. Use `ArchitectureStructureKindTriage@Project` when its fields help that work.

**What change of arrangement could change the answer or its grounds?** Follow the effect through the structures involved (§§4.2–4.3). A module view may locate the component to isolate. To check continuity of supply, compare what can reach the user through the remaining paths and reserves with demand throughout isolation. Include the time to switch. Stop when the remaining uncertainty cannot affect the answer, or name the missing relation and limit the use. Keep one sentence or use the fields in §4.3.

Identify the selected structure through A.22. Start with `C.30` for the architecture relation or claim. Use C.30.ASV to decide what a structural description must show for that use, to check what it supports or to test conformance to a viewpoint in its own right. Claim `ArchitectureStructuralView` only when the description episteme passes E.17.0 conformance to the viewpoint. Use the fuller record when its organized fields help the intended action, correspondence, source return, comparison or other use; adequate existing wording remains sufficient.

What goes wrong if C.30.ASV is missed: one favored diagram, module view, TEVB viewpoint, generated relation graph, control sketch, or neural-network block diagram is treated as the architecture, selected structure, `U.View`, or proof without naming the description episteme, selected structure kind, viewpoint-conformance occurrence, hidden or lost structure, correspondence, and next architecture use.

Follow a proposed change through the connections the description shows. If a hidden difference could change the answer, find what else to inspect (§§4.7–4.8). Distinguish description identity, selected structure and structure kind, viewpoint conformance, representation, and publication before relying on a view. Construction history, hidden or lost structure, correspondence, source return, and admissible use remain separately inspectable.

Do not use C.30.ASV when the question is only about a general architecture claim, subject-side `ArchitectureRelation`, structure as such, selected transformation-flow relation, mathematical graph description, transformation-flow path relation, or crossing relation. Use `C.30`, `A.22`, `E.18`, `E.18.2`, `C.29`, or `C.30.TFS-REL` as appropriate. If the view is used for another claim, use the pattern for that claim and keep C.30.ASV only for the view portion.

If the issue under repair is still whether *view*, *architecture view*, *architecture structural view*, *diagram*, *model*, *graph*, *layer*, or *functional architecture* names a structural description, a `U.View`, an architecture description, a representation, a publication occurrence, a publication form, a source relation, or another claim or relation named by value, use `C.30.P` first. Apply C.30.ASV only after the architecture structural-view claim or non-ASV claim named by value is recoverable.

### C.30.ASV:2 - Problem

Architecture structural-view work is selected-structure triage: which architecture-relevant structure is described, which structure kind is under consideration, which viewpoint's fixed rules the description satisfies, and what relation, constraint, invariant, operation, dynamics description, hidden or lost structure, correspondence, source-to-use path or work-reliance relation, and source-return condition changes the next architecture move.

The candidate is first one C.2.1 description episteme. That same episteme is a `U.View` only while an `EpistemeViewpointConformanceRelation` to an independently identified `U.Viewpoint` episteme obtains. Diagram, representation, publication occurrence, form, carrier, and rendering remain separate.

The problem includes these misreadings:

- a module-interface view is treated as all architecture;
- a selected transformation-flow structure, mathematical graph description, or control diagram is treated as proof;
- a structure kind is treated as a `U.Viewpoint`;
- a viewpoint label, query, authoring route, family-declaration membership, diagram, or publication is treated as enough for `U.View`;
- E.17.2's TEVB template or a project-local TEVB declaration is treated as a global bundle and mutated to carry architecture-specific structure kinds;
- a diagram, table, dashboard, generated relation graph, or ADR is treated as the view episteme itself;
- functional architecture is treated as a peer ontology rather than a structure-kind interpretation under C.30;
- cross-view consistency is asserted without a supported correspondence claim or obtaining relation;
- omitted structure is relied on in subsequent work without a source-return condition.

### C.30.ASV:3 - Forces

| Force | Tension |
| --- | --- |
| View usefulness vs view overread | Views make architecture discussable, but a useful description episteme, diagram, or publication form can be mistaken for architecture, selected structure, view membership, proof, or decision. |
| Structure kind vs viewpoint | A structure kind classifies selected structure; one viewpoint episteme states the rules under which the same candidate episteme is a view. They often appear together but are not the same object. |
| TEVB template reuse vs architecture-specific structure | E.17.2 distinguishes four useful authoring positions but supplies no current family or viewpoint references. Only a materialized project-local family declaration supplies that family's reusable `U.ViewpointRef` members; architecture-specific structure kinds are defined beside them and alter neither the resolved P editions nor declaration membership. |
| Small triage vs full view record | Naming the kind of structure and its intended use can suffice. Give the full description and grounds for conformance when the use requires them (§1). |
| Multi-view correspondence vs single-view shortcut | Architecture work often needs relations among functional, flow, control, module, information, work, evidence, scale, and placement views; one favored diagram cannot carry all claims. |
| Hidden structure vs practical compression | A useful view can omit structure; an omission becomes a problem when the intended use needs the omitted distinction. |

### C.30.ASV:4 - Solution

To make or choose a description, trace the connections the work needs (§4.8). In a drawing, read a link by its legend and check its participants against the source (§4.7). To qualify the description as an architecture structural view, identify one candidate description episteme, its selected `U.Structure` EntityOfConcern, effective `ReferenceScheme`, structure kind and viewpoint episteme. Test conformance under §4.1. Identify the conformance occurrence if the test succeeds. Then add construction history, correspondence, hidden or lost structure, source-to-use path or work-reliance relation when at issue, source-return condition when needed, admissible use, and next architecture move. Use `ArchitectureStructuralView` only for the same episteme whose E.17.0 conformance obtains.

A conforming `ArchitectureStructuralView` is not a second individual beside its description. The candidate retains one C.2.1 identity `<ClaimGraph, one selected-structure EntityOfConcern, effective ReferenceScheme>`. The viewpoint and `EpistemeViewpointConformanceRelation` qualify that same episteme as `U.View`; they do not enter its C.2.1 identity.

The full view's `claimGraph` and `effectiveReferenceScheme` use the C.2.1:4.1.2 ranges and retain the narrower condition that they are the complete content and operative interpretation rules of the `viewEpistemeRef`. With an assertion in hand, find the marks for its subject and participants. With only the graph, choose a link relevant to the work and read the marks at both ends. Use the notation’s rules to recover the assertion, including direction and qualifications. An arrow might mean that one operation can call another or that it actually did. If you started from a claim, compare it with the one you just read. A partial scheme can belong to the declared range yet leave a required structure or conformance claim uninterpreted. Resolve that gap before the dependent judgement.

C.30.ASV is the selected-structure structural-view adequacy pattern for architecture work. It explains how descriptions of different selected structure kinds may satisfy declared viewpoints and concerns. It is not a complete architecture-description pattern; `C.30.AD` composes separately identified descriptions, view-use claims, and correspondence only when that broader description use is being made.

C.30.ASV does not extend any TEVB family by implication. It defines architecture structure kinds and architecture-specific bindings to viewpoint epistemes. A one-off architecture viewpoint can be identified and used directly under E.17.0 without a family catalogue. Reuse of a declared TEVB or architecture viewpoint family resolves its `U.ViewpointRef` members through the materialized declaration in an E.17.1 catalogue. E.17.2 and C.30.ASV otherwise provide templates, not family values. Source-to-use, work-reliance, project-use, representation, and publication relations remain separate from viewpoint conformance.

#### C.30.ASV:4.1 - Architecture structural view record

`StructuralAspectDescription` describes one selected structural aspect under A.22. It is not an `ArchitectureStructureKindRef` or `U.View` by itself. `ArchitectureStructuralView` names the same architecture-description episteme only after E.17.0 conformance obtains.

```text
ArchitectureStructuralView ::= ArchitectureDescription & U.View & {
  viewEpistemeRef: U.EpistemeRef,
  claimGraph: NonemptyClaimContent, byValue, // complete claim content of viewEpistemeRef
  entityOfConcernRef: selectedStructureRef,
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue,

  selectedStructureRef: SelectedStructureReference,
  relatedStructureRefs?: FinSet(SelectedStructureReference),
  structureKindRef: ArchitectureStructureKindRef,

  viewpointRef: U.ViewpointRef,
  viewpointConformanceRelationRef: EpistemeViewpointConformanceRelationRef,
  concernRefs?: FinSet(U.EntityRef),

  describedHolonRef?: U.HolonRef,
  architectureRelationOccurrenceRefs?: FinSet(ArchitectureRelationRef),
  architectureClaimRefs?: FinSet(U.EpistemeRef constrained to ArchitectureClaim),
  claimScope?: U.ClaimScope, byValue,
  modelUseStructureRef?: SelectedStructureReference,
  empiricalGroundingRelationRefs?: FinSet(EpistemeEmpiricalGroundingRelationRef),

  recordPatternLocator,
  selectedRelationKindRefs?,
  selectedConstraintRefs?,
  selectedInvariantRefs?,
  selectedOperationDescriptionRefs?,
  selectedDynamicsDescriptionRefs?,
  viewConstruction?:
    directDescription | projection | query | extraction |
    coarsening | correspondenceSlice | sourceReturnSlice,
  structuralAspectDescriptionRef?: U.EpistemeRef,
  hiddenOrLostStructure,
  structureKnowledgeState?:
    declared | observed | inferred | generated | simulated |
    extracted | hypothesized | unknownRegionPresent,
  correspondenceClaimOrRelationRefs?: FinSet(U.EpistemeRef | U.RelationRef),
  sourceToUsePathRefs?: FinSet(PathCitationRecordRef),
  workRelianceRelationRefs?: FinSet(U.RelationRef),
  sourceReturnCondition?,

  representationRefs?: FinSet(U.EntityRef),
  publicationOccurrenceRefs?: FinSet(EpistemePublicationRelationRef),
  publicationFormRefs?: FinSet(U.EntityRef),
  carrierRefs?: FinSet(U.EntityRef),
  admissibleUse,
  nonAdmissibleUse?
}
```

`recordPatternLocator` identifies the pattern whose record form is being used. It is a locator, not a substitute for any rule needed by a claim at issue. When source-to-use citation is needed, `PathCitationRecordRef` has the meaning given in `C.30.AD:4.3`: it resolves the `G.6` graph, path and applicable slice together with citations of the independently established direct relations.

For publication use, each carrier reference resolves to an independently identified physical or digital entity whose actual state or realization yields the relevant expression. The carrier's domain supplies its identity rule. When the bearing claim needs inspection, recover its `PublicationExpressionBearingRelation` and expression under E.24.PUB. A reusable form has its separate conformance relation. A file object, immutable snapshot value and individual copy retain their different identity rules.

The selected `U.Structure` is the one EntityOfConcern. Before that field can be filled, A.22 identifies the structure from constituents, selected independently obtaining relation occurrences, applied constraint claims, and one receiving-use frame.

A description, query, diagram, family declaration, file, representation, or publication creates none of those discriminators. `relatedStructureRefs` may name structures needed to interpret correspondence, allocation, or crossing, but they do not create a union-valued EntityOfConcern.

When another selected structure becomes primary, identify another description episteme under C.2.1. Assert edition continuity only when its historical-continuation predicate obtains, and apply A.6.4 separately when retargeting is claimed; do not overwrite identity through a view field.

The conformance occurrence has exactly two participants: `viewEpistemeRef` as candidate E and `viewpointRef` as P. Its fixed E.17.0 predicate requires:

1. Independently identified E and admitted P;
2. `EntityOfConcern(E)` recovered;
3. P's fixed EntityOfConcern-kind criterion succeeds for that object;
4. E has an independently admitted episteme kind accepted by P without circular `U.View` use; and
5. E's fixed claim content under its effective scheme satisfies P's concern-coverage, semantic-form, consistency, completeness, and admitted-omission rules.

The occurrence is participant-determined by `<E,P>`.

An architecture claim can carry positive, negative, unresolved, required, desired, expected, or candidate content. `architectureRelationOccurrenceRefs` is affirmative only for independently obtaining `ArchitectureRelation` occurrences. `describedHolonRef` and participant traces keep the subject recoverable; neither an optional claim nor a diagram derives the subject-side occurrence.

`ClaimScope`, concern, model-use structure, and empirical grounding remain optional neighboring qualifiers or relations. `modelUseStructureRef` appears only when an independently selected DDD-style bounded-model-use structure changes interpretation or selection for this use. None enters base episteme or selected-structure identity.

`viewConstruction?` records provenance when that history is known and needed. It is separate from the E.17.0 conformance test: a candidate can satisfy the fixed viewpoint rules even when its generation history is unknown. If the receiving use requires that history, the gap limits that use. Direct authoring, A.6.3 construction, query, extraction, selection or publication does not by itself establish conformance or the selected structure.

`structureKnowledgeState?` states how the selected structure is known when partial knowledge matters: declared, observed, inferred, generated, simulated, extracted, hypothesized, or with an unknown region present. Where several layouts remain possible, try bounding the effect over a nonempty range that covers them. A flow bound may settle capacity even though the actual path is unknown. To identify that path, follow the possible routes until they diverge. Look there for evidence of where this particular item went. Check earlier or later branches too if the first observation still leaves several routes open. A status label supplies no proof of the layout, decision, assurance, gate, release or causal effect.

#### C.30.ASV:4.2 - Architecture structure-kind classifier

`ArchitectureStructureKindRef` is a C.30-local `DiscriminatorToken` enumeration over architecture-relevant `U.Structure` references selected under A.22 and used by C.30. It is not `U.Kind`, `U.Viewpoint`, `U.ViewpointBundle`, `StructuralAspectDescription`, `ArchitectureStructuralView`, or a root `U.*` kind. An `ArchitectureStructuralView` uses `structureKindRef` to state which kind of selected structure its claim graph describes; that token neither identifies the structure nor grants `U.View` membership.

```text
ArchitectureStructureKindRef ::= one of {
  FunctionalStructure,
  TransformationFlowStructure,
  ControlStructure,
  ModuleInterfaceStructure,
  RuntimeInteractionStructure,
  PlacementDeploymentStructure,
  InformationDataStructure,
  SecurityTrustBoundaryStructure,
  ConstraintStructure,
  MaterialSpatialStructure,
  DeclaredLogicalStructure,

  WorkMethodStructure,
  AllocationResponsibilityStructure,
  EvidenceAssuranceStructure,
  ScaleEvolutionStructure,
  OtherDeclaredStructureKind
}
```

The first group is the seed classifier set for ordinary architecture structural-view use. `SecurityTrustBoundaryStructure`, `WorkMethodStructure`, `AllocationResponsibilityStructure`, `EvidenceAssuranceStructure`, and `ScaleEvolutionStructure` are classifier values over selected `U.Structure` references, not new root kinds. ASV may use them to name the selected architecture-relevant structure, but their full semantics stay in the named security, work and method, allocation-responsibility, evidence and assurance, scale, characterization, or mathematical-lens patterns.

Take a claim to explain or a step the recipient has to justify. Try changing a condition on which it depends. If there is a diagram, check whether it would reveal the change. Trace the change to a dependency, such as two apparently independent services using the same store. Use §§4.5–4.8 to choose the structure kinds that let the recipient examine these dependencies. For a claim about their interaction, establish which connections make them interact under compatible conditions. One view can describe a selected interaction structure that connects several systems or practices. When the contributing views describe different selected structures, relate their findings through C.30.AD:4.3. Ordinary names suffice where identifying a specific `ArchitectureStructureKindRef` would add nothing to the result.

**Reading older views.** If a record names `ConstraintRequirementStructure` or `ConstraintRequirementStructureView`, recover the condition, its grounds and the affected structure before using `ConstraintStructure` or `ConstraintStructureView`. For a recorded `RequirementToStructureConstraint`, keep both participants and establish which choices the condition excludes. In a former `sourceReturnRequirement?` field, identify when the user needs to consult the source and express that condition in `sourceReturnCondition?`. If an agreement assigns that work to someone, retain the commitment separately. Keep the original record where the grounds remain unknown.

`OtherDeclaredStructureKind` is admissible only when the local text names:

- `declaredStructureKindName`;
- `declaredStructureKindDefinition`;
- allowed relation families;
- locally triggered overreads;
- applicable patterns for non-ASV claims;
- a selected-structure admission test, plus the effective `ReferenceScheme` when the local classifier name depends on one.

Each structure kind needs a short definition, allowed relation families, locally triggered overreads, applicable patterns for its non-ASV claims. Demonstrate a difficult classification where that helps the reader. This is a controlled classifier set over `U.Structure` values, not a new root-kind set.

#### C.30.ASV:4.3 - Small triage output

Retain an adequate triage sentence for comparison or handoff. `ArchitectureStructureKindTriage@Project` can organize the result when the practitioner needs its fields; it is not a required step before a full view record. In either triage form, include `effectiveReferenceScheme` only when the selected classification or description claim needs its interpretation rules stated separately, and name the claim those rules interpret. The value is an `EpistemeInterpretationScheme`; satisfying that range does not establish the selected-structure admission test or viewpoint conformance.

The `@Project` suffix helps retrieve a record. If project locality matters, identify the composite `U.Work` under `A.15.6`. Establish how this use concerns it. Use A.6.RCD for a missing relation definition. For a known rule with an unresolved occurrence, retain the open question and omit the relation reference. When locality is immaterial omit both project fields.

```text
ArchitectureStructureKindTriage@Project ::= {
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work,
  architectureStructuralViewProjectUseRelationRef?: U.RelationRef, only when a named pattern defines this project-use relation and the occurrence obtains,
  architectureClaimRef?: U.EpistemeRef constrained to ArchitectureClaim,
  architectureRelationOccurrenceRef?: ArchitectureRelationRef,
  describedHolonRef?: U.HolonRef,
  candidateViewEpistemeRef?: U.EpistemeRef,
  exactViewpointRef?: U.ViewpointRef,
  viewpointConformanceRelationRef?: EpistemeViewpointConformanceRelationRef,
  claimScope?: U.ClaimScope, byValue,
  effectiveReferenceScheme?: EpistemeInterpretationScheme, byValue,
  modelUseStructureRef?: SelectedStructureReference,
  architectureConcernCue?,
  sourcePhrase?,
  inspectedDescriptionOrViewRef?: U.EpistemeRef,
  candidateStructureKindRefs: FinSet(ArchitectureStructureKindRef),
  usefulStructureKindRefs: FinSet(ArchitectureStructureKindRef),
  selectedStructureRefs?: FinSet(SelectedStructureReference),
  hiddenOrLostStructureCueRefs?,

  admissibleArchitectureMove:
    inspect | split | relate | downgrade | nameApplicablePattern | stop |
    otherDeclared,
  claimPatternRefs?: FinSet(PatternRef),
  nonAdmissibleOverread?,
  stopCondition
}
```

In `usefulStructureKindRefs` retain the structure kinds sufficient for the next move (§§4.2, 4.8). Try dropping a kind, together with the information it alone supplies. Repeat the test on the proposed combination of omissions, since one view may make another dispensable only while it remains available itself. After each removal, use the retained views, their correspondences and the practitioner’s assumed knowledge to derive the result or construct a justified action for the arrangements still possible (§4.8). If two such arrangements demand incompatible answers before the practitioner can tell them apart, the omission matters. Losing one route alone may leave another. An earlier `smallestUsefulStructureKindRefs` can provide such a selection without showing that no smaller set will work.

`architectureConcernCue?` and `sourcePhrase?` are recognition wording. `claimPatternRefs?` names only patterns that define or test separate claims; it does not assert that a pattern-application occurrence exists. `inspectedDescriptionOrViewRef?` and `candidateViewEpistemeRef?` name epistemes only when identified under C.2.1. None creates an `ArchitectureStructureKindRef`, selected structure, architecture relation, or `U.View`.

Fill `exactViewpointRef` when the independently admitted viewpoint is identified; fill `viewpointConformanceRelationRef` only when the same candidate episteme conforms to that viewpoint.

When `architectureClaimRef` is absent, `describedHolonRef`, `architectureRelationOccurrenceRef`, or at least one candidate selected structure must keep the subject recoverable for the intended triage. `claimScope`, `effectiveReferenceScheme`, and `modelUseStructureRef` are present only when they change this use. The card publishes no architecture claim and creates no subject relation. A full `ArchitectureStructuralView` requires the candidate episteme's C.2.1 identity plus obtaining E.17.0 conformance; it does not require an architecture-claim record when the selected-structure EntityOfConcern and subject trace are otherwise recoverable.

Practitioner prompt labels are first-entry cues, not `ArchitectureStructureKindRef` values. When the triage is retained as a record, use the technical values below:

```text
Functional -> FunctionalStructure
Flow -> TransformationFlowStructure
Control -> ControlStructure
Module -> ModuleInterfaceStructure
Method and work -> WorkMethodStructure
Allocation and responsibility -> AllocationResponsibilityStructure
Evidence -> EvidenceAssuranceStructure
Scale -> ScaleEvolutionStructure
Security -> SecurityTrustBoundaryStructure
```

#### C.30.ASV:4.3a - Evolutionary-engineering candidate structural view

Use this branch when a retained variant, front member, selected set, or architecture-candidate palette needs structural-description triage. The claim is "this candidate makes a selected structure or structure kind relevant to an architecture claim or possible architecture move." It is not "this archive is architecture" or "this record is already a `U.View`." Trace a candidate’s proposed effect to the connections that could produce it. Vary one such connection and follow the effect on the characteristic in question (§4.2).

```text
ArchitectureCandidateStructuralDescription:
  CandidateSetOrArchiveRef:
  CandidateRef:
  DescribedHolonOrArchitectureRelationRef:
  SelectedStructureOrStructureKindRef:
  CandidateDescriptionEpistemeRef:
  ExactViewpointRef?:
  ViewpointConformanceRelationRef?:
  AffectedCharacteristicRef:
  CorrespondenceOrLossRef?:
  NextQuestionPatternLocator:
```

If the candidate cannot name a selected structure or structure kind, keep it in `C.18`, `C.19`, or `G.5`. If the description is used only to publish, compare, or explain the candidate, use `C.30.AD`, the comparison pattern, or the publication-use pattern named by value. It is an `ArchitectureStructuralView` only when the description has the selected structure as its EntityOfConcern and conforms to the viewpoint under E.17.0. Relate a separate structural view to the candidate description on the grounds in §4.7.

#### C.30.ASV:4.4 - Project-local architecture viewpoint-family template and binding rows

C.30.ASV ships no architecture viewpoint catalogue, family value, reference, or viewpoint episteme edition. `VF.ARCH.STRUCTURE`, `VF.TEVB.ENG`, and `VP.Architecture*` are therefore not current global values. To claim reuse of such a family, identify the catalogue episteme L and its reference bindings. A local viewpoint itself can be admitted and used independently under E.17.0.

When a recurring viewpoint family is needed, reuse its admitted catalogue and declaration while their edition, scheme, bindings and relied-on premises remain unchanged; resolve only the members needed for this use. For a new family, or when its constitution or binding is missing or disputed, perform these steps:

1. constitute or verify L through obtaining `EpistemeConstitutionRelation(G_L, K_L, R_L)`;
2. identify or declare the local claim block inside `G_L`, retrieved by ordinary `familyDesignator = f_arch` under `R_L`;
3. state or verify the target-kind compatibility condition and a finite non-empty set of `U.ViewpointRef` members;
4. resolve every retained reference under `R_L` to one P already admitted under E.17.0; and
5. preserve catalogue and member provenance for any imported project-local TEVB reference rather than importing a family label.

Until those bindings exist, use this only as an authoring template:

```text
ArchitectureViewpointFamilyTemplate ::= {
  catalogueConstitution: <G_L, K_L, R_L>,
  catalogueEpistemeRef: L,
  catalogueLocator: <editionDesignator(L), f_arch>,
  targetKindCompatibilityCondition: criterion that candidate E has recoverable C.2.1 identity and EntityOfConcern(E) is one selected U.Structure, stated by value or by ClaimGraph reference,
  viewpointRefs: {
    r_architecture_structure,
    r_architecture_correspondence,
    r_architecture_source_return,
    r_architecture_decision_affected_structure
  },
  resolutions: {
    resolve_R_L(r_architecture_structure) = P_architecture_structure,
    resolve_R_L(r_architecture_correspondence) = P_architecture_correspondence,
    resolve_R_L(r_architecture_source_return) = P_architecture_source_return,
    resolve_R_L(r_architecture_decision_affected_structure) = P_architecture_decision_affected_structure
  },
  optionalReaderDesignators: {
    d_architecture_structure,
    d_architecture_correspondence,
    d_architecture_source_return,
    d_architecture_decision_affected_structure
  },
  importedReferenceProvenance?: {
    <editionDesignator(L_source), sourceFamilyDesignator, exactSourceViewpointRef>
  }
}

ArchitectureStructureKindViewRecordBinding ::= {
  catalogueEpistemeRef: L,
  catalogueLocator: <editionDesignator(L), f_arch>,
  structureKindRef: ArchitectureStructureKindRef,
  allowableViewpointRefs: FinSet(U.ViewpointRef),
  candidateViewRecordSetRef,
  allowedViewConstructionModes,
  requiredConformanceRuleRefs,
  requiredCorrespondenceClaimOrRelationRefs?,
  sourceReturnCondition?,
  claimPatternRefs: FinSet(PatternRef)
}
```

Every `r_*`, `P_*`, `d_*`, L, and `f_arch` above is a variable until one project supplies the binding. A `d_*` value is only P's ordinary designator; it is neither a reference nor P. Another project with matching spellings has not reused this family unless it resolves the same L, declaration, and members.

Project-local TEVB reuse follows the same rule. A project may retain one or more references from a materialized local TEVB declaration when their P rules fit. It preserves each `<editionDesignator(L_source), sourceFamilyDesignator, sourceViewpointRef>` tuple and any omission decision. It does not expand a global TEVB core, infer a cross-family import relation from labels, or claim that E.17.2's four-position template is a materialized family.

`candidateViewRecordSetRef` names a collection of permitted description or specification-use record forms for one structure-kind binding. Use C.13 when a construction trace of that collection is needed.

The binding and family declaration may help retrieve candidate E and resolve P, but neither makes the fixed E.17.0 predicate true, identifies an `EpistemeViewpointConformanceRelation` occurrence, grants `U.View` membership, or creates the selected structure.

The collection is not a publication face or package grouping, and it neither supplies a `ViewFamilyId` nor adds a viewpoint; publication forms, carriers, catalogue locators, and family designators remain separate.

#### C.30.ASV:4.4a - Structural-view publication-use boundary

C.30.ASV covers the description episteme's identity, selected architecture-relevant structure, structure kind, E.17.0 viewpoint conformance, construction history, correspondence, hidden and lost structure, source return, and the next architecture move. When a view, diagram, graph, card, benchmark, probe output, model publication, or architecture note is used for evidence sufficiency, safety assurance, gate passage, release permission, work record, or decision authority, use the pattern for that claim; keep only the structural-view record and next architecture move in C.30.ASV.

#### C.30.ASV:4.5 - Initial architecture structure kinds and view records

Use the table to find a structure kind that bears on the question. When the explanation needs several structures, establish their contribution and correspondence. Follow a further pattern where its subject claim is needed. [Follow a change through the structures it affects](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views).

| Seed structure kind | Structural view | Structure-specific content to recover as needed | First boundary |
| --- | --- | --- | --- |
| `FunctionalStructure` | `FunctionalStructureView` | `functionalBehaviorClaimRefs`, `requiredOrDesiredEffectClaimRefs?`, `actualTransformations?`, `selectedTransformationFlowStructureRefs?`, `functionalElementClaimRefs?`, `transformerSideSystems?`, `candidateBearerRefs?`, input-condition refs, output-condition refs, functional-port refs, capability refs, dependency refs, allocation refs, correspondence refs | Required or desired content stays a claim; use `A.3.4` only for independently actual transformations, and use the patterns for capability, work or module allocation for those claims. For a proposed effect, check how it would help in use. For an obligation, identify who is bound and by what rule or undertaking. |
| `TransformationFlowStructure` | `TransformationFlowStructureView` | `transformationFlowStructureRef`, `pathSliceRefs`, `crossingRefs`, `valuationRefs`, `mathematicalDescriptionRefs?` | Use `E.18` and `C.30.TFS-REL` for selected transformation-flow structure, transformation-flow path, or crossing input; use `E.18.2` and `C.29` for mathematical graph descriptions; use `C.28` for causal claims. |
| `RuntimeInteractionStructure` | `RuntimeInteractionStructureView` | runtime elements, connectors and protocols, event topology and message topology, failure boundaries and latency boundaries | Use temporal, failure, evidence, or assurance patterns when runtime claims exceed structure. |
| `ModuleInterfaceStructure` | `ModuleInterfaceStructureView` | module claim or admitted relation refs, interface specs, admissibility conditions, substitutability policy or change policy | Use `A.6.M` to repair the module claim and identify the admitted interface or relation separately when those claims are being made. |
| PlacementDeploymentStructure | PlacementDeploymentStructureView | allocation-to-site refs or environment refs, network locality or physical locality, jurisdiction constraints or safety constraints | Use temporal, evidence, law-domain, regulatory, or safety patterns when claims of those non-placement kinds are being made. |
| `InformationDataStructure` | `InformationDataStructureView` | state bearer and residence refs, schema refs, semantic refs, persistence locus, provenance relation, custody relation, source-return conditions, privacy constraints | Use evidence, privacy, or source-return patterns when those claims are being made. |
| `SecurityTrustBoundaryStructure` | `SecurityTrustBoundaryStructureView` | protected asset or effect refs, trust boundary refs, untrusted input refs, privilege or authority refs, data-flow and control-flow refs, attack exposure refs, abuse or misuse path refs, secure-default or hardening boundary, supply-chain or update-channel refs, detection-response boundary refs when the corresponding claim is being made | Gives a first security-architecture move before evidence, assurance, gate, risk-score, or compliance proof. |
| `ControlStructure` | `ControlStructureView` | control-participant refs, declared control-rate refs, observer, estimator, controller, planner, and supervisor relations, feedback refs | Use `C.30.LCA`, dynamics, temporal, causal, evidence, and assurance patterns when those claims are being made. |
| `ConstraintStructure` | `ConstraintStructureView` | constraint and invariant refs, affected structures, conditions for admissibility and their sources | Which choices does each condition rule out, and on what grounds? A use hypothesis may change with new evidence. An acceptance rule applies within its scope. Use A.6.B to distinguish a rule from an undertaking by an accountable party. |
| `MaterialSpatialStructure` | `MaterialSpatialStructureView` | geometry, adjacency, containment, energy flow or material flow, safety separation | Physical separation is not safety proof; use the safety, evidence, dynamics, or causal pattern for those claims. |
| `DeclaredLogicalStructure` | `LogicalStructureView` | local logical relation class, relation constraints, correspondence to functional structures, module structures, runtime structures, and data structures | Covers `logical architecture` without making `logical` a universal ontology token. |

Classifier values defined outside C.30.ASV remain admissible when they are the architecture-relevant structure under consideration, but C.30.ASV does not define their full record families:

| Classifier value defined outside C.30.ASV | ASV use | Full semantics and applicable patterns |
| --- | --- | --- |
| `WorkMethodStructure` | A Method's organization or an arrangement of performed work changes the architecture move. | §4.5a selects the relevant questions for Methods. `A.3.1` supplies Method identity and relation recovery; `B.1.5` qualifies Method composition and interfaces. `A.15` keeps MethodDescription, one WorkPlan and dated Work occurrences separate. Use the rule for an allocation, exception, launch or gate claim when that claim is being made. |
| `AllocationResponsibilityStructure` | Responsibility relations or enactor-allocation relations change the architecture move. | For each responsibility, show what it covers and which parties the rule connects. Locate the assignment or proposed allocation in the view. For a claim about actual responsibility, establish when the rule applied and what made this party responsible. Keep the System, local system-role kind, separate System-classification judgment, assignment, enactor relation, organization relation, Work basis, concern or affected-party relation, authority, ownership, stewardship, and responsibility distinct. Recover `owner`, `steward`, and `stakeholder` from the claim they make and use the corresponding ownership, governance, stewardship, concern, affected-party, participation, responsibility, authority, or ordinary-label route. Use `E.10.ROLE` only when the source wording uses unresolved claim-bearing *role*. Use `missing-governor` when the required rule is absent. With a rule, check the assignment, chart or act against it and leave an unestablished occurrence open. |
| `EvidenceAssuranceStructure` | Evidence reuse or assurance arrangement changes affected structure or source return. | Use `A.10` for bounded source-to-use reliance, `G.6` for citable provenance paths, and `B.3` only for a named assurance claim; the applicable result pattern establishes evidence sufficiency. ASV only names the structure and loss boundary. |
| `ScaleEvolutionStructure` | Scale window, replacement or change policy, trajectory reference, or coarse-graining changes the architecture move. | Use `C.29`, `C.16`, temporal, source-return, or decision patterns for scale, characterization, or selection claims. |
| `OtherDeclaredStructureKind` | A local structure kind is declared because none of the seed or externally defined values fits. | Name its definition, selected-structure admission test, relation families, applicable patterns, and effective reference scheme when local meaning depends on one; do not mint a root kind by label alone. |

How to recognise a structure kind and where the next claim belongs

| Structure kind | Relation or claim to recover | False interpretation | Pattern for the first non-ASV claim |
| --- | --- | --- | --- |
| `FunctionalStructure` | Capability, required or desired effect claim, or separately actual transformation allocation. | Treating a statement of purpose, a finding of compliance or a proposed effect as an actual transformation. | Use `A.6.F` for a function and `A.3.4` only for an actual transformation. For a capability or work claim use its own pattern. For a proposed effect, test the use. For a binding limit, recover its source and scope. |
| `TransformationFlowStructure` | Transformation-flow path, crossing, valuation, or selected transformation slice. | Whole architecture or causal proof. | `E.18`, `C.30.TFS-REL`, `E.18.2`, C.29, or C.28 when selected structure, graph description, transformation-flow path, crossing, mathematical-lens, or causal-use claim kind is being made. |
| `ControlStructure` | Controller, observer, plant, feedback, or rate relation. | Stability, safety, or assurance proof. | `C.30.LCA`, temporal, dynamics, causal, evidence, or assurance pattern when that claim kind is being made. |
| `ModuleInterfaceStructure` | Module relation, interface spec, or substitutability boundary. | Module tree as all architecture. | `A.6.M` module-relation repair, conformance evidence, or decision pattern when that claim kind is being made. |
| `InformationDataStructure` | State bearer, residence, provenance, and custody. | Database label. | Evidence, privacy, or source-return pattern when that claim or reliance use is being made. |
| `SecurityTrustBoundaryStructure` | Trust boundary, untrusted input, privilege path, or attack exposure. | Security proof, risk score, or compliance label. | Evidence, assurance, gate, `C.24` call planning after the action or option is fixed, C.16, C.25, or C.30.LCA when that security, evidence, assurance, gate, call-planning, measurement, quality, or control claim or use is at issue. |
| `MaterialSpatialStructure` | Separation, adjacency, containment, or energy path or material path. | Safety proof or geometry as architecture truth. | Safety, evidence, dynamics, or causal pattern when that claim kind is being made. |
| `DeclaredLogicalStructure` | Local logical relation class with correspondence to other structures. | Universal logical architecture ontology. | Use the correspondence, function, module, runtime, or data pattern for the relation or claim. |

Minimal `SecurityTrustBoundaryStructureView` fields:

```text
SecurityTrustBoundaryStructureView ::= {
  architectureStructuralViewRef:
  protectedAssetOrEffectRefs:
  trustBoundaryRefs:
  untrustedInputRefs:
  privilegeOrAuthorityRefs:
  dataFlowOrControlFlowRefs:
  attackExposureRefs:
  abuseOrMisusePathRefs:
  secureDefaultOrHardeningBoundary:
  updateOrSupplyChainChannelRefs:
  detectionResponseBoundaryRefs?:
  claimPatternRefs:
    A.10 | G.6 | B.3 | C.28 | A.20 | A.21 |
    C.16 | C.25 | C.24 call planning after the action or option is fixed | C.30.LCA when a control relation is being claimed
  admissibleUse:
  otherClaimBoundary:
    compliance, risk-score, assurance, checklist-security, and zero-trust claims use the applicable evidence, assurance, risk, gate, or security pattern
}
```

`SecurityTrustBoundaryStructure` carries adversarial-boundary interpretation: which protected assets or effects are under consideration, who or what is trusted, where untrusted input crosses, what authority or privilege is exposed, which adversarial paths and attack exposures matter, which data-flow or control-flow security boundaries matter, and where secure defaults, hardening, update or supply-chain channels, detection, or response boundaries change the next architecture move.

Apply evidence, assurance, gate, or compliance patterns only when the architecture move relies on evidence sufficiency, assurance verdict, gate passage, regulatory acceptance, or release authority. If the selected move is structural, first recover the structure: trust boundary, loss-control relation, control relation, evidence reuse structure, or affected structure or affected view.

To find the loss-control structure, trace how the controlled system could contribute to a loss and which intervention could prevent it (C.30.LCA §4.0a). A `SafetyLossControlStructureNote` can retain the result for architecture work:

```text
SafetyLossControlStructureNote:
  lossOrHarm:
  hazardOrUnsafeState:
  unsafeControlActionOrMissingControl:
  controlledProcessOrPlantRef:
  controlConstraintRef:
  feedbackOrObservabilityBoundary:
  timingOrRateBoundary:
  operationalDesignScopeOrMisuseScope:
  foreseeableMisuseRefs?:
  architectureStructureKindRefs:
    ControlStructure | ConstraintStructure |
    SecurityTrustBoundaryStructure | InformationDataStructure |
    EvidenceAssuranceStructure
  claimPatternRefs:
    A.3.3 dynamics, C.27.TA temporal aspect or rate, C.27 temporal claim adequacy,
    C.28 causal use, A.10 bounded source-to-use reliance, G.6 citable provenance paths,
    B.3 named assurance, A.20 internal-constraint validity, A.21 gate decisions
  nonAdmissibleUse?:
    not safety proof, not safety-case verdict, not regulatory acceptance
```

The note gives a first architecture move: find the loss-control structure, controlled process or plant, constraint, foreseeable misuse, operational design scope, and action-relevant boundary. It does not replace evidence, assurance, gate, causal, dynamics, or temporal claims. [Trace a control relation](72-c-30-lca---control-structure-view-adequacy.md#c30lca41---interpret-control-relations-and-the-claims-they-support) from what one participant can observe through the choice and resulting action to what the next participant can observe.

#### C.30.ASV:4.5a - Select structures for a Method and its uses

Use this profile when “the architecture of the method” is too vague to decide what can change, what must remain compatible, or what a drawing leaves out. Start from one identified Method and what you need to establish or decide. A.3.1 supplies that non-agentive holon's identity; C.30 relates a holon to a selected A.22 structure when its architecture predicate obtains. For several independently usable Methods, retain that plurality until an encompassing Method is established. A useful account of their connections can remain ordinary prose.

Start with what the Method is for (A.3.1 §§4.1, 4.4). Identify what the performer works on and what they must do or establish. For a question about a fact, start with the claim and the grounds needed to answer it. For each intended use, try the recipient’s next step with what the Method would supply. Vary the result and its timing to find what that step depends on. Trace any interruption to the work it affects and to those who depend on it. What must each still be able to do? Check any instructions or agreement separately for what the performer has to achieve, what must continue during the change and what must be available afterwards. Restoring a service by closing time may allow an interruption that a promise of continuous service would rule out. A proposed receiving use, an actual use of a result, a statement in a description and a binding in a declaration answer different questions. State which one matters here. E.10:0.2c.7–7a helps when result, purpose or work-product wording hides that choice.

**Which questions matter to the explanation or decision?** The following questions are a first-use repertoire, not a mandatory collection of views or new universal structure kinds. Answer in the language of the work. Select an A.22 structure only when reliance on its organization matters, and apply the rule that defines each relation. A proposed dependency or correspondence remains a claim until its obtaining relation is established; a convenient name or a local graph edge does not admit it.

| Working question | Structure or account to inspect | What the answer lets the practitioner do |
| --- | --- | --- |
| What constitutes this Method, and what conditions belong to the whole? | Methods and `methodPartOf` relations under B.1.5, including admitted alternatives and the whole's stable construction rule. | Trace what the whole supplies to the part and what it needs back. Try the replacement on the inputs that can reach that part, including what earlier steps produce. Check when the whole Method can be used, what it delivers and what must hold during a performance. Include both what the work depends on and what the applicable rules prescribe. A step in a description or part of a Work occurrence does not settle Method parthood. |
| What action or result is required under which conditions? | What must change, continue or be established, for whom and when, the actions needed and what each uses or supplies, with any stated correspondences to a functional structure. | Find a missing action or test whether a supplied result meets its receiving condition. This functional question is separate from which System will perform the Method. Use §4.6 and A.6.F when a function claim is being made. |
| What can another Method use or replace at the boundary? | Exposed, forwarded or encapsulated inputs, results and controls under B.1.5:4.4; independently defined interface or module claims where needed. | Tell whether a change is internal, changes a receiving condition, or changes the Method's identity. Publishing a constituent's description does not expose its interface. |
| What may follow, run together, repeat or return? | Order and guard conditions, result-use dependencies, joins and feedback. Use B.1.5 for the composite construction and A.22.CGUS when the availability of alternatives is the question. | Preserve prerequisites while allowing independent or conditional continuations. A planned result flow differs from Work order; use E.18 only when its transformation-flow claims are made. |
| Is this a part, a variant, a more specific Method, or a replacement? | A.3.1 identity and comparison conditions, with separately justified parameterization, refinement, classification or substitution claims. | Keep a permitted variation within one Method, or compare distinct Methods without turning generality into parthood. Follow B.1.5.RS for an affected constituent replacement. |
| What changes the Method itself? | A proposed new or revised Method, the basis for its construction, and its justified introduction into later use. | Separate developing or revising a Method from enacting it, and preserve unaffected uses. A Method that develops another Method is not thereby its encompassing whole. |
| What makes its performance possible, and where? | Separate structures of participating Systems, capabilities, resources, roles and assignments, Work and its spatial placement; relate them to the Method only through their own rules. | Check combined demand, available capability and access; change a performer or equipment placement without silently changing Method identity. The non-agentive Method is not the performer, and a box's position is not equipment placement. |

**Connect the answers through one changed condition.** Take each use in turn. Does an earlier result still meet the recipient’s conditions? Can the participants produce another such result with the means now available? A result already delivered can remain usable after access to its source ends. Conversely a new arrangement can reproduce a result whose old evidence has expired. [Trace what each performance requires](87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa41---eight-actions-to-explain-how-methods-performers-and-support-work-together) and check the uses that need those means together.

**What must still be possible?** For an existing result, compare what you can establish about that very result with each recipient’s conditions. For a new performance, work back from those conditions to what the proposed Method can deliver with the available means. Keep the two comparisons separate. A changed tolerance can disqualify an old result. A loss of means can instead remove the ability to produce another result to the same standard.

When one choice must serve several uses, find which settings satisfy each. Keep the settings common to all the uses and available in practice. If the uses must run together, check their demands together before concluding that a setting works (§4.8). For an upper limit on the error of a single additive correction, suppose you subtract c from a discrepancy d and the permitted absolute error is e. Solve −e ≤ d − c ≤ e for c. Each discrepancy allows settings from d − e to d + e inclusive. For a nonempty finite list, take the largest lower limit and the smallest upper limit. An available setting between them, including either end, works for all. If the lower limit exceeds the upper or no available setting lies in the interval, none works. If the correction subtracts the same amount from every discrepancy, their separation stays fixed. Two discrepancies more than twice the permitted absolute error apart already exclude every correction of this form. For a nonempty finite set with a common tolerance and unrestricted real settings, the midpoint of the extremes attains half their separation as the smallest possible worst error. To carry the conclusion beyond those observations, bound the discrepancies in the rest of the required range and check what applying the correction can change ([§5.1](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv51---which-uses-survive-a-change-of-editor)).

**Choose the picture last.** Establish which relations the reader needs and which way each runs. State the convention that gives each axis or arrow its meaning ([A.22 §4.3a](../07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md#a2243a---orientation-belongs-to-a-representation-of-a-named-structure)). Compare diagrams by the subjects and relations they describe. A change of direction on the page can leave all those relations intact. A change of relation can alter what a user may rely on even when the drawing stays the same.

The first useful result is a short explanation of what changes and what remains usable. A typed structural view adds value when the decision depends on exact correspondence, hidden structure or viewpoint conformance. If several structures expose a conflict or move burden between participants, C.32.MWA supplies the synthesis and comparison; a clear single connection can stop here.

#### C.30.ASV:4.6 - Functional structure view boundary

A `FunctionalStructureView` under C.30.ASV does not mint `U.Function`, `U.Transformation`, or a bearer relation. It is the same `ArchitectureStructuralView` episteme whose EntityOfConcern is one selected functional `U.Structure` and whose viewpoint conformance obtains. It may carry `FunctionalElementClaim` epistemes when the claim graph relates that selected functional structure to required or desired behavior or effect content and to a bearer or candidate-bearer locus. The claim is not identical with any actual behavior occurrence, bearer, capability, port, allocation, or relation.

Keep three branches explicit:

- **intended behavior or effect:** identify the claim under C.2.1. Is it a hypothesis about use, a criterion for acceptance or an undertaking? See E.10:0.2b.1 for the distinction and A.6.F for the function attributed to a system.
- **actual transformation:** an independently identified `U.Transformation` only after A.3.4 recovers the changed referent, extent or boundary, boundary conditions, before, during, and after facts, and continuity or reidentification basis;
- **compound flow organization:** a selected `TransformationFlowStructure` under E.18, whose constituents and selected obtaining relations are independently identified; the structure is not itself an actual transformation.

`FunctionalElementClaim` has ordinary C.2.1 identity `<ClaimGraph, one EntityOfConcern, effective ReferenceScheme>`. For this use its EntityOfConcern is the selected functional structure. Its claim content may name:

- one or more required or desired behavior or effect claim refs;
- actual transformation designations only when the complete A.3.4 basis independently obtains;
- selected transformation-flow structure refs for compound flow organization;
- a bearer or candidate-bearer locus, normally a `U.System` or candidate system for a separately established transformer system-role-kind claim;
- capability, input and output condition, functional-port, dependency, allocation, and correspondence refs only when the applicable pattern defines or tests that relation or claim.

If no bearer or candidate allocation is current, do not claim a filled functional element. Record a required-behavior gap, required-effect gap, capability gap, functional-behavior slot, or candidate allocation question. To propose a bearer, follow the required effect back to the action that would produce it. Look for systems able to take that action with the available inputs (§4.5a). A module, component, diagram row, function word, target value, or selected flow structure does not establish the bearer or actual change by itself.

```text
FunctionalStructureViewUse ::= {
  architectureStructuralViewRef: U.EpistemeRef constrained to ArchitectureStructuralView,
  functionalElementClaimRefs?: FinSet(U.EpistemeRef),
  sourceFunctionWordingRefs?,
  functionalBehaviorClaimRefs?: FinSet(U.EpistemeRef),
  requiredOrDesiredEffectClaimRefs?: FinSet(U.EpistemeRef),
  actualTransformations?: FinSet(U.Transformation), byValue,
  selectedTransformationFlowStructureRefs?: FinSet(SelectedStructureReference constrained to TransformationFlowStructure),
  transformerSideSystems?: FinSet(U.System), byValue,
  candidateBearerRefs?: candidate system refs; explicit gap refs,
  holderAbilityClaimRefs?: qualified A.2.2 claims about identified holder Systems,
  inputConditionRefs?,
  outputConditionRefs?,
  functionalPortRefs?,
  functionalDependencyRefs?,
  allocationRefs?,
  correspondenceClaimOrRelationRefs?,
  nonFunctionClaimNotes?,
  flowRelationRefs?,
  moduleInterfaceClaimOrRelationRefs?,
  admissibleUse,
  nonAdmissibleUse?
}
```

`actualTransformations` and `transformerSideSystems` designate the identified Transformation and System individuals directly. When an external format stores addresses, declare its correspondence to these values and use its effective scheme to resolve each address to one individual of the stated kind. No target, several targets, or an unsettled identity leaves that dependent use unresolved. A report or record may identify the individual but does not substitute for it. Retarget an address explicitly and recheck the target and receiving conditions. Keep proposed bearers in `candidateBearerRefs`; a System designation alone establishes neither transformer-role membership nor actual participation in a transformation.

**Which effect did the arrangement achieve?** Identify the subject of the claim, the condition it is said to meet and when it is to do so. If you need to propose an interval, trace when the recipient depends on that effect and check the interval against the use and any applicable rule. Check that observations concern the same subject and bound their uncertainty. For attainment within a period, establish that the condition held at some time within it. If a change is required, establish the earlier state and locate the transition within the allowed period. For maintenance throughout, one confirmed violation in that period defeats the claim. To warrant maintenance, bound what could have happened between observations too. Use a bound on the rate of change when it constrains the whole interval. If a quantity can change by at most r per unit time, add r times the time since the last observation to the upper bound at that observation. Compare that upper bound with the required limit. For a strict limit the bound must lie strictly below it to settle the question by itself. If the bound fails this test, the actual value could still have met the limit. Use only a rate bound justified throughout the gap. Repeat for each gap, including any uncovered ends where a corresponding bound is available. If the bound on change applies in both directions, also work back from later observations. At each instant take the lowest of the warranted upper bounds. [Check consistency and coverage across the interval](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings). Two readings together can settle a gap that neither covers alone. To justify the choices made during the run, use only the evidence each decision maker could use at that choice ([C.27.RTA §4.3](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta43---reconstruct-what-could-guide-the-choice)).

Trace the contribution of each path over the relevant interval. What else could bring about or offset that change? To attribute the outcome, recover the other contributions and test the causal claim under C.28 ([§5.2](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv52---what-happened-during-the-run)).

A selected transformation-flow structure, mathematical graph description, transformation-flow path slice, crossing, or flow valuation is not a functional element or actual transformation by default. When a transformation-flow relation is being used, connect the functional view to the `TransformationFlowStructure` through `C.30.TFS-REL`. When a mathematical graph description is being used, connect it through `E.18.2`; when math-lens use is being claimed, connect it through `C.29`.

When module allocation is being claimed, use `A.6.M` to repair the module claim and identify the admitted allocation or interface relation separately rather than treating function and module as one kind.

Functional ports and module interfaces can both use `U.Signature` discipline, but functional ports specify behavior input and output slots while module interfaces specify substitution, compatibility, boundary, and change-policy claims.

Which claim does the view make? For assembly, check whether the specified interface admits the proposed combination of parts. If a claim extends to their operation together, verify the required exchanges under the stated operating conditions. A successful assembly can leave those exchanges in doubt. If the view claims that a quality of the whole follows from the parts, establish the quality and its composition rule under the applicable domain pattern or C.25. Use C.16 for any measurements the argument needs. A formal or qualitative argument can suffice.

```text
Composability:
  Can the constituents be assembled under the specified interface? What would establish joint operation if required?
  recoveredRelationOrRecordKind: ModuleAllocationRelation | InterfaceSpecification
Quality compositionality:
  Establish how the characteristic of the whole follows under those conditions.
  recoveredRelationOrRecordKind: QBundleSlot | structuralCharacteristicQBundleInputSlot | structuralCharacteristicCausalHypothesisForQBundleSlot | structuralCharacteristicEvidenceRelationForQBundleSlot(A.10 describes bounded source-to-use reliance; cited direct relations require their own defining patterns)
Non-admissible:
  successful assembly is not quality propagation
```

Compositional formalisms may express composition structures, view relations, and model relations. They do not make required behavior actual, create transformations, or make safety, latency, reliability, or another quality propagate automatically.

#### C.30.ASV:4.7 - Correspondence and source return

When a view relates structures, state the correspondence and its basis. An ordinary sentence can carry a warranted correspondence claim; use a record when it helps retain or compare that content. Shared packaging or graph adjacency alone supplies no correspondence. For a timing comparison, match the events at the two ends, their operating conditions and the clocks or time bases used. Follow the intervening path. An allowance for a whole connection must cover its interactions as well as the component delays. For each new case, seek a case covered by the old upper bound. Trace both exchanges in time. Look for extra transfers, repeated attempts, waiting and changes in what can overlap. Bound the increase in total delay, including changes in interaction. For each matched case add that allowance to the old bound and [compare with the limit](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution). If the sum exceeds the limit, this estimate leaves compliance open. Bound total delay separately for any unmatched case. [Follow the timing claim across a replacement](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views).

**Which correspondence does the claim require?** [Follow the relation back to the wording in a view](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views).

| Relation in the claim | Recover |
| --- | --- |
| Allocation of a function to a module | Trace the required effect to the operation and the module assigned to it. Cite `FunctionToModuleAllocationRef` or the specific allocation or relation record. |
| Correspondence between a flow and an interaction across a runtime boundary | Match the result transferred to the send and receive events for that transfer. Follow any intermediaries. Cite `FlowToRuntimeInteractionCorrespondence` where it applies. |
| Application of existing evidence to a replacement | `EvidenceReuseToAffectedStructure`; use `A.10` for bounded source-to-use reliance, `G.6` for citable provenance paths, and `B.3` only for a named assurance claim. Identify which premises of the old result still hold for the replacement. Compare what the result still establishes with what the new use depends on and with any rule governing reliance on that evidence. Recheck each affected claim when the operating circumstances, the use or the rule changes. |
| Constraint on structural choices | Identify the condition, its basis and which structural choices it rules out. Use `ConstraintStructure` for their organization. |
| Change in the relevant structure kind with the scale window | Compare what must interact over each range and how it affects the answer. Identify `ScaleWindowToStructureKindCorrespondence` and use `C.29` for a mathematical claim about scale. |

Use `SourceReturnCondition` when compression, extraction, coarsening, evidence reuse, ML evaluation, bounded exception, many-to-many allocation, publication, or decision claim hides a distinction needed for action, assurance, causal use, law-domain review, regulatory review, comparison, or reopening.

If `viewConstruction` is `query`, `extraction`, `coarsening`, `correspondenceSlice`, or `sourceReturnSlice`, and omitted structure changes action, assurance, causal use, law-domain or regulatory review, or subsequent decision reopening, `SourceReturnCondition` is needed.

When the view names affected structures for an architecture use, recover their kinds and references, any relevant ASV references or view loss, and the allowed use or needed source return. C.30 `AffectedArchitectureStructureNote` can organize this content; an adequate ordinary account is sufficient. The note is not an architecture decision, ADR, gate passage, evidence sufficiency, or release authority.

Show where the claim came from and what the architect can use it for. Give enough for the next action and its grounds. Use fuller source, evidence, assurance, or claim-kind relation only when the source or reliance relation being used cannot be inspected, used, compared, refreshed, or bounded without it. A `ControlStructureViewNote` may precede full `C.30.LCA` use or use of the applicable proof or assurance pattern when one control relation and its boundary are enough for the architecture move being made.

Treat source return as a user action, not only a metadata field:

```text
SourceReturnAction:
  returnTo:
    sourceStructure | sourceEpisteme | sourceView | sourceTrace |
    sourceCorpus | sourceModel | sourceEvidence | sourcePublication
  because:
    hiddenRelation | lostConstraint | coarsenedScale |
    ambiguousExtraction | staleEdition | crossViewMismatch |
    lawDomainOrRegulatoryUse | assuranceOrDecisionUse
  nextSourceReturnAction:
    inspect | split | downgradeUse | addCorrespondence |
    openNeighborPattern | stop
```

Identify the distinction you need and what the source could establish about it. Check how items were grouped, omitted or reinterpreted in making the view. Return to the relevant source to recover that distinction. If the source never recorded it, look for an independent observation or return to the work. If an omission cannot affect the decision, show why. Otherwise narrow reliance until it can be resolved. Naming a source or recording a loss leaves the distinction unresolved.

Model cards, system cards, and evaluation harness reports may publish or substantiate an architecture structural view only when the structural-view claim is recoverable. The view must name the relevant structure kind, such as `RuntimeInteractionStructure`, `InformationDataStructure`, `SecurityTrustBoundaryStructure`, `EvidenceAssuranceStructure`, `ModuleInterfaceStructure`, or another declared structure kind.

It must also state:

- intended-use scope;
- evaluation scope and known loss when evaluation is used;
- deployment-context mismatch when that mismatch is being claimed; and
- the applicable evidence or assurance pattern when the publication is used beyond transparency.

A card or harness is not architecture adequacy, safety proof, or release claim or gate claim by publication alone.

**Currentness and smallest reopen.** When a decisive input changes, reopen only the `ArchitectureStructuralView` locus and use conclusions that depend on it.

- A changed selected structure or structure kind reopens its structure fields and, when another structure becomes the EntityOfConcern, requires a separately identified description episteme.
- A changed description identity reopens only that episteme's view admission.
- A changed viewpoint or conformance occurrence reopens only the E.17.0 predicate.
- Changed construction or knowledge state, correspondence, source edition or lost structure reopens the matching provenance, correspondence, source-to-use, hidden or lost structure, or source-return locus.
- A changed admissible-use boundary or applicable rule reopens only its dependent use or claim.

Update that locus, narrow use, return to the named source, or stop. If conformance to the current viewpoint is not established, use a structural description or `ArchitectureStructureKindTriage@Project` for the next move.

Changed use alone leaves fixed `<E,P>` conformance unchanged; unrelated structures, views, and claims stay closed.

#### C.30.ASV:4.8 - Which connections must the views preserve together?

Start with what the user needs to establish, explain or change. Follow each result into any work that uses it. For each required occasion, including use before the work ends, find what must be available, to whom and for how long. For continuing service use its promised hours even if no final request is known. Trace what enables each route and check which shared limits or combinations of failures could disable the alternatives together. For a promise of continuity, check the handover itself and the work already under way. Recover how the incoming participant can take over in time with the state, authority and means then available ([§5.3](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views)).

**Can the views all be true of the same arrangement?** Match the common participants, relations, versions and times. Where one view shows the whole and another its parts, trace the interaction across the boundary to the parts that carry it, including any intermediaries ([§5.3](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views)). For each view, identify which possibilities it leaves open. Retain only combinations that satisfy every correspondence and the constraints of the subject together. If none fit, locate the disagreement and [return to the source](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv47---correspondence-and-source-return). If several fit, follow the proposed change in each. A difference that changes the required action calls for a further distinction, a way of adapting in time or a limit on use. Where several models contribute jointly, [coordinate them for that use](102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm411---choose-and-connect-the-required-ranges).

**Would a closer view answer the question?** When a boundary hides the participants or links you need, open the relevant part. Match its incoming and outgoing relations with the ones shown at the larger scale. What would be visible at the finer scale if the account were right? If the missing distinction is instead about the order of interactions, identify the participants in a specific course of work and follow the exchanges in order. Adding more detail about the parts alone can leave the order open. Stop when the remaining differences cannot change the intended use. [Try the handover](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views).

A difference between the original and revised accounts can come from the subject, the extraction or the interpretation. Establish which connections were observed, inferred or supplied later and what was never examined. Check whether the same grounds cover each variant. For credit or responsibility, recover who discovered a connection, who verified it, who could decide and who could carry the decision out. Apply the direct rules for each claim.

**What could the author establish from the material examined?** If a link disappears from an account, compare the subject and its version, the material made available, what was examined, and the relation the author reported at each point. The link may have changed, been omitted, been corrected or fallen outside the question. Its omission alone establishes none of these explanations. For a claim about maintaining a description during a search, check successive accounts against the same source, including whether earlier answers remained available.

To separate finding material from interpreting it, reconstruct which observations and notes were available by the time of the report. Use the applicable rules to derive whether the link holds, or show how the same material permits both its presence and its absence. What a particular reader reported is a separate question. Look first for existing records. What would change if the participant had to choose what to examine? To isolate the work of selecting while holding the material fixed, first check whether both procedures can give the same observations in the same order. If so and the effect on performance still matters and is unresolved, seek a comparison on that basis. Match the other relevant conditions, including retained notes and the occasion for reporting. An account built from a different selection can help assess coverage. A difference then cannot be attributed to the work of choosing alone. Test a claim about the cause of a difference under [C.28](56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c284---solution). [Compare successive maps](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv53---follow-a-change-across-views).

### C.30.ASV:5 - Archetypal Grounding

| Tell-Show-Show row | Grounding |
| --- | --- |
| Tell | A practitioner looks at an architecture "view" and asks whether it is functional, flow, control, module-interface, information or data, placement, scale, work, evidence, or declared logical structure. Trace the connections needed to answer the user’s question. Check which the description shows, which other views must agree with it and what a missing connection could change. Check conformance separately if the use calls for it. |
| Show: `U.System` | A plant, vehicle, software system, product platform, AI-agent system, or neural-network model can require several structural descriptions over the same subject-side architecture. A maintenance engineer treats the pump as a replaceable module when asking which connections to undo. To determine whether water still reaches the user after isolation, she checks supply throughout isolation, including the switch to an alternative source or reserve. |
| Show: `U.Episteme` | To decide whether a dependency diagram serves as a structural view, recover the description it expresses. Is one selected structure its EntityOfConcern under the applicable scheme (C.2.1)? Identify the structure kind (§§4.2, 4.5). Check which dependencies the viewpoint requires and apply E.17.0. If the drawing expresses a separate overview, establish its correspondence to the view. Recover any omitted dependency needed for the decision before relying on it (§4.7). |

The [Method case](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv51---which-uses-survive-a-change-of-editor) shows why composition, result acceptance, method development and performer placement answer different change questions. The practitioner chooses the needed structures before drawing their representations.

#### C.30.ASV:5.1 - Which uses survive a change of editor?

Suppose a studio proposes a recording-preparation Method for correcting the offset between movement and sound. The studio requires the editor to keep all movement samples, in order and at their original spacing. At each corresponding mark subtract the movement time from the sound time (C.39 §5.2). To reduce this offset by a constant, shift the sound earlier by that amount, keeping the movement times fixed. Check the editor’s sign convention (C.39 §5.3) and allow room at both ends so the edit cuts off no samples. A common change of time origin for both tracks leaves their offsets unchanged. The Method requires corresponding time marks and observed offsets, a calculation, grounds for applying it between marks, a qualified edit and a check against each receiving use.

**Which choices can share the calculation?** The offsets at three marks are 40, 42 and 45 ms. Subtracting 42.5 ms leaves −2.5, −0.5 and 2.5 ms. The extremes are 5 ms apart. Subtracting the same number from both leaves that distance at 5 ms. If each were less than 2.5 ms from zero they would be less than 5 ms apart. Thus one residual must reach at least 2.5 ms in magnitude (C.39.RO:5.1).

**What carries over to the recording?** Suppose the engineer establishes that the offset stays within 40–45 ms throughout the interval and the editor can make this shift exactly without adding distortion or cutting off samples. Only with those further grounds does this argument give the 2.5 ms bound throughout. Losing either leaves the calculation at the marks intact.

Now [select the structures the studio needs](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv45a---select-structures-for-a-method-and-its-uses).

1. **Composition.** The construction rule admits the calculation as a constituent (B.1.5). A calibration Method can share it and remain a separate whole.
2. **Interface and result use.** Does the recipient get the corrected recording and its qualification? Under both premises, preparation serves analysis at 3 ms and viewing at 8 ms. Neither use thereby becomes part of preparation. For a delivered file, establish the edit applied to that recording or check it directly.
3. **Change of use.** At 2 ms for analysis, the 5 ms separation already defeats every constant shift, even without the interval premise. Viewing remains qualified on the original grounds. If those lapse, obtain a sufficient bound or check the recording. For analysis try a different correction, another recording or a justified revision of the tolerance.
4. **Change of means.** Suppose the replacement editor can apply any one constant shift in whole milliseconds to the original recording. Under the same interval and accuracy premises, 42 ms meets 3 ms. At 2.5 ms the old file still qualifies if the engineer established that the 42.5 ms shift was correctly applied to it and checked the result over the required interval. On the original recording the extreme marks would require exactly 42.5 ms. A shift of 42 leaves 3 ms at the last mark, and 43 leaves −3 ms at the first. No whole-millisecond setting works. If only the workstation moves, check access, timing and resources. Method identity changes only if its defining conditions change. Check any new rule against preparation and each affected use before introduction.

These are design choices. Actual performance needs its own evidence. C.39:5.3 develops the preparation and E.4.CM:5.4 the account for a framework.

**Choose the picture last.** A composition drawing may place the preparation above its constituents, with each edge naming Method parthood. A result-use drawing may place preparation to the left of analysis and viewing, with each edge naming the used result and its acceptance condition. These are the vertical and horizontal directions of those representations, as A.22:4.3a explains. Neither axis gives a universal Method level, a lattice, a performer hierarchy or a place in a room.

#### C.30.ASV:5.2 - What happened during the run?

**Intended cooling effect and actual cooling.** The team proposes bringing Rack 7 below 30 °C during operation. Its design statement `RequiredCoolingEffect-1` specifies the intended effect. A functional view, flow diagram or selected `TransformationFlowStructure` can refer to this target before the equipment is installed. To establish a `U.Transformation`, investigate what actually changed.

Later, `Rack7CoolingTransformation-42` may be identified under A.3.4 when the changed referent and boundary are fixed, operating and ambient boundary conditions are stated, before facts show 38 °C, during facts recover heat removal, after facts show 27 °C, and continuity or reidentification keeps the same referent recoverable.

First establish the intended effect and its time interval. Suppose the same rack was at 38 °C at the start of the run and at 27 °C before the run ended. Those readings put the change below 30 °C within the run. A final reading taken only after shutdown would leave the time of the change open. A claim that the rack stayed below 30 °C throughout the run would be refuted by a verified 38 °C reading within that run. A reading before the run cannot settle that question. Showing that the named path carried heat from the rack establishes its participation. To credit that path with achieving the threshold, account for other heat gains and losses and test the stated causal claim under C.28.

Return to [§4.6](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv46---functional-structure-view-boundary) if the question changes from whether the rack reached a temperature below 30 °C during the run to whether it stayed below 30 °C throughout. Check which claim the use calls for before revising the proposed cooling target.

#### C.30.ASV:5.3 - Follow a change across views

[Which connections are needed together](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv48---which-connections-must-the-views-preserve-together)? A first answer can be brief. “The diagram describes runtime interactions and control but omits the failover relation. Recover that relation before relying on the diagram to decide whether failover works.”

**What does the author mean by “covers”?** A reviewer reads “This evidence covers the replacement.” Which result, obtained on which assembly, is supposed to hold for the replacement? Compare the inputs, interactions and operating range of the original assembly with those of the replacement. For each difference, look for where the argument depends on the old arrangement. For the other claims in the [correspondence table](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv47---correspondence-and-source-return), try reading an actual sentence from the view. “This function is implemented by that module.” “This flow crosses that runtime boundary.” “This limit rules out that arrangement of parts.” “This scale window changes the structure kind.” Trace the first effect to the operation assigned to the module, the second exchange to events on both sides, the constraint to a choice it excludes and the change of range to a dependency that now matters.

**Open the box or follow the exchange?** A system context diagram shows a client using a service. A closer view shows a primary and a standby worker inside the service. The client connects to the service. Which worker received this request? Trace it from the service boundary through any gateway or load balancer to that worker. The outer view can be correct whichever worker received it. Both workers can access the same store. This still permits two orders. The standby can answer before the primary saves the last update, or it can wait for confirmation of that save. Follow the request, write, confirmation and answer in a dynamic view. To learn which order actually occurred on a particular request, consult its trace. These are different returns to [§4.8](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv48---which-connections-must-the-views-preserve-together).

**Runtime degradation.** A team wants to explain why service sometimes becomes unavailable during failover. It follows the promised service across the handover and asks which participants can still serve the same request with the required state. The view below is useful where runtime interactions, control, placement and the available observations can distinguish rival accounts. An account of an actual outage also needs grounds that identify the conditions on that occasion.

```text
Runtime degradation slice:
  selected structure kinds:
    RuntimeInteractionStructure
    ControlStructure
    InformationDataStructure
    PlacementDeploymentStructure
    EvidenceAssuranceStructure
  first architecture move:
    recover runtime interaction topology, control relation or failover relation,
    state custody, placement relation, locality relation, evidence relation, and observability relation
  nonAdmissibleUse?:
    deployment diagram as runtime proof,
    observability dashboard as evidence sufficiency,
    green indicator value as gate authority or release authority
```

Use `C.24` when a fixed action or option needs budgeted tool-call planning or replanning. Use `A.15.1` for Work and identify any call-graph structure under its applicable pattern. Keep those claims and uses separate from the architecture structural-view claim.

**CPS or plant architecture.** Suppose an engineer must explain how separation of plant sections can be maintained during a control change. Select the paths that could connect the sections and the conditions under which the control can operate them. The views below illustrate what may be needed when a drawing omits one of those relations.

```text
CPS and plant architecture first recovery:
  MaterialSpatialStructure:
    physical separation, adjacency, energy path or material path
  ControlStructure:
    controller, plant, observer, supervisor, control rate
  InformationDataStructure:
    sensor data semantics, provenance, custody, source return
  PlacementDeploymentStructure:
    locality, environment, jurisdiction, safety separation
  EvidenceAssuranceStructure:
    evidence reuse boundary and affected structures
first architecture move:
  relate physical separation, sensor data semantics, control rate,
  placement boundary, and evidence reuse
correspondenceOrLossLine:
  show how the view represents the required separation, data, control rate,
  placement and use of prior evidence, and which connections it omits or merges
stop condition:
  the account explains continuity or loss of the required separation under the permitted changes, or identifies the unresolved path that changes the answer
```

**Chiplet or device architecture.** A team wants to know whether a replacement can meet the agreed interface and timing conditions in its assembled package. A packaging diagram or interconnect sketch may describe several relevant structures. Match the events at both ends under the required operating conditions ([§4.7](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv47---correspondence-and-source-return)). Include propagation along the package path when comparing assembled timing with the allowed window.

```text
Chiplet and device architecture first recovery:
  MaterialSpatialStructure:
    packaging, adjacency, thermal path, energy path
  TransformationFlowStructure:
    interconnect topology, data flow path, energy flow path, or signal flow path
  ModuleInterfaceStructure:
    interface specification, protocol, conformance boundary
  PlacementDeploymentStructure:
    physical locality, substrate, host environment
first architecture move:
  separate interconnect topology, packaging path, thermal path, or energy path,
  interface specification, and evidence boundary and conformance boundary
correspondenceOrLossLine:
  match each signal path to its location in the package and the interface
  it serves. Identify what the benchmark or packaging view leaves open
stop condition:
  show whether a permitted replacement meets the required interface and timing conditions in the assembled package,
  or identify a missing path or condition that could change that conclusion
```

**Organization or operating-model architecture.** Suppose colleagues need to explain how an approved handover keeps a service available when participants change. Follow the work that the recipient needs across the handover. Identify which responsibility, enactor, information and evidence relations account for that continuity. A question about one assignment can use just its relevant relations.

```text
Organization and operating-model architecture first recovery:
  AllocationResponsibilityStructure:
    direct responsibility relation occurrences and enactor-allocation boundary;
    if the responsibility predicate is unavailable, missing-governor
  WorkMethodStructure:
    repeatable work method and exception-handling relation
  InformationDataStructure:
    information custody, state residence, provenance
  EvidenceAssuranceStructure:
    evidence reuse, approval, audit trail, source return
first architecture move:
  relate the responsibility and enactor-allocation relations, work repeatability,
  information custody, and evidence reuse
correspondenceOrLossLine:
  state who is responsible for what, under which rule and for what period. Include any party to whom that responsibility is owed
  record separately any local system-role kind and any System-classification judgment,
  assignment, enactor relation, complete Work basis, concern or affected-party relation,
  information, and evidence structures,
  plus any org-chart or work-method-diagram loss
stop condition:
  explain how the next participant can continue the required work under the permitted changes and why the relevant connections endure,
  or state which missing connection leaves that explanation open
```

**Evidence reuse across product variants.** A certification or test package reused across module variants may be architecture-relevant as an evidence-and-assurance structure view, but it is not an assurance verdict:

```text
Evidence reuse across product variants:
  structureKindRef: EvidenceAssuranceStructure
  structuralFeature:
    evidence package shared across module variants
  affectedQBundleSlot:
    assurance maintainability or release readiness
  architectureMove:
    name affected structures, variant boundary, hidden view losses,
    and source-return condition
  claimPatternRefs:
    A.10 for bounded source-to-use reliance, G.6 for citable provenance paths, B.3 only for a named assurance claim; the applicable result pattern for evidence sufficiency
  nonAdmissibleUse?:
    evidence-structure view as assurance verdict
```

**Organization service architecture.** A service organization sketch that shows teams, handoffs, escalation points, and dashboards is not the organization architecture by itself. First recovery can require:

```text
Organization service architecture first recovery:
  describedHolonRef: service organization or service-delivery system
  candidateStructureKindRefs:
    WorkMethodStructure:
      method arrangement, work-plan boundaries, exception handling, and performed-work records
    AllocationResponsibilityStructure:
      admitted direct responsibility relations and their participant split, enactor-allocation relations,
      escalation relations, and separately any local system-role kind,
      System-classification judgment, and obtaining assignment;
      use missing-governor when the source says responsibility but no direct predicate is admitted
    InformationDataStructure:
      ticket state, customer record custody, dashboard source, and source-return condition
    EvidenceAssuranceStructure:
      audit trail, service-level evidence relation, assurance claim, and gate or release record only when those claims are being made
  C30ASVBoundary:
    ASV names selected structure and view boundary; staffing decision, work authority, evidence sufficiency, assurance, and service-quality claims use their applicable patterns
```

**AI agent diagram.** A "planner-memory-tools" diagram is not the agent's architecture by itself. It may start first recovery as a structure-kind set, without minting an AI-domain ontology:

```text
AI-agent architecture first recovery:
  RuntimeInteractionStructure:
    interactions among the model, tools, memory, planner, evaluator and any other participants in the configuration under study
  InformationDataStructure:
    memory scopes, data custody, provenance, retention,
    context-window relation and source-return relation
  SecurityTrustBoundaryStructure:
    untrusted content channels, prompt-injection or instruction boundary,
    tool authority, secret-bearing contexts, memory custody crossing and data custody crossing,
    output handling, supply-chain or update channel
  ModuleInterfaceStructure:
    tool specs, API specs, and interface specs and substitutability limits
  EvidenceAssuranceStructure:
    evaluation results, any approval required for this use, evidence decay, incident feedback
admissibleArchitectureMove:
  split runtime interaction, information, security boundary, module-interface, and evidence-assurance claims before relying on the diagram
correspondenceOrLossLine:
  follow a relevant exchange, such as a memory read or an actual or proposed tool call. Match it to the data used,
  who controls those data, the security boundary, the interface and the supporting evidence,
  and identify what the diagram or evaluation harness fails to show
claimPatternRefs:
  C.30.TFS-REL when an E.18 flow relation is being used,
  A.6.M module-relation repair for tool, API, or interface relation claims,
  A.10 for bounded source-to-use reliance, G.6 for citable provenance paths, or B.3 only for a named assurance claim,
  C.24 for call planning after the action or option is fixed, E.16 for autonomy budgets and enforcement, A.20 for internal-constraint checks in transformation flow, or A.21 for gate decisions; use the defining pattern for any separate tool-call authority claim
stop condition:
  ASV contains only the structural-view record; evidence sufficiency, assurance, gate, autonomy, and tool-call authority claims use their applicable patterns
```

For a tool call that publishes a result, distinguish permission to call the tool from authority to approve publication. The agreement may delegate the decision to the service, reserve it to another participant or require joint approval. Recover the governing terms and the acts they require. Check execution separately.

Structural AI-agent security is architecture structure when these structure kinds change the next architecture move. When the claim is instead about latent representation, decoding, or effect adequacy, keep the phrase as a reduced-use source cue and use the applicable representation, decoding, or effect-adequacy pattern.

**Generated code-agent relation graph.** A probe output can supply a diagnostic description or representation. To claim an architecture structural view, establish its description identity, selected-structure subject and E.17.0 conformance. Recover relation meanings and the source basis for the claims being made. Distinguish observed, inferred or unknown relations and unexplored regions where that distinction changes the use. If the extractor found calls and the designer identified a missing dependency on shared data, the completed map can support a change review. The designer’s contribution is the dependency they identified and supported. Verifying supplied edges is a different contribution. Add a source-return condition when hidden distinctions matter. Claims about an agent's internal belief or the safety of a code change need their own grounds.

Keep the code and the question fixed. The first map shows that two processes write to the same store. A later map omits one of the writes. The source still contains both. Check whether the later answer was meant to include both and whether the record of the first inspection was still available. If the retained observations identify both writes and the same store, the reviewer can derive the shared dependency even without the later map. If the unseen part could contain either a write or no write by the second process, the observations alone leave that dependency open. In comparing actual reports, supplying files that show both writers together can change the observations as well as who selects them. Neither the derivation nor another reader’s report establishes what the original author remembered ([§4.8](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv48---which-connections-must-the-views-preserve-together)).

**Neural-network block replacement.** For a neural-network modification, such as substituting an attention block or changing MoE path selection, recover which selected structure or relation changes and use `C.30` for its architecture relevance. Follow what reaches each block, which paths can carry its output and which interface commitments still hold. Match those connections to what the description shows or omits. Identify the affected characteristic and how the source supports the claim where they matter to the change. Establish any separate decision or evidence conclusion under its own rule; a modification need not assert every one of these claims.

In each case, return to [the selection of structures](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv45---initial-architecture-structure-kinds-and-view-records) if the proposed change or the required conclusion changes.

### C.30.ASV:6 - Bias-Annotation

The following risks concern structural descriptions and their use in architecture decisions.

| Bias risk | Mitigation |
| --- | --- |
| Module-view bias | Make module-interface one structure kind, not the default meaning of architecture. |
| Viewpoint-kind conflation | Keep selected structure kind, viewpoint episteme P, catalogue L, local family declaration, `U.ViewpointRef`, candidate description E, and conformance relation separate. |
| TEVB mutation bias | Reuse only references from a materialized project-local TEVB declaration when their resolved P rules fit; do not treat E.17.2's template or a `VF.TEVB.ENG` spelling as a current family value. |
| Check-only bias | Every failed conformance check gives a repair action or use of an applicable pattern. |
| Didactic-thinning risk | Try a change the reader must assess. Can the description distinguish arrangements that warrant different answers (§4.8)? |

This checklist verifies the preceding guidance after the practitioner has chosen the repair action; it is not a required project control form and not a substitute for the card, note, description, conformance relation, or repair guidance above.

### C.30.ASV:7 - Conformance Checklist

| ID | Requirement | Failed-check repair |
| --- | --- | --- |
| **CC-ASV-1 Structure target.** | Every architecture structural view has one selected `U.Structure` as its C.2.1 EntityOfConcern. | Name and constitute the selected structure under A.22, or keep the inspected episteme or publication as an architecture question input that does not yet claim to be a structural view. |
| **CC-ASV-2 Structure kind.** | Every architecture structural view names `structureKindRef`. | Identify the structure kind in ordinary wording or `ArchitectureStructureKindTriage@Project`; if no structure-kind claim is needed, keep the text as ordinary prose or a source note. |
| **CC-ASV-3 Episteme identity and subject trace.** | The view preserves one claim graph, one selected-structure EntityOfConcern, effective `ReferenceScheme`, and the subject trace to the holon and any obtaining `ArchitectureRelation`; optional architecture claim, ClaimScope, empirical grounding, and model-use structure remain separate. | Restore the episteme identity and subject trace, or identify a new description before relying on it; do not derive identity from an architecture-claim field or context bundle. |
| **CC-ASV-4 Viewpoint conformance.** | The candidate episteme and viewpoint episteme satisfy the fixed five-part E.17.0 predicate, and `viewpointConformanceRelationRef` names the participant-determined obtaining occurrence. A bundle or viewpoint label is only discovery support. | Apply E.17.0. If the predicate does not obtain, keep a structural description or triage result and do not call it `U.View`. |
| **CC-ASV-5 Lost structure.** | The view makes any hidden or lost structure relevant to its intended use recoverable. A use with no relevant omission needs no invented loss. | Identify the loss and recover what the decision requires, or limit use to what remains warranted (§4.7). |
| **CC-ASV-6 Correspondence.** | Cross-view use rests on a warranted correspondence claim or independently established obtaining relation. Ordinary prose can state that claim; shared packaging or graph adjacency alone cannot supply its basis. | Add a correspondence claim or direct relation, or stop at a single-view statement without a cross-view consistency claim. |
| **CC-ASV-7 No representation or publication collapse.** | A diagram, model, table, dashboard, generated relation graph, ADR, publication occurrence, form, or carrier is kept separate from the view episteme and selected structure. | Identify the description and any representation or publication objects needed by the use. Use C.29 when a mathematical representation or transfer needs its construction; use E.24.PUB for the publication occurrence, form and carrier. Claim `U.View` only when E.17.0 conformance obtains. |
| **CC-ASV-8 No single-view architecture.** | If a decision uses an architecture view, it names the affected structures and views, not only one favored diagram. | Follow the proposed decision through those structures. Check whether the views support the conclusion together (§4.8). Add the references needed or limit the decision to what the view supports. |
| **CC-ASV-9 No proof overread.** | The view does not stand in for empirical grounding, evidence, safety proof, causal proof, gate decision, or work record; each such claim needs the basis required by its pattern. | Use `EpistemeEmpiricalGroundingRelation` for grounding, `A.10` for bounded source-to-use reliance, `G.6` for citable provenance paths, `B.3` only for named assurance, `A.20` for internal-constraint validity, `A.21` for gate decisions, `C.28` for causal support, and the applicable safety or Work pattern for its result; mark an unsupported claim as such. Do not add more ASV fields as a substitute. |
| **CC-ASV-10 Relation or correspondence record named by value.** | Every cross-reference names the kind, claim, relation, or record: selected structure, structure kind, viewpoint, conformance occurrence, correspondence claim or relation, allocation record, bridge record, evidence relation, publication relation when publication is at issue, interface specification, or applicable record kind named by value. | Replace the ambiguous reference with the object that carries the claim, or split the sentence into separate objects. |
| **CC-ASV-11 Source return.** | When compression, extraction, coarsening, evidence reuse, publication, or many-to-many allocation hides distinctions on which the intended use relies, `SourceReturnCondition` is present. | State when to return and resolve the distinction in time for the affected use. Otherwise narrow that use. |
| **CC-ASV-12 Architecture-name recovery.** | When `<X>Architecture` carries a technical claim, its selected structure, structure kind, relation or claim must be recoverable. | Repair the phrase in ordinary wording or a triage note if needed. Keep an already clear name or ordinary prose; word shape alone supplies no ontology. |
| **CC-ASV-13 Useful action.** | The repair leaves an admissible architecture move: inspect, split, relate, downgrade, generate candidates, state a structural description or view, add correspondence, add source return, use the applicable pattern, or stop. | Try that move on the original question (§4.8). State what it can establish and what remains open. If none is warranted, classify the phrase as reduced-use cue, quote-only wording, blocked transfer, or incomplete rewrite. |

For a Method-architecture use, check that the selected questions in §4.5a recover the affected Method, its relations and the consequence of a changed condition. A calculation and a domain claim used to extend its application retain their separate premises and limits; state which uses must be reconsidered if either loses its basis. Keep allocation and Work facts under their own rules. When orientation carries a claim, apply A.22:4.3a to its named structure and representation convention.

### C.30.ASV:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| **Module diagram as architecture view** | One module-interface diagram is treated as the whole architecture or as a `U.View` by appearance. | Use structure-kind triage; keep module-interface as one structure kind and apply E.17.0 conformance only when view membership matters. |
| **Viewpoint as structure kind** | `VP.Functional`, `VP.ModuleInterface`, or another viewpoint is used as if it were the selected structure kind. | Recover `ArchitectureStructureKindRef`; keep its binding to a viewpoint episteme separate. |
| **Structure kind as viewpoint** | `FunctionalStructure` or `ControlStructure` is treated as if it were already an admitted viewpoint P. | Keep structure-kind classification separate; identify P and test E.17.0 conformance. When reusing a declared family, resolve its `U.ViewpointRef` from the materialized catalogue declaration. |
| **Publication-face collapse** | A diagram, model, table, dashboard, generated relation graph, ADR, or C4 view is treated as the view episteme. | Distinguish the description episteme, its representation and the E.24.PUB occurrence, form and carrier. To establish whether the description qualifies as an `ArchitectureStructuralView`, identify the selected structure it describes and test conformance to the viewpoint under §4.1. Check any proposed use separately (§4.8). |
| **Single-view decision** | A decision uses one architecture view as if it covered all affected structures. | Trace what the decision depends on. Check coverage and agreement across the relevant views (§4.8) and cite them, or narrow the decision to what the single view supports. |
| **Lost-structure silence** | Extracted, generated, coarsened, or compressed views hide distinctions but still justify action. | Recover the omitted distinctions the action requires (§4.7) or narrow admissible use. |
| **Proof overread** | The structural view is used as evidence sufficiency, safety proof, causal proof, gate decision, or work record. | Use the applicable evidence, assurance, causal, gate, or work pattern and keep ASV only to view adequacy. |
| **Risk color as security architecture** | A red, yellow, or green risk cell, risk matrix, maturity score, or compliance color stands in for `SecurityTrustBoundaryStructure` or resource-allocation priority. | Recover protected asset or effect, trust boundary, untrusted input, privilege or authority relation, data flow or control flow, abuse or misuse path, and the evidence named by value, assurance, measurement, causal, gate, selection, or allocation claim kind if that claim is being made; do not treat ordinal risk color as security architecture adequacy, resource-allocation priority, or gate passage. |
| **Taxonomy without action** | The text classifies a view but does not say what changes in practice. | Try using the view to answer the original question (§4.8). State what the practitioner can now justify or do (`admissibleArchitectureMove`), or stop at plain wording that helps them recognise what to investigate. |

### C.30.ASV:9 - Consequences

| Benefit | Cost or trade-off |
| --- | --- |
| Architecture views are description epistemes over selected structures; a diagram's appearance does not establish view membership. | A conforming use states C.2.1 identity, selected structure, structure kind, viewpoint, obtaining conformance relation, and admissible use. |
| Project-local TEVB reference reuse does not enlarge either template. | Architecture-specific structure-kind bindings add one record when their coverage matters; every reused viewpoint reference retains its materialized catalogue and member provenance and grants no view membership. |
| Functional, flow, control, module-interface, placement, information, runtime, work, evidence, scale, material, and logical structures can be separated. | Some familiar names require triage before they can carry FPF claim kinds. |
| Failed checks produce repair actions rather than only classification objections. | The checklist is longer than a pure taxonomy, but it is more useful for action. |

### C.30.ASV:10 - Rationale

Architecture descriptions are commonly multi-view, but "view" cannot stand in for every architecture claim. A structure kind and a viewpoint are different. A structure kind says what kind of selected structure is described; a viewpoint is one episteme whose fixed rules the candidate description must satisfy. The conformance occurrence, not a label or bundle, makes the same episteme a `U.View`.

The first useful result is an explanation of the selected structure, its kind and the intended use. An adequate ordinary sentence can finish triage. `ArchitectureStructureKindTriage@Project` and the fuller view record organize content when that helps a receiving use; neither is required merely because the explanation is retained or published. A claimed architecture structural view still requires description identity and E.17.0 conformance.

E.17.2 supplies a four-position project-local authoring template, not a current family or importable bundle. To reuse a declared family, resolve `U.ViewpointRef` values from its materialized local declaration and preserve catalogue and member provenance. Direct use of an independently admitted viewpoint does not require forming that family. Architecture-specific structure kinds and candidate-record bindings are defined beside those local references rather than mutating their resolved viewpoint epistemes or treating declaration membership as conformance.

### C.30.ASV:11 - SoTA-Echoing

| Practice or source line | C.30.ASV adoption | Action consequence | Boundary |
| --- | --- | --- | --- |
| FPF `C.2.1`, `A.22`, `E.17.0`, `C.30`, and `C.30.AD` | Use episteme identity, selected-structure discipline, viewpoint conformance, architecture relation, and architecture-description boundaries together. | ASV records require one primary selected structure as EntityOfConcern, effective scheme, structure kind, viewpoint, obtaining conformance relation, correspondence when used, and admissible use. | A view remains the same episteme about selected structure; no context field, authoring route, or suffix creates it. |
| [Dyad physical-system modeling and analysis](https://help.juliahub.com/dyad/stable/) | Its documentation connects physical modeling with simulation, control analysis, calibration, surrogates and deployment. | Recover the selected structure and the description's contribution. Include construction provenance when needed; retain hidden or lost distinctions and source return where they affect reliance. | Tool execution or presentation alone does not establish viewpoint conformance, subject facts, evidence sufficiency or authority. |
| UAF, ArchiMate and the [C4 model](https://c4model.com/diagrams), including its [dynamic diagram](https://c4model.com/diagrams/dynamic) | **Adapt** the use of a viewpoint library and the choice of detail for a particular audience. A closer static view and an account of one interaction answer different questions. | In §4.8 follow the same connection across views. Switch to the order of interactions when more detail about parts would still leave the answer open (§5.3). | Establish the description, selected structure, structure kind, conformance and any publication relation separately. A named diagram type alone cannot establish them or show which interaction occurred. |
| Systems security engineering, secure-by-design, SSDF, and CSF-style practice | Adopt security as architecture-side structure when trust boundaries, authority, untrusted input, secure defaults, hardening, update channels, and detection and response boundaries change action. | Use `SecurityTrustBoundaryStructure` before evidence, assurance, gate, risk score, or compliance proof. | A security framework, checklist, risk color, or control catalog is not security architecture adequacy, evidence sufficiency, assurance, or gate passage by itself. |
| [Sapunov, *Theory of Code Space*, v4](https://arxiv.org/abs/2603.00601v4), §§3 and 6.4–6.5 | **Adapt** the comparison of successive reports, active exploration and replay. A final map alone hides which relations appeared earlier and what the author had seen. | In §§4.8 and 5.3 check the actual observation sequence and access to earlier reports. A replay of somebody else’s search can change the material as well as the duty to choose. | The experiments are preliminary. **Reject** inferring an internal state from a missing link or attributing a performance difference to choosing alone when the observations also changed. Check afresh when access or the reporting task changes. |
| GonzoML neural-network architecture discussions | Adopt practitioner operation language for architecture views: block substitution, relation retargeting, dataflow changes, memory placement or cache placement, path-selection or gating, MoE expert-selection, pruning, distillation, NAS, ablation, and compute, memory, or latency tradeoffs. | Use those phrases as recognition cues for changed structure kind, flow relation, module-interface claim kind, security or trust boundary, data-custody relation, preserved and lost structure, affected characteristic, source relation, and the applicable decision or evidence pattern. | Neural-network labels, benchmarks, ablations, pruning masks, block, layer, router, cache, or state labels, or search outputs are not FPF ontology, architecture decisions, evidence sufficiency, gate passage, assurance, or architecture adequacy by themselves. |

**Which structures help a Method change without inventing a universal Method diagram?** The answer in §4.5a is an FPF construction from A.3.1, B.1.5 and A.22: select by the change question, then connect composition, interfaces and result use to separately grounded performance facts. A catalogue can suggest views. To decide what survives a change, check whether an existing result still serves each use and whether the available means can produce another suitable result.

[Essence 2.0 beta 2, §§7.3–7.4 and 9.3–9.4](https://www.omg.org/spec/Essence/2.0/Beta2/PDF) is the method-engineering comparator: it supports composable and adaptable Practices in a common descriptive language. **Adapt** its attention to coherent composition; recover the FPF participants and relations instead of transferring its Method/Practice metaclasses by name.

The studio case demonstrates the narrower gain: under the separately supplied interval basis, preserve viewing while reopening the stricter analysis condition, without first imposing a common method-description metamodel. It does not establish superior expressiveness, lower measured effort or a general ranking of the frameworks.

The cost is relation recovery; an existing suitable domain model can reduce that cost. Reopen the profile when a case needs a decision-changing structure it cannot recover, or another explanation supplies the same distinctions with less reconstruction.

### C.30.ASV:12 - Relations

Builds on: `C.30.P`, `C.30`, `A.1`, `A.22`, `C.2.1`, `E.24.PUB`, `A.6.3`, `E.17.0`, `E.17.1`, `E.17.2`, `A.7`, `E.10.D2`, `E.10`, `C.2.P`, and `F.18`.

Coordinates with: `A.6.F`, `A.6.M`, `C.30.TFS-REL`, `C.30.LCA`, `C.30.ILC`, `E.18`, `C.29`, `C.16`, `C.25`, `C.28`, `A.10`, `G.6`, `B.3`, `A.20`, `A.21`, `A.15`, `C.11`, `C.32.P2S`, `C.32`, `C.32.PAD`, `C.32.ADR`, `C.32.ADA`, `C.33`, `C.34`, and `C.35` when problem-to-structure carry-through, candidate-set, architecture-decision, ADR-projection, decision-adequacy, capture, preservation, or generated-carrier claim kinds are being made. Use `A.6.M` when a module-interface claim is being made, and separately identify the admitted module or allocation relation required by that claim.

Use these patterns for the other claims:

| Pattern | Claim or use |
| --- | --- |
| `C.30` | Direct architecture relations, bounded architecture claims, and selected-structure adequacy. |
| `A.1` | The described holon. |
| `A.22` | Selected-structure identity. |
| `C.2.1` | Description episteme identity. |
| `E.17.0` | Viewpoint conformance. |
| `E.24.PUB` | Publication occurrence, form, and carrier. |
| `C.29` | Representation and mathematical-lens use. |
| `C.33` | Captured and lost selected structure in a view. |
| `C.34` | Preservation or correspondence between a view and another structure-bearing object. |
| `C.35` | Generated or discovered carriers before candidate admission. |
| `E.18` | Selected transformation-flow structure, transformation-flow path, and crossing discipline. |
| `E.18.2` | Mathematical graph descriptions. |
| `C.16` | Characterization. |
| `C.25` | Q-Bundles. |
| `C.28` | Causal use. |
| `A.10` | Bounded source-to-use reliance. |
| `G.6` | Citable provenance paths. |
| `B.3` | Named assurance. |
| `A.20` | Internal-constraint validity. |
| `A.21` | Gate decisions. |
| Applicable domain pattern | Release. |
| `A.15` | Work alignment. |
| `A.15.6` | Project-Work recovery, with project-use relations supplied by their own defining patterns. |
| `C.11` | Decisions. |
| `C.32.P2S` | Problem-to-structure carry-through when the view is one captured or lost-structure stage. |

`C.30.ASV` covers structural-view adequacy for the selected structure being viewed.

### C.30.ASV:End
