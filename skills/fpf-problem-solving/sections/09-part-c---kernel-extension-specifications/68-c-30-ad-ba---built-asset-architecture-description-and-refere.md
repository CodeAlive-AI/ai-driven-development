## C.30.AD.BA - Built-Asset Architecture Description and Reference Designation

> **Type:** Architecture-description subpattern under `C.30.AD`
> **Status:** Stable
> **Normativity:** Normative for built-asset architecture-description, reference-designation, model-exchange, and digital-twin use

**Builds on.** `C.30`, `C.30.AD`, `C.30.ASV`, `A.1`, `A.22`, `C.2.1`, `E.17.0`, `E.17`, `E.24.PUB`, and `A.7`.

**Coordinates with.** `A.6.P`, `A.6.RCD`, `A.6.REL`, `A.6.F`, `A.6.M`, `C.30.TFS-REL`, `C.30.LCA`, `C.29`, `C.16`, `C.27`, `C.27.TA`, `C.28`, `A.3.4`, `A.10`, `G.11`, `A.15`, `A.15.1`, `A.15.5`, `A.21`, `A.2.8.PER`, `A.2.9`, `B.3`, and `F.18`.

**Use this when.** Use this pattern when a BIM or IFC publication, asset-information description, reference designation, cost, schedule, operation, maintenance, sustainability, or energy view, or digital-twin description is being used to say something about the architecture of one built asset.

**What goes wrong if missed.** A rich model is treated as the asset or its architecture; a file or multi-view bundle is allowed to select structure or grant `U.View` membership; or a designation and a live data feed are asked to carry identity, occurrence, truth, and currentness claims that their direct relations do not establish.

**What this buys.** Work back from what the asset has to do in each mode to the connections that matter (§2). An engineer can then locate the relevant asset or component, combine descriptions for the same configuration and judge which conclusions their contents and freshness support. Actual asset relations, candidate claims and the descriptions of them remain distinguishable.

**Not this pattern when.** Use `C.30` when the object is the direct architecture relation or bounded architecture claim, `C.30.AD` when no built-asset specialization is needed, and `C.30.ASV` when one structural view is under repair. Use the direct designation/reference, evidence, currentness, Work, decision, transformation, or causal-use pattern when that relation rather than built-asset architecture-description use is current.

When auxiliary-view, telemetry, simulation, maintenance, or digital-twin material is used to claim that an intervention caused an effect, handle that causal use under `C.28`; `C.27` remains the owner of temporal-claim adequacy.

When a twin, dashboard, exchange result, or release screen looks like gate passage, recover whether a named gate decision is current. Use `A.21` when that gate must decide a bounded action or when its `GateDecisionResult` is being relied on. An identified, current result presented there may already answer the question. For permission to proceed, determine what the operative acceptance rule makes that result sufficient for. Return any separate evidence, work-entry readiness, assurance, Work, or other claim to its own governor.

Do not collapse release into gate passage: route a release action or other performed Work to the `A.15.1` `U.Work` occurrence, work-entry readiness to `A.15.5`, a permission result or exercise to `A.2.8.PER`, an instituting or revoking grant act to `A.2.9`, and a claim that a subject was released to its named subject predicate and participants; if that predicate cannot be recovered, return `A.6.RCD missing-governor`. An authorization-looking label does not choose among these claims.

### C.30.AD.BA:1 - Problem Frame

Built-asset work joins descriptions made for design, fabrication, construction, commissioning, operation, maintenance, adaptation, and decommissioning. A hospital, bridge, plant, railway corridor, or campus can therefore have a geometry model, spatial decomposition, functional and flow descriptions, product and equipment structures, cost and schedule descriptions, operation and maintenance records, sustainability and energy views, asset registers, live telemetry, inspection histories, and several reference-designation schemes.

These descriptions select different structures of the same built asset, or sometimes describe different entities related to that asset. They are not interchangeable descriptions of one undifferentiated object. The architect needs to recover which EntityOfConcern each description has, which A.22 structure each claimed view describes, how the views correspond, which designation or reference relation makes an entity retrievable, and what currentness boundary permits the description to guide the next architecture move.

### C.30.AD.BA:1.0 - Problem

How can an engineer assemble a usable built-asset architecture description from model exchanges, designation systems, and operational information without making the exchange schema, designation code, dashboard, or digital-twin system stand in for the built asset, an obtaining architecture relation, a selected structure, or a conforming view?

### C.30.AD.BA:1.1 - Forces

| Force | Tension |
| --- | --- |
| Long asset life vs changing descriptions | The built asset can retain identity while descriptions, model editions, sensor systems, representations, publications, and information uses change. |
| Many useful structures vs description identity | Spatial, functional, flow, module, interface, placement, control, and information structures can all matter, but every description still has one C.2.1 EntityOfConcern and every selected structure keeps its own A.22 identity. |
| Exchange interoperability vs FPF relation meaning | IFC and related exchange formats carry explicit object and relation data, but exchange content supplies source description; claims that its relations obtain in the asset need their subject-pattern basis, while proposed relations remain candidate content. |
| Designation stability vs aspect dependence | A reference designation can make an object retrievable across descriptions while still depending on a declared structuring aspect, designation scheme, referent, and qualification window. |
| Auxiliary-view usefulness vs direct claim ownership | Cost, schedule, operation, maintenance, sustainability, and energy views can guide architecture work; their characteristic measurement, Work, temporal-claim adequacy, causal use, evidence, assurance, and currentness claims still require `C.16`, `A.15.1`, `C.27`, `C.28`, `A.10`, `B.3`, and `G.11`. |
| Live coupling vs currentness | Telemetry and simulations can update a digital-twin description rapidly; freshness and fidelity still bound each claim made from it and do not create physical change. |

### C.30.AD.BA:2 - Solution

