## C.32.PAD - Project Architecture Decision After Candidate Synthesis

> **Type:** Architecture decision pattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.PAD:1 - Problem frame

Use this pattern when a project must commit to an architecture that will guide design, construction, operation or change. A commission to choose any conforming design can be satisfied with one qualified option. Choosing the best of several designs calls for a comparison. An agreement may already fix a design, leaving the project to establish feasibility and decide how to put the commitment into effect.

An architect or another practitioner responsible for the decision uses the pattern to settle what the project will pursue, which conditions bind it and what can be decided during implementation.

Typical entry phrases:

```text
"We have three candidate architecture configurations; which one becomes the project decision?"
"The candidate improves maintainability but worsens evidence reuse; what is the accepted trade-off?"
"Developers need to know which architectural style, method, or pattern use is now required."
"The architecture decision must say which structure is fixed by this decision and which refinement remains open."
"The ADR cannot be written yet because the decision relation is not clear."
```

**How far should the decision go?** Ask which choices by one team can prevent another from doing what the project has promised. For each dependency, identify what has to stay compatible, who can coordinate a change and when. Check which decisions a rule or agreement already settles. Leave the remaining choices to the teams wherever they can make them independently and still keep the agreement.

**What binds the project?** Record the governing act, scope, remaining choices and condition for reconsideration. If the architect was commissioned to recommend, give the intended recipient the recommendation and its grounds. If no choice is warranted yet, identify what still needs to be established or agreed. To establish what the project has undertaken, identify the act that binds it and the authority for that act. An ADR can describe either status. See the choice of a service architecture in §5.

The primary `EntityOfConcern` is `ArchitectureDecisionRelation@Project`: an architecture decision relation over one bounded architecture question with one exact composite project `U.Work` as a participant. It links that work, the decision subject, candidate basis or binding condition, selected architecture option, affected structures, architecture characteristics, rationale, accepted losses, consequences, method and work expectations, publication projection, evidence or eval exits, and reopen conditions.

`ArchitectureDecisionRelation@Project` is not a new `U.*` kind. `@Project` is a compatibility and retrieval cue, not the source of project identity or scope. The relation is project-local only when `projectWorkOccurrenceRef` identifies the exact composite `U.Work` that participates in it. When another slot becomes load-bearing as an FPF object, recover the subject pattern for that object.

The **system-of-interest (SoI)** is the product System that a particular extended enterprise is organized to create, change, sustain in use or retire. A.1.STM:4.1 explains how to recover that organization, the agents' objectives and agreements. The decision's described holon can be the creator organization itself. Choose its architecture in light of the capability needed for the product use, and state which local result the work must establish and how it will be accepted under A.1.STM:4.1.1. The organization remains a creator when its development has a separate budget, contract or external provider, or when the business is sold. A distinct usable machine or component supply can have its own product SoI under that pattern's receiving-use and fitness grounds. Keep every product demand and shared condition that can change this decision. The singular System reference below addresses one designation; preserve other relevant designations and relations separately rather than binding a plurality to it.

When this decision designates a **project system-of-interest**, `projectSystemOfInterestRef?` names only an independently admitted existing `U.System`. Before identity inception, keep the intended referent in `intendedProjectSystemClaimRef?` as `U.WorkPlan`, decision, system description, or other claim content. A local kind is named separately in `systemOfInterestKindRef?`, while `systemOfInterestClassificationRef?` cites an independently obtaining classification judgment; neither entails an assignment. A current assignment uses separate species and occurrence refs, and the occurrence's holder is that System. Route any source phrase such as `SystemOfInterestRole` through `E.10.ROLE` before filling these fields. A taxonomy or scheme is not assignment content. Designation, kind, classification, assignment, Work, change, use facts, and the decision remain distinct. When a compound project-selection claim is needed, use A.15.6:4.1a to construct or reuse its sufficient local semantics and test the required facts. Return `missing-substrate[project-selection-conjunction]` only when the needed operator semantics are unavailable; retain unknown or failed case facts as those distinct outcomes.

When the decision uses a transformation-flow network, `transformationFlowStructureNetworkRef?` names only an independently selected E.18.NET `TransformationFlowStructureNetwork@Context <: U.Structure`; `projectNetworkSelectionResultRef?` may cite the separate C.2.1 judgment about why that network answers the project question, and `architectureTransformationFlowStructureRelationRef?` cites C.30.TFS-REL when architecture use is current. A network record, a C.32.CONWAY frame or exact pair row, and this decision create no network member, cross-flow occurrence, architecture-influence occurrence, architecture relation, or other world-side fact.

A team writes an architecture record, diagram, shortlist, ranking, or local choice without a recoverable architecture decision relation to exact project work. Later workers cannot tell which architecture configuration is selected, which structures are affected, whether the decision fixes a method and, if so, which one, which losses were accepted, or when the decision must be reopened.

Practitioners performing the project work can turn a candidate palette into one governed decision relation that can guide work, be described in an ADR-like record, support review, and be reconsidered as the architecture evolves.

Recover the decision to be made. Compare the feasible options if their differences affect the choice. If a binding condition fixes the design, identify it and check whether the project can fulfill it. State what the project commits to, how that affects subsequent work and what could reopen the decision.

Another practitioner can recover why the project will pursue this design, the structures and commitments affected, any alternatives and losses considered, the consequences for methods and work, and the conditions for reopening it.

Not this pattern when the current work is candidate synthesis, architecture-description adequacy, ADR publication projection, adequacy evaluation, evidence, assurance, gate passage, local choice, or performed work. Use the pattern for the next question named in `Relations` for those claims.

Show which choice is proposed or has been made, what would follow from it and what remains open. To report a binding decision, establish who made it and on what authority (§4). The following form can describe `ArchitectureDecisionRelation@Project`; ordinary prose can carry the same required values, and optional or inapplicable branches need not be filled:

