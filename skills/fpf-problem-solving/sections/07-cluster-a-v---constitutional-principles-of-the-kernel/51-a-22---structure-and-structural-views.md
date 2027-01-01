## A.22 - Structure and Structural Views

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.22:1 - Problem frame

Use this pattern to choose which organization of constituents and relations someone needs to understand a situation, make a decision or design an arrangement. When that organization is claimed as a `U.Structure`, it can be the `EntityOfConcern` in its own right. Its constituents and selected relation occurrences must have independent grounds.

Start from the use that calls for a structural account. To find a relevant arrangement, trace what must arrive, meet or work together for the intended result. Keep the participants and try changing who connects to whom, where or when. Follow the consequences for the result or its justification. To design an arrangement, take a contribution the result needs. Look for who or what could supply it, for example by examining the outputs of available operations. Try connecting a supplier to the step that needs that contribution. If you already have an arrangement, try rerouting or sharing a contribution as well as filling gaps. Check the conditions on both sides and the demands on shared resources.

1. Identify the subject and the relations on which the required conclusion or decision depends. Two independent organizations can authorize a handover through a relation between them. When composition matters, trace a part to the whole whose use it affects, or trace a whole result to the parts whose arrangement can change it. Another System may use a part's output without containing that part. Where several kinds matter, distinguish, for example, the operations of a Method from the performers or performances it calls for.
2. Choose the relations and constraints that account for that difference. Does the answer depend on a property of each participant, on what one supplies to another or on a condition they must meet together? Identify the participants in each selected relation. Establish each claimed occurrence under its own predicate, including any membership in a whole used in the argument.
3. At the scales the question uses, decide what the description must distinguish. Try an allowed change of arrangement that leaves the proposed description the same. For an exact answer or specified justification, a required difference defeats sufficiency. If any suitable action will do, work out the actions available under each arrangement. One must serve across all arrangements the recipient still cannot distinguish when choosing. If the description falls short, restore the distinction or limit what you claim. To rely on it, show how to get the required answer or choose a suitable action throughout the stated range using the distinctions available in time.
4. State the selection-use frame, the constraints applied, the selected organization and the conclusion it warrants. For a design, work through the intended use assuming the proposed connections. Trace how each needed contribution would reach its recipient. Explain what the proposed connections would make possible and how to test that expectation. Establish that those connections obtain before using them as the actual structure of an installation.

When the account asserts dated selection Work, establish its independent grounds under §4.1. The act of selecting an organization gives the selector no automatic place in it. If the judgment must persist, identify a separate C.2.1 result episteme whose claim content designates the selected structure.

The four identity discriminators in §4.1 can be stated in ordinary prose or recovered from an existing description. The following optional aid also keeps use limits and any separately needed claims visible:

```text
StructureQuestionCard@Project:
  named selection use:
  independently identified constituents:
  obtaining relation occurrences selected:
  constraints applied:
  selected structure:
  which constituents, relations, constraints or operations you can recover, and how the account shows them:
  which arrangements the account leaves indistinguishable or excludes:
  admissible conclusion or action:
  stop or non-admissible overread: stop or return condition
  grounded non-admissible overread, optional:
  selecting participant and grounds, when the claim concerns who chose the arrangement:
  selection Method, when the way of choosing matters:
  dated selection Work and its grounds, when that occurrence is asserted:
  selection-result episteme, when a durable result is needed:
  claim scope or effective reference scheme of that claim, if current:
  reliance relation, if a neighboring reliance claim is being made:
```

`StructureQuestionCard@Project` is a project-side triage aid for this selected-structure use. It is not a new structure kind. Fill the reliance row only when extraction, coarsening, source-description, base-dependence, grounding, evidence, lens, simulation, representation, or action reliance is being claimed; otherwise leave it unused and keep the move on selected structure.

The `@Project` suffix is a local retrieval cue. If the account separately asserts a composite project `U.Work`, identify that Work and how the current selection, decision or description concerns it. The suffix supplies neither identity nor that relation; the same applies to `ArchitectureStructureKindTriage@Project`.

Stop when the organization is established as required for that use and the distinctions you kept (§1) support the conclusion, or identify the grounds still needed. Develop a neighboring description, view, publication, extraction, comparison or other claim only when the receiving task needs it.

What goes wrong if A.22 is missed: the practitioner reasons from the visible diagram, source publication, source-use record, lens output, generated representation, project record, or architecture description instead of asking which organization is selected and what loss or reliance boundary matters for action.

A practitioner can choose the relations a conclusion or action depends on, explain which arrangements can be treated alike for that use and identify the resulting structure. Use a `StructureUseReturnCondition` when a later use needs a distinction left out of its description.

Not this pattern when the question under repair is grounded architecture adequacy, architecture structural-view adequacy, or mathematical-lens use. Use `C.30`, `C.30.ASV`, or `C.29` respectively. For any other claim, use the pattern that defines or tests that claim and keep A.22 only to the selected-structure portion.

For unresolved wording: when the wording still may name a structure, a structure description, an architecture description, a view, a publication form, or another claim, use `C.30.P` or `C.30.STRAT` first as triggered. Apply A.22 only after the selected-structure claim or structure-view portion is recoverable.

### A.22:2 - Problem

A dependency recurs across cases. A description of a method may hide it. A model that compresses a trace may preserve one relation and lose another. An architect may need the organization of a holon before describing its architecture.

How can we identify that organization as an `EntityOfConcern` across domain ontologies, notations and mathematical formalisms? Which changes affect it, and which affect only our evidence, the way we recovered it, a view or its publication? Use §4.7 to separate the claims.

### A.22:3 - Forces

| Force | Tension |
| --- | --- |
| First-principles structure EntityOfConcern vs ontology inflation | FPF needs a reusable selected-structure EntityOfConcern for organizations that expose relations, applied constraints, invariants, variation classes, preserved arrangement, and lost arrangement, but adding one such EntityOfConcern can accidentally invite many false root kinds. |
| Useful compression vs structure-use return | Structure makes work easier by compressing cases, but a `StructureUseReturnCondition` is needed when compression, extraction, coarsening, source-description reuse, base-dependence reuse, grounding reuse, evidence reuse, lens reuse, simulation reuse, or representation reuse hides a distinction needed for the conclusion or action. |
| Description and view usability vs structure confusion | Descriptions and views make structure inspectable, but a useful view can be mistaken for the structure itself. |
| Mathematical-lens application vs mathematical overread | C.29 lens output is usable within its declared mapping, preserved structure, lost structure, and stop condition; any evidence, causal, assurance, or decision claim uses its predicate and result. |
| Architecture dependency vs architecture takeover | Architecture uses selected structure through `C.30`; A.22 does not import architecture as its parent or make every structure an architecture. |
| Plain engineering speech vs Tech recovery | Words such as structure, graph, architecture, module, function, interface, pattern, block, layer, level, tier, stack, expert, cache, router, and gate can remain in Plain prose, but a claim that depends on their precise meaning needs recoverable Tech fields and pattern applications. Use `C.30.STRAT` when a source label leaves the selected-structure claim ambiguous. |

### A.22:4 - Solution

Select `U.Structure` as the A.22 ontic head: a dependent, non-agentive organization selected from independently identified constituents and obtaining relation occurrences under applied constraints for one named use frame.

The constituents keep their identities and kinds. Every selected relation occurrence must already satisfy its defining predicate and retain identity under that predicate's occurrence rule. A system or practitioner selects their organization; A.22 supplies the identity and boundary rule for that selected organization.