**Which structures matter?** Take a use of the built asset and the effect it requires in each operating mode. Trace the actions that would produce or prevent that effect. For each action, locate what must pass, what must stay apart, the space needed and who or what controls the action. Trace each transfer to its connections, each separation to what keeps the parts or flows apart, each use of space to the clearances it needs and each control action to what can carry it out. Try changing one relation while keeping the available descriptions true. If that could change the verdict, seek a description or observation that constrains the relation too (§2.1).

Distinguish a choice of design for each mode from a single design that must support them all. For a common design, keep the fixed parts the same. For an allowed switch, work back from the time the new mode has to be ready. Include time to detect the need, act and complete the transition. Who detects the need, who can authorize a switch and who can make it? Where these roles are separate, include what has to reach each participant and when. Trace the required performance through the transition itself. For an installed asset, which configurations still fit the evidence? Establish that these cover the actual one. At each commitment, group the possible modes and configurations by what the participant making that choice can then tell apart. Can the participants each choose one response per group, act together and still meet the duties through every remaining change of mode ([C.43 §4.2](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice))?

Name the asset and the selected A.22 structures. Recover subject-relation occurrences for claims about actual relations. For a proposed arrangement keep the corresponding candidate content. Cite an obtaining `ArchitectureRelation` only when its C.30 predicate holds. Otherwise retain the required, desired, expected, candidate, negative or unresolved content in a bounded `ArchitectureClaim`.

Constitute each architecture description under C.2.1 about exactly one EntityOfConcern: the built asset, one obtaining `ArchitectureRelation` occurrence, or one selected structure. Keep its ClaimGraph and effective reference scheme recoverable. The same episteme is a `U.View` only while a separately identified E.17.0 conformance relation to one viewpoint episteme obtains. Then recover reference designation, model exchange, source use, representation, publication, and currentness through their own objects and relations.

For a first use, follow a connection the work depends on through the relevant descriptions. Match what each identifies by aspect and time (§2.2, C.30.AD §4.3). Show what the descriptions together let you establish. Keep the structures, reference designations, sources and limits on use recoverable. Ordinary wording is sufficient when it answers the question; stop there. The following record can organize the references when that helps the receiving work:

```text
BuiltAssetArchitectureDescriptionUse@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  builtAssetDescriptionProjectUseRelationRef?: U.RelationRef governed by the description-use or work-use pattern
  architectureDescriptionRef: U.EpistemeRef constrained to ArchitectureDescription
  descriptionContentDesignation: C.2.1 ClaimContentDesignation, selecting the whole content of architectureDescriptionRef
  descriptionEntityOfConcernRef:
    exactly one builtAssetRef |
      ArchitectureRelation occurrence ref |
      selected U.Structure ref
  effectiveReferenceScheme: C.2.1 interpretation rules, byValue
  builtAssetRef: U.HolonRef
  architectureRelationOccurrenceRefs?: FinSet(U.RelationRef)
  architectureClaimRefs?: FinSet(U.EpistemeRef)
  selectedStructureRefs: FinSet(SelectedStructureReference)
  architectureStructuralViewRefs?: FinSet(U.EpistemeRef constrained to ArchitectureStructuralView)
  viewpointConformanceRelationRefs?: FinSet(EpistemeViewpointConformanceRelationRef)
  claimScope?: U.ClaimScope, byValue
  architectureConcernRefs?: FinSet(U.EpistemeRef)
  modelUseStructureRef?: SelectedStructureReference
  empiricalGroundingRelationRefs?: FinSet(U.RelationRef)
  referenceDesignationRelationRefs?: FinSet(U.RelationRef)
  assetInformationDescriptionRefs?: FinSet(U.EpistemeRef)
  digitalTwinDescriptionRefs?: FinSet(U.EpistemeRef)
  designRunSeparationUse?: BuiltAssetDesignRunSeparationUse, byValue
  sourceToUsePathRefs?: FinSet(PathCitationRecordRef)
  sourceReturnCondition?:
  representationRefs?: FinSet(U.EntityRef)
  publicationOccurrenceRefs?: FinSet(EpistemePublicationRelationRef)
  publicationFormRefs?: FinSet(U.EntityRef)
  carrierRefs?: FinSet(U.EntityRef)
  descriptionFreshnessClaimRefs?: FinSet(U.EpistemeRef)
  publicationCurrentnessRelationRefs?: FinSet(U.RelationRef)
  admissibleUse:
  nextGoverningPatternApplicationRef?:
  nonAdmissibleUse?:
```

Resolve `descriptionContentDesignation` under C.2.1:4.2.6 to the whole content of the same episteme selected by `architectureDescriptionRef`. Its by-value effective scheme must be the rules governing that content, not the rules of a document that merely describes the scheme. A missing or conflicting resolution leaves this use record unresolved; it does not reidentify the asset or establish view conformance.

This is a project-side use record, not a description identity constructor or a new root kind. `@Project` is a compatibility and retrieval cue and establishes no project entity, Work occurrence, authority, context, viewpoint, parthood, or use relation. When the use is local to one project, `projectWorkOccurrenceRef` identifies the composite `U.Work`, and `builtAssetDescriptionProjectUseRelationRef` identifies the separately governed obtaining relation by which this description use concerns that Work. Otherwise both remain absent.

`architectureDescriptionRef` resolves to one C.2.1 episteme whose identity is the cited ClaimGraph, one `descriptionEntityOfConcernRef`, and effective reference scheme. If that EntityOfConcern is the built asset, it is exactly `builtAssetRef`. If it is an architecture-relation occurrence or selected structure, its participants or selection trace recover `builtAssetRef` without deriving identity from an optional architecture claim. `architectureClaimRefs` carry bounded claim content or trace only.