```text
ArchitectureDecisionRelation@Project:
  decisionId:
  projectWorkOccurrenceRef: U.EntityRef constrained to exact composite U.Work
  projectSystemOfInterestRef?: U.EntityRef constrained to one independently admitted existing U.System
  intendedProjectSystemClaimRef?: U.WorkPlan, decision, system-description, or other claim episteme ref before identity inception
  systemOfInterestKindRef?: U.KindRef resolving to one exact local system-role kind
  systemOfInterestClassificationRef?: U.RelationRef resolving to the exact classification judgment for projectSystemOfInterestRef under systemOfInterestKindRef
  systemOfInterestAssignmentSpeciesRef?: U.RelationKindRef constrained under U.SystemRoleAssignment
  systemOfInterestAssignmentOccurrenceRef?: U.RelationRef constrained to an obtaining occurrence of systemOfInterestAssignmentSpeciesRef, with participants, applicability, extent, and projectSystemOfInterestRef as holder recoverable
  decisionSubjectRef:
  describedHolonRef:
  decisionQuestion:
  intendedDecisionUse:
  claimScopeRef: U.ClaimScope
  decisionWindowRef:
  candidateBasisRefs?: qualification of a sufficient option or the basis for comparing alternatives
  bindingConditionRefs?: rule or agreement that settles a particular design choice
  comparisonOrSelectionRefs?
  structuralInformationLensUseRefs?
  holonTransitionOrBOSCTriggerRefs?
  architectureInfluenceCorrespondenceRef?: C.32.CONWAY frame or exact pair-row ref
  transformationFlowStructureNetworkRef?: exact independently selected E.18.NET TransformationFlowStructureNetwork@Context ref
  projectNetworkSelectionResultRef?: exact C.2.1 result episteme whose EntityOfConcern is transformationFlowStructureNetworkRef
  architectureTransformationFlowStructureRelationRef?: exact C.30.TFS-REL use/trace ref when architecture uses that network
  selectedArchitectureOptionRefs:
  selectedStructureEffects:
    - structureKindRef:
      selectedStructureRef:
      decisionEffect:
      relationFunctionClaimRef?: exact defining or constraining ClaimGraph when rule identity matters to this decision
  bindingConstraintRefs?: agreed conditions and applicable rules that the selected design must continue to meet
  feasibilityBasisRefs?: physical limits, available resources and assumptions behind the feasibility judgement
  noLiveTradeoffReason?: when the decision involves no trade-off
  architectureCharacteristicTradeoffs?:
    - architectureCharacteristicRef:
      criteriaRowRef?
      expectedGain:
      acceptedLoss?: when the choice entails this loss
      evalResultRef?
      guardrailRef?
  rationaleRefs: grounds for the choice, including who adopted it and on what authority if the project has made a decision
  rejectedOptionRefs?: when an option was considered and rejected
  consequenceRows:
  architectureDescriptionRefs:
  methodUseInstructions?: when the decision prescribes a way of working
    - methodDescriptionRefOrPatternRef:
      expectedStructureEffect:
      intendedPerformerSystemRef?: U.EntityRef constrained to U.System
      intendedPerformerKindRef?: U.KindRef
      intendedPerformerClassificationRef?: U.RelationRef resolving to an exact classification judgment
      currentPerformerAssignmentSpeciesRef?: U.RelationKindRef constrained under U.SystemRoleAssignment
      currentPerformerAssignmentOccurrenceRef?: U.RelationRef constrained to an obtaining occurrence of currentPerformerAssignmentSpeciesRef, with participants, applicability, extent, and intendedPerformerSystemRef as holder recoverable
      plannedAssignmentRef?: plan, policy or decision stating which assignment is needed, on what terms and any intended performer
      actualImplementationWorkRef?: U.EntityRef constrained to U.Work
      actualImplementationWorkAttributionRef?: U.RelationRef constrained to one obtaining F.6 performedUnderAssignment relation, only when the instruction represents attribution
      responsibilityRelationRef?: U.RelationRef resolving to an independently obtaining admitted domain relation
      responsibilityMissingGovernor?: exact A.6.RCD result when responsibility is required but no predicate is admitted
      authorityRelationRef?: U.RelationRef resolving to an independently obtaining admitted domain relation
      authorityMissingGovernor?: exact A.6.RCD result when authority is required but no predicate is admitted
      permissionRelationRef?: U.RelationRef resolving to an independently obtaining admitted domain relation
      permissionMissingGovernor?: exact A.6.RCD result when permission is required but no predicate is admitted
      commitmentRelationRef?: U.RelationRef resolving to an independently obtaining admitted domain relation
      commitmentMissingGovernor?: exact A.6.RCD result when commitment is required but no predicate is admitted
      workBoundaryRef:
      readinessOrGateExitRef?
  architectDeveloperSplit:
    decisionFixedStructureRefs:
    openRefinementScopeRefs:
    sourceReturnCondition:
  publicationProjectionRef?
  evidenceOrAssuranceExitRefs?
  governanceExitRefs?
  reopenConditions:
  supersedesDecisionRefs?
  status:
```

The decision result must make its selected option, affected structures, criteria and trade-offs, scope, window, consequences and status recoverable. The relation and a description of it remain distinct; no second generic result or context record is required.

For an older `intendedAssignmentRequirementRef`, read the cited plan, policy or decision. Carry into `plannedAssignmentRef` what it settles, including any qualifications, scope and timing. If it leaves the performer open, identify who can assign the work. To report an assignment in force, establish which assignment took effect and what work it covers.

The field names in this first-output form are publication-friendly filled-reference fields. Durable relation positions must be expressible through `A.6.5` SlotSpecs: each position has a local `SlotKind`, an admitted `ValueKind`, and a by-value or concrete `RefKind` filling mode. A field name such as `decisionSubjectRef` is not a SlotKind, not a U-kind, and not an ADR heading; it is the filled-reference field by which this relation record points to the value governed by the slot-bearing relation.

When an instruction cites actual implementation Work, recover each performer through A.13 and let `actualImplementationWorkRef` name the `U.Work` occurrence independently admitted through A.15.1. Assignment species and occurrence fields remain optional neighboring claims. Add `actualImplementationWorkAttributionRef` only when the instruction or receiving use represents precise assignment-bound attribution through the same obtaining A.13 assignment; missing or failed F.6 attribution alone leaves the Work ref intact while the referenced Work's independent A.13/A.15.1 grounds hold. The decision record creates none of these facts.

### C.32.PAD:2 - Problem


Architecture synthesis produces candidates; the Systems performing project Work need a decision, while any local system-role kind, assignment species, authority, or responsibility claim remains a separate fact established through its own pattern. The decision is not the candidate palette, the declared selected-set result, its publication, the architecture description, or the ADR file. It is the architecture decision relation that identifies the composite project Work, says which architecture option is now pursued for it, and records what follows from that selection.

The problem is difficult because architecture decisions sit between structures and Methods. C.30 keeps an obtaining `ArchitectureRelation` with its holon and selected `U.Structure` separate from an `ArchitectureClaim` carrying candidate, required, desired, or expected content. To find what the decision fixes for the developers, try a different way to arrange the parts. Check what would have to connect differently or would now depend on something the project requires to stay separate. The project may also tell the developers to follow a particular method description, architectural style or pattern, or limit the work they can undertake. A client–server requirement can fix a structure while leaving teams free to choose how to build it. Requiring a joint review before changing the shared interface fixes part of the Method too. The decision relation must keep actual or modal structure content, intended Systems, local kinds, separate System-classification judgments, planned and current assignments, plans and commitments, permissions and authority, and actual Work as separate branches. Route unresolved role wording through `E.10.ROLE`. When C.32.CONWAY supplies an influence-source architecture or selected structure, that source remains non-agentive and does not become the performer.

The architecture decision can fix selected structures while leaving other design choices open, either for the same holon or for its constituents. In this pattern, “refinement left open” names those unresolved design choices. State the fixed structures, the open choices, the source detail that must remain recoverable and the result that can reopen the decision. A constituent is located by the composition relation; any additional claim of model refinement requires B.5.MR's comparison. If these boundaries are missing, the decision becomes either empty advice or uncontrolled micro-management.

Finally, architecture decisions are evolutionary. They are made under current candidate knowledge, current characteristic criteria, current eval readings, and current organization or tool constraints. They should be explicit enough for present work and cheap enough to supersede when a better candidate, changed characteristic pressure, or architecture-influence/transformed-side fit changes.

C.32.PAD makes the decision relation recoverable for later use. Drafting its description can help develop the decision; a published account must distinguish a proposal from a decision that has been made.

### C.32.PAD:3 - Forces

| Force | Tension |
|---|---|
| Candidate plurality | Several candidate configurations can be valid under different trade-offs, while project work needs one current direction or a bounded exception. |
| Trade-off visibility | Architecture characteristics compete; a decision that hides accepted losses cannot be responsibly executed or reopened. |
| Structure and method coupling | State how the parts of the whole concerned are or should be arranged. The project can fix what the arrangement must achieve while leaving developers free to choose how to achieve it, or prescribe the method too. |
| Work split | Structures fixed by the decision and refinement left open must be separated without severing source return. |
| Evolution | A decision must close enough work for now while staying reopenable when context, eval readings, or candidates change. |
| Publication pressure | Teams often want an ADR file before the decision relation is recoverable. |

### C.32.PAD:4 - Solution