The applied constraints are the constraint claims used in the selection judgment, not the identity of the document, table, rule card, or constraint episteme that carries them. A usable frame states the question, admissible conclusion or action, and stop or return condition. A generic phrase such as “current use” or “appropriate structure” is not a use frame. Any optional explanatory overread follows F.19:4's plausible-reader test and remains outside structure identity.

For identity, use the four discriminators below. For the work of selecting, establish its own grounds (§4.1). A durable result episteme, operation binding, direct participation relation or decision keeps its own identity.

If you start with a diagram, graph, table, model or publication, take something the question asks you to establish. Follow a participant, condition or result it mentions back to a connection the answer depends on (§1). Use the legend and any applicable construction rule or source description to identify the participants and what would make the connection true. Trace it back to the design, installation or work concerned. For a supply arrow, for example, check what leaves one participant and what reaches the other. Could the same arrow under these conventions represent a plan even if nothing arrived? If both readings fit, ask the author which was intended when that matters. Make the distinction available to anyone who needs it to read the diagram. To establish actual delivery, seek a receipt or an observation at the receiving end. Leave each question open where its own evidence runs out. Use C.2.1 for a description, E.17.0 for view membership, the relevant publication or source-use pattern for those claims, and C.29 for unresolved mathematical representation, transfer or reliance. Test the relations themselves under their own predicates.

#### A.22:4.1 - Base `U.Structure` Identity and Selection

First determine which organization would answer the question in §1. For example, a venue must offer one room for a rehearsal of 70 people who need to work together. Its two rooms have 120 usable places in total. A division of 80 and 40 places and a division of 60 and 60 give the same total but different answers even when both rooms are free. Trace which places belong to which room. The usable capacity of an identified available room can settle the offer without a seat-by-seat drawing. For an order for the total number of usable places across both rooms, the certified total alone can suffice. The change in what the model must distinguish comes from the use of the answer.

For the organization selected for that use, recover four identity discriminators:

```text
StructureIdentity(S) = <
  independently identified constituents,
  selected obtaining relation occurrences,
  constraints as applied,
  one named selection-use frame
>
```

Base `U.Structure` identity has no ambient context field. A bounded-context label, `U.ContextSlice`, `U.ClaimScope`, project record, description, view, graph, table, or publication is not automatically an additional discriminator. If a scope is referenced by an applied constraint, that constraint contributes through the third discriminator. If a model-use structure is independently selected as a constituent of another structure, it contributes through the first discriminator.

The first discriminator is a plurality, not a graph node set created by notation. A separately useful C.13 collection may designate the same constituents, but collection membership neither proves parthood nor replaces their identities. The second discriminator contains the relation occurrences chosen for this organization; a relation name, edge label, tuple position, or adjacency row is insufficient. The third contains the semantic constraints applied; changing only the rationale, formatting, or publication of an unchanged constraint claim does not change this discriminator. The fourth names the use question, admissible conclusion or action, and stop or return condition.

Two references resolve to the same `U.Structure` when all four discriminators resolve to the same values. A changed designator, selecting system, method, work occurrence, result episteme, description, graph, representation language, view, or publication leaves the structure unchanged when the four discriminators remain unchanged. Replacing a constituent, a selected relation occurrence, an applied constraint, or the named use frame can identify another structure.

If a relation occurrence may have been reidentified, apply its relation pattern before reapplying A.22. A change to an explanatory guard alone does not change identity. If its content changes an applied constraint or a frame value, compare that existing discriminator.

If no current predicate definition, applicability condition, or occurrence rule can identify the required constituent or test the obtaining-relation claim for this use, stop at the description or representation and return `missing-governor`. If the governor exists and the available case basis is sufficient to apply its positive test but that test fails, return `factually unsupported`; if a fact needed to decide the test is unavailable, return `missing-information`.

State a negative only when an applicable non-obtaining criterion or complete closure basis and satisfying facts establish it. If the constraints or named use frame are absent, name that gap: the material may show an arrangement, but it does not yet support the claimed selected `U.Structure`.

For asserted dated selection Work, first establish the A.13 core: the performing System, local agential-role kind and membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits the performance with its enacted Method and extent; F.6 applies afterward only for assignment-bound attribution. Establish any direct participation or A.6.1 operation binding needed by the receiving claim separately.

The following two records are recovery aids, not new ontic kinds. In `SelectedStructureBasis`, the selected structure, constituents, selected obtaining relations, applied constraints, and use frame state identity; the preserved/lost and action/stop rows state the use-return boundary rather than adding identity fields. For `preservedStructure` and the corresponding loss field, identify the parts, relations or constraints you need and show how to recover them, or where recovery fails. If the question concerns a grouping, check which members belong together. For a decision to use them together, also check the conditions for joint use at the required time. Where a form asks for the admissible action, state what the recipient can conclude if that is the entire use. When action is also at issue, specify what that conclusion permits the recipient to do.

```text
SelectedStructureBasis:
  selectedStructureRef:
  constituentRefs:
  selectedObtainingRelationOccurrenceRefs:
  appliedConstraintClaimRefs:
  namedSelectionUseFrame:
  preservedStructure:
  lostHiddenOrExcludedStructure:
  admissibleAction:
  stopOrNonAdmissibleUse: stop or return condition
  groundedNonAdmissibleUse?:

StructureSelectionUse:
  selectingSystemRef:
  selectionMethodRef:
  selectionWorkRef:
  directParticipationOrOperationBindingRefs?, when the receiving claim needs them:
  selectedStructureRef:
  selectionResultEpistemeRef?, when the judgment must persist:
  selectionDecisionRef?, when an accountable choice is current:
```

`StructureSelectionUse` records how the system performed the selection and reached the judgment. Enter the system, work, method, result episteme or decision in `SelectedStructureBasis` only if it independently figures in one of the four discriminators. For example, a team choosing which supply relations to study might itself be a supplier in one of them.

A `U.ClaimScope`, effective reference scheme, or model-use structure that merely qualifies a claim about either record does not enter base identity. A scope referenced by an applied constraint or a model-use structure selected as a constituent enters only through that already declared discriminator. `stopOrReturnCondition` is another name for `stopOrNonAdmissibleUse`, not an independently filled value.

A.22 structure-aspect names such as functional, mereological, modular, transformation-flow, control, semantic, causal, dynamical, algebraic, topological, geometric, or coarse-grained remain cues for which relations and constraints to recover. They do not identify a structure without the four discriminators. C.30.ASV `ArchitectureStructureKindRef` values remain architecture-local classifiers; a matching label does not imply identity.

#### A.22:4.1a - Auxiliary boundary

Use description, publication, source-use, evidence, work, gate, decision, release, architecture-description, and mathematical-lens patterns when those claims are being made. The A.22 application contains the selected-structure portion and any structure-use return condition required by §4.5; use each neighboring pattern only for the definition or test it contributes. A publication, diagram, graph, table, dashboard, file, model card, generated representation, or lens output may make a structural description or view available; it does not become the selected structure or supply neighboring claim authority by appearance.

#### A.22:4.1b - Constraint-governed unfolding structure

Use `A.22.CGUS` when the question is whether a particular continuation is available, whether any can work, or what the complete set is. Use the conditions and extent required by that question. Use its formal branch when the named use depends on the identity or CGUS membership of the selected organization. Then identify one A.22 structure with several locally declared loci whose bindings identify the independently selected constituents for the unfolding question; its selected obtaining relation occurrences and applied constraint claims must define at least two potential continuations across allowed cases. The loci are not free-standing A.6.5 slots. A separate case- and time-indexed result may enable zero, one, or several candidates. This specialization remains `U.Structure`; a Method, plan, Work or present-case continuation result is a separate object.