Every value in `architectureStructuralViewRefs` identifies a description episteme admitted as `U.View` only through an independently obtaining `EpistemeViewpointConformanceRelation` to one viewpoint. It can be the same episteme as `architectureDescriptionRef` only when that description's one EntityOfConcern is the selected structure required by C.30.ASV; otherwise it is a separately identified description episteme connected through an explicit description-set use or correspondence claim or independently obtaining relation. A multi-view use can cite several such description/view epistemes; the use record, collection, file, bundle, list order, or publication creates neither their identities nor their conformance.

`claimScope`, architecture concern, empirical grounding, and `modelUseStructureRef` remain neighboring qualifiers or relations. A DDD-style bounded-model-use structure appears only when that independently selected structure changes interpretation or selection for this use. It replaces none of the asset, relation, structure, description, scheme, scope, grounding, viewpoint, Work, or project-use objects and is absent from base identity.

When a model publication, exchange, measurement description or other source enters the architecture use, identify its edition and contribution. Use `sourceToUsePathRefs` for citable G.6 paths as defined in C.30.AD:4.3, keeping their cited direct relations distinct. Add a source-return condition when stronger use needs the named source. Keep representation and publication occurrence, form and carrier separate. Use G.11 when description freshness, publication currentness, model decay or synchronization currentness changes the claim.

When ISO 19650 contributes to a use, cite the published part and edition and identify what it contributes. The cited ISO 19650-1:2018 edition supplies whole-life information-management concepts and principles; ISO 19650-3:2020 supplies operational-phase information management and exchanges. Keep the used information or model edition recoverable. Add a source-status date, validity window or refresh condition when the receiving use or governing regime depends on current status; a historical interpretation of a named edition needs no invented expiry. A draft or later edition does not silently replace the source used. These standards supply information-management discipline, not the asset's architecture facts or a separate authority claim.

#### C.30.AD.BA:2.1 - Recover the selected structures before combining views

For every included architecture structural view, state the candidate description episteme, its selected-structure EntityOfConcern, the architecture concern for which it is used, the viewpoint episteme, and the obtaining E.17.0 conformance occurrence. A geometry or coordination model can expose several structures, but the file boundary does not select one structure or grant view membership.

| Encountered description | First recover | Architecture-description use |
| --- | --- | --- |
| Spatial model | Spatial containment, placement, access, or separation structure under its direct relation pattern. | Cite the description episteme, selected structure, viewpoint, and conformance occurrence for the built asset. |
| Functional or flow model | Required or desired effect claims, functional structure, selected transformation-flow structure, ports, and interfaces under `A.6.F`, `E.18`, or `C.30.TFS-REL`; an actual transformation only under A.3.4. | Keep required content, selected flow organization, actual change, and the description/view use distinct; record correspondence or positive co-reference only when its direct predicate obtains. |
| Product or equipment model | Module claim or admitted module relation, component, interface, allocation, or placement relations under `A.6.M` and their subject patterns. | Keep the physical asset parts distinct from the description elements, representations, and publications that refer to them. |
| Control or operational model | Selected control structure under `C.30.LCA`, together with direct control, measurement, Work, and currentness relations. | Cite the control description/view without treating live values, a dashboard, or the LCA diagram as architecture adequacy or proof. |
| Cost, schedule, operation, maintenance, sustainability, or energy view | The description episteme and selected structure; then any measurement-result episteme for a claimed Characteristic under `C.16`, operation or maintenance Work under `A.15.1`, positive temporal aspect under `C.27.TA` or adequacy of a temporal claim for an explanation or action under `C.27`, causal use of an intervention, maintenance action, simulation, telemetry change, or claimed effect under `C.28`, and evidence, reliance, or assurance under `A.10` or `B.3`. | Keep the description or view, measured Characteristic, Work, temporal aspect or claim, causal-use question and verdict, currentness boundary, evidence, and assurance distinct; cite its source-to-use path and `G.11` validity or reopen condition. |

The last row is a recognition branch, not a new auxiliary-view kind. An asserted architecture structural view must have the selected-structure EntityOfConcern, viewpoint and independently obtaining E.17.0 conformance required by `C.30.ASV`. Another `U.View` keeps its own EntityOfConcern and E.17.0 viewpoint conformance without thereby becoming an architecture structural view. Return each embedded claim to the applicable pattern named in the row.

A single IFC publication may carry source descriptions for several rows. Conversely, one selected structure may be the EntityOfConcern of several descriptions and may be represented or published several times. `C.30.AD.BA` therefore keys each use to description identity, selected structure, view conformance, built-asset trace, and declared use rather than to a file, platform, package, or view count.

#### C.30.AD.BA:2.2 - Recover a reference designation as a relation

A reference designation makes information about an entity retrievable under stated structuring and designation rules. When comparing two identifiable systems of designations, E.5.2.L:4.1 supplies the tests for formation, reading and resolution. For one asset, give the rules by value when that already identifies its aspect, issuer and effective interval. Omit `designatedEntityRef` when no unique assignment is established. A complete register may show the code is unassigned. For multiple matches, compare what each entry describes, where the item fits and when the designation applies. Use the specified aspect and time to narrow the matches. If necessary, seek a distinguishing fact in an independent record or by inspecting the item where that can resolve the question. If that still leaves several possibilities, report the limit. An unavailable register can leave even assignment open. First recover the designation or reference relation through its direct representation/reference/naming owner. `C.30.AD.BA` records only its built-asset architecture-description use; a code, field, repeated string, list row, or the record below neither admits a relation kind nor makes an occurrence obtain. If no current subject pattern supplies the needed relation, keep the designation use as bounded C.2.1 claim content; apply `A.6.RCD` only when a named repeated receiving use needs a reusable predicate definition or admitted direct relation.