Identify the rule, charter or agreement that gives someone the right to commit the project to a design. Check which choices it covers and whose agreement is still needed. Without that authority you may be able to prepare a recommendation. Work out who can take it forward. Work back from the uses at stake. Trace what the recipients rely on and distinguish agreed uses from those still under consideration. Which relations among the parts make those uses possible? Which changes can one team make without consulting others?

**Derive the limits of independent choice.** Follow a local change through the interfaces and shared resources it affects. For an exchange, establish what one party may supply and what the other can accept. For a shared resource, work out which demands can coincide and what capacity will then be available. When revising a body of knowledge, trace each conclusion the project needs to retain to its premises and the rules used to derive it. Try the permitted revisions together. Can the responsible teams still establish all the required conclusions from compatible premises in time? Another argument may suffice unless the project also requires the original grounds. If a team must choose what evidence to preserve before learning which revision will arrive, check that its preparation serves every revision still possible to it ([C.32.MWA.PP §4.7.2](89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp472---what-must-we-prepare-before-we-know-which-work-will-be-needed)). Two changes can each work with the current design and fail when made together.

To leave choices independent, show how the shared condition will hold across the combinations the teams are allowed to choose. At an interface, each receiving party has to handle the full range that can reach it. For a shared resource, check the combined demand against capacity, taking account of any rule that already prevents simultaneous use. If choices interfere, agree limits within which teams can still decide independently or specify who will coordinate the affected changes and before which decision.

Distinguish what is feasible from what the parties have agreed. An estimate can change when capacity changes. A design that becomes feasible may still call for a change to an agreement. Record the affected structures, the basis of the choice, the losses accepted, what stays open and which findings would reopen the decision. When the commission is to recommend, identify who will decide and which consequences depend on adoption.

Work in this order:

1. Name the composite project `U.Work` participant and the decision subject: described holon, decision question, intended use, ClaimScope, decision window, and status. If the decision designates a project system-of-interest, recover the named extended enterprise and agreement grounds under A.1.STM:4.1; cite the existing `U.System` or the pre-inception intended-system claim. Add a local kind only when it is current, add a separate System-classification judgment only when that judgment independently obtains, and add an assignment only through its separately declared A.2.1 species and obtaining occurrence whose holder is that System. Route `SystemOfInterestRole` source wording through `E.10.ROLE`; establish every Work, change, and use fact through its own predicate and pattern. For a needed compound project-selection claim, apply A.15.6:4.1a to its sufficient local semantics and case facts. Return `missing-substrate[project-selection-conjunction]` only for unavailable required semantics; missing or failed facts retain their own outcomes.
2. Identify what is still open to choice. If a proposal is missing, use C.32 §4, step 4 to build one. Work out which proposals would support the intended uses with the resources available and which would meet the project’s obligations. Where the answers differ, identify the gap before choosing. Give the basis for the chosen design. If the commission permits any conforming option, identify the option and how it meets the binding conditions. If the decision turns on a preference, cite the alternatives compared. Identify the condition that fixes the design when a prior commitment settles it. For a binding choice, check whether any implementation remains feasible and what the project can still decide. When the decision calls for comparing alternatives, use `C.32` for the candidate palette, `C.32.MLAO` for residual-reducing multilevel candidate frames, `C.32.CONWAY` when an influence-source architecture and transformed-side architecture content shaped the candidate, and `C.32.FAIL` for repaired candidate errors. Cite a C.32.CONWAY synthesis frame while either side is modal or the direct influence relation is unresolved; cite an exact pair row only for its already obtaining direct occurrence and two obtaining C.30 architecture-relation participants.
3. Cite comparison or selection input only when it exists. Use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `G.5` for selected-set result declaration, and `C.11` for local choice. For publication, use `E.24.PUB` for the occurrence and audience availability; add `E.17` when a source-backed face and source return are needed.
4. State the selected architecture option or bounded exception. Name the affected structures and explain how they bear on the choice. A pattern reference can locate a rule. When the decision depends on the identity of that rule, resolve `relationFunctionClaimRef` to its defining or constraining ClaimGraph. A decision in force can already fix the boundary for later work. To report actual operating behavior, establish what happened in the relevant use. To attribute an improvement to the chosen design, justify the comparison with the relevant alternative.
5. Record the architecture-characteristic trade-off, or why no live trade-off is needed. Reuse adequate criteria, readings and explanations. Use `C.32.ACS`, `C.32.ACE`, `C.16`, `C.25` or `C.31` for the particular missing criterion, evaluation, measurement, quality bundle or modularity/scale claim. Recover description correspondence and relevant loss through `C.30.AD`; use `C.29` when mathematical representation choice, transfer or reliance remains unresolved. None of these inputs decides the architecture by itself.
6. Record the rationale and consequences. Identify any rejected options and the losses the project accepts. For organizational architecture, explain how the selected structure can provide the needed capability for the named products, which provision and cooperation it relies on, and who is entitled to accept a consequential change to their commitments. Keep expenditure, financing and expected product benefit distinguishable. A rejected option can remain useful as a stepping stone or archive item; do not turn it into a failure unless the receiving failure pattern is triggered.
7. Relate the decision to the architecture descriptions it uses. Work back from the intended use to the relations it requires. Could two arrangements fit the same view yet differ in what the user can do or justify (C.30.AD §4.3)? Can the user recover the difference from an accessible source in time? Use `C.30.AD` for architecture-description adequacy and `C.30.ASV` for selected-structure view adequacy. A diagram, model, file, or view can describe the decision basis; it does not become the decision relation.
8. Start with the obligations that bind the design. For each kind of change left to the developers, trace what users and other teams rely on in the affected parts, interfaces, resources or procedures. Include changes they might make together (§4). State what the developers must still supply, which limits bind them and which choices remain theirs. For a prescribed procedure, identify the rule, agreement or authorized decision that fixes it, the work it covers and what it is meant to achieve. If an implementation choice would break a shared condition, specify when to bring it back for a joint decision. Use `A.15`, `A.15.1`, `A.15.2`, `A.15.5`, `A.6.M`, `E.8`, `E.11.PUR`, and `C.24` according to the live claim.
9. State the architecture-to-refinement boundary. Name selected structures fixed by the decision, refinement scopes left open, source-return conditions, readiness exits, and patterns for any later governance question. For creator development, carry the finite local result and the evidence needed to accept its promised capability into the work boundary. Remaining product-use uncertainty does not make that local work endless; local completion does not establish every later product effect. When level or whole-change wording leaves the boundary unclear, use `C.30.STRAT` or `B.2.P` to recover its meaning. Use `B.2` for a remaining question about retaining or reidentifying the whole; keep an existing-whole answer when its supported explanation is sufficient, and preserve unresolved grounds; cite the resulting claim in `holonTransitionOrBOSCTriggerRefs?` when needed.
10. Use `C.32.ADR` when an ADR-like description is needed, and `E.24.PUB` for actual publication and audience availability. Add `E.17` when a source-backed face and source return are needed. The description must retain whether the decision is proposed, made or superseded.
11. Add the evidence, assurance, gate or governance grounds required by the claims being made. Use the subject rule for evidence support, `A.10` for a needed replayable source-to-use account, `B.3` for assurance, `A.21` for a gate and the applicable governance rule for authority.
12. State when to reconsider or replace the decision. Reconsider it when a change in use, priorities, operating circumstances or commitments can affect the choice. Also reconsider it when the candidate basis changes, a protected architecture characteristic crosses its guardrail, an independently typed influence-source structure or arrangement no longer fits the transformed-side actual or modal architecture content, a stronger source changes the accepted loss, or the decision's method-use instruction proves unusable.