A route card, table, graph, README entry, narrative, slide, or happy-path example may describe or demonstrate the unfolding structure, but it is not the structure itself.

#### A.22:4.1c - Bounded And Cross-Context Model-Use Structure Specializations

`BoundedModelUseStructure` is a `U.Structure` selected over one model episteme, admitted model-use holons, the obtaining model-applicability, actual model-use, and model-expression-coherence occurrences defined and tested by A.1.1, applied constraint claims used by the selection judgment, and one named bounded-model-use frame. Its A.22 identity uses exactly those constituents, selected occurrences, constraint claims, and frame.

A claim scope, membership outcome, boundary display, or carrier is not an applied constraint by itself; a constraint claim may instead state a proposition about that scope or its A.2.6 membership predicate. No boundary crossing participates in that identity.

Continuity across model editions additionally requires the C.2.1 episteme-edition relation and declared A.1.1 continuity rule. `BoundedModelUseStructure` is not a holon, description, view, or endpoint manufactured by a later crossing.

`CrossContextRelationStructure` is a conditional specialization of a different already identified `U.Structure`. Membership requires obtaining crossing occurrences that satisfy independently defined predicates, selected among several bounded model-use structures, applied constraints, and one named crossing-analysis use, with all four A.22 base discriminators established.

Until a compatible crossing predicate and current facts establish those occurrences, a Context Map can describe only a proposed crossing organization and no positive `CrossContextRelationStructure` member is asserted. The selecting system and its work remain separate. Sharing a participant does not merge structures, and overlap does not prove parthood.

`CrossContextRelationStructure` is a provisional A.22-local designator for this conditional membership rule.

DDD `Context Mapping` names a repeatable way of constructing a Context Map; a `U.Method` claim uses A.3.1. When a mapping plan is needed, use A.15.2. An asserted dated mapping Work uses the complete admission grounds in §4.1; assignment-bound attribution additionally uses F.6.

C.2.1 identifies the resulting Context Map episteme independently. While crossing occurrences or the four structure discriminators are missing, its EntityOfConcern is the proposed or described organization. Once both are established, an episteme may designate the selected structure. It is additionally a `U.View` only when E.17.0 establishes `EpistemeViewpointConformanceRelation(E, P)`. Use C.29 for an unresolved mathematical correspondence or transfer question, and E.17/E.24.PUB for rendering or publication. These conditions preserve the source terms without merging the mapping, its product and the described organization.

#### A.22:4.1d - Transformation-flow structure network profile

Use `E.18.NET` when one engineering use selects two or more independently identified transformation-flow structures, or nested networks of them, together with obtaining relations across their boundaries. Apply the four A.22 discriminators: the TFS or nested-network members are the constituents; the cross-member relation occurrences satisfy their defining predicates and identity rules; the applied endpoint, boundary-exposure, and acyclic direct-member constraints are selected under E.18.NET; and the named network-use frame states the practical question, admissible conclusion or action, and stop or return condition.

Any optional explanatory overread follows F.19:4 and remains outside structure identity. The return condition reopens selection when a member, relation, constraint, or use-frame value changes and is not a fifth identity discriminator. The result is one dependent, non-agentive `U.Structure` specialization. E.18.NET defines the network's detailed identity, reference, recursion, local-state, and conformance rules; A.22 does not copy those fields.

Use the first discriminator to record structure constituents. Introduce a separately re-identifiable world-side membership relation only when a receiving use needs it and can supply its participants, obtaining predicate, and identity rule.

#### A.22:4.9 - Resolve a reference to one selected structure

Use `SelectedStructureReference` when a description, view, transformation account, or architecture claim must refer to the same selected structure. It is a bounded C.3 kind of reference values and an A.6.5 `RefKind` for this use, not another durable public U-kind. Its target range is the `U.Structure` individuals identified in :4.1.

A candidate reference value is interpreted as `<R, d>`: one effective reference scheme and one designation value identified under that scheme. R supplies designation equality and the resolution Method. Designation d includes every registry snapshot/version, temporal qualifier or other input that selects its target under R. A time of inspection or freshness observation that does not select the target remains an evaluation condition. Successful resolutions of one fixed <R,d> must identify the same S; using a lookup basis that selects another target requires an explicit change to d or R.

The reference value remains the same when both components remain the same under those rules. Different reference values can resolve to the same structure; identical printed tokens under different schemes need not. A carrier, description episteme, diagram, or the structure itself is outside this reference-value domain.

The membership criterion requires R to resolve d to exactly one independently identified structure S with all four :4.1 discriminators. The receiving use fixes the declaration edition and C.3.2 judgment slice with explicit versions and a temporal selector. It evaluates resolution using the target-selecting pins already fixed in d under R; a time-independent resolution states that condition. A new assessment can leave the same reference unresolved when its fixed resolution grounds are unavailable, without selecting another target.

For an admissible reference candidate, established unique resolution to S satisfies the criterion; a completed resolution to no target, several targets, or an object outside the target range fails it. If missing resolution data or an uncertain target still leave the criterion unsettled, the judgement is unknown. An uninterpretable candidate or an inapplicable slice is not-applicable under C.3.2.

If unique resolution is unestablished, you cannot rely on this reference to identify the structure. No negative claim about a purported structure follows. For an answer that can stand without that identification, check the alternatives under §1 on their own grounds. The kind continues while this candidate interpretation and membership distinction remain unchanged.

A returned document can help recover S, but the reader must recover the structure it describes rather than use the document as S. Resolve the four discriminators before testing any additional receiving condition, such as model-use or transformation-flow specialization. Reference membership establishes neither that specialization nor a description, viewpoint, architecture, or reliance relation. A proposal lacking established structure identity remains proposal content under C.2.1.

Retargeting explicitly selects a new <R,d> by changing R or a target-selecting component of d, then repeats resolution and the affected receiving tests. A path whose current content describes a different organization cannot replace S. Preserve the earlier target and dependent conclusions; reopen only uses whose target or required basis changed. A changed carrier or notation can preserve both reference and target when R retains their meanings.

For example, two drawings can designate one pump-flow structure with the same constituents, obtaining connections, applied constraints and use frame. They may use different reference values while resolving to that same S. A new drawing that proposes a replacement connection is proposal content until its required structure basis is established; retaining the old file path does not retarget the earlier reference or make the proposed connection obtain. For a registry reference with d=(CoolingFlow, registry@v1, t1), choosing the same printed path under registry@v2 and t2 changes d and requires explicit selection of that new reference. If the v1 snapshot becomes unavailable, the earlier reference remains the same and its resolution judgment becomes unknown; v2 does not supply a replacement target for it.

#### A.22:4.2 - Structure claim reliance relation selection


When a structure claim relies on something beyond the selected structure, identify the reliance relation and apply the definition or test that supplies its participants and conditions. Use that definition for the relation's required fields and use limits.