```text
BuiltAssetReferenceDesignationUse:
  designationValue: local designation value, byValue
  referenceDesignationScheme: designation rules and their domain, byValue
  designatedEntityRef?: U.EntityRef, when established
  selectedAspectStructureRef: SelectedStructureReference
  designationOrReferenceRelationRef?: U.RelationRef
  qualificationWindow:
  correspondingEntityRef?: U.EntityRef
  correspondenceClaimOrRelationRef?: U.EpistemeRef | U.RelationRef
  admissibleUse:
  nonAdmissibleUse?:
```

`selectedAspectStructureRef` names the structure in which the designation is interpreted, such as a functional, product, location, or declared local structure. It is not a free aspect label. Where resolved, `designatedEntityRef` names the entity designated in that structure. Include `designationOrReferenceRelationRef` only when the designation or reference relation kind is admitted and the occurrence independently obtains. If a design object and a realized component both need to be retrieved, name the two entities and a bounded correspondence claim or independently obtaining correspondence relation rather than letting one code silently collapse them.

The designation use permits retrieval and cross-description coordination. Part-whole, function, location, identity across aspects, and evidence claims still come from their direct relations or claim owners. Repeated appearance of the same designation expression is insufficient to merge referents when the scheme, selected structure, local sense, or qualification window differs.

#### C.30.AD.BA:2.3 - Keep exchange checking distinct from architecture evaluation

An IFC exchange or another machine-readable model is a representation and publication of one or more epistemes. For a relation you need, identify what the source states about the participants. Look up how that relation is written in the exchange schema. For a claim about an actual exchange, follow an entry through export and import. For a proposed exchange, follow an arbitrary permitted source relation through both mapping rules. From the fields available at the receiving end derive which participants and relation the receiver can recover. If two inputs calling for different conclusions can give the same complete record there, identify the lost distinction. To establish what an application actually imported, use existing exchange records where sufficient. Try an entry if its result could settle a remaining question about the application, and keep the claim within what the test shows. For a spatial link, check whether it places an item, refers to it from another location or identifies a part of a whole. Follow the links relevant to the work, counting each item once when the question asks for distinct items (§3.1). Apply the following checks when using the exchange to describe architecture.

1. identify every source episteme used, its representation, and the publication occurrence, form, and carrier;
2. recover the A.22 selected structures and the status of the relation content being used; identify subject-relation occurrences only when asserting that those relations obtain;
3. record the source-to-use path into the architecture description or view episteme;
4. state the admissible architecture use and any lost, inferred, unknown, stale, or unavailable relation content.

An exchange checker can establish which records satisfy a computer-interpretable information specification. State the population it actually checks. If the checker verified a maintenance identifier on every exported equipment occurrence, the receiver can report that property of the export. Establish what reached the recipient. Apply the agreement (§2.4), including when passing that check itself effects acceptance. For coverage of the installation, use an established correspondence to all equipment in scope. A verified complete export of a current asset register may already provide it. Otherwise reconcile the export with a grounded inventory and check for omitted units or multiple records for one unit. A shared equipment type may suffice to select maintenance instructions. Establishing which unit was serviced requires a correspondence to the individual unit. Use the relevant architecture, characteristic, evidence or assurance method for conclusions about the asset.

#### C.30.AD.BA:2.4 - Keep a digital-twin description coupled without merging its objects

The phrase *digital twin* can cover a model episteme, software system, sensor systems, telemetry epistemes, simulation methods, operational Work, interfaces, representations, and publications. Recover each object by its kind and relation. `C.30.AD.BA` uses only the descriptions and views that contribute to the built asset's architecture-description use.

**Which configuration does a reading describe?** Locate the observed part on the asset as it stood at the time of the observation. Follow the reference designation and the record of replacements to the part in the configuration under review. Compare where the sensor was mounted, what it measured and how that measurement was used to judge performance in each configuration. Check what else could change the relation between the reading and the required performance, including the load and the arrangement of the parts. Carry those changes into the comparison. Establish that the relation holds across those changes, use a warranted correction or confine the result to the earlier configuration. For a decision about the part, apply any rule governing that configuration, including its treatment of uncertainty. Such a rule can call for action even when the state of the part remains uncertain.

When a use crosses design and operation, identify the descriptions on each side and the correspondence that warrants combining them. The optional `designRunSeparationUse` record can organize that explanation.

```text
BuiltAssetDesignRunSeparationUse:
  designSideDescriptionRefs: FinSet(U.EpistemeRef)
  runSideDescriptionRefs: FinSet(U.EpistemeRef)
  designSideWorkOccurrenceRefs?: FinSet(U.EntityRef constrained to U.Work)
  runSideWorkOccurrenceRefs?: FinSet(U.EntityRef constrained to U.Work)
  telemetryEpistemeRefs?: FinSet(U.EpistemeRef)
  sourceToUsePathRefs?: FinSet(PathCitationRecordRef)
  descriptionFreshnessClaimRefs?: FinSet(U.EpistemeRef)
  publicationCurrentnessRelationRefs?: FinSet(U.RelationRef)
  designToRealizationCorrespondenceClaimOrRelationRefs?:
    FinSet(U.EpistemeRef | U.RelationRef)
  directCouplingRelationRefs?: FinSet(U.RelationRef)
  actualTransformationRefs?: FinSet(U.EntityRef constrained to U.Transformation)
  classificationBasis:
  admissibleCrossLifecycleUse:
  blockedMerge:
```

This is a by-value classifier for one built-asset description use, not a new FPF kind, a generic tag, or a relation constructor. `designSideDescriptionRefs` cite epistemes used for intended, required, proposed, or design-state material; `runSideDescriptionRefs` cite as-built, observed, operating, inspection, or maintenance-state epistemes. The classification is local to the declared use, not intrinsic to an episteme. If one publication carries both, identify the description or ClaimGraph loci before classifying them.

Every referenced object and relation keeps its subject pattern. C.2.1 governs description identity; `A.15.1` governs each `U.Work`; `G.11` governs freshness, currentness, and decay; the source-use owner governs each source path; the direct correspondence or coupling owner governs an affirmative relation; and `A.10` or `B.3` governs reliance or assurance.