If one project question uses an E.18.NET network, first establish under A.22 and E.18.NET which flows and connections belong to that network. Use that selection here. A persistent project-network judgment stays in its C.2.1 result episteme under A.15.6, and C.30.TFS-REL explains how to use that result in the architecture decision. A C.32.CONWAY exact pair row may be cited in `architectureCorrespondenceRowRefs[]` of a network record, but that citation is only a qualified reading: it adds no network member or cross-flow occurrence, and PAD repeats none of the network's member, relation, constraint, endpoint, or use-frame fields.

#### C.32.PAD:4.1 - Decision readiness

You can develop a proposal while writing. To draft a decision for adoption, identify the composite project `U.Work`, the candidate basis or the condition that fixes the design, the affected selected structures, the trade-offs that matter or why none is at issue, the expected consequences for the work, the conditions for reopening the choice (§4.3), and any triggered `holonTransitionOrBOSCTriggerRefs?` or `structuralInformationLensUseRefs?` needed to preserve source return. When system-of-interest local-kind, separate System-classification, assignment, architecture-influence, or network fields are present, the applicable A.15.6, A.2 and A.2.1, C.32.CONWAY, E.18.NET, and C.30.TFS-REL preconditions must already be satisfied or the reference remains absent.

If a contract already fixes the interface, establish which interface it requires, whether the design can satisfy it and which choices remain with the project. If the interface clause rules out every feasible implementation, establish whether anyone can revise it. If so, take the conflict to them. Otherwise report why no permitted implementation works. The existing terms govern until a change takes effect. One option you can implement on those terms can settle feasibility. Before calling it the only option or the best, define the range covered by that claim. Could a different division of the system have escaped review because [the designers had no way to develop it together](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives)? Check whether the comparison or its supporting argument covers the omitted alternatives. For uniqueness, identify what an option must satisfy to count and show why each rival fails on at least one of those grounds. For a unique feasible implementation, include the actual limits on what the project can build as well as the constraints it must respect. For a claim of superiority or equality to every admissible rival, establish that comparison under the agreed rule. An option that none outranks can still be incomparable with some. If the grounds fall short, narrow the claim or reopen the search. Use C.32 to construct alternatives when the decision can still turn on their differences. If the decision lacks adequate architecture criteria, use `C.32.ACS` or `C.25`; a separate new row is unnecessary when the needed criterion is already recoverable. If the decision only says "the metric is best", recover the affected structure, criterion, loss and comparison basis through the applicable `C.32.ACE`, `C.16` or `A.19.CPM` contribution. If a required work Method is unclear, use its subject pattern and `A.15` for the relevant work claim. If an existing system, role assignment, project-network judgment, network selection, architecture use, or influence pair is unresolved, require its subject pattern and keep only the designation, modal claim, candidate frame, or explicit stop in PAD.

A creator-architecture decision uses the product-use, capability and local-result connection from A.1.STM:4.1.1. If the needed resources, cooperation or authority are unresolved, keep the dependent capability or implementation commitment conditional. The decision can select bounded research with its own epistemic acceptance or another supported local result. For shared creators, an accepted loss must identify the affected product commitments and the decision basis that permits changing them; one product's improved metric supplies neither.

#### C.32.PAD:4.2 - Constructive architecture decision path

Some decisions tell a team how to build, change or maintain an arrangement. Follow what the team supplies to the parts or partners that use it. To find out what the design must still allow, trace a change that a team needs to make on its own. Try making that change while the other teams carry on with their work. Where would another team have to act, stop or agree? Check which connections the project requires, which it forbids and which it leaves open. A restriction on a direct connection might allow the same exchange through an intermediary. Check the scope of the rule before forbidding the exchange itself. Establish which procedures were already binding and which the project has adopted in this decision. Try a different way to supply the same result. Check whether it would meet the obligations of all parties, including any rule on how to do the work. If the project chooses a common procedure to coordinate work, explain what depends on that coordination and who made the choice. The authority to prescribe a procedure can differ from the authority to change the agreement it serves.

A plan can name a prospective performer or leave the choice open. To report a current assignment, a permission or a commitment, find the act or rule and the facts that establish it. For the prescribed work identify the following:

- which parts need to work together and how, which interactions the decision rules out and under what conditions. Include requirements on the arrangement of the parts themselves. For a connection that must continue, cite the actual architecture relation and selected structure. For a proposed arrangement, cite the `ArchitectureClaim` that specifies it and say whether the project requires, permits or expects it;
- any method description, architectural style, pattern use or work practice the decision prescribes, and what the team can choose;
- the intended System when known; an optional local kind and an independently optional System-classification judgment; any current assignment through separate species and obtaining-occurrence refs whose holder is that System; and any merely intended assignment as plan, policy, or decision content rather than an occurrence;
- any responsibility or authority claim under its direct predicate, with the required participants, applicability and identity. An obtaining claim needs satisfying case facts; a prospective allocation states its intended participants and conditions without asserting a current occurrence. Use A.6.RCD for a missing predicate, and distinguish that from unknown facts or a failed applicable test;
- the expected structure effect on the described or transformed-side holon, kept modal until its direct C.30 architecture predicate obtains;
- the work-planning boundary and readiness or gate exit;
- the source-return condition and reopen trigger.

After the work, check which structures actually changed. A team can follow the prescribed procedure and still miss the intended effect. A team free to choose its procedure can achieve the effect by another route.

#### C.32.PAD:4.3 - Minimum sufficient relation and slot-change impact

Start from what each recipient must be able to decide, do or justify under this decision. Use what each could obtain and apply by then. Try leaving out a detail. Could two decisions then fit the account yet differ in what binds the project, the grounds for its choice, the changes still open to someone or when to seek agreement? Keep that distinction recoverable with the information required by §§4–4.2. Repeat the check on the proposed account after all omissions, since several details may carry the same distinction. For a decision that fixes both an interface and a review procedure, see the OrderFlow decision in §5.

When a filled field changes, repair the smallest declaration or claim record that carries the changed content:

| Changed filled field | Immediate repair locus |
|---|---|
| `candidateBasisRefs` or `selectedArchitectureOptionRefs` | Use `C.32`, `C.32.MLAO`, comparison or selection inputs, then update PAD before ADR projection. |
| `bindingConditionRefs`, `bindingConstraintRefs` or `feasibilityBasisRefs` | Check what the current rule or agreement still fixes and which choices it leaves open. Reassess feasibility when resources or operating conditions change and revisit the choices that relied on it. A change in acceptable cost can reopen the choice even with the same estimates. Where the best available option calls for an amendment, take it to those who can change the agreement. Use the terms in force until an amendment takes effect. |
| `projectSystemOfInterestRef?`, `intendedProjectSystemClaimRef?`, `systemOfInterestKindRef?`, `systemOfInterestClassificationRef?`, `systemOfInterestAssignmentSpeciesRef?`, or `systemOfInterestAssignmentOccurrenceRef?` | Use A.15.6 for actual-versus-intended designation and the compound-selection stop, C.3/A.2 for the exact local kind and its separate classification judgment, and A.2.1 for the declared assignment species and its separately obtaining occurrence. Route unresolved role wording through `E.10.ROLE`. Keep every independently obtaining Work, change, and use fact; remove any reference the decision alone was being used to prove. |
| `architectureInfluenceCorrespondenceRef?` | Use C.32.CONWAY. Keep a frame for modal or unresolved sides and cite an exact pair row only for the already obtaining direct occurrence and its exact C.30 architecture-relation participants. |
| `transformationFlowStructureNetworkRef?`, `projectNetworkSelectionResultRef?`, or `architectureTransformationFlowStructureRelationRef?` | Use E.18.NET for exact network identity, A.15.6/C.2.1 for the project-question judgment, and C.30.TFS-REL for architecture use. Update or remove only the affected refs; do not copy or repair network members, relations, constraints, endpoints, or use frame inside PAD. |
| `selectedStructureEffects` | Repair the architecture claim or selected-structure view in `C.30`, `C.30.AD`, or `C.30.ASV`; then update PAD consequences. |
| `architectureCharacteristicTradeoffs` | Reconsider the choice under the current terms. Repair any affected criterion, reading or comparison (§4). |
| `methodUseInstructions`, `plannedAssignmentRef` or `architectDeveloperSplit` | Identify who can revise the prescription and what stays fixed by other agreements. Repair Method, plan, intended-System, local-kind, separate System-classification, assignment, actual-Work, readiness, and work-boundary claims through their subject patterns. Route unresolved role wording through `E.10.ROLE`; use `A.15`, `E.8`, `E.11.PUR`, or `C.24` only for the claim that pattern defines, constrains, or tests. |
| `holonTransitionOrBOSCTriggerRefs?` | Use `B.2.P` for wording and claim-kind recovery; use `B.2` only when the decision depends on whole reidentification. |
| `structuralInformationLensUseRefs?` | Recheck the mathematical assumptions. Trace the calculation back to the proposed arrangement. Try changing a part or connection in a way the model would miss. Check whether that could make the proposal unworkable, undermine the reason for choosing it or change what the project is committing to. State what the calculation can settle and which of these questions still need evidence. Use C.29 when representation choice, transfer or reliance remains unresolved; return to source when a consequential loss changes. |
| `publicationProjectionRef?` | Repair the projection through `C.32.ADR`, any source-backed face through `E.17`, and actual publication/availability through `E.24.PUB` as applicable; do not rewrite the decision by template pressure. |
| `reopenConditions` or `supersedesDecisionRefs?` | Update PAD and the active ADR-like projection; old decisions remain historical unless a governed archival policy says otherwise. |