| Reliance relation kind | What is named | Definition or test to apply |
| --- | --- | --- |
| Source-description relation | source episteme, source view, publication form or rendering where relevant, described structure or structure claim, source-basis pins or structure-use return condition, admissible use, and any grounded non-admissible use | `A.7` when nearby objects need distinguishing; `C.2.1` and `E.10.D2` for the episteme and describing use; `E.17.0` for claimed view membership; `A.6.3` for a source-to-receiving construction; `E.17` for a source-backed reader face; `E.24.PUB` and local rules for publication |
| Base-dependence or basedness | dependent and base, named direct predicate, and an optional C.2.1 assertion episteme; scope, time and evidence only when the relation or receiving use needs them; admissible use and any needed return condition | `A.6.6` for direct-relation recovery and optional assertion content; the subject-specific relation pattern supplies participant meanings, applicability, obtaining predicate and any needed occurrence identity |
| EntityOfConcern or empirical grounding | claim-bearing episteme, its EntityOfConcern, and effective ReferenceScheme; when empirical grounding is claimed, the grounding holon, covered claim subgraph, and obtaining C.2.1 `EpistemeEmpiricalGroundingRelation`; claim scope, optional model-use structure, describing-use viewpoint, reference plane, and observation or witness condition only when current | `C.2.1`, `A.2.6`, `A.1.1`, `E.17.0`, `A.6.4`, `A.6.3.RT`, and `A.6.6` only for a separate base-dependence claim |
| Evidence or witness reliance | the evidence-use relation and target claim; provenance, witness publication or observation record, time and currentness when the receiving use needs them; if an evidence graph is current, its graph path remains a mathematical or provenance expression rather than an action route | `A.2.4` for evidence-use classification; `A.10` when provenance or bounded reliance must remain recoverable; `G.6` when a citable evidence-provenance path is needed |
| Mathematical-lens reliance | the mathematical object and its correspondence to the named subject, how the relevant constituents, relations and operations are represented, what you can infer or do in the subject from the result and what the representation loses, and the use and stop conditions needed by the receiving claim; when C.29 is applied, retain its result and any output reference required by the receiving use | `C.29` when mathematical representation choice, transfer, or reliance remains unresolved; `C.26` only when a residual contextual-model obstruction calls for its quantum-like lens; `F.9` only for separately needed cross-context semantic correspondence; the named mathematical-lens pattern for its claims |
| Simulation, generated representation, model, or extracted trace | source episteme and publication when source availability matters, representation or extraction method, validation boundary, which participants, connections and constraints you can recover from the result and which distinctions it omits or obscures, and any structure-use return condition required by §4.5 | `C.29` when a mathematical representation-choice, transfer, or reliance question remains unresolved; `E.10.D2` and `E.17.0` for description and view claims; `E.17` and `E.24.PUB` for publication; `C.2.1` only for episteme identity or a claimed empirical-grounding relation; `A.10` for evidence; or the pattern that defines or tests the simulation, extraction, or validation claim |

If the required reliance relation remains unestablished, retain the usable source description or recognition cue with that limit. Do not create a generic reliance record to make the claim look resolved.

`U.Structure` does not carry description, representation, extraction, mathematical-lens, simulation, or generic reliance state as an internal structure field. Those are source-description, source-use, base-dependence, evidence, lens, extraction, simulation, or publication relations about a structure. `PublicationRef` is not an admissible substitute for the source episteme, source view, evidence relation, direct-relation assertion, or lens output.

#### A.22:4.3 - Structural descriptions and views

Structural descriptions use C.2.1 episteme identity; claimed view membership uses E.17.0. Every record whose name ends in `Description@Context` here designates an existing `U.Episteme`: C.2.1 supplies its identity and E.10.D2 constrains its describing use. Every record whose name ends in `View@Context` remains that same episteme and has `U.View` membership only when the E.17.0 conformance test to a viewpoint episteme passes. A.6.3 supplies only an optional source-to-receiving construction. The `@Context` suffix is a local retrieval convention; it does not add a context object or identity field.

In the description and view forms below, `admissibleUse` states the use and its limits. `nonAdmissibleUse?`, also named `groundedNonAdmissibleUse?`, carries one optional explanatory guard under F.19:4's plausible-reader test; the two names do not introduce separate fields.

```text
StructuralDescription@Context ::= {
  descriptionId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  structureRefs: FinSet(SelectedStructureReference),
  structureClaimRelianceRefs?: FinSet(EvidenceRelationRef | EvidenceProvenanceRelationRef | MathLensUseOutputRef | StructureUseReturnConditionRef | U.EpistemeRef),
  describingEpistemeRef,
  admissibleUse,
  nonAdmissibleUse?
}

StructuralView@Context ::= {
  viewId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  structureRefs: FinSet(SelectedStructureReference),
  structuralAspectDescriptionRefs?,
  selectedRelationsOrOperations,
  hiddenOrLostStructure,
  admissibleUse,
  nonAdmissibleUse?
}
```

The EntityOfConcern and effective scheme identify the episteme with its claim content under C.2.1. `selectedViewpointRef`, when present, records that this named describing use selects viewpoint P; it does not establish conformance or `U.View` membership.

`selectedModelUseStructureRef`, when present, resolves one independently selected `BoundedModelUseStructure` used by the receiving assertion or calculation; it is neither episteme identity nor another viewpoint field.

When reliance is on a named claim, `U.EpistemeRef` resolves the C.2.1 claim-bearing episteme; a PatternID normally locates the definition, constraint, or test it uses, and a ClaimGraph is added only when that identity changes the use.

#### A.22:4.3a - Orientation belongs to a representation of a named structure

Use *vertical*, *horizontal*, *above*, *below*, or *at the same level* as structural shorthand only when the reader can recover **which object's structure is represented, which relation is shown, and how the drawing or ordering convention represents it**. These words can make an explanation easier to follow. Their useful content comes from the named structure and convention.

For example, a diagram of a Method's composition may place encompassing Methods above their constituents and draw each established `methodPartOf` connection upward. A diagram of result use may point from a supplying Method on the left to a receiving Method on the right. State which result the receiving Method uses and under what conditions. For an actual run, trace who produced that result and who used it. The horizontal arrow establishes no parthood. Rotating either diagram changes its orientation, not those relations. Conversely, two boxes at the same height need not denote peers, independent participants, objects of one kind, or simultaneous work.

Recover the relation before choosing an axis:

| Represented subject and question | What gives the orientation meaning |
| --- | --- |
| A System or Method and its constituents | The whole–part relation and its independently established participants; nesting or height alone supplies neither. |
| Kinds, concepts, or Methods ordered by generality | The declared classification, inclusion, subsumption, or refinement relation and its direction. This is a different structure from composition. |
| Actions, result uses, or possible continuations | The named order, dependency, guard, overlap, or return relation. Several relation kinds may require different arrow labels in one picture. |
| Systems, resources, or performed work in space | Their placement, adjacency, or spatial relation in the stated reference frame. Literal vertical and horizontal directions remain spatial claims about these participants. |

A holon can participate in several structures, each with its relevant relations and constraints. A family of holons drawn as a hierarchy need not be one tree. Calling a representation a *lattice* requires the mathematical claim used: a specified order, the requisite meets and joins, and a justified correspondence to the represented subject. Use C.29 when a mathematical representation-choice, transfer, or reliance question remains unresolved. A branching picture or the presence of several encompassing wholes establishes none of these properties.

For a first explanation, a sentence such as “in this diagram of Method composition, upward arrows connect a constituent to its encompassing Method” is sufficient when the relations are already clear. Add a separate structure, view, or mathematical account only when the intended use needs it. C.30.ASV:4.5a develops the selection of structures for Methods; C.30.STRAT recovers an unresolved architecture label.

#### A.22:4.4 - Extracted and transformed structural views

Recover the extraction or transformation basis when a view of structure is obtained from a corpus, trace, model, simulation, or generated representation, through a mathematical lens or coarsening pass, or within an observer or budget boundary, and may hide distinctions. To fill the preservation and loss fields, follow one relation from its participants in the source through each grouping or omission. Try working back from the result. For example, combining two stages into one box can leave both incoming connections visible while hiding which stage receives each input. Try exchanging the two destinations and check whether both arrangements are possible under the source constraints. To rely on the shorter account, show why every permitted arrangement it represents supports the intended inference. To check coverage, start independently of the extracted view. Trace the contributions the question covers back to their possible sources (§1). Establish which relations there would reach the source record and which the extraction would retain. If a relevant relation could escape either step, test whether its presence would change the conclusion. Limit the claim where the answer remains open (see the code analysis in §4.8).