`C.28` governs a causal use of telemetry, simulation, maintenance, or a claimed physical or energy change; `C.27` continues to govern the temporal adequacy of the change statement. A.3.4 governs an actual physical transformation only when the changed referent, boundary, conditions, before/during/after facts, and continuity or reidentification basis are complete. A required or desired effect, live value, simulation result, control-view row, or local design/run classification is not that actual transformation.

The local classification states only which already identified references belong on each side of this one cross-lifecycle use. Its nested source and currentness refs must resolve to the same refs cited by the enclosing use record, not duplicate or replace them.

When a required side identity, source path, claimed Work occurrence, currentness boundary, or direct relation cannot be recovered, state the gap and narrow or block the dependent cross-lifecycle use. Use `blockedMerge` for that gap when keeping this record.

| Local anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Design/run collapse | A design description, realized asset description, telemetry episteme, operation or maintenance Work, and physical change are treated as one because a platform links or displays them together. | Recover the side-specific descriptions, sources, currentness and any claimed Work; use `BuiltAssetDesignRunSeparationUse` if helpful. Cite correspondence, coupling, or transformation only under its subject pattern; narrow or block only the use whose needed relation remains unsupported. |
| Lifecycle view merge | Original design, as-built model, operation record, maintenance Work, and an alleged transformation are merged because one dashboard presents them as one lifecycle view. | Keep each existing object and relation reference explicit; actual change enters only through A.3.4, and identity, parthood, evidence, assurance, or architecture adequacy is never inferred from co-display. |

The twin's coupling to the asset establishes neither parthood nor identity between the digital and physical objects. Connection, synchronization, rendering, bundling and publication on their own establish none of the subject relations, conformance, assurance, decisions or Work that the display reports.

A green indicator invites inspection. A trustworthy display of the effective decision for the identified gate, subject and action can establish that the gate passed. Use `A.21` when a named gate must decide a bounded action or when its decision result is being relied on. Establish or recover the `GateDecisionResult` episteme, its applicable profile application and check-application results. Publication and the optional `DecisionLog` follow A.21:4.10 when publication, audit, or reuse is needed; an ordinary one-time decision can stop at its result and rationale. Where the display reports another result, establish what it supports about evidence, work-entry readiness, assurance, Work or the neighboring claim under `A.10`, `A.15.5`, `B.3`, `A.15.1`, or its direct governor. For a `GateDecisionResult` with `decisionValue=pass`, check the terms in force for the particular action. An asset-information exchange agreement may admit a delivery as soon as its specified checks pass. If it reserves acceptance to the asset custodian, the same result supports the custodian’s decision. Establish the named person’s assent when the terms require it personally, or the service or joint body’s decision when the terms entrust it to them. Whether the recipient received the delivery or the proposed equipment was installed calls for grounds about those events.

Recover the release-looking claim before routing it. An actual release action is one `A.15.1` `U.Work` occurrence. Use `A.15.5` for work-entry readiness, `A.2.8.PER` for a non-prohibition, granted permission, permission exercise, non-violation, or permission conflict, and `A.2.9` for an instituting or revoking grant act. A further claim that a subject was released needs its named subject predicate and participants. Keep the display as a cue while either is unresolved; return `A.6.RCD missing-governor` only when the predicate cannot be recovered, and state any missing participant information separately. No current model, source, gate result, dashboard, or the word *authorized* supplies one of these relations by appearance.

**Currentness and smallest reopen.** When a decisive input changes, reopen only the built-asset description-use locus and conclusion that depend on it:

- A changed asset or selected structure reopens the dependent description identity, built-asset trace, or structural-view use.
- Changed view conformance reopens that view’s admission and each conclusion that depended on it.
- A changed designation scheme, referent, or qualification window reopens its `BuiltAssetReferenceDesignationUse` and uses that depend on it.
- A changed source, model, publication, or telemetry edition or freshness/fidelity boundary reopens its source-to-use or currentness locus.
- Changed design/run classification, cited Work, source/currentness ref, correspondence, coupling, or transformation reopens only the affected `BuiltAssetDesignRunSeparationUse` and dependent admissible cross-lifecycle use.
- A changed project-use relation or direct governor reopens only that relation reference and dependent admissible-use conclusion.

Update the affected description, designation, design/run, or currentness locus; when the required input cannot be recovered, narrow or block only that use while unrelated views, descriptions, designations, and uses stay closed.

### C.30.AD.BA:3 - Worked Cases

#### C.30.AD.BA:3.1 - Hospital ventilation and fire compartmentation

The hospital engineer needs to assess smoke control under a proposed ventilation change. For each operating mode, check which rules and agreed acceptance criteria apply. Use the operating scenarios to locate the compartment boundaries involved and the flow or separation specified at each one. Where the proposal adds a prediction, identify what observation would test it for that mode and configuration. Work back to the physical connections and permitted control actions on which that function depends, then find descriptions of those features for the same design. Here the IFC publication, fire-compartment and ventilation-flow views, equipment register and control information serve different parts of that inquiry.

The engineer names the hospital facility as `builtAssetRef`, recovers the actual subject relations and fire-compartment, ventilation-flow, equipment-module, and control structures, and cites an obtaining `ArchitectureRelation` only if its C.30 predicate holds. Required or proposed content remains in a bounded architecture claim. Each used architecture description has its ClaimGraph, one EntityOfConcern, and effective reference scheme; each claimed structural view additionally has a viewpoint and independently obtaining E.17.0 conformance relation.

The IFC publication supplies a source-to-use path for the spatial and equipment descriptions while its representation, publication occurrence, form, and carrier stay separate. The telemetry episteme has a currentness boundary and can support separately governed operating-state claims; it is not itself the control structure, an architecture relation, an actual physical transformation, or architecture evaluation.