### C.32.PAD:5 - Archetypal Grounding


**Software service architecture.** To decide what to fix across teams, trace which exchanges can wait and which decisions depend on a reply. In the order system, fulfilment can receive an order event later, but the seller has agreed to confirm payment authorization before accepting an order. The platform team compares synchronous calls, event delivery and a shared kernel. It wants to replace a fulfilment service without changing the order service. Under the Q3 charter it chooses a stable order event for the handoff, keeps the payment check on the acceptance path and adopts the joint review specified below. Teams can choose internal implementations that preserve those agreements. The platform team accepts the extra work of coordinating schema versions and reopens the payment design if payment volume leaves the assessed range or the measured delay exceeds the agreed limit. For the general test of what to keep in the account, see §4.3.

**Example of a decision that fixes both an interface and a procedure.** In this project the platform team has authority under the Q3 project charter to decide how services exchange orders and how teams change the shared schema. The seller’s agreement with customers governs when it can accept an order. Changing the seller’s agreement falls outside the platform team’s authority. Here is a compact account of its decision.

```text
ArchitectureDecisionRelation@OrderFlow:
  decisionId: OrderFlowArchitectureDecision-2026Q3
  projectWorkOccurrenceRef: ProductFamilyQ3OrderArchitectureWork, exact admitted composite U.Work
  decisionSubjectRef: order-integration architecture for product-family Q3
  describedHolonRef: product-family order-flow system
  decisionQuestion: which candidate architecture should guide Q3 order-flow implementation?
  intendedDecisionUse: direct the Q3 implementation work while preserving the stated refinement boundary
  claimScopeRef: order-flow architecture for ProductFamilyQ3OrderArchitectureWork
  decisionWindowRef: accepted for Q3 implementation; reopen on a listed trigger or superseding decision
  candidateBasisRefs: [C32CandidatePalette:order-flow-2026-06]
  selectedArchitectureOptionRefs: [event-carried integration with payment exception]
  selectedStructureEffects:
    - structureKindRef: module structure
      selectedStructureRef: order events between service modules
      decisionEffect: choose the event boundary to support service replacement under the agreed event meanings and delivery conditions, and accept the cost of coordinating schema changes
  architectureCharacteristicTradeoffs:
    - architectureCharacteristicRef: substitutability
      criteriaRowRef: C.32.ACS order-flow substitutability criterion
      expectedGain: service replacement without order-flow rewrite
      acceptedLoss: additional schema-version coordination
      guardrailRef: version-skew eval band
  rationaleRefs: Q3 charter and platform team decision to coordinate schema changes across independently deployed services
  consequenceRows: retain the payment check before order acceptance and review schema changes across supported versions
  methodUseInstructions:
    - methodDescriptionRefOrPatternRef: Q3 joint review of schema changes before deployment
      expectedStructureEffect: compatible event schemas across service modules
      intendedPerformerSystemRef: Orders team, proposed in the Q3 plan
      intendedPerformerKindRef: ServiceTeamDeveloperSystemRole
      intendedPerformerClassificationRef: existing classification of the Orders team under ServiceTeamDeveloperSystemRole
      plannedAssignmentRef: plan to assign the Orders team to the review before implementation starts
      workBoundaryRef: schema refinement left open inside the event boundary fixed by the decision
  architectDeveloperSplit:
    decisionFixedStructureRefs: [event boundary, payment exception]
    openRefinementScopeRefs: [schema fields inside approved event boundary]
    sourceReturnCondition: return to PAD when a field change would break an accepted order, the payment exception, the event boundary or the version-skew band
  holonTransitionOrBOSCTriggerRefs?: [B.2.P: no new operational whole claimed for team-local schema refinement]
  architectureDescriptionRefs: [C.30.AD: event-flow view omits deployment and rollout structure; source-return keeps the model refs recoverable]
  publicationProjectionRef?: C.32.ADR:order-flow-adr
  reopenConditions: [payment volume outside the assessed range, payment latency guardrail crossed, schema-version coordination cost guardrail crossed]
  status: acceptedForDeveloperWork
```

The decision fixes the joint review. A team may propose another way to check compatibility, but the platform team would have to amend its decision before the team could dispense with that review. The Q3 plan names a team for the review. Check the assignment in force before relying on that team to do the review.

**Example of deriving a limit on local changes.** To add optional detail within the agreed event boundary, check that the service would still accept every form of order allowed by the contract. Keep the payment check, stay within the allowed differences between versions and make sure the required joint review of the change is complete before deployment. A newly required field can exclude a previously valid order even if the service name and version label stay the same. Check that ordinary and exception orders still have a route through the new schema.

Suppose the contract leaves the size of an internal note open. Today the sender emits at most 40 bytes and the receiver accepts up to 120. The sender proposes raising its limit to 100. The receiver proposes lowering its limit to 60. Each change works with the other service as it stands. Together they would let the sender issue an order with an 80-byte note that the receiver rejects.

For independent deployment, agree how large a note every supported receiver will accept and keep every sender within that bound. A project that controls which versions can run together can instead check each permitted pairing. If the project will use only one agreed pair, checking that pair suffices for this compatibility question. Return any change to a fixed commitment to the party authorized to amend it.

The decision determines what teams may change. Inspect the deployment to find which schema is in use. To judge whether adoption made service replacement easier, identify the replacement work and a supported comparison with the previous arrangement. The deployed schema could already have been present before adoption.

**Must the order service be able to call fulfilment?** Consider a further proposal to let fulfilment collect orders only through a queue. The project wants to replace fulfilment without changing the order service. Trace a replacement. If the sending team must enter the new service’s address in its own configuration, the handover still requires that team to act. With a queue that keeps the same address and terms, only the new consumer might need setting up. Check which orders it can read, including those already waiting. A ban on direct calls alone would leave this route open. A rule against passing order data to fulfilment at all would rule it out. Neither rule follows from seeing no direct call on the drawing. Use the decision and its grounds to establish what the teams may change.