```text
ExtractedStructuralView@Context ::= {
  extractedViewId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  sourceCorpusOrTraceRefs,
  structureRefs: FinSet(SelectedStructureReference),
  extractionDescriptionRef,
  preservedStructure,
  lostStructure,
  validationBoundary,
  structureUseReturnCondition?,
  admissibleUse,
  nonAdmissibleUse?
}

StructureExtractionDescription@Context ::= {
  extractionDescriptionId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  sourceInputKind,
  lensOrMethodRef,
  budgetOrObserverBoundary?,
  preservedStructureKinds,
  lostStructureKinds,
  validationBoundary,
  structureUseReturnCondition?,
  admissibleUse,
  nonAdmissibleUse?
}

StructuralAspectDescription@Context ::= {
  aspectDescriptionId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  aspectKindRef,
  structureRefs: FinSet(SelectedStructureReference),
  structureClaimRelianceRefs?: FinSet(EvidenceRelationRef | EvidenceProvenanceRelationRef | MathLensUseOutputRef | StructureUseReturnConditionRef | U.EpistemeRef),
  admissibleUse,
  nonAdmissibleUse?
}

StructuralCoarseningDescription@Context ::= {
  coarseningDescriptionId,
  entityOfConcernRef,
  effectiveReferenceScheme,
  selectedViewpointRef?,
  selectedModelUseStructureRef?,
  sourceStructureRefs: FinSet(SelectedStructureReference),
  resultStructureRefs: FinSet(SelectedStructureReference),
  preservedUnder,
  brokenBy,
  lostStructure,
  structureUseReturnCondition?,
  admissibleUse,
  nonAdmissibleUse?
}
```

#### A.22:4.5 - Structure-use return

Can two arrangements that the shorter account shows alike require different conclusions? For one suitable action, take all arrangements the recipient still cannot distinguish at the choice (§1). Which action, if any, works throughout? If each action fails somewhere, trace one such failure for each option. If an arrangement permits no suitable action, more detail can reveal that obstacle but cannot supply the missing action. If each arrangement does permit one, look for information that can separate some of the conflicting arrangements in time and repeat the test on the groups it leaves (A.21 §4.6). A `StructureUseReturnCondition` names the hidden distinction, the use that needs it and when to recover it. Stop with the shorter account if it suffices. Otherwise trace the difference back through the steps that produced the account (§4.4). Recover the last source that still distinguishes the arrangements, or look for independent evidence of the connection in question (§4).

