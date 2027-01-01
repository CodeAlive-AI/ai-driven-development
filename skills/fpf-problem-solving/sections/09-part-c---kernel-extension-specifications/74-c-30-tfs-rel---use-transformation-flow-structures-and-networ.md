## C.30.TFS-REL - Use Transformation-Flow Structures and Networks in Architecture

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative
> **Tech-name:** `ArchitectureTransformationFlowStructureRelation` (relation record)
> **Plain-name:** architecture transformation-flow structure relation
> **Governed object:** the bounded architecture-use record connecting an actual `ArchitectureRelation`, selected architecture structure, structural-view or description episteme, or bounded architecture claim to one selected `TransformationFlowStructure` under `E.18` or one selected `TransformationFlowStructureNetwork` under `E.18.NET`; the record does not itself instantiate a direct relation.

### C.30.TFS-REL:1 - Problem frame

Use this pattern when an architecture discussion depends on one selected `TransformationFlowStructure`, one selected `TransformationFlowStructureNetwork`, or a current path, path slice, crossing, flow valuation, edition pin, plane pin, context pin, no-hidden-scalarization claim, or mathematical description of the selected flow structure.

Begin with what the architecture account must explain or help someone decide. If an existing flow map establishes the required path, use it even if its author is unknown. To construct a missing account, trace what a recipient needs to the work that could supply it. If only a diagram is available, pick a connection and identify what its ends stand for and what could pass between them. Check which activity could depend on that transfer. For an actual transfer, trace the particular result from the work that produced it to the recipient. Check separately what they used (§4). For a claim that the result was indispensable, test the other possible ways of doing the work (§4). Use E.18:5.1–5.2 to identify a flow structure and assess the path through it. For several such structures use E.18.NET:4.1 and :4.5 to establish how their connections matter. Show what the selected structure establishes for the architecture in question. To assess the designer's own contribution, distinguish the dependencies they identified from those already supplied. `ArchitectureTransformationFlowStructureRelation` can retain the resulting architecture-to-flow account.

The locus can be an `ArchitectureRelation` occurrence, selected architecture structure, architecture-description or structural-view episteme, or bounded architecture claim. For a network, distinguish an actual containing-holon relation, a bounded claim about one named holon, and a use spanning several named holons.

When the optional scheme field is used, supply the rule collection by value in the C.2.1:4.1.2 range `EpistemeInterpretationScheme`. It must interpret the designations and claims used by this architecture-flow record.

```text
ArchitectureTransformationFlowStructureRelation:
architectureRelationOccurrenceRefs?:
architectureClaimRefs?:
selectedArchitectureStructureRefs?:
architectureStructuralViewRefs?:
architectureDescriptionRefs?:
architectureUseConcernRefs?:
claimScope?: U.ClaimScope, byValue
effectiveReferenceScheme?: EpistemeInterpretationScheme, byValue
modelUseStructureRef?: SelectedStructureReference
empiricalGroundingRelationRefs?:

functionalStructureViewRefs?:
functionalElementClaimRefs?:
functionalBehaviorClaimRefs?:
requiredOrDesiredEffectClaimRefs?:
actualTransformations?:
transformerSideSystems?:
candidateBearerRefs?:
inputConditionRefs?:
outputConditionRefs?:
functionalPortRefs?:

transformationFlowStructureViewRefs?:
transformationFlowStructureRef?:
transformationFlowStructureNetworkRef?:
networkCrossFlowRelationRowRefs[]?: E.18.NET NetworkCrossFlowRelationRowRef
networkArchitectureUseBranch?: namedContainingHolon | singleHolonClaim | explicitInterHolon
containingHolonRef?:
containingArchitectureRelationRef?:
containingArchitectureClaimRef?:
participatingHolonRefs[]?:
participatingArchitectureRelationRefs[]?:
participatingArchitectureClaimRefs[]?:
noNetworkBearerHolonAsserted?:
transformationFlowUnfoldingStructureRef?:
selectedPathOrSliceRefs?:
crossingBundleRefs?:
flowValuationRefs?:

mathematicalDescriptionRefs?:
mathLensUseRefs?:
correspondenceClaimOrRelationRefs?:
sourcePublicationOrEditionRef?:
representationRefs?:
publicationOccurrenceRefs?:
publicationFormRefs?:
carrierRefs?:
extractionOrProbeLocusRef?:
relationObservationClassRef?:
unexploredRegionRefs?:
hiddenRelationStructureReturnCondition?:
admissibleUse:
stopOrReturnCondition:
nonAdmissibleUse?:
```

This is a use/trace record, not a universal direct `U.Relation` declaration and not an obtaining-condition shortcut. Establish each positive `architectureRelationOccurrenceRef`, flow relation, cross-member relation, correspondence relation, empirical-grounding relation, publication occurrence, or project/work relation under its direct pattern before asserting it. Keep a bounded claim or description separate from an obtaining relation occurrence.

`groundedNonAdmissibleUse?` is an alias for the optional `nonAdmissibleUse?` value, used only for a supported restriction that matters to the receiving use.

For each question, pair the architecture subject with the relevant flow, network or portion of a flow (§4). Name at least one architecture-side reference (`architectureRelationOccurrenceRefs`, `selectedArchitectureStructureRefs`, `architectureStructuralViewRefs`, `architectureDescriptionRefs`, or a bounded `architectureClaimRefs` entry) and at least one flow-structure reference (`transformationFlowStructureRef`, `transformationFlowStructureNetworkRef`, `transformationFlowUnfoldingStructureRef`, `selectedPathOrSliceRefs`, `crossingBundleRefs`, or `flowValuationRefs`), the admissible use, and the condition for stopping or returning to the governing pattern. A network use also selects exactly one network architecture-use branch and supplies its required holon and relation/claim refs.

Keep another trace field only when it changes the next architecture move or receiving use; unused optional fields may be omitted. State non-use, uncertainty, or missing information when that distinction changes the operation.

Trace the connection as the account states it, using the terms and conventions available to its intended reader. Include an explanatory `nonAdmissibleUse` guard only where the wording, a familiar convention or a documented misunderstanding suggests a specific alternative and the difference changes a conclusion or action. For instance, a service can return a decision while the caller uses an earlier one (§4.5). An unused guard may be omitted without an absence entry unless a concrete receiving use needs to distinguish absence from missing information.

Use this record only when an actual architecture relation, bounded architecture claim, selected architecture-relevant structure, structural-view episteme, functional-structure view, transformation-flow-structure claim, or conditional architecture-description use depends on an E.18 TFS, an E.18.NET network, or one of the selected TFS's paths, crossings, or valuations. Stop when that architecture-to-flow-structure use and its stop or return condition are clear. If another claim is being made, apply its governing pattern and keep this record to the architecture/flow boundary.

What goes wrong if this pattern is missed: a transformation-flow diagram, graph-shaped mathematical description, path slice, flow valuation, statement of a desired or prescribed effect, or functional-view row becomes functional architecture, whole architecture ontology, actual `U.Transformation`, performed Work, work-result record, evidence, gate passage, or project decision by appearance.

For a completed transfer, trace what reached the recipient and establish what they used. Try removing the contribution in question and follow the remaining routes (§4). A design can permit a transfer without requiring it, even if that is how the work was done. Use E.18 for one TFS or E.18.NET for one network while C.30 remains the direct architecture-relation and selected-structure adequacy locus and C.30.ASV remains the architecture-structural-view locus.