**Manufacturing fixture architecture.** To decide which products can share a fixture, trace how each part will be held and which surfaces the tool has to reach. An adapter can locate a part accurately and still block the tool. The architect compares dedicated fixtures, one base with interchangeable adapters and a mixed cell. The decision uses the common base where the adapters preserve location accuracy and tool access together within the setup time available. Products outside that range keep dedicated fixtures. Sharing the base avoids buying a dedicated fixture for each product that can use it. In exchange, the architect accepts extra setup time within the production schedule and asks cell designers to check location and tool access together. They can choose the adapter design. If adapter complexity exceeds the agreed limit or additional adjustment or maintenance of a more complex adapter takes the cell beyond its available time, reopen the choice between a shared base and a dedicated fixture for that product.

**Project system-of-interest and network.** To decide which system the project serves, ask which product the participating organizations have agreed to change and sustain in use. To identify the work that can bring about that change, follow the contributions between the creators. A plant-modernization decision designates already admitted `PumpUnit-3 : U.System` as the project system-of-interest and cites exact composite `PumpUpgradeWork-7`. The source label `SystemOfInterestRole` is recovered through `E.10.ROLE`. In this constructed case, the operator, controller supplier and maintenance organization have agreed the alteration, provision and qualification responsibilities that organize their extended enterprise. The local `SystemOfInterestSystemRole` criterion selects the product System of that enterprise: the intended delivery use, designation, agents' decisions and agreed contributions are recoverable. Merely being under investigation would not satisfy that criterion. The kind is cited through `systemOfInterestKindRef`, and the separate judgment classifying `PumpUnit-3` under it is cited through `systemOfInterestClassificationRef`. This optional technical account serves a receiver that needs the classification; ordinary project reasoning need not introduce it. For this constructed case, the complete A.2.1 declaration of `PumpQualificationSystemOfInterestAssignment` is independently established: its assigned-kind domain contains `SystemOfInterestSystemRole`, and its predicate, applicability, participant meanings and occurrence-identity rule are settled. Case facts establish that predicate throughout the cited occurrence’s interval for `PumpUnit-3` as holder, the assigned kind and every other required participant. PAD cites the species and its obtaining occurrence `PumpUnit-3-QualificationAssignment-7` separately. A taxonomy or scheme is not an assignment participant, and neither kind, classification, nor assignment establishes Work, responsibility, or authority. Each Work-to-pump, Work-to-change, evaluation, production, or use fact keeps its own subject pattern. An independently selected E.18.NET network may connect production-system change, pump change, and qualification flows for the named project question. PAD cites that exact network, the optional C.2.1 selection judgment, and the C.30.TFS-REL architecture-use trace; it does not recreate network identity or infer cross-flow relations from a record or C.32.CONWAY pair row. If the decision needs a combined project-selection claim, apply A.15.6:4.1a to recover its local constructor semantics and required case facts. A separately materialized substrate is needed only under that pattern’s stated conditions. Return `missing-substrate[project-selection-conjunction]` only when the needed operator semantics are unavailable; distinguish unresolved case facts from an established failure of the claim.

**Method-family architecture.** In a review, what information has to survive a change of reviewer? A new reviewer needs to identify the edition examined and the evidence behind each unresolved finding. The team wants more peers to learn the method, so it chooses rotation with a shared record linking findings to passages and evidence. At handover, the incoming reviewer opens the cited edition and checks that the underlying evidence is still accessible. That extra work takes time but lets the reviewer pursue a disputed finding. It leaves local checklist design open while fixing what the next reviewer must be able to recover. For a disputed meaning of “reviewer”, use E.10.ROLE to distinguish a local kind, an assignment and who actually did the review.

**Can the modules be upgraded separately?** A tool always reinstalls both modules. If the project need only keep the version of B when upgrading A, check whether the tool can deliver that combination and whether the versions work together. If the agreement forbids reinstalling B, the present tool cannot do the job. Change the tool, provide another route or renegotiate the requirement. This production limit leaves open why the designers chose that module boundary. Could the groups responsible for the modules have proposed and tested a different boundary together ([C.32.CONWAY §4.1.1](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives))? In PAD record which dependency matters, which product structure the project chose, the intended systems, assignments and methods, and what finding would reopen the choice. To report an actual assignment, work on the tool or a change to the product, establish each on its own grounds.

**Digital-twin structural information loss.** To decide which detail can be left out of a view, test what the intended user could still establish or do without it (§4, step 7). A built-asset team publishes a 6D-style digital-twin decision view for construction planning. The view omits supplier agreements and temporary works. A planner deciding when a bay can be occupied retrieves the dates for removing temporary supports and the agreements governing their removal. A view of the finished bay alone leaves that choice open. C.32.PAD records the selected building, placement, schedule, cost, operation, and evidence structures that the decision uses; `C.30.AD` keeps the view correspondence and recoverable source structures explicit, and PAD states which accepted loss reopens the decision. Use `C.29` additionally when mathematical representation choice, transfer or reliance remains unresolved. The view count, file, and model do not become the decision authority.

**Workshop development and local completion.** The workshop and receiving organizations have agreed component-supply and acceptance obligations that organize their extended enterprise. During an admitted workshop-development project, the architect compares an additional machine, an integrated production-and-measurement arrangement and external machining for components with an agreed surface finish and order flow. The machine-only option lacks a qualified measurement Method and operator, so it cannot support the promised workshop capability. The selected option includes those contributions and material access, with capacity, cost and handover conditions checked for the affected products. The decision fixes the measurement and production interfaces, leaves detailed scheduling open within the capacity limit, and gives the responsible performers the corresponding work expectations under the independently established authority. Acceptance requires evidence that the combination can meet the agreed capability conditions; buying the machine alone closes only the acquisition result. The organizational project can finish before future components operate. A changed workload, loss of operator availability or failed product-use hypothesis can reopen the relevant decision. The components remain the product SoI throughout; the workshop's own architecture and acceptance remain explicit.

### C.32.PAD:6 - Bias-Annotation

| Risk handled | How C.32.PAD handles it |
|---|---|
| Record-before-decision drift | The account preserves the decision relation and its actual or proposed status; an ADR template does not make the decision. |
| Description-as-decision drift | Architecture descriptions remain `C.30.AD` objects; PAD records the decision relation that may cite them. |
| Metric-winner drift | Eval readings and metrics can inform trade-offs but do not select or decide by themselves. |
| Method-structure collapse | Describe the intended structures separately from any instructions about how to obtain them. Identify choices left to the teams. |
| Work-split loss | Structures fixed by the decision, refinement scopes left open, and source-return conditions are explicit. |
| Evolution lock-in | Supersession and reopen conditions are part of the decision relation. |

### C.32.PAD:7 - Conformance Checklist