An air-handling unit has a product-aspect designation and a location-aspect designation. Each designation use names its scheme, selected structure, designated entity, qualification window, and direct relation when one obtains. To find which unit occupied that location on the inspection date, compare installation and replacement records with the identifiers on the inspection record. Establish or cite the correspondence for that time. The same location may house a different unit today. The product structure and the location structure remain distinct.

For each required mode, trace proposed paths across each required compartment boundary. Compare what each proposed control can change on those paths with the separation or flow specified for the mode. Check availability, timing and effect together. To conclude that every admissible arrangement can serve a mode, establish that at least one is admissible and that all meet its requirements. For a common design, check that one arrangement can serve all required modes and that the available signals permit the required control actions in time. To identify the actual mechanism, distinguish the arrangements whose mechanisms differ. For a claim about the installed system’s capability, establish its configuration to the extent needed. If the evidence leaves alternatives, show that they cover the installation and that the capability follows in each, including any common response needed while modes or configurations remain indistinguishable to whoever must act (§2). For an account of a past event, establish which mode and paths were involved then. The separate energy comparison retains its own unit, period and measurement basis.

**What can the energy reading establish?** Live air-handling telemetry and the energy-use view also serve a second commission, a bounded comparison of consumption.

For the energy use, one current `C.16` measurement-result episteme attributes `112 kWh ± 4 kWh` electrical-energy consumption to air-handling unit `AHU-3` over a declared 24-hour commissioning window. It names the measurand, Characteristic, Scale and unit, method and model, calibration basis, dated measurement Work, time stance, and uncertainty. Its source-to-use path cites the meter telemetry and source edition; its `G.11` currentness condition limits use to the named sensor, calibration, model editions, and validity window and reopens that use when one changes.

If the engineer claims that the control revision will reduce the daily consumption rate, the action-guiding temporal claim enters `C.27` with the intervention, window, resistance or cost, evidence or assumption relation, supported use, unsupported use, and reopen condition. For the causal claim that the control revision produces the reduction, `C.28` additionally governs the causal-use class, support basis, supported use, unsupported use, and verdict. `C.27` temporal adequacy does not establish a causal intervention effect, and `C.28` does not replace the `C.16` measurement result, `C.27` temporal claim, or `G.11` currentness boundary.

`A.10` and `B.3` still govern material reliance and assurance. With no comparable baseline given, the reading supplies the reported commissioning-window consumption, not a conclusion that consumption fell. To assess sustainability, smoke control or the adequacy of the architecture, obtain the evidence for those claims separately.

**What does a link to a storey mean?** In a model exchange for this facility, the team needs to count the modelled curtain walls and to find each storey affected by work on one wall. For each entry read the IFC relation. One wall can be [assigned to one storey](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelContainedInSpatialStructure.htm) and [referenced by several others](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelReferencedInSpatialStructure.htm). In the agreed model scope, start from the wall occurrences. Count each once using its model identifier, even if several storeys refer to it. Check how the model identifies the same wall across files before combining counts. For the work, follow the references as well and check the actual extent and access required. To find which components an assembly includes, look for a [whole–part relation](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelAggregates.htm) or another explicit account of its components. If an import turns all three relations into links marked “belongs to”, return to the source before using those links to infer composition. The installation needs its own check (§2.3).

#### C.30.AD.BA:3.2 - Bridge inspection twin

A bridge operator wants to know whether a strain reading warrants inspecting a particular connection. Before combining a design, an inspection record and a simulation, establish what they describe in common. Locate the recorded sensor on the as-maintained bridge, identify the member and connection its reading can bear on, and check which configuration the proposed comparison describes. A matching label in the original design and the monitoring display gives the operator a place to start that search.

A bridge operator combines an as-maintained geometry model, structural-member view, inspection history, strain telemetry, and a simulation view. The bridge remains the built asset across model editions. The structural-member and sensor-placement structures are selected explicitly; each description keeps C.2.1 identity and each claimed view E.17.0 conformance. Inspection and telemetry claims retain their evidence, grounding, source-use, and currentness relations. A revised simulation model retains the same C.2.1 episteme identity when its claim content, EntityOfConcern, and effective reference scheme are unchanged. Otherwise identify another episteme; assert an `EpistemeEditionRelation` only when its historical-continuation predicate obtains. Assess any declared lineage or continuity claims separately for the intended reuse.

When the operator compares an original design description with the as-maintained geometry, inspection history, and live telemetry, `designRunSeparationUse` cites the design-side and run-side descriptions, the design, inspection or maintenance Work claimed, the sources and currentness conditions needed by the comparison, and any separately governed design-to-realization correspondence. `actualTransformationRefs` remains absent unless a repair or other physical change satisfies A.3.4. Apply the inspection criterion for this configuration to the reading with its uncertainty. The inspection rule may already require action on that uncertainty. When the rule leaves a choice unresolved, trace its application back to the first uncertain input. A record of a sensor relocation may settle which member the reading concerns while leaving the measurement uncertainty unchanged. If the evidence still falls short, report the open choice and follow any applicable instructions for that situation. A successful data-exchange check, recent sensor sample, simulation result, polished dashboard, or local design/run classification cannot by itself establish that the bridge architecture is adequate or that design and realized objects are identical.

### C.30.AD.BA:4 - Conformance Checklist