Not this pattern when the question is only the TFS or network, a mathematical description, path, crossing, or flow valuation and no architecture use is being made. Use E.18 for one TFS, E.18.NET for one network, E.18.2 for its mathematical description, and C.29 when mathematical-lens use is current. Use C.30 for a direct architecture relation or architecture claim without this flow-structure use; use C.30.AD for a durable architecture description and C.30.ASV/A.6.F for a functional view without it. Apply any other claim's governing pattern and keep C.30.TFS-REL only for the architecture/flow relation.

### C.30.TFS-REL:2 - Problem

Using actual architecture relations, selected architecture-relevant structures, architecture structural views, and conditional architecture descriptions often requires E.18 TFS objects or one E.18.NET network when the question concerns transformation-flow structure, required functional dependencies, actual change, data movement, control paths, evidence-flow descriptions, neural-network dataflow, or code-agent relation graphs.

C.30.TFS-REL prevents collapse by requiring the architecture-side reference before any E.18 TFS, E.18.NET network, path, slice, crossing, or valuation receives architecture use. It also keeps required or desired behavior/effect claims distinct from actual A.3.4 transformations. A network use chooses the branch in :4.4a from its named holons and actual relation or bounded claim; its graph, description, publication, or record cannot supply those facts.

### C.30.TFS-REL:3 - Forces

| Force | Tension |
| --- | --- |
| Transformation-flow relation vs architecture takeover | One E.18 TFS, one E.18.NET network, or a selected path or crossing can be essential, but none becomes all architecture ontology or an unnamed characteristic bearer. |
| Functional view vs transformation-flow view | A functional structure view may need a transformation-flow relation, but a required effect, path, crossing, valuation, or mathematical description is not a functional element or actual transformation by itself. |
| Structure precision vs work/change overread | E.18 gives selected structure, path, and flow-valuation objects; actual transformation, Work occurrence, and work results remain outside this record unless their own patterns admit those claims. |
| No-hidden-scalarization vs architecture scoring | E.18 set-return and no-hidden-scalarization discipline can inform architecture reasoning, but it does not by itself define a general architecture score. |
| Small relation vs unneeded non-architecture apparatus | One recoverable architecture-to-flow use may finish the question. Mathematical, evidence, assurance and decision claims require their own grounds only when made. |
| Flow-structure-owner stability vs C.30 integration | An actual architecture relation, selected structure, structural view, or conditional architecture-description use needs a trace to E.18 for one TFS or E.18.NET for one network without rewriting either owner as generic architecture adequacy theory. |

### C.30.TFS-REL:4 - Solution

C.30.TFS-REL is the C.30 entry record to E.18 and E.18.NET when an actual architecture relation, bounded architecture claim, selected architecture-relevant structure, architecture structural view, or conditional architecture description uses one selected `TransformationFlowStructure`, one selected `TransformationFlowStructureNetwork`, or a current path, crossing, or flow valuation.

**Which part of a flow matters to this design?** Start where the intended effect would become apparent. Work back from what each participant does there to what must be available at that point. Try delaying one contribution or leaving it out. Follow what else could compensate for it. Where several contributions are needed together, identify who can supply each and when, and check that they can do so together. For a transfer, trace the production, passage and use of the result. Which alternative sources and paths remain available under the proposed change? Follow the surviving connections forward to check the combined effect. A feasible path can establish possibility. For a guarantee, check all choices and failures the design must tolerate. At each decision, consider together the cases the performer cannot yet tell apart. Try one move for all of them and trace the remaining work in each. At the next choice, group cases again by what the next performer can know in time. Include the possibility of no reply where the delivery terms allow it. Show that the resulting procedure achieves the promised result in time.