| Check | What the decision establishes |
|---|---|
| `CC-PAD-1` | The exact composite project `U.Work` participant, decision subject, described holon, decision question, intended decision use, ClaimScope, and decision window are explicit. |
| `CC-PAD-2` | The decision cites candidate basis from `C.32` or a named receiving candidate pattern, or states why no candidate-set question is live. |
| `CC-PAD-3` | The selected architecture option or bounded exception is named. |
| `CC-PAD-4` | Affected selected structures are named with subject pattern refs. |
| `CC-PAD-5` | The decision carries forward the binding constraints and applicable guardrails. It records the relevant trade-offs and accepted losses, or explains why the decision involves no live trade-off. For creator development, the choice retains the affected product uses, promised capability, finite acceptance, provision conditions and authority to change commitments. |
| `CC-PAD-6` | Which effects does the decision fix? Who can choose the means? Where a procedure is prescribed, who prescribed it, on what authority, for what work and to what end? Who can change it? Distinguish the prescription from the description of the design and the work actually performed. |
| `CC-PAD-7` | The architect-developer split, source-return condition, and reopen conditions are recorded. |
| `CC-PAD-8` | Unresolved whole-transition wording uses `B.2.P`, and a remaining whole-reidentification claim uses `B.2`. Use `C.29` when mathematical representation choice, transfer or reliance remains unresolved; ordinary description correspondence and loss use their description rules. |
| `CC-PAD-9` | ADR-like publication, evidence, assurance, gate, comparison, selection, selected-set result declaration, audience publication, local choice, and work claims exit to their patterns for the next questions. |
| `CC-PAD-10` | Any project system-of-interest designation has the named extended enterprise and agreement grounds under A.1.STM:4.1. Its ref denotes one independently admitted existing `U.System`; a pre-inception intended referent stays in claim content. `SystemOfInterestRole` wording is recovered through `E.10.ROLE`; any local kind, separate classification judgment, and separately obtaining A.2.1 assignment are cited independently. Decision designation, kind, classification, assignment, and direct facts neither entail one another nor establish the missing compound project-selection truth. |
| `CC-PAD-11` | Any network ref resolves to one independently selected E.18.NET structure, its project-question judgment stays in a separate C.2.1 episteme, and architecture use docks through C.30.TFS-REL. A PAD decision, network record, C.32.CONWAY frame, or exact pair row creates no member, cross-flow occurrence, influence occurrence, architecture relation, or actual structure effect. |

### C.32.PAD:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| `ADRBeforeDecisionRelation` | The team starts from an ADR template and fills prose before the selected option, trade-off, and work consequences are recoverable. | Develop the selected option, grounds, trade-off and consequences while drafting; preserve proposal versus actual decision status. Use `C.32.ADR` for the needed description, without requiring a second record. |
| `CandidateWinnerByMetric` | One score, benchmark, or eval reading is treated as the architecture decision. | Recover the missing criterion, evaluation or comparison basis through its applicable pattern. Decide only when the affected structures, trade-offs and accepted losses support the intended use. |
| `StructureOnlyDecision` | The decision names a target structure but leaves teams unable to tell what they can change independently. | Try a change each team wants to make. Trace its effects through the connections and resources the teams share. Check permitted changes together (§4). State the expected effect, shared conditions, readiness and scope of independent choice. Cite a specific Method when the decision fixes it. Separate planned assignments from current ones and identify performers and their classification where those facts matter. Add responsibility, authority, permission, or commitment only under its independent direct predicate. If no predicate is admitted, record the missing governor. If actual Work is claimed, recover each performer through A.13 and let A.15.1 independently admit the `U.Work`. Add an F.6 ref only when precise assignment-bound attribution is consumed; its absence or failure alone leaves independently admitted Work intact. Recheck any admission premise questioned by the same finding and its dependent conclusions. |
| `MethodOnlyDecision` | The decision names a style, pattern or tool. Developers cannot tell how the parts are supposed to work together. | Trace the reason for choosing that method back to what the arrangement must achieve. Identify the required structures and the gains and losses expected from them. Use `C.30`, `C.30.ASV` or `C.32` if the intended arrangement is unclear. |
| `FrozenArchitectureDecision` | The decision has no source-return or reopen condition. | Trace the choice to a premise that could change. Identify what would undermine the choice or call for another look at the source (§4, step 12). State how to recognise that change and who can reconsider or supersede the decision. |
| `LensOrQBundleAsDecisionAuthority` | A view, structural-information lens, measurement row, Q-Bundle, or eval reading is treated as if it selected the architecture. | Use the subject predicate for the source: the mathematical rule and, when representation choice, transfer or reliance is unresolved, `C.29`; `C.25` for Q-Bundle, `C.16` for measurement, `C.32.ACE` for eval, and PAD for the actual decision relation. |
| `GovernanceByImplication` | Teams are expected to follow the decision, but no readiness, gate, evidence, assurance, or governance exit is named. | Check which steps need permission, evidence or a separate decision and when (§4, steps 8–11). Identify the rules and who can establish readiness or grant approval. Keep that determination separate from the design decision. |
| `ProjectSelectionOrRoleByDecision` | A PAD field is treated as proof that a project selected a System, or that the System gains a kind, classification, or assignment because the decision names it. | Keep the decision designation and every direct fact; recover role wording through `E.10.ROLE`, apply A.15.6, A.2, and A.2.1 independently, and construct or reuse the sufficient local compound claim only when needed. Return `missing-substrate[project-selection-conjunction]` only for unavailable required semantics, preserving separate unknown or failed case facts. |
| `NetworkOrInfluenceByCitation` | A cited network record, C.32.CONWAY frame or pair row, or PAD decision is treated as a network member, cross-flow occurrence, architecture-influence occurrence, performer, or actual structure effect. | Restore the exact E.18.NET network and direct relation patterns, use C.30.TFS-REL for architecture use, and keep expected structure effect modal until C.30 independently establishes the actual architecture relation. |

### C.32.PAD:9 - Consequences

| Consequence | Benefit | Cost |
|---|---|---|
| The architecture decision relation to exact composite project work is recoverable. | ADRs, design memos and governance files preserve the decision and its status. | Drafting can support decision work, but the record must not report an unresolved proposal as a made decision. |
| The decision identifies the scope of local choice. | Developers can tell what the parts must achieve together after a change and which procedures the project requires. | The architect has to establish how local changes affect other participants. |
| Trade-offs and accepted losses are recorded. | Later teams can reopen the decision under changed characteristics instead of guessing the original rationale. | Decisions may look less tidy because loss is visible. |
| Architect-developer split is stated. | Team refinement can proceed without losing source return. | Architecture governance must maintain split and reopen conditions. |

### C.32.PAD:10 - Rationale

C.32 supplies alternative arrangements. In C.32.PAD the authorized decision maker chooses an arrangement or a bounded exception. The choice fixes some conditions for later work. A prescription of the means needs its own grounds, since teams can often build and maintain the same arrangement in several ways.

The pattern distinguishes four objects: an obtaining C.30 `ArchitectureRelation` over one architecture-bearing holon and selected `U.Structure`; any `ArchitectureClaim` that states actual, negative, unresolved, candidate, required, desired, or expected content about the holon, relation, or structure; `ArchitectureDecisionRelation@Project`, which connects composite project Work to the selected option and declared work consequences; and `ArchitectureDecisionDescription@Project`, which can be published in ADR-like or other forms and whose project use requires the exact composite `U.Work` and an independently obtaining use relation defined by its own pattern. Optional system-of-interest, local-kind, System-classification, assignment-species, assignment-occurrence, architecture-influence, and network references retain their A.15.6, A.2 and A.2.1, C.32.CONWAY, E.18.NET, and C.30.TFS-REL subject patterns. This lets FPF reuse its existing architecture, description, Method, work, evidence, assurance, measurement, publication, project, and network patterns instead of creating a separate architecture-decision ontology for those facts.

The pattern is architecture-reusable across holon kinds, not because every decision target is itself a holon kind. The same decision relation can apply to admitted holons such as systems, organizations-as-systems, built assets, AI-agent setups, epistemes, work occurrences, or disciplines. It can also concern Method, evidence, or an exact object or relation recovered from role wording, provided those values stay under `A.3.1`, `E.10.ROLE`, `A.2.7`, `A.10`, and `A.15` rather than being admitted as holons by label.

### C.32.PAD:11 - SoTA-Echoing

These sources inform the decision-relation fields, boundaries, and reopen conditions used below.