| ID | Check | Repair when absent |
| --- | --- | --- |
| `BA-1` | The account shows which connections matter to the intended use and what the descriptions together establish or leave open (§2). The built asset is recoverable, and every used architecture description has one ClaimGraph, one EntityOfConcern—built asset, obtaining `ArchitectureRelation`, or selected structure—and effective reference scheme. | Trace the needed effect in each relevant mode to the connections that could supply or prevent it. Recover the asset under `A.1`, subject relations and architecture relation under `C.30`, selected structure under `A.22`, and description identity under C.2.1; do not derive the subject from an optional architecture-claim field. |
| `BA-2` | Every asserted architecture structural view is the same description episteme whose selected-structure EntityOfConcern, structure kind, viewpoint, and independently obtaining E.17.0 conformance relation are named. | Apply `A.22`, `E.17.0`, and `C.30.ASV`; do not use the file, bundle, dashboard, representation, publication, or current use as the structure or view constructor. |
| `BA-3` | Every designation relied on to identify an entity names its scheme, designated entity, selected aspect structure, qualification window, and designation/reference relation when one is claimed; design/realization correspondence remains a separate claim or relation. | Recover the direct designation/reference owner and occurrence, or keep a bounded designation-use claim; never use repeated spelling as entity identity or parthood proof. |
| `BA-4` | Exchange checking and architecture evaluation have different evaluated objects and governors; source episteme, representation, publication occurrence, form, carrier, actual subject relations, selected structures, and descriptions remain distinct. | Keep description conformance with the exchange use; return relation truth, architecture adequacy, evidence, and assurance to their direct patterns. |
| `BA-5` | Reused or live descriptions name source-to-use, source-return when stronger use needs it, description freshness, and publication-currentness objects appropriate to the claim. | Apply `G.11`; do not turn freshness, synchronization, recent publication, or live data into grounding, truth, evidence sufficiency, or architecture adequacy. |
| `BA-6` | Digital and physical objects retain kinds, identities, coupling relations, Work, and transformations; actual change is cited only with the full A.3.4 basis. Project-local use additionally names both composite Work and the obtaining project-use relation. | Identify the model, systems and epistemes in question. For identity or parthood, establish the relevant criterion and facts. Trace the interfaces and coupling you rely on. For a transformation recover the changed referent and facts under A.3.4. For project locality recover the composite `U.Work` and `builtAssetDescriptionProjectUseRelationRef` for the separately governed relation by which this use concerns that Work. |
| `BA-7` | Every used cost, schedule, operation, maintenance, sustainability, or energy view names description identity and, when asserted as a structural view, selected structure, viewpoint, and conformance; its characteristic, Work, temporal, causal-use, evidence, assurance, and currentness claims keep their subject patterns. | Use `C.16` for the measurement result, `A.15.1` for Work, `C.27.TA` or `C.27` for the temporal use, `C.28` only when the view, telemetry, simulation, maintenance action, or claimed change is used causally, `A.10` or `B.3` for reliance or assurance, and `G.11` for currentness; do not let the auxiliary view itself establish a causal effect, sustainability, acceptance, evidence, assurance, or architecture adequacy. |
| `BA-8` | An ISO 19650-based use identifies the part and edition, the used information or model edition, and the source's contribution. Dates, validity windows, refresh and stronger-use return conditions are supplied when the receiving use or regime requires them. | Recover missing grounds for that use; a historical interpretation can retain its named edition. Reconsider affected claims when their source basis changes; do not silently substitute a successor or infer asset facts or authority from the standard's terms. |
| `BA-9` | Every use that crosses design-side and run-side material makes its side-specific descriptions, claimed Work, sources, currentness, classification basis and admissible use recoverable; correspondence, coupling, and transformation refs appear only when their direct predicates obtain. `BuiltAssetDesignRunSeparationUse` can organize these distinctions and any unresolved merge. | Recover the missing content in ordinary wording or the local record, or narrow or block the dependent cross-lifecycle use. Do not restore a generic tag, infer identity or parthood from co-display, or treat telemetry, Work, correspondence, coupling, or a proposed effect as actual A.3.4 change. |
| `BA-10` | Distinguish what a twin, dashboard, exchange result or release screen reports from what the applicable terms make effective. Gate decision, release action, work-entry readiness, permission or grant act, performed Work and a subject-release predicate remain distinct claims. | When a named gate decision is current, establish or recover its `GateDecisionResult`, applicable profile application and check-application results; use publication and the optional `DecisionLog` under A.21:4.10 only when those uses are current. Route a release action or other performed Work to its `A.15.1` occurrence, readiness to `A.15.5`, a permission result or exercise to `A.2.8.PER`, an instituting or revoking grant act to `A.2.9`, and a subject-release claim to its named predicate and participants (§2.4). Use `A.6.RCD missing-governor` for a missing predicate. Check what a pass effects under the terms for that action. |

### C.30.AD.BA:5 - Consequences

Assembling multi-view built-asset descriptions takes additional work because the engineer must recover the objects and relations represented in the tool's outputs. That cost is local and reviewable: each description gains C.2.1 identity; each asserted structural view gains a selected structure, viewpoint, and conformance relation; each resolved designation use gains a referent, scheme, aspect structure, qualification window, and direct-relation disposition; and each live description gains an explicit currentness boundary.

By tracing what must work together in each operating mode, you can see whether the descriptions support one design across those modes and which connections still need checking. You can also reuse findings whose grounds still hold. A changed model edition, replacement sensor system, revised designation scheme, new representation, or new publication can be incorporated without changing the built asset's identity, inventing an architecture occurrence, or silently reidentifying a description. Architecture evaluation can use the description while remaining distinct from exchange checking, information currentness, evidence sufficiency, assurance, Work, and project locality.

### C.30.AD.BA:6 - Rationale

Built-asset practice is exposed to semio-bias because one information environment often spans geometry, equipment, Work, sensor state, and maintenance history. The repair is a constructive chain from the physical asset and independently obtaining subject relations to selected A.22 structures, any actual `ArchitectureRelation`, bounded architecture claims, C.2.1 description epistemes, independently conforming views, and the source, representation, publication, designation, grounding, currentness, Work, and project-use relations that make those descriptions usable.

Reference designation demonstrates why this chain matters. Its engineering value is retrieval across heterogeneous descriptions. That value depends on the scheme, selected aspect structure, referent, qualification window, and direct-relation disposition being explicit. Treating the code as universal identity would remove the aspect discipline that makes the designation useful.