**Could the result have arrived another way?** To [identify an actual transfer](../11-part-e---the-fpf-constitution-and-authoring-guides/60-e-18-net---network-of-transformation-flow-structures.md#e18net47---keep-descriptions-demonstrations-architecture-and-work-outside-identity), start with what reached the recipient. Look separately for what they used. Trace the particular copy, batch or decision through the work that produced it and the inputs to that work. If several sources could have supplied the same result, look for evidence of which source the recipient or a preceding supplier drew on. The result alone can leave that open. Contact with another source can occur without any use of its answer. Does delivery require a fresh contribution from that source? Allow earlier results that remain usable and see whether delivery can proceed without a new contribution. Does it depend on that source at all? Exclude its earlier contributions and anything that relies on them as well. In each test keep the independent conditions fixed and follow what else changes as a result. Look beyond the diagram. For each missing input, work back through the available records and procedures to what the recipient could retrieve, derive or request in time. Work forward from those starting points to see whether the route supplies that input by the deadline. Check the sources, permissions and dependencies of each proposed route, including independent ways to produce the result. Test the required inputs together. Ask the recipient about a missing fact if they can supply it and the answer still matters. One feasible completion without the contribution shows that delivery is possible without it. Could the design still guarantee delivery? Repeat the preceding test for a procedure without that contribution, including any checks available before each choice. An alternative that depends on guessing where to look can preserve the possibility while losing the guarantee. To establish necessity for either purpose, establish that the original design can achieve it and show why all the alternatives without that contribution fail for the same purpose. For a claim about every completed use, look for a completed use in scope that lacks the claimed contact or reliance. If relying on a trace identifier, establish what it distinguishes and where it is taken from (§4.5).

C.30.TFS-REL supplies only the architecture-to-transformation-flow use boundary. The field set in section 1 names the contributions that a use may need. An existing account can carry these contributions if it is sufficient and qualified and has accessible exact returns. No separate form or entries for unused optional fields are required, and no populated field makes a direct relation obtain.

```text
ArchitectureTransformationFlowStructureRelation minimum:
  architectureLocusRef: one principal architecture subject for this use, an actual ArchitectureRelation,
    selected architecture U.Structure, description/view episteme,
    or bounded ArchitectureClaim used by this question
  flowLocusRef: one principal flow subject for this use, an E.18 TFS, E.18.NET network,
    unfolding, member-local path/slice/crossing, or valuation
  requiredOrDesiredEffectClaimRefs?: claim content only
  actualTransformations?: only with complete A.3.4 basis
  networkArchitectureUseBranch?: one complete branch from section 4.4a
  admissibleUse:
  stopOrReturnCondition:
  nonAdmissibleUse?:
```

Name both subjects by value. Keep all supporting references for the pairing, including the relations and participants of an inter-holon use. Make a separate pairing for another question that needs a different branch. Network branch fields obey `C.30.TFS-REL:4.4a`; other optional trace fields follow the ordinary minimum in section 1. The explanatory `nonAdmissibleUse` guard follows the ordinary minimum in section 1 and needs no absence entry unless a concrete receiving use requires that distinction.

#### C.30.TFS-REL:4.1 - Use trigger

Use this pattern only when an `ArchitectureRelation` occurrence, bounded architecture claim, selected architecture-relevant structure, architecture structural view, functional-structure view, transformation-flow-structure claim, or conditional `ArchitectureDescription` use depends on one or more of the following:

- `TransformationFlowStructureRef`;
- `TransformationFlowStructureNetworkRef`, when architecture use selects an E.18.NET-conforming network;
- `PathId` or `PathSliceId`;
- `CrossingBundleRef`;
- a flow valuation on the E.18:5.2 connection/cut domain, with its channels and regime and its resolution to the same selected structure;
- edition, plane, or context pin;
- no-hidden-scalarization or set-return discipline;
- a correspondence claim or independently governed relation between functional structure and transformation-flow structure;
- a generated or extracted relation graph used as candidate input for the architecture-to-transformation-flow use.

For a dated Work claim, recover its A.13 basis and independent A.15.1 admission; use F.6 only for precise assignment-bound attribution. Ordinary practitioner action wording needs no invented occurrence or assignment. If it says that a referent changed, use A.3.4 before citing a `U.Transformation`. If it only says that one selected TFS exists, use E.18; if it only says that one independently identified E.18.NET-conforming TFS network is selected, use E.18.NET. If the sentence uses a graph-shaped expression as mathematical description, use E.18.2. If it relies on a mathematical lens, use C.29.

Use `transformationFlowUnfoldingStructureRef?` only when the architecture use depends on one A.22-selected CGUS qualified under `E.18.3`. The ref names that selected CGUS; its E.18.3 account separately names one independently identified E.18 substrate branch and the positions, bindings, and already-obtaining occurrences the CGUS uses.

Architecture, decision, work, feedback, narrative, or refresh values connect only through already-obtaining supporting relations, with predicate-definition content and current facts when the claim needs them; the pattern reference adds no connection relation.

Generic architecture use of a constraint-governed unfolding structure belongs in `C.32.P2S` or the direct C.30 architecture governing pattern; this pattern keeps only the architecture-to-transformation-flow trace.

#### C.30.TFS-REL:4.2 - Relation to functional structure

A `FunctionalStructureView` under C.30.ASV may cite `ArchitectureTransformationFlowStructureRelation` when a transformation-flow use is current. That record does not make the selected E.18 structure a functional element or actual transformation, and does not make a functional-element claim identical with the system, module, method, bearer, or flow. It states a bounded claim or trace that functional-view content corresponds to, or is declared relative to, one E.18 selected structure, member-local path, crossing, or valuation. Positive co-reference states that the functional-structure and flow-structure designations refer to the same selected `U.Structure`.

`actualTransformations`, `transformerSideSystems`, and the single `transformerSideSystem` in the note below use the direct-value designation and external-address resolution rules in C.30.ASV:4.6.

Keep the same three branches used by C.30.ASV:

- `functionalBehaviorClaimRefs` and `requiredOrDesiredEffectClaimRefs` remain C.2.1 claim content about the proposed effect, binding limit, architecture, capability, method, functional view or other subject. Identify the source of any binding limit and use the pattern that governs the claim;
- `actualTransformations` cite only independently identified A.3.4 occurrences with changed referent, boundary or extent, boundary conditions, before/during/after facts, and continuity or reidentification basis;
- `selectedTransformationFlowStructureRefs` cite E.18 structures, which may organize several independently identified transformations and transfers but are not themselves required effects or actual transformations.

A `FunctionalElementClaim` is a bounded C.2.1 claim about one selected functional structure. Its bearer or candidate-bearer locus, capability, port, allocation, transformation, and correspondence refs retain their direct owners. A graph-shaped expression, path, valuation, required-effect statement, or flow packet is therefore not the functional element by default.

Group functions by what each transforms. Follow material, signals and descriptions separately. Establish what each recipient receives, how they interpret or transform it and which operation uses it. For a measurement, establish how the reading relates to the quantity of interest (C.16). For control, find the rule that uses the signal and trace the command to its effect (C.43). Where order matters, recover when each operation can use what arrives (§5).

**Can an operation move across a junction?** Write out what each branch sends and what the recipient needs. To combine first, hold the combined input and everything else the recipient can use fixed. Could the required answer change as the individual contributions vary? If so, try carrying the missing distinction or doing more work on the branches. Otherwise show how to obtain the answer in time.

To move work in the other direction, ask what each branch could produce from its own input. A common linear map applied to a sum gives the sum of its separate applications in exact arithmetic. What if we do not know the local operations yet?

Suppose two branches must return real numbers or vectors of one fixed size whose sum alone gives the required result. Allow any local values of that kind and use exact arithmetic. For a finite table of allowed input pairs, draw one point for each distinct input the first branch can recognise and, separately, one for each distinct input the second can recognise. If two cases give both branches the same respective inputs but need different sums, no such calculation can work. Otherwise connect the two points for each allowed pair and write the required sum on the link ([C.29.1 §4.4.1.1](61-c-29-1---mathematical-result-transfer.md#c2914411---which-individual-results-must-i-keep-alongside-two-sets-of-totals)). In each connected group set one point to zero. Follow the links, subtracting the known value from the required sum to get the other value. Check every link. A disagreement rules out this division of work. In any solution we could shift one side by a constant and the other by its opposite to make the chosen point zero. From there the links force every value we found. If all agree, give each branch its own table. Check whether it can look up and deliver its contribution in time.

Suppose each branch sees only its own real input, each input can take at least two values and every pairing is possible. Can the two local answers add up to the square of the sum? Change the first input from x to a different value u. The change in the sum of local answers must be independent of the second input y. But the square changes by (u − x)(u + x + 2y), different for the two values of y. A further operation after addition would allow a different design. Compare communication, storage and accuracy for the proposed change.

```text
FunctionTransformationFlowRelationNote:
functionalStructureViewRef:
functionalElementClaimRef?:
functionalBehaviorClaimRefs?:
requiredOrDesiredEffectClaimRefs?:
actualTransformations?:
selectedTransformationFlowStructureRefs?:
transformerSideSystem?:
candidateBearerRef?:
inputConditionRefs?:
outputConditionRefs?:
functionalPortRefs?:
transformationFlowStructureViewRef?:
architectureTransformationFlowStructureRelationRef:
pathOrSliceRef?:
crossingBundleRef?:
correspondenceClaimOrRelationRefs?:
preservedStructure:
lostOrHiddenStructure:
sourcePublicationOrEditionRef?:
extractionOrProbeLocusRef?:
relationObservationClassRef?:
unexploredRegionRefs?:
hiddenRelationStructureReturnCondition?:
admissibleUse:
stopOrReturnCondition:
nonAdmissibleUse?:
```

**Read `preservedStructure` and `lostOrHiddenStructure` for the intended use.** Start with a connection that matters to the function. From the flow account alone, try to establish which contribution can reach which operation and what that enables. Vary the connections the account leaves open. Name the dependence you can still establish, what remains undecided and where to find out. If a distinction could change the operation, check the input and rule actually used. The source itself may lack that information (§5).

**What can we say before and after cooling?** In C.30.ASV §5.2 the team proposes bringing Rack 7 below 30 °C. `RequiredCoolingEffect-1` states that target. The team can relate that proposal to a selected cooling-flow structure before any change occurs. In that first use, fill `requiredOrDesiredEffectClaimRefs` and the selected TFS fields. Leave `actualTransformations` empty.

A later `Rack7CoolingTransformation-42` is actual only when A.3.4 fixes Rack 7 as the changed referent, its thermal boundary and operating/ambient conditions, 38 °C before facts, heat-removal during facts, 27 °C after facts, and continuity or reidentification of Rack 7.

Identify the rack, the temperature being judged and the time or period in the claim. If the interval is undecided, trace the work that depends on the rack. Find out when the temperature needs to be below the limit and whether it must stay there for a whole period (C.30.ASV §4.6). A reading of 27 °C can establish “below 30 °C at the specified instant” if it refers to the specified part or measure of that rack at that instant and the evidence rules out all temperatures at or above 30 °C. For “below 30 °C throughout the shift”, a single reading of 38 °C during the shift establishes a violation when it concerns the same quantity and rules out every temperature below 30 °C (A.4 §4.2). A reading before the shift alone leaves the claim about the shift open. Temperature and net heat removal can agree under two different cooling routes. Observed transfer through the named route can establish its participation. To decide whether that route was necessary for bringing the rack below 30 °C, consider the same operating conditions without that transfer. Recalculate the other heat exchanges that could change in response. Check whether any alternative allowed by the question could still meet the target (§4).

Use this note when the practitioner needs to see whether the function-to-transformation-flow relation changes inspection, split, relation-making, downgrade, selection of the governing pattern for the claim named by value, candidate generation, or stop.

Use C.30.ASV for the functional structure view, A.6.F for function-like wording recovery, A.3.4 for an actual transformation, A.6.M for module-claim repair and the direct allocation/interface owner, and E.18 for selected transformation-flow structure.

`FunctionTransformationFlowRelationNote` is the one-TFS form. When architecture use selects a network, use the top-level `ArchitectureTransformationFlowStructureRelation` and the branch in `C.30.TFS-REL:4.4a`. Name a member TFS in this note only when the function correspondence is to that member; membership in the selected network alone does not create a function correspondence.

When several transformation-flow variants are kept or compared as candidate architecture inputs, keep each selected transformation-flow structure, path, crossing, valuation, graph-shaped expression, or mathematical description under `E.18`, `E.18.2`, and this record. Apply `C.32` only to the architecture candidate palette that uses those selected structures. The graph, path, and flow description do not become architecture adequacy, evidence, assurance, gate passage, selected-set result declaration, publication occurrence, or decision by serving as a candidate input.

#### C.30.TFS-REL:4.3 - Claim-kind applications named by value

| Claim kind being made | Governing pattern to apply |
| --- | --- |
| Work occurrence or work result | Use `A.15.1` for the occurrence, `A.15` for Method/Work alignment and the applicable result relation for what the work produced. Use `E.18.1` to show how an accepted problem claim affects the question. |
| Gate decision | `A.21` |
| Evidence claim | `A.10` for source recovery and bounded reliance; `G.6` for an addressable provenance path; the applicable subject rule to judge how far the evidence supports the named claim or whether it meets a specified standard of evidence for that use |
| Assurance claim | `B.3` |
| Causal flow or intervention claim | `C.28` |
| Mathematical-lens use | `C.29` |
| Architecture adequacy, description use, or structural-view adequacy | `C.30` for architecture adequacy, `C.30.AD` for architecture-description use, or `C.30.ASV` for structural-view adequacy |
| Function-like wording | `A.6.F` |
| Interface, signature, or module compatibility | `A.6.M` for module-claim repair and the direct pattern for the interface claim; `A.6.5` only when reusable relation-participant typing is needed, and `A.6.0` when a signature declaration is being made |
| Architecture decision | the project-side architecture decision pattern when the corresponding claim is being made |

Apply a row when its claim is made; a sufficient architecture-to-flow account can finish without those further inquiries. For another claim kind, use the rule that governs it.

#### C.30.TFS-REL:4.4 - E.18 selected-structure boundary statement

For an E.18-governed selected `TransformationFlowStructure` used by an `ArchitectureRelation` occurrence, selected architecture structure, `ArchitectureStructuralView` episteme, or conditional `ArchitectureDescription` episteme, the architecture-use record may cite that E.18 structure plus MVPK faces and correspondence claims or independently governed relations.

Grounded architecture adequacy and bounded architecture claims are governed by C.30; description identity by C.30.AD; view conformance by E.17.0 and C.30.ASV. E.18 supplies selected transformation-flow structures and relations; it does not define all architecture structure kinds, create an architecture relation, or turn required flow content into actual change.

#### C.30.TFS-REL:4.4a - Architecture use of a transformation-flow structure network

First recover the independently selected E.18.NET network and the architecture question. For one named holon, distinguish an obtaining architecture relation whose selected structure is that network from a bounded claim that does not assert such an occurrence. Use the inter-holon branch when the claim concerns a connection among participants. Use the containing-holon branch when the question depends on the network actually organizing that whole. A connection between two participants can be the subject of inquiry even when a containing holon is known. Select the branch for the particular claim.

1. **Named containing-holon use.** Set `networkArchitectureUseBranch=namedContainingHolon`. Name exactly one `containingHolonRef` and one actual `containingArchitectureRelationRef` whose selected structure is the same network. `containingArchitectureClaimRef` is optional claim/trace content. Keep all participating arrays and `noNetworkBearerHolonAsserted` absent. Member TFS values and their Work, valuations, boundaries, actual transformations, and direct relations remain independently governed.
2. **Explicit inter-holon use.** Set `networkArchitectureUseBranch=explicitInterHolon`. Put at least two distinct holons in `participatingHolonRefs[]`. Add exactly the actual `participatingArchitectureRelationRefs[]` and bounded `participatingArchitectureClaimRefs[]` on which this question relies; a network member whose architecture is not used by the question stays outside those arrays. Keep all containing fields absent and set `noNetworkBearerHolonAsserted=true`. This states one architecture-use question spanning named holons; it does not invent a containing holon, architecture relation, or characteristic bearer whose identity is the network.
3. **Single-holon claim use.** Set `networkArchitectureUseBranch=singleHolonClaim`. Name one C.30 `ArchitectureClaim` Q in `architectureClaimRefs`; its content names the described holon H and the same selected network N. Preserve Q's `doesNotObtain`, `unresolved`, or `candidateOrExpectedOnly` disposition and its scope, reference scheme, and supporting or missing basis. Keep the containing fields and participating arrays absent; set `noNetworkBearerHolonAsserted=true`.

   Use N's admitted positions and relations to inspect the bounded architecture question. Keep the resulting claim or question with its basis. Use `admissibleUse` and `stopOrReturnCondition` to state what may be done with it and what must be recovered before stronger reliance. An unavailable fact remains unknown; a negative claim needs its own C.30 basis.

   An architecture use that relies on an actual R(H,N) belongs in the containing-holon branch; retaining Q does not supply that occurrence.

Every other populated architecture-side reference must agree with the selected branch.

- In `namedContainingHolon`, each value in `selectedArchitectureStructureRefs` belongs to the containing architecture relation's selected structure route, and each structural view, architecture description, functional structure view, or architecture claim used by this record traces to the same containing holon and relation.
- In `singleHolonClaim`, each reference traces to H or Q and retains its own actual or modal status; an independently grounded current relation R(H,S) used for comparison does not establish R(H,N).
- In `explicitInterHolon`, each such reference traces to one named participating holon and, when actual, its architecture relation; a singular reference names only that participant and does not imply a containing architecture.

If a reference depends on another holon or architecture relation, add it only when the current question relies on it, or use a separate record.

The branches are mutually exclusive. When `transformationFlowStructureNetworkRef` is absent, `networkCrossFlowRelationRowRefs[]` and all network branch fields are absent. A network ref without one complete branch is not ready for architecture use.

When the record also names a member’s path, slice, crossing, valuation, required effect or actual transformation, bind it to the member TFS that owns the value and to the local positions, participants, or bindings that identify that value. When it names a network-aware unfolding, the E.18.3 substrate branch must name the same network. For each position it uses, follow the member path down to the position in its own flow. Check the path and the corresponding binding under E.18.3. Use `selectedCGUSRef` for the separate A.22-selected CGUS. The network ref does not lift member-local values into network-global state.

Use `networkCrossFlowRelationRowRefs[]` only for E.18.NET-owned composite locators. Each locator's current containing record must describe the same selected network, and the direct occurrence plus complete ordered endpoint-binding identity must resolve exactly one nested row. Zero matches, several matches, or a record for a different network stop this architecture use. The locator identifies the row; it neither creates the relation occurrence nor changes its direct governor.

For every maintainability, capability, responsibility, production, safety, or other architecture-characteristic claim made or used by this record, name the holon, actual architecture relation, selected structure, description/view episteme, bounded claim, or other bearer governed by C.30 or the characteristic's direct owner. A network may have selected structural facts—members, relations, recursion, or exposed positions—but those facts do not make an unnamed network the bearer of holon characteristics, agency, Work, production, required effects, or actual transformations.

For an effect sought from a whole, identify the whole and trace the contributions it needs from its member flows (§4). For a transfer recover what passes, who produces it and how it is used. Establish what must hold jointly and why. If a release rule calls for production on qualified equipment, identify the batch and the equipment proposed or used for it. Check whether the qualification covers that work at the relevant time. For any such relation, name the participants and their positions. Check whether all can meet the condition together (E.18.NET §4). A member’s output can meet its own specification and arrive too late to contribute.

A network diagram, member graph, mathematical description, publication, or `TransformationFlowStructureNetworkRecord` may supply facts or claims used in the account. Its form alone establishes neither an architecture relation nor the applicable branch. Keep its identity distinct from the network and any architecture relation, and qualify its representation, description or publication use under the applicable pattern.

**Named containing-holon case.** The holon `ManufacturingPlatform-7` has one obtaining architecture relation whose selected structure is the product-development/production-system-change network. C.30.TFS-REL may use that network to localize an architecture change while each member TFS, production relation, Work occurrence, and actual transformation keeps its own owner.

**Explicit inter-holon case.** A supplier holon and a plant holon use one selected E.18.NET-conforming supply-linked TFS network to inspect a cross-company dependency. Both appear in `participatingHolonRefs[]`, with only the actual architecture relations and claims the question uses in their corresponding arrays. No containing supply-chain holon has been grounded, so `noNetworkBearerHolonAsserted=true`. The network is not called the architecture of an unnamed enterprise.

**Single-holon claim case.** N is an independently selected development/production network. Q asks whether N organizes `ManufacturingPlatform-7`; the available account leaves one constituent's inclusion in that holon unknown. Keep Q `unresolved` and inspect N's admitted cross-member dependency to identify which allocation or boundary fact must be recovered. A proposal to use N instead keeps `candidateOrExpectedOnly` and may support a bounded comparison. If a sufficient C.30 basis establishes that N does not organize this holon, retain `doesNotObtain`; missing facts alone do not support that result. These uses retain a useful architecture question without an actual R(H,N).

If N's own cross-member relation or endpoint binding is missing, stop at E.18.NET's proposed description or selection blocker instead of naming a selected N.

A detached account carries Q's disposition, H, N, basis and usable return; the bare phrase “N is the platform architecture” would lose the distinction on which this use depends.

#### C.30.TFS-REL:4.5 - Worked slices

**Functional architecture and a flow diagram.** To check whether the required effect *authorize payment* depends on the path drawn, recover the functional structure view. Start from what the checkout may do after authorization. Check the rules in force for that order, including when a decision expires. Follow each eligible source of a decision through the flow to the step that uses it. Compare the permitted routes with those the diagram shows (§4). Compare the views and state the warranted correspondence. To find which branch actually supplied an authorization, follow the issued decision back to its source below.

For the filled record below, suppose the current checkout configuration and its verified connections independently establish the cited CheckoutService architecture relation. With only the proposed diagram, retain the bounded architecture claim and omit the occurrence. For the designer, identify what the checkout has to establish before it can proceed and which decision would suffice under the applicable rules. Find out whether the drawing distinguishes receiving a stored authorization from obtaining a new one for this request. If the answer matters and both fit, inspect the branch that selects the response. An operator asking how a particular request was authorized needs evidence of the decision actually returned. The route matters to that question to the extent that it distinguishes the answer.

```text
ArchitectureTransformationFlowStructureRelation:
architectureRelationOccurrenceRefs: obtaining CheckoutService architecture relation
architectureClaimRefs: bounded CheckoutService architecture claim when current
selectedArchitectureStructureRefs: selected request-handling and payment-authorization structure
architectureStructuralViewRefs: CheckoutRuntimeFlow view episteme
functionalStructureViewRefs: CheckoutRequiredEffects view episteme
functionalBehaviorClaimRefs: required-effect claim `authorize payment`
requiredOrDesiredEffectClaimRefs: required-effect claim `authorize payment`
  // The functional view’s selectedTransformationFlowStructureRefs includes the TFS identified below.
transformationFlowStructureViewRefs: PaymentAuthorizationPath description/view episteme
transformationFlowStructureRef: TransformationFlowStructure@Checkout-v3
selectedPathOrSliceRefs: PathSlice@request-to-payment-authorization
correspondenceClaimOrRelationRefs: claim that required effect `authorize payment` corresponds to the E.18 path slice; this is correspondence, not identity or actual change
sourcePublicationOrEditionRef: model or generated-graph edition when the flow relation was extracted from one
extractionOrProbeLocusRef: path-slice extraction or code-agent probe locus when current
relationObservationClassRef: observed, inferred, or unknown relation class when current
hiddenRelationStructureReturnCondition: reopen if mathematical-description edition, path slice, relation observation class, or required-effect declaration changes
admissibleUse: inspect whether the functional structure view depends on the E.18 path slice and whether an architecture split or correspondence claim is needed
stopOrReturnCondition: stop at the bounded architecture-to-flow correspondence and reopen when its source, path, observation class, or required-effect declaration changes
```

For the Rack 7 case in §4.2, the flow design supplies a candidate route to the proposed cooling target. A reading at the specified time can settle whether the rack was below the limit then if its uncertainty leaves only one answer. That reading alone cannot show that the rack stayed below the limit throughout the shift. Before, during and after facts about Rack 7 can establish the cooling occurrence. Identified heat transfer through the selected route establishes participation. A second route might already have been sufficient to reach the target. To assess the effect of the transfer through the first route, compare the arrangement with one in which the transfer is absent, if that alternative is meaningful and the comparison is justified. Recompute the heat exchanges that could respond to its loss and check the target under the same independent operating conditions (§4). These uses can be decided separately.

Near miss: if the selected transformation-flow structure has no C.30-side architecture reference named by value, the case stays in `E.18`. If the same sentence is a mathematical description, use `E.18.2`; if it is a math-lens-use claim, use `C.29`. If it is a Work log, evidence claim, gate decision, or benchmark result, apply the governing pattern to that non-flow claim and keep this record only for the architecture-to-transformation-flow use.

**Pump-station flow relation.** A plant team says, "the safety architecture is the bypass flow." C.30.TFS-REL applies only if the plant holon, its actual architecture relation or bounded architecture claim as current, selected control or material-flow structure, and E.18 selected bypass-flow structure are named.

The bypass path may be architecture-relevant, but it is not an actual cooling/pumping transformation, safety proof, performed maintenance Work, gate passage, or release permission.

The account names the plant architecture locus, selected E.18 path or crossing, any hidden relation that matters to the conclusion or action, the condition for returning to its source, and what the bypass relation lets the team conclude or change. An adequate conclusion need not propose an architecture change.

**Supply-chain transformation-flow relation.** A logistics architecture view may use an E.18 selected flow structure for supplier handoff, transport crossing, freshness window, and valuation. The subject holons, actual architecture relations when claimed, and selected supply-chain structures remain named; Work occurrences, contractual commitments, evidence, and gate decisions stay with their governing patterns.

**Neural-network dataflow change.** Source labels such as attention block, SSM block, convolution block, memory mechanism, cache mechanism, and MoE expert-selection go through `C.30.STRAT` unless the changed value is already recovered. C.30.TFS-REL applies only when the changed structure kind and transformation-flow relation are named. A benchmark, ablation, or pruning result may bear on a non-architecture claim named by value, but it does not make the flow relation an architecture decision, actual transformation, or evidence sufficiency by itself.

**Which branch supplied the authorization?** In a generated graph distinguish an import present in a source edition, a call permitted in a configuration and a call actually observed. An allowed path with jointly compatible conditions establishes a possible route in the model. A response marked `authorized` could have come from a cached decision or an invoked payment service. Matching send and receive records can establish contact with the handler. Trace the issued response to the step that selected a decision. For example, match the decision identifier in the response to the entries for this request and the cached entry. Check that the identifier distinguishes the decisions and that the responding branch reports the identifier of the decision it uses. If the records only say `authorized`, look for the branch taken or the rule in force and the inputs it actually used. A background refresh can contact the service while the caller receives the cached decision. One response shown to have relied only on a decision made before the request refutes the claim that every response used a service decision made for that request. To refute the claim that every request contacted the service, establish a completed request with no such contact. A feasible path that completes without contacting the service can refute a claim that the architecture requires contact, while leaving the history of particular requests open. To conclude that no bypass exists, account for the permitted alternatives, including any paths outside the extraction. Retain the edition, extraction locus and relation semantics needed to repeat that judgement. If a generator supplied both branches and an analyst traced the issued decision for Q to one of them, the analyst established which branch supplied Q’s response. Any other calls made while handling Q remain a separate question. To credit the analyst with discovering the bypass, recover how they identified it and what the generator had already supplied.

#### C.30.TFS-REL:4.6 - Lowering and currentness conditions

Start at the changed premise, such as a flow relation or the edition of the source from which the flow was generated. Follow its effect through every dependent branch and join, including connections across members (E.18 §5.13 and E.18.NET). Reopen the uses whose grounds could change. Return when any of the following changes affects that use.

- E.18 one-TFS structure, path, crossing, or flow-valuation semantics change;
- E.18.NET network identity, direct membership, exposed positions, cross-member relations, or nested-row locator resolution changes;
- the selected network architecture branch or any architecture claim used by that branch changes;
- edition, plane, context pin, set-return, or no-hidden-scalarization discipline changes;
- source publication or graph edition, path slice, relation observation class, edition or context pin, unexplored region, or hidden relation-structure return condition changes;
- the C.30 architecture locus, selected architecture-relevant structure, architecture structural view, conditional architecture description, or C.30.ASV relation changes;
- functional-to-transformation-flow correspondence changes;
- a non-flow claim is being made and requires the direct governing pattern identified in `C.30.TFS-REL:4.3` rather than this architecture-to-flow record;
- C.29, C.16, C.28, A.10, G.6, B.3, A.20, A.21, A.15.1, A.15, C.30, C.30.AD, C.30.ASV, A.6.F, C.30.STRAT, E.18, or E.18.NET changes the governing boundary used by the relation.

Where such a change matters, choose the repair that restores the intended use or limits it to what still holds.

- update the affected TFS or network reference, network branch, or row locator;
- add or change correspondence or the hidden relation-structure return condition;
- narrow admissible use;
- keep the one-TFS claim inside E.18 and the network claim inside E.18.NET;
- keep the mathematical-description claim inside E.18.2;
- keep the math-lens-use claim inside C.29;
- apply the governing pattern to a non-flow claim;
- lower to quote-only or reduced-use cue;
- block the architecture-to-transformation-flow use.

### C.30.TFS-REL:5 - Archetypal Grounding

| Tell-Show-Show row | Grounding |
| --- | --- |
| Tell | Work back from the needed result. Check which contributions can reach the recipient together and in time. Could an earlier result or another path suffice (§4)? Name the relevant TFS or network and the architecture claim or structure it helps examine. For a network, distinguish an actual containing-holon relation, a bounded single-holon claim, or an explicit inter-holon use. The result is one usable trace or a stop. |
| Show: `U.System` | A software system, plant, AI agent, neural network, vehicle, or supply chain may have transformation-flow structure. A diagram or mathematical description can inform architecture reasoning about that structure without carrying the required-effect, actual-transformation, or other non-flow claims named in `C.30.TFS-REL:4.3`. During a repair, a drawing showing machining feeding assembly helps the planner ask which bushing is available. If an accepted bushing from stock can be used for this order, machining another blank is no longer a prerequisite for this assembly. Whether the jobs can run together also depends on the performers, tools and other inputs each needs. |
| Show: `U.Episteme` | For a mathematical graph description, generated relation graph, code-agent probe output, neural-network diagram, dashboard, or architecture note, distinguish the description episteme from its representation or publication; E.17.0 governs whether that episteme is a view. The episteme can support the transformation-flow use only when E.18 TFS or E.18.NET network, the selected network architecture branch when applicable, edition/plane/context pins, correspondence, any relied-on row locator, hidden relation-structure return condition, and admissible use are recoverable. |

**Which value was used?** A process engineer can group functions by what they transform: mixing ingredients, converting meter pulses into a volume, or selecting a valve command using that volume. A process-flow view can show the mixture delivered to a filler. A signal-flow view can show an estimate of the volume going both to a display and to the controller. Check what each receives. The display may round the estimate before showing it. For a claim about the actual volume, recover how the pulses relate to the delivered mixture under operating conditions (C.16). To rely on either connection, identify the producer, the recipient and the material or value that passes. To infer control through this signal, find the rule the controller uses. Check how the estimate can affect the command and how the command reaches the valve (C.43). Sending the same estimate to two devices tells you nothing by itself about which uses it first or whether one controls the other. A description of the signal path becomes an input to performed work if, for example, a technician actually uses it to configure that route.

A diagram can show that two instruments receive a signal from the same meter yet leave open whether the controller uses a rounded reading. If the difference can change the command, check the controller input and rule in the configuration in use. It may be the original account that lacks the answer.

### C.30.TFS-REL:6 - Bias-Annotation

| Bias risk | Mitigation |
| --- | --- |
| Structure-or-description-as-architecture bias | Direct architecture relations and bounded claims stay with C.30, descriptions with C.30.AD, mathematical representations with C.29, mathematical descriptions with E.18.2, math-lens uses with C.29, and structural views with C.30.ASV/E.17.0. |
| Function-flow/change collapse | Required functional content, selected transformation-flow structure, and actual A.3.4 transformation remain separate. Functional and flow structures are related, not identical by default. |
| Non-flow claim overread | The relation table assigns non-flow claim kinds to their governing patterns. |
| Mathematical overread | For a path in a graph, test that its transfers can occur together, with the same versions and inputs where required (§4). Use C.29 for the mathematical use of a graph or valuation. |

This checklist verifies the preceding guidance after the practitioner has chosen the repair action; it is not a required project control form and not a substitute for the card, note, use record, direct relations, or repair guidance above.

### C.30.TFS-REL:7 - Conformance Checklist

| ID | Requirement | Failed-check repair |
| --- | --- | --- |
| **CC-C30TFR-1 Flow-structure object.** | The record names the E.18 TFS, E.18.NET network, path, slice, crossing, or flow valuation object it uses. | Add the E.18 or E.18.NET reference named by value, or use C.30 or C.30.ASV without this record. |
| **CC-C30TFR-2 Architecture locus.** | The record names an actual `ArchitectureRelation`, selected architecture structure, `ArchitectureStructuralView` or `ArchitectureDescription` episteme, or bounded `ArchitectureClaim`. | Add the architecture relation/structure/episteme/claim as the selected use requires; otherwise keep the TFS or network claim with E.18 or E.18.NET, the mathematical-description claim with E.18.2, or the math-lens-use claim with C.29. |
| **CC-C30TFR-3 Functional, required, flow, and actual-change separation.** | Required/desired behavior and effect remain claim content; selected TFS remains structure; an `actualTransformationRef` appears only with the complete A.3.4 changed-referent, boundary, conditions, before/during/after, and continuity/reidentification basis. Functional and flow structure co-reference is explicit rather than assumed. | Repair through `FunctionTransformationFlowRelationNote`; split the required claim, selected structure, and actual transformation; add correspondence or positive selected-structure co-reference only when its predicate is governed. |
| **CC-C30TFR-4 No architecture takeover.** | The selected transformation-flow structure, network, mathematical description, or use record is not treated as generic architecture ontology or all architecture structure kinds. | Assign actual architecture relations, selected architecture-relevant structures, bounded claims, or description use to C.30/C.30.AD and keep this pattern to the architecture-to-transformation-flow trace. |
| **CC-C30TFR-4a Network architecture branch.** | A network use selects exactly one branch. The containing branch has one holon and actual architecture relation whose selected structure is the network. The single-holon claim branch has Q about H and independently selected N, preserves Q's `doesNotObtain`, `unresolved` or `candidateOrExpectedOnly` disposition and basis, has no containing fields or participating arrays, and sets `noNetworkBearerHolonAsserted=true`. The inter-holon branch has at least two holons, exactly the actual architecture relations and bounded claims this question uses, no containing fields, and `noNetworkBearerHolonAsserted=true`; a singular participant ref never implies a containing architecture. | Complete the applicable branch and its return, remove or reroute a conflicting architecture-side ref, or keep the network claim under E.18.NET without architecture use. A missing network discriminator still stops E.18.NET selection. |
| **CC-C30TFR-4b Named characteristic bearer and representation boundary.** | Every architecture characteristic claimed or used remains on a named holon, actual architecture relation, selected structure, view/description episteme, bounded claim, or other governed bearer; no graph, representation, mathematical description, publication, or network record becomes that bearer merely by presenting it. | Name the bearer under C.30 or its direct owner; demote the visible object to representation, description, or publication use. |
| **CC-C30TFR-4c Member-local, unfolding, and row-reference boundary.** | Bind each member’s paths, slices, crossings, valuations, required effects and actual transformations to their local positions, participants or bindings. For an effect required of a whole, name the bearer and check the transfers and joint conditions among the contributing members at their respective positions (§4.4a). A network-aware unfolding selects the same network through its E.18.3 locator. Every `NetworkCrossFlowRelationRowRef` resolves exactly one row in a current record for that network without replacing the obtaining relation occurrence. | Restore the member-local binding or network-locator match; repair or remove a row locator that resolves zero or several rows or points to another network; keep occurrence truth with its direct governor. |
| **CC-C30TFR-5 Work boundary.** | Establish a dated Work occurrence from its A.13 basis and independent A.15.1 admission; establish a work-result claim through its governing predicate. | Keep the selected TFS, network, path, or slice as the flow-structure reference used by that claim; use A.15 for Method/Work alignment. |
| **CC-C30TFR-6 Evidence, assurance, and gate boundary.** | Establish any evidence-sufficiency, assurance, internal-constraint, gate-decision, or release-permission claim through its direct governing application and result. | Apply A.10 for source recovery and bounded reliance, G.6 for an addressable provenance path, and the applicable subject rule for evidence sufficiency; use B.3 for assurance, A.20 for an internal-constraint result, A.21 for a named gate decision, or the direct domain pattern for the release, admissibility, or approval claim. |
| **CC-C30TFR-7 Causal and mathematical boundaries.** | Causal or intervention claims and mathematical-lens claims are assigned to C.28 and C.29. | Apply those governing patterns or narrow the record's admissible use. |
| **CC-C30TFR-8 Pin and scalarization boundary.** | Edition, context, and plane pins plus no-hidden-scalarization claims remain E.18-governed. | Add E.18 pin and set-return references or remove the comparison or selection claim. |
| **CC-C30TFR-9 Hidden relation return.** | Extracted, generated, coarsened, or partial relation graphs or flow diagrams state the source publication or edition, extraction or probe locus, relation observation class, unexplored regions, and hidden relation-structure return condition when hidden distinctions could change a finding, its grounds or an action. | Try a different connection consistent with the same drawing (§4.2). For a difference that matters, return to the source, supply the missing fields or limit the use to what the evidence establishes. |
| **CC-C30TFR-10 Useful action.** | The repair explains what the flow permits or establishes for the architecture question, or which missing fact about a connection leaves it open (§4). It can identify a TFS, path, crossing or network branch, add a correspondence, direct the reader to a source or governing pattern, or show why to stop. | Try the proposed step on that question. Restore the connection or limit the use. Where appropriate, classify the phrase as reduced-use cue, quote-only wording, blocked transfer, or incomplete rewrite. |
| **CC-C30TFR-11 Lowering and currentness.** | The record states the smallest changed locus when E.18 TFS semantics or pins, E.18.NET network identity or relations, selected network branch or architecture loci, a relied-on row locator, relation observation class, correspondence, hidden relation-structure return, or related governing boundary changes. | Follow the dependency through branches and joins (§4.6). Update the affected references, branch, architecture locus or row locator. Where grounds fail, narrow or block use. Keep subject claims with their direct owners. |

### C.30.TFS-REL:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| **Structure-as-architecture** | The E.18 selected transformation-flow structure is called the whole architecture. | Use C.30 for the actual architecture relation, selected structure, or bounded claim; C.30.AD for description; keep this record only for the transformation-flow use. |
| **Unnamed network as architecture bearer** | A connected network or its graph is assigned maintainability, capability, responsibility, agency, production, required effect, or actual transformation without a named bearer and the basis for that claim. | Use the applicable branch in :4.4a, restore every characteristic to a named bearer, and preserve the actual or modal status of the architecture claim. |
| **Graph-description-as-functional-architecture** | A graph-shaped mathematical description or diagram is treated as functional architecture, functional element, or actual change. | Split functional claim, selected TFS, actual transformation, mathematical description, representation, and publication; add correspondence when needed. |
| **Flow-as-work-log** | Path or slice wording is treated as Work occurrence. | Use A.15.1 for the occurrence and establish the relation to the claimed result separately. Use E.18.1 when the question depends on an accepted problem claim. Keep E.18 to selected structure, path, slice, or valuation. |
| **Crossing-as-gate-result** | A crossing relation is treated as gate passage. | Assign gate-decision claims to A.21 and keep crossing relation under E.18. |
| **Valuation-as-score** | A flow valuation is used as a generic architecture score. | State E.18 valuation and set-return discipline; assign measurement, characterization, selection, or candidate-set claims to `C.16` or an admitted governing pattern. |
| **Generated relation-graph proof** | A code-agent relation graph or probe output is used as proof of architecture understanding or safety. | For a claim about understanding, distinguish what the graph supplied from what the practitioner inferred or checked (§4.5 and C.30.ASV §4.8). Recover source publication/codebase edition, extraction/probe locus, observation class from {observed, inferred, unknown}, unexplored regions, hidden structure, and direct evidence or assurance application. |
| **Prompt-data-tool flow as authority proof** | A prompt, data, or tool-flow diagram is treated as permission for tool action or proof that authority is safe. | Keep it as a transformation-flow use or E.18.2 mathematical description. Route a selected `SecurityTrustBoundaryStructure` view through C.30.ASV; for agentic tool use, route call planning to `C.24` after the action or option is fixed and autonomy-budget enforcement to `E.16`. Use `A.20` for an internal-constraint result, `A.21` for a named gate decision, or the direct domain pattern for the release, admissibility, or approval claim when that claim is current. |

### C.30.TFS-REL:9 - Consequences

| Benefit | Cost or trade-off |
| --- | --- |
| A path can be feasible, actually used or indispensable to the result. Establish each claim separately (§4). E.18 TFS paths, crossings, valuations, and E.18.NET network structure become usable across actual architecture relations, bounded claims, selected architecture structures, structural views, and conditional descriptions without merging owners. | Every use names the architecture locus. A network use also distinguishes the actual containing-holon, single-holon claim, or explicit inter-holon branch and keeps every characteristic on a named bearer. |
| Required functional content, transformation-flow structure, and actual transformation stay separable. | Concise "the diagram is the architecture/change" prose is repaired before it carries an FPF claim. |
| Non-flow claim kinds are assigned to their governing patterns. | More governing patterns are named when practitioners try to overuse the diagram, mathematical expression, or selected structure. |
| The E.18 selected-structure boundary stays narrow. | Generic architecture adequacy remains outside E.18. |

### C.30.TFS-REL:10 - Rationale

E.18 governs one selected TFS, its paths, crossings, valuations, and pins; E.18.NET governs one selected network and its cross-member relations. Architecture needs to use either object without taking over its ontology or inventing an unnamed architecture bearer. The smallest stable result is therefore one qualified C.30-side account identifying the architecture and flow objects it uses and preserving the applicable architecture-use branch from :4.4a when a network is selected.

This pattern also protects functional architecture and actual-change semantics. A functional structure may correspond to a transformation-flow structure, and in some cases both views may designate the same selected `U.Structure`; that identity is not automatic. Required or desired effect remains claim content, while an actual `U.Transformation` requires the independent A.3.4 basis.

### C.30.TFS-REL:11 - SoTA-Echoing

| Practice or reference line | C.30.TFS-REL adoption | Action consequence | Boundary |
| --- | --- | --- | --- |
| E.18 one-TFS discipline and E.18.NET network discipline | Adopt E.18 as owner of one TFS, paths, crossings, and valuations; E.18.NET as owner of one selected network, member-local references, and cross-member relations. | Name the TFS or network and the architecture question. For a network choose the branch in §4.4a. Explain what the transfers establish for that use and when to revisit the conclusion. | Neither flow-structure owner becomes generic architecture or architecture-description ontology. |
| ISO/IEC/IEEE 42010:2022 and multi-view architecture practice | Adapt view and correspondence discipline to architecture-to-transformation-flow reliance. | Transformation-flow views relate to actual architecture relations, selected structures, structural views, or conditional descriptions through C.30, C.30.AD, C.30.ASV, and correspondence claims/relations. | Architecture views do not become proof, evidence, gates, decisions, required-effect realization, or actual transformation by view status alone. |
| MBSE and SysML v2 view and relation practice | Adapt model-derived flow views and path views as descriptions derived from a model publication or edition. | State which model edition the description uses, which flow it represents, what connections a reader can establish, which it leaves open and what conclusions that allows. | Tool models or query results do not establish FPF E.18, C.30, A.3.4, or E.17.0 relations without their defining predicates and case facts. |
| Neural-network dataflow and GonzoML architecture-operation corpus | Adopt practitioner recognition for block replacement, path selection, memory/cache placement, MoE expert selection, pruning, distillation, ablation, and compute/memory/latency tradeoffs. | Keep source labels with `C.30.STRAT` until the values are recovered; C.30.TFS-REL applies only when recovered flow structure changes the architecture move. | Benchmarks, ablations, pruning masks, or search outputs do not become evidence, assurance, gate passage, actual transformation, or architecture decision by themselves. |
| Theory of Code Space (arXiv:2603.00601) code-agent relation graph probing | Adapt component-belief statuses from {observed, inferred, unknown} and partial-observability warnings to relation-graph use. | Interpret each relied-on link under the relation rules for that source edition. If an omitted connection could change the answer, identify the extraction or probe, the observation class and unexplored regions, and say when to return to the source. | Do not mint `U.CodeSpace`; probe output alone does not prove internal belief or establish architecture adequacy, assurance, or a release-evidence claim. |

**Currentness boundary.** Inputs are E.18 TFS semantics and pins; E.18.NET network identity, cross-member relations, and row-locator resolution when selected; the chosen network architecture branch and its named holons, relation refs and claim content; C.30/C.30.AD/C.30.ASV architecture-side rules; observation class; required-versus-actual status; and non-flow governors named in `C.30.TFS-REL:4.3`. Trace dependent uses through §4.6. Update the affected reference, branch, row locator, correspondence, hidden relation-structure return condition, admissible-use boundary, or governing-pattern assignment.

### C.30.TFS-REL:12 - Relations

Builds on: `C.30`, `C.30.AD`, `C.30.ASV`, `A.22`, `A.6.F`, `A.3.4`, `E.18` for one TFS, `E.18.NET` for one selected conforming network and obtaining cross-member relations, `E.17.0`, `E.24.PUB`, `A.7`, `E.10`, `C.2.P`, and `F.18`.

Coordinates with:

- `C.30.STRAT`;
- `C.32.P2S` when architecture-to-transformation-flow grounding is one stage of problem-to-structure architecturing;
- `C.32` when selected transformation-flow variants become candidate architecture inputs;
- `C.33` when transformation-flow relation descriptions capture or lose selected architecture structure;
- `C.34` when transformation-flow claims must be preserved across a mapping, model, generated output, or realization;
- `C.35` when a generated or discovered carrier may seed synthesis;
- `A.15.1` for Work occurrence;
- `A.15` for Method/Work alignment;
- `A.20`, `A.21`, `A.10`, `G.6`, `B.3`, `C.28`, `C.29`, `C.16`, admitted measurement, selection, or candidate-set governors;
- `A.6.M` module-claim repair and direct interface owner;
- `A.6.5` when reusable relation-participant typing is needed;
- `A.6.0` when a signature declaration is being made.

Related claims stay with their governing patterns:

| Governing pattern | Related claim or use |
|---|---|
| `C.30.STRAT` | Stratification wording and source-label repair |
| E.18 | One selected TFS, path, crossing, and flow valuation |
| E.18.NET | Network identity and cross-member relations |
| E.18.2 | Mathematical descriptions |
| C.29 | Mathematical representations and lens use |
| C.30 | Direct architecture relations and selected-structure adequacy |
| C.30.AD | Description identity/use |
| E.17.0/C.30.ASV | Structural-view conformance and adequacy |
| A.3.4 | Actual transformations |
| C.32.P2S | Connected problem-to-structure carry-through |
| A.6.F | Function-use repair |
| Non-flow governors named in section 4.3 | Non-flow claims |

C.30.TFS-REL governs only the bounded architecture use of the selected TFS or TFS network.

### C.30.TFS-REL:End