**Who can change the way the work is judged?** Follow the result into the recipient’s work to find what would let them proceed. Read any acceptance clause separately. Trace the rule for judging the work to its grounds and check how the test applies it. Try a result that would pass, close to a limit if there is one. Establish what that would settle about acceptance and what the recipient could still be unable to do. Before counting on such a result, check whether the work can produce it. If no attainable result passes, trace the conflict to the rule or the means of meeting it. Trace the expected answer back to its source. If it is a prediction, establish what agreement with it would show. Follow the work to the observation used in that test. Where the two paths share a source, could one mistake change the expected and observed answers together and leave them in agreement? Return to the [applicable constraint and the actual result](48-a-20---constraint-validity-for-transformation-steps.md#a2043---constraint-families-and-outcome-rules). If the difference is in the original material, who could read it without relying on that source? If it never reached the material, who could still observe the effect in use? A shared influence can also be exposed by [changing how it affects one of the observations](../../dpfs/rmp/33-rmp-12---design-studies-that-can-challenge-one-another.md#rmp1242---choose-what-to-share-and-what-to-change).

**To change views**, keep the work and the particular result fixed as you go from performers to methods and back (E.18.NET §4.7). Trace the judgement to the result received, the result to the test run, and the test to the rule and the means built to apply it. Use instructions and records to identify who chose the rule, built the means, ran the test, received the result and judged it. At each step distinguish performing the work from choosing how it was to be done. Follow the judgement forward to see who acted on it. At which point could a different choice have been made (A.3.1.MR §4.2.1)? Establish separately who has the means and authority to change it now.

For example, the same report can come from a service that builds tests from a description of the expected behaviour or one that runs tests supplied ready-made. If the program under test supplied its own expected answer, agreement can hide the fault. To revise the test, a developer may need access to the builder even when the service can repeat every run.

#### A.22:4.6 - Relation to architecture
`StructuralAspectDescription@Context` describes one selected structural aspect under A.22. It is not an `ArchitectureStructureKindRef` by itself. `ArchitectureStructuralView@Context` is a C.30.ASV view over the architecture claim or selected architecture-relevant structures. An asserted architecture relation is an independently obtaining C.30 `ArchitectureRelation` between a holon and a selected structure.

A.22 identifies the selected organization. C.30 tests the `ArchitectureRelation` between it and one holon. C.30.ASV tests an architecture structural view. Apply the relevant C.30 subpattern for description and adequacy. A reference in an architecture description establishes neither the relation nor view conformance.

#### A.22:4.7 - Boundary and repair table

| Tempting collapse | A.22 repair |
| --- | --- |
| A reliance relation is taken for the structure. | Identify the structure by §4.1. Establish any claim about source description, source use, base dependence, grounding, evidence, lens use, simulation, extraction or representation separately under its own test. |
| A diagram, graph, table, dashboard or publication is taken for the structure. | Use the legend or construction rule to identify the connection being claimed. Check it in the subject concerned (§4). Recover the description or view and, where relevant, its publication occurrence, form or carrier. Test reliance as above. |
| A transformation-flow graph expression is the structure in every sense. | Use `E.18` for one selected TFS and its internal paths, crossings, and valuations; use `E.18.NET` for a selected network of independently identified TFS members and cross-member relations; use `E.18.2` for the graph expression and `C.29` only when a mathematical representation-choice, transfer, or reliance question remains unresolved. A.22 supplies only the selected-structure identity, and `C.30.TFS-REL` defines and tests the architecture-to-transformation-flow relation claim. |
| A mathematical lens output is the structure. | Use `C.29` for lens-use result and admissibility, and cite `MathLensUseOutputRef` when the receiving use needs that reference. Show how to read the needed relation back from that result, what it leaves open and where to stop (§4.4). |
| A structure is cited as sufficient basis for evidence reliance, assurance, safety, causality, or gate passage. | Use `A.10` for claim-bound evidence reliance, `G.6` when a citable evidence-provenance path is needed, `B.3` for a named assurance claim, the safety pattern for safety, `C.28` for causal use, `A.20` for internal-constraint validity, and `A.21` for a gate decision. |
| A structure is a decision or work record. | Use `C.11` or the project-side decision pattern for the decision, `A.15` for the work-family object, and `C.2.1` for an episteme describing it. `A.20` or `A.21` applies only when an internal-constraint result or gate decision is at issue. |
| Architecture is treated as identical to a selected structure. | Use `C.30` to test the `ArchitectureRelation` between the holon and selected structure. Recover the architecture claim and any description or view separately. |
| Function, module, interface, platform, layer, stack, block, expert, cache, router, or gate becomes a root kind by appearing in structure prose. | Use `C.30.STRAT` for an ambiguous source label, then the definition or test required by the recovered claim: `A.6.F` for function, `A.6.M` for a module-interface relation, `A.6.0` for a signature, `A.6.5` for relation slots, `A.6.B` for boundary norms, `A.6.C` for contract unpacking, `A.6.P:4.11a` for service or access wording, `E.18` for transformation-flow structure, or `C.30.ASV` for an architecture structural view. Apply any other pattern only for the claim it defines or tests. |

#### A.22:4.8 - Worked slices

**Maintenance-isolation structure selection.** In this constructed case, a planner chooses which relations matter for planning pump-skid isolation. Under the project’s independently tested installation predicates, Motor_12 drives Pump_37, Bus_7 supplies Motor_12, and Valve_In_4 and Valve_Out_4 lie on the inlet and outlet material paths of Pump_37. Assume these are the complete live energy and material paths for this illustration.

```text
named selection use: choose isolation points before Pump_37 maintenance
constituents: independently identified Pump_37, Motor_12, Valve_In_4, Valve_Out_4, and Bus_7
selected obtaining relations: the established drive, supply, inlet-path, and outlet-path occurrences with the participants named above
applied constraints: isolate every live energy and material path to Pump_37; retain only relations relevant to this isolation use
selecting system: MaintenancePlanner_A
selection method: IsolationStructureSelectionMethod
selected structure: Pump37_MaintenanceIsolationStructure
admissible action: prepare the isolation sequence from the selected paths
stop: reopen selection when a constituent, selected occurrence, or isolation constraint changes
```

`Pump37_MaintenanceIsolationStructure` is identified by the constituents, selected obtaining occurrences, applied isolation constraints, and maintenance-isolation use frame. The selection method and any C.2.1 episteme describing the judgment remain separate.

The selected organization directs planning to Bus_7 and both material-path valves; it establishes no completed isolation. If the completeness assumption fails, return to path identification before planning from this selection.

A C.29 graph may represent the same organization, while the predicates of the selected relation occurrences remain its obtaining basis. A visually identical graph with an unestablished connection remains a representation candidate.

**Which connection does the graph show?** A team wants to identify the next stage on the refrigerant path. Use the refrigerator scheme of E.18.2:4.5. Suppose the selected design edition specifies that the compressor discharge feeds the condenser directly. Its graph maps the two design positions to labelled vertices and direct flow to a directed edge. The edge runs from the compressor to the condenser. Here the graph describes the selected transformation-flow structure. It answers which stage follows compression on that path in this design.

In a record of reliance, `relationKind` can therefore be *source-description*. The `relationContribution` is the represented direction and adjacency of these two positions. The identified circuit description supplies the correspondence. A reversal of the arrow with the same legend would misdescribe this connection. A change of circuit or legend requires checking the correspondence again. The graph can retain this answer while the installed device stands idle. To report actual flow on that connection, look for observations or other evidence that establishes its direction and timing on the installed device. A claim about circulation through the whole circuit also needs grounds for the rest of the path. A sample during startup can establish flow then and leave later circulation open.

Other uses of the same drawing can require a different relation. E.18 defines the selected flow structure or crossing, A.6.6 tests base dependence, A.10 traces the grounds of an independently supported evidence claim, and C.29 tests the adequacy of a mathematical representation for the proposed inference. Choose the one the receiving question relies on. Use C.30.TFS-REL for a claim relating an architecture to this flow structure. A work, gate or decision claim draws on its own grounds under A.22:4.7.

**Extracted code structure slice.** A code-agent relation graph or probe JSON reports imports, calls, registry wiring and data-flow links. Trace a reported link to the code edition and the extraction rule. For a declared import, check which name the module imports as written. To establish the target file, resolve the name under the applicable loading rules. For a stage loaded by a registry, check the configuration against the code that loads it. For each reported link the claim relies on, check its type and what it connects. To find omissions, start independently from the sources the question covers. For explicit imports, read the declarations in each module in scope and match them back to the graph. For a claim about runtime calls, check which calls the observation method would capture. To establish a call on one run, look for the caller, target and call event in a trace of that run. A trace covering only part of the run can miss the call. State the coverage of the check and when to return to the code or trace. Limit the extraction claim to the relations and scope checked. For an A.6.3 epistemic-viewing claim, identify source episteme `X` and receiving episteme `Y`, their same EntityOfConcern, and the projected or re-expressed ClaimGraph and ReferenceScheme. Qualify `Y` as a `U.View` only when the applicable E.17.0 viewpoint conformance independently obtains. A claim about the codebase architecture, internal agent belief, assurance or release readiness still needs its evidence and governing predicate.

```text
ExtractedStructuralView@Context:
  sourceCorpusOrTraceRefs: repo snapshot, probe outputs, traces
  preservedStructure: for each explicit import checked here, the graph identifies the declaring module and the name as written. No target file is inferred from that name alone
  lostStructure: unexamined modules and generated code outside the snapshot, unresolved link types, dynamic calls the extraction misses
  validationBoundary: probe coverage and source codebase or publication edition
  structureUseReturnCondition: when an architecture decision, assurance use, or repair depends on a relation not observed by the extraction
```

### A.22:5 - Archetypal Grounding

| Tell-Show-Show row | Grounding |
| --- | --- |
| Tell | Start with what the recipient needs to establish or do. Trace a needed contribution to its source, a part to its whole or a shared constraint to its participants (§1). Could a permitted change leave the description unchanged but alter the answer, action or grounds? Retain the constituents, relations and distinctions needed to justify the result. Establish which relations hold for the subject in question. A diagram can supply grounds for that work when its interpretation and scope support the claim. |
| Show: `U.System` | For planning isolation (§4.8), trace the paths that can supply energy or material to the pump. An omitted live feed bypassing every planned isolation point would change the plan. Restore it and recheck completeness. Planning from those paths leaves actual isolation to be established. |
| Show: `U.Episteme` | For the refrigerator drawing in §4.8 use the legend to recover which stage directly follows the compressor. The direction answers a question about the design. To infer actual circulation you need further evidence. State what the description supplies, any reliance boundary and when to recheck it (§4.5). For the organization of the description itself, trace each represented connection to the design claim it expresses and the convention it depends on. A change of legend can change what the drawing says while the circuit stays the same (§4.8). Test any claimed A.6.6 base dependence separately. |

### A.22:6 - Bias-Annotation

| Bias risk | Mitigation |
| --- | --- |
| Architecture bias | Do not make architecture the parent of all structure. A.22 stays upstream; C.30 carries grounded architecture and selected-structure adequacy. |
| Mathematical-formalism bias | Use C.29 to test the proposed inference and its limits. For instance, follow a directed edge back to a design connection before relying on its direction (§4.8). |
| Diagram bias | A useful diagram or generated relation graph is attractive enough to be mistaken for the structure. Description, specification-use, and publication boundaries stay explicit. |
| Review-only bias | A check returns the supported recognition, conclusion or action needed for the receiving use. Repair a defect when the check exposes one. |

Use the checklist to inspect the selected structure claim and only the neighboring claims made.

### A.22:7 - Conformance Checklist

| ID | Requirement | Failed-check repair |
| --- | --- | --- |
| **CC-A22-1 Base identity.** | The selected `U.Structure` is recoverable from independently identified constituents, selected obtaining relation occurrences, constraints as applied, and one named selection-use frame. | Recover the missing discriminator. If a constituent lacks its defining identity content or a relation lacks its predicate or occurrence rule, stop at that blocker rather than naming a structure from a graph or record. |
| **CC-A22-1a Independent grounding.** | Every constituent and selected relation occurrence keeps its identity; a collection, constraint episteme, graph, table, description, view, or publication neither creates them nor makes a relation obtain. | Apply the constituent and relation patterns first; treat the visible artifact as a C.29 representation or C.2.1 episteme only when that is what is present. |
| **CC-A22-1b Selection work and result separation.** | When dated selection Work is asserted, establish the complete A.13 core and A.15.1 admission in §4.1 and the method-enactment relation. Establish any direct participation or A.6.1 binding relation needed by the receiving claim separately. Any durable result is a separate C.2.1 episteme, and any accountable choice uses its decision predicate and test. | Establish the acting system, method, work and any needed binding, result or decision. If one also figures in the structure, establish that relation separately. |
| **CC-A22-1c Reidentification.** | A changed designator, method, work, result episteme, graph, description, or publication leaves the structure unchanged when all four identity discriminators remain unchanged; a changed discriminator reopens identity. | Compare the four discriminators and apply each selected relation occurrence's identity rule before reapplying A.22. |
| **CC-A22-1d Transformation-flow network profile.** | An E.18.NET value applies all four A.22 discriminators to TFS or nested-network constituents, cross-member relation occurrences satisfying their predicates, the E.18.NET constraints as applied, and one named network-use frame. A constituent row supplies no generic membership occurrence, and A.22 carries no duplicate network fields. | Recover any missing member, relation predicate, or identity rule, then apply E.18.NET. If a separate membership relation is needed, state its participants and apply its predicate rather than inferring it from the constituent list or graph. |
| **CC-A22-2 Non-agentive structure.** | Any claimed action has a recoverable capable actor. Use F.19:4 to test literal or metonymic action wording; apply the relevant proof, decision, warrant, or adaptation predicate when that claim is current. | Recover the actor and action; identify System and Work only when the claim needs their identity. For another claim, use the pattern that defines or tests its result. |
| **CC-A22-3 Structure-claim reliance relation boundary.** | When source-description, source-use, base-dependence, grounding, evidence, lens, simulation, extraction, or representation reliance is claimed, name the relation and the definition or test used for it. | Add the relation kind, definition or test, admissible use, and any validation boundary or stop condition required by that relation or receiving use. Add a structure-use return condition when §4.5 requires it. Test any optional non-admissible use through F.19:4. If no admissible reliance is established, mark the reliance phrase as carrying no admissible reliance. |
| **CC-A22-4 Description and view separation.** | A structural description, structural view, extracted view, diagram, table, graph, dashboard, or publication face is not treated as the structure itself. | Recover any description or view and its publication form or occurrence; resolve any source-description relation or A.6.6 base declaration separately. Name the selected structure separately only if selected organization is being claimed. |
| **CC-A22-5 Describing-use separation.** | Description epistemes keep claim content, EntityOfConcern, and effective scheme under C.2.1. A named describing use may separately select one viewpoint, and a receiving calculation or assertion may separately select one independently identified `BoundedModelUseStructure`. E.17.0 alone supplies the `U.View` conformance test; A.6.3 supplies optional viewing construction. | Remove any compound context field; state only the episteme values and the optional use selections that the current action needs. |
| **CC-A22-6 Structure-use return.** | `StructureUseReturnCondition` is present when hidden selected-structure, source-basis, source-description, evidence, lens, simulation, extraction, or representation distinctions are used for explanation, action, assurance, causal use, legal or regulatory review, comparison, or decision reopening. | Add one structure-use return condition or narrow the record's admissible use so the hidden distinction is not relied on. |
| **CC-A22-7 Non-structure claim kind.** | Evidence, assurance, gate, release, causal, dynamics, measurement, work, decision, publication, bridge, and mathematical-lens claims use the patterns that define or test those claims. | Apply the appropriate test before relying on the further claim. Leave it open if its grounds are missing. Keep the A.22 record limited to selected-structure use. |
| **CC-A22-8 Architecture pattern application.** | Architecture claims use `C.30` and `ArchitectureRelation`; A.22 does not treat architecture as a root kind or define C.30-specific records. | Apply C.30 or a C.30 subpattern and keep A.22 only as the selected-structure EntityOfConcern and structure-claim reliance relation. |
| **CC-A22-9 Plain and Tech recovery.** | Plain structure phrases may remain, but if they carry ontological, evidence, causal, assurance, bridge, gate, work, decision, or admissibility claim, the relevant Tech fields and FPF pattern applications are recoverable. | Add the missing Tech fields or demote the Plain phrase to ordinary recognition wording. |
| **CC-A22-10 Useful action.** | The selected organization and the distinctions retained in its description support the recipient's decision or explanation. A conclusion about an encompassing whole gives the relation or constraint that carries it there. | Restore the information or action required by that use. If the wording cannot support it, use `E.10:17` to name any remaining use as a cue or quotation, identify a blocked transfer, or say that the rewrite is unfinished. |
| **CC-A22-11 CGUS qualification and case use.** | A formal CGUS qualification identifies one A.22 structure by the four discriminators; its local locus bindings, selected relations, and applied constraints define at least two potential continuations. The present-case result, any description, and every stronger neighboring claim are judged separately. | Use `A.22.CGUS`'s ordinary branch to clarify available alternatives and their conditions. Use formal qualification when the named use depends on structure identity or CGUS membership. If case facts are missing, return `unknown` only where the gap prevents deciding the alternative. A known failure of a necessary condition can already exclude it. If only a display is present, keep it as an explanation; send description adequacy and stronger claims to their patterns. |

### A.22:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| **Structure-as-document** | A diagram, table, dashboard, relation graph, or prose section is called the structure. | Recover the publication, form, description or view relation. For a claim about the organization itself, trace the represented connections to their participants and test them (§§4–4.1). |
| **Reliance-interpretation-as-structure** | A trace used as source basis, benchmark, lens output, model, or simulation is treated as the structure. | Name the A.6.6, source-description, evidence, or lens relation and its definition or test; state the validation and stop conditions required by that relation or intended use, and add a structure-use return condition when §4.5 requires it. Use F.19:4 for any optional explanatory guard. |
| **Loss-free extraction** | An extracted or coarsened account hides a loss that changes the receiving use. | Trace a needed connection through extraction (§4.4). Show how it can be recovered or which arrangements the output leaves indistinguishable. State the supported use and any required validation boundary. Add a structure-use return condition under §4.5 or narrow the use so the hidden distinction is not relied on. |
| **Architecture root-kind rebound** | Structure work reintroduces `U.Architecture` or treats architecture as parallel to structure. | Use `ArchitectureRelation` and C.30; keep A.22 as the upstream selected-structure EntityOfConcern. |
| **Lens ontology import** | A mathematical lens output becomes the imported ontology. | Apply C.29. Cite the result, show what it establishes about the arrangement and specify which further inference would need an omitted distinction or other grounds (§4.4). |
| **Sterile precision rewrite** | The text removes overread but no longer tells the practitioner what to do. | Try the recipient’s task using just the revised account. Where a needed connection has disappeared, show how to establish it and what it permits the recipient to conclude or do (§§1, 4.5). |

### A.22:9 - Consequences

| Benefit | Cost or trade-off |
| --- | --- |
| FPF gains a reusable selected-structure EntityOfConcern without minting architecture, module, interface, platform, or graph as root kinds. | A conforming use recovers the four structure-identity discriminators, including the question, admissible conclusion or action and stop or return condition in the named use frame. Extraction, coarsening and reliance claims also retain the preservation, loss, validation and structure-use return information required by their receiving use. |
| A reader can tell which connections a view supports, what other arrangements it still allows and when those alternatives matter for action (§§4.3–4.5). | Trace the claim through the view to its grounds. A change of drawing, publication or source can leave the organization intact. |
| Structure claims can rely on C.29 mathematical-lens results or E.18 transformation-flow structures through separately established relations, without treating them as the general structure ontology. | FPF pattern applications are named when evidence, assurance, causal-use, gate, work, or decision claims are being made. |
| Architecture work can start from selected structure through C.30 instead of forcing architecture to be either a document or a module diagram. | Architecture-specific conformance stays outside A.22, so practitioners can require one extra C.30 application when the architecture claim or durable architecture-description use is being made. |

### A.22:10 - Rationale

FPF needs one general selected-structure kind because many useful claims depend on organization before they depend on an architecture, mathematical, measurement, or publication pattern. The selected structure is dependent and non-agentive. Claims about it are carried by separate epistemes and views: it can be described, sourced, compared, coarsened, extracted, or used by architecture.

A practitioner can state the four identity values and stop when they answer the receiving question. `StructureQuestionCard@Project` is one optional aid. Heavier describing-use viewpoint selection, independently selected model-use structure, A.6.6 base-dependence, extraction, lens, evidence, and structure-use return records are used only when the next use would otherwise hide loss, source-basis dependence, or a non-structure claim kind.

C.30 defines the `ArchitectureRelation` between one holon and one selected A.22 structure. An architecture claim states whether that relation obtains, or describes candidate or expected structure. Architecture descriptions and views are epistemes; publication makes them available. A.22 supplies the selected structure and its identity basis.

### A.22:11 - SoTA-Echoing

| Practice or source anchor | FPF adoption | Action consequence | Boundary |
| --- | --- | --- | --- |
| FPF `C.2.1` and `E.10.D2` description discipline, `E.17.0` view membership, `A.6.3` construction, and `E.17`/`E.24.PUB` publication discipline | FPF separates EntityOfConcern, effective reference scheme, viewpoint, grounding holon, view, publication, rendering, and carrier. | A.22 structural descriptions and views reuse those relations rather than inventing a local display ontology or mandatory context field. | A description or view does not become the selected structure and supplies no evidence, assurance, gate, or decision authority by form. |
| Evans, [Context Mapping with an AI-based Component](https://www.domainlanguage.com/articles/context-mapping-an-ai-based-component/), 2026 | The cited DDD case motivates distinguishing model-use boundaries and their relationships from the Context Map used to inspect them; the FPF identities are an adaptation. | A.22 admits the `BoundedModelUseStructure` membership condition and the conditional `CrossContextRelationStructure` membership condition; the latter has no positive member until independently defined crossing occurrences and all four base discriminators exist. A mapping Method and any dated Work use their admission grounds; the product is a C.2.1 episteme concerning a proposed organization until a structure can be designated; it becomes `U.View` only under E.17.0 conformance. | The DDD terms do not turn a system part, method, proposal, structure, view, and diagram into one object. |
| C.29 mathematical-lens discipline | Use the correspondence test in C.29 §4.1 to establish which inferences the representation supports. | Cite the C.29 result. Identify the relation in the work, the feature of the representation that lets you infer it and the distinctions the representation omits. State when to stop and when to recover the missing detail (§4.5). | The lens output remains separate from the selected structure. Its evidential use, any assurance or causal-use claim, and any decision need their grounds. |
| [arXiv:2603.00601](https://arxiv.org/abs/2603.00601) code-space architecture relation-graph work and related code-probing practice | Adapt partial-observability, typed-relation, uncertainty, and structure-use return pressure for extracted structural views. | State the extraction basis, its validation boundary and, where needed, whether a relation is `observed`, `inferred`, or `unknown`. Add a structure-use return condition when §4.5 requires it. | Do not mint `U.CodeSpace`. Probe and benchmark outputs may contribute evidence under an established evidence-use relation; their presence alone does not establish structure adequacy, assurance or release readiness. |
| Coarsening, compression, and RG-adjacent traditions | Trace which constituents, relations and constraints remain recoverable after grouping and what the grouping hides (§4.4). | Use `StructuralCoarseningDescription@Context` when the receiving use needs that account; add `StructureUseReturnCondition` when §4.5 requires it. | For RG, epiplexity, structural information, or equivalence reasoning, use C.29, C.16, or the cited pattern that defines or tests the claim. |
| GonzoML neural-network architecture discussions as practitioner-language intake | Adapt block replacement, dataflow change, memory placement, cache placement, path-selection, pruning, distillation, and architecture-search wording as general architecture-operation recognition material. | Keep the source's local terms when their meaning is clear. Use `C.30.STRAT` when a label leaves the claimed object or relation unresolved. Recover the selected or proposed organization, and any further relation, only when the current claim needs it. | Neural-network labels, benchmark results, ablations, or pruning masks do not become structure ontology, architecture decisions, evidence sufficiency, gate passage, assurance, or architecture adequacy by themselves. |

**How can an orientation cue preserve a structural claim across different diagrams?** §4.3a uses the named subject, relation and representation convention. The default is to read height, nesting or direction as one common relation across holons, kinds and activities. That reading fails when the same Method is shown inside one composition and beside a Method using its result. The FPF construction retains each claim when the drawing rotates or changes layout, at the cost of naming the relation once. [OMG Essence 2.0 beta 2, Figure 7.1](https://www.omg.org/spec/Essence/2.0/Beta2/PDF) is a positive comparator: its vertically arranged boxes already have differently labelled relations for composition, description and definition. **Adopt** that relation-sensitive reading; the figure does not establish FPF parthood or a universal holon lattice.

### A.22:12 - Relations

Builds on: `A.1`, `C.13`, `C.2.1`, `A.6.REL`, `A.6.0`, `A.6.5`, `A.3.1`, `A.6.1`, `A.15.1`, `A.6.P`, `A.7`, `A.6.2`, `A.6.3`, `A.14`, `C.16`, `C.29`, `E.10.D2`, `E.10`, `C.2.P`, `E.17.0`, `E.17.1`, `E.24`, `E.24.PUB`, and `F.18`.

Coordinates with: `A.1.1`, `A.2.6`, `A.22.CGUS`, `C.30.P`, `C.30.STRAT`, `C.30`, `C.30.ASV`, `C.30.TFS-REL`, `C.30.LCA`, `C.30.ILC`, `A.6.F`, `E.18`, `E.18.NET`, `E.18.3`, `A.10`, `G.6`, `B.3`, `A.20`, `A.21`, `C.28`, `A.15`, `C.11`, `C.16`, `C.25`, `G.5`, `C.33`, `C.34`, and `C.35` when architecture-specific structure-capture, preservation, or discovery adequacy claim kinds are being made.

Architecture-specific adequacy: `C.33`, `C.34`, and `C.35` define or test architecture-specific capture, preservation, and discovery adequacy over selected structures. A.22 keeps the general selected-structure portion; it does not decide architecture use, candidate admission, measurement, evidence, assurance, or decision authority for those adequacy claims.

Does not replace: `C.30.P` or `C.30.STRAT` wording-use precision restoration, `C.30` for grounded architecture adequacy and conditional architecture-description use, `C.29` for mathematical-lens use, `C.16` for measurement and characterization, `C.28` for causal-use relation, `B.3` for assurance, `A.10` for claim-bound evidence reliance, `G.6` for citable evidence-provenance paths, `A.20` for internal-constraint validity, `A.21` for gate decisions, the subject pattern for release claims, `A.15` for work-family objects, `C.11` for decisions, `E.17` for a source-backed reader face, or `E.24.PUB` for publication occurrence, form, carrier, audience, bounded use, and availability.

Use `F.19` for ordinary precise-plain-language repair and its plausible-reader test for optional guards; unresolved structure or architecture wording follows `C.30.P` or `C.30.STRAT`.


### A.22:End