### C.30.AD.BA:7 - SoTA-Echoing

| Source line | Contribution used here | Mutation of the pattern | Practitioner implication |
| --- | --- | --- | --- |
| [ISO 19650-1:2018, Part 1: Concepts and principles](https://www.iso.org/standard/68078.html) and [ISO 19650-3:2020, Part 3: Operational phase of the assets](https://www.iso.org/standard/75109.html) | Part 1 contributes whole-life information-management concepts and principles; Part 3 contributes the operational-phase process and information exchanges. | Use their identified contributions without importing standard terminology as FPF kinds, asset facts or authority. | Cite the part and edition used. Add current-status and refresh grounds when the receiving use needs them; the historical edition remains identifiable when a successor appears. |
| [buildingSMART IFC 4.3.2 official documentation](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/) | IFC 4.3.2 exposes explicit object identities, relationship entities, decomposition, systems, processes, products, and aspect-specific schemas. | IFC content enters through source epistemes, representations, publication objects, and source-to-use paths; selected structures need their A.22 basis; a claim that exchange relations obtain in the asset additionally needs the relevant facts and subject predicates. | Preserve useful machine-readable relation content without making an exchange schema, file, representation, or publication the built asset, relation truth, or FPF ontology. |
| [buildingSMART IDS 1.0](https://www.buildingsmart.org/standards/bsi-standards/information-delivery-specification-ids/) | An IDS 1.0 specification states expected IFC information in a computer-interpretable form for an exchange checker to test. | `C.30.AD.BA:2.3` separates exchange-description checking from architecture evaluation and world-side relation truth. | A pass establishes conformance on the population checked. Verify delivery, coverage, acceptance and any claim about the asset on their own grounds (§2.3). |
| [IEC 81346-1:2022](https://webstore.iec.ch/en/publication/64021) | The cited reference-designation standard connects unambiguous retrieval to system structuring, aspects, objects, corresponding components, and relations between objects. | The pattern uses a scheme-expression-entity-structure use record, a direct designation/reference relation when one obtains, and a separate correspondence claim or relation when design object and realized component both matter. | A stable code remains useful across descriptions without becoming universal identity, parthood proof, or an occurrence constructor. |
| [Digital Twin Consortium AECO working-group priorities](https://www.digitaltwinconsortium.org/working-groups/aeco/) | The AECO working group's stated priorities cover model fidelity, interoperability, interactions between physical and digital components, lifecycle use, and synchronization. | `C.30.AD.BA:2.4` assigns model, system, telemetry, simulation, Work, transformation, representation, publication, and currentness to their direct governors; when one use crosses design and run, `BuiltAssetDesignRunSeparationUse` classifies only existing refs on the two sides. | Select the fidelity and freshness needed for the architecture use, recover the design/run distinction when the use depends on it, and never treat connection, co-display, or the local classification as architecture adequacy, identity, parthood, or actual change. |
| FPF `A.1`, `A.22`, `C.30`, `C.30.AD`, `E.17.0`, and `C.30.ASV` | Holon identity, selected structure, direct architecture relation, bounded claim, description episteme, viewpoint, and structural-view conformance already have separate subject patterns. | This pattern specializes their use for built assets rather than importing a built-environment upper ontology or a second description/view identity. | The same method works for a building, plant, bridge, transport asset, or another engineered built holon. |

### C.30.AD.BA:8 - Relations

- **Specializes:** `C.30.AD` for built-asset architecture-description use.
- **Uses architecture and structure patterns:** `C.30`, `C.30.ASV`, `A.22`, `A.6.F`, `A.6.M`, `C.30.TFS-REL`, and `C.30.LCA`.
- **Uses description, view, representation, and publication patterns:** `C.2.1`, `A.7`, `E.17.0`, `E.17`, `E.24.PUB`, and `C.29`.
- **Uses relation, naming, and currentness patterns:** the designation/reference predicate and assertion; `A.6.P` for precision repair; `A.6.RCD` only for a demonstrated missing reusable predicate; `A.6.REL` only after the relation kind is admitted, current facts satisfy its obtaining predicate, and occurrence identity matters; `F.18`; and `G.11`.
- **Uses lifecycle information-management source discipline from:** published `ISO 19650-1:2018` and `ISO 19650-3:2020` editions through source-to-use, edition, currentness, source-return, and admissible-use boundaries, without ontology or authority import.
- **Records design/run separation in:** an ordinary account or local `BuiltAssetDesignRunSeparationUse` over the descriptions and correspondence needed by the use. Include A.15.1 Work, source paths, G.11 currentness, coupling or A.3.4 transformation refs when those facts are claimed or consumed.
- **Use for auxiliary-view claims:** `C.16` for characteristic measurement, `A.15.1` for operation or maintenance Work, `C.27.TA` for positive temporal aspects, `C.27` for what the temporal claim supports in an explanation or decision, `C.28` when an intervention, maintenance action, simulation, telemetry change, or claimed effect is used causally, `A.10` for evidence or material reliance, `B.3` for assurance, and `G.11` for currentness and reopen conditions.
- **Use for gate- and release-looking claims:** `A.21` when a named gate must decide a bounded action or its `GateDecisionResult` is being relied on; the display remains a cue until the required result is established. Route a release action or other performed Work to `A.15.1`, work-entry readiness to `A.15.5`, a permission result or exercise to `A.2.8.PER`, an instituting or revoking grant act to `A.2.9`, and a subject-release claim to its named predicate and participants or `A.6.RCD missing-governor`; none of these conclusions follows merely from a display or an authorization-looking label.
- **Use for other claims:** `A.3.4` and the direct transformation, evaluation, evidence, assurance, Work, decision, acceptance, or project-use pattern named by the claim.

### C.30.AD.BA:End