| Source to inspect | Why this source is load-bearing here | Transfer into PAD | Blocked overread |
|---|---|---|---|
| ISO/IEC/IEEE 42010:2022 official standard (`https://www.iso.org/standard/74393.html`; IEEE page `https://standards.ieee.org/ieee/42010/6846/`) | Current official source for architecture-description requirements; it explicitly scopes itself to AD structure and expression, not architecting methods or the architecture itself. | Keep architecture descriptions as description objects and use PAD for the decision relation that may cite them. | ISO 42010 architecture-description structure does not replace C.32 synthesis, A.15 method work, or PAD decision relation. |
| Michael Nygard, `Documenting Architecture Decisions` (`https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions`) | Practitioner source for small, statused records that preserve context, decision, and consequences across time. | Use context, decision, status, consequences, and supersession as publication-relevant decision-description fields. | ADR records are not the architecture decision relation with its exact project-work participant and do not by themselves ground selected structures. |
| MADR 4.x (`https://adr.github.io/madr/`) | Current ADR practice with options, outcome, status, links, and confirmation pressure. | Preserve candidate basis, outcome and decision status, with related-decision links or confirmation/eval exits when the receiving use needs them. | MADR's broad "any decision" use is not imported as FPF architecture-decision ontology. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`) | Current practitioner source for guided incremental architecture change and source-side fitness-function wording. | Treat eval support as `C.32.ACE` inputs and reopen conditions, not as the decision itself. | Fitness-function terminology is not imported as an FPF object name. |
| Ford, Richards, Sadalage, and Dehghani, `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Current practitioner source for trade-offs, least-worst choices, and architecture characteristics under uncertainty. | Record material accepted losses and protected characteristics; explain when no live trade-off is present. | A trade-off discussion does not replace candidate synthesis, comparison, evidence, or governance. |
| NASA Systems Engineering Handbook, decision analysis and trade-study practice (`https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf`) | Non-software engineering source for alternatives, selection criteria, assumptions, limitations, recommendation, impacts, and final decision documentation. | Generalize PAD beyond software ADR practice by requiring candidate basis, selection criteria or comparison refs, assumptions or accepted losses, impacts, and decision-maker commitment. | NASA trade-study process is not imported as FPF architecture ontology and does not by itself decide the architecture. |
| Melvin Conway, [How Do Committees Invent?](https://melconway.com/research/committees.html), on delegation and the alternatives open to designers. See also [C.32.CONWAY §11](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway11---sota-echoing) on Team Topologies. | The organization of design can limit which alternatives reach comparison. | When a decision relies on coverage of the alternatives, check what participants could explore together (§4.1). For a claim about two architectures use the correspondence frame. An exact pair requires an established direct influence occurrence between two actual C.30 architecture relations. | Limits on what a tool can deliver leave the history of the design open (§5). Evidence of influence alone establishes neither who made the decision nor who performed a change. |
| Current FPF `A.15.6`, `A.2`, `A.2.1`, `E.18.NET`, and `C.30.TFS-REL` | Existing FPF subject patterns for project Work and system-of-interest designation, role interpretation and assignment, selected recursive transformation-flow networks, persistent project-network judgments, and architecture use of those networks. | Let PAD cite already established objects needed by the decision while keeping their identity and truth with those subject patterns. | A decision designation establishes no compound project-selection truth; a network, record, or citation creates no member or direct relation occurrence. |
| Current FPF `A.15`, `E.8`, `E.11.PUR`, `C.30`, `C.30.AD`, `C.32`, `C.32.ACS`, `C.32.ACE`, `C.32.ADR`, and `C.32.ADA` | Existing FPF ontology for actual and modal architecture content, method descriptions, pattern use, architecture descriptions, candidate synthesis, evals, publication projection, and adequacy evaluation. | Keep PAD narrow: decision relation after candidate synthesis. | PAD does not duplicate FPF architecture, method, publication, evidence, assurance, or pattern-form doctrine. |

**Source-currentness boundary.** Recheck a source row when an ADR template, architecture-description standard, evolutionary-architecture practice, FPF pattern, or project governance practice changes the decision field, method-work boundary, or reopen condition that PAD uses. Reopen only the affected optional docks if A.15.6 changes the actual or intended System or project-selection stop, A.2 or A.2.1 changes the role or assignment boundary, C.32.CONWAY changes its frame or qualified-pair threshold, or E.18.NET or C.30.TFS-REL changes network identity or architecture-use requirements.

### C.32.PAD:12 - Relations

- **Builds on:** `A.1.STM`, `A.15.6`, `A.2`, `A.2.1`, `C.30`, `C.30.ASV`, `C.30.AD`, `C.30.TFS-REL`, `E.18.NET`, `C.32.P2S`, `C.32`, `C.32.MLAO`, `C.32.ACS`, `C.32.ACE`, `C.32.CONWAY`, `C.32.FAIL`, `C.25`, `C.16`, `C.29`, `C.31`, and `C.31.ASAP`.
- **Comparison and selection boundary:** Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for set-returning selection, `G.5` for selected-set result declaration, and `C.11` for local choice. When audience availability is current, use `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use and availability, with `E.17` when a source-backed face and return to source are needed. PAD records the architecture decision relation with its exact composite project-work participant after those inputs are sufficient.
- **Description boundary:** `C.30.AD` and `C.30.ASV` govern architecture-description and selected-structure view adequacy. PAD may cite those descriptions but does not replace them.
- **Structural-information boundary:** Use `C.33` and `C.34` to establish what the project can recover about the arrangement, which differences it could miss and which ones the decision needs. Use `C.35` for the exact generated or discovered result, the organization concerned and the status of its actual or proposed claim, including any unresolved basis, its next-use condition, and the limit or return. Resolve representation, publication-form, or carrier questions separately when the decision's use depends on them. Use PAD for the decision relation, rationale, consequences, accepted losses, Method consequences, Work consequences, source return, repair, and supersession claims.
- **Publication boundary:** Use `C.32.ADR` for an ADR-like `ArchitectureDecisionDescription@Project`, `E.24.PUB` for the publication occurrence and audience availability, and `E.17` when a source-backed face and source return are needed.
- **Adequacy boundary:** `C.32.ADA` evaluates a PAD decision relation, method docking, and publication projection for a declared use.
- **P2S docking:** P2S reaches PAD only when implementation commitment is live; PAD records the decision relation and returns reopen conditions to P2S when actual structures, eval results, or source-return change the architecture question.
- **Project system-of-interest boundary:** Use `A.1.STM:4.1–4.3` for the common product-use purpose and the engineering and finite acceptance of its creator. Use `A.15.6` for composite project Work, actual-versus-intended System designation, independent Work, change and use facts, project-network judgement, and a needed compound project-selection claim; its missing-substrate return applies only when the required semantics are unavailable. `E.10.ROLE` recovers `SystemOfInterestRole` wording; use `A.2` and `A.2.1` separately for local kind, classification, and obtaining assignment. PAD cites those objects only when the architecture decision uses them and proves none of them.
- **Network and architecture-influence boundary:** use `E.18.NET` to identify the selected network, its members, obtaining cross-flow occurrences, constraints, endpoints, and use frame; `C.30.TFS-REL` defines architecture use; `C.32.CONWAY` is the pattern for the synthesis frame and exact qualified pair row. PAD cites the smallest exact refs and never turns a record or row citation into network membership, a direct relation occurrence, actor identity, performance, or actual structure effect.
- **Method and work boundary:** `A.15`, `A.15.1`, `A.15.2`, `A.15.5`, `E.8`, `E.11.PUR`, and `C.24` govern method descriptions, work plans, readiness, pattern-use recommendations, and agentic tool-use work.
- **Evidence, assurance, and gate boundary:** Evidence claims retain their direct support; `A.10` supplies a replayable source-to-use account when needed, `B.3` assurance calculus and `A.21` gate profiles for those current claims.

### C.32.PAD:End
