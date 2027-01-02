## C.30.LCA - Control Structure View Adequacy (LCA)

> **Type:** Architectural subpattern under `C.30`
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.30.LCA:1 - Problem frame

Use this pattern when a control diagram, control-language source, or selected control structure changes the next architecture move. Start with a change the device or team is supposed to bring about or prevent. Trace the proposed or actual intervention back to who or what chooses it and which observations, targets or supervisory decisions could affect that choice. For feedback, follow the response forward to a later choice. If all you have is the drawing, follow one signal from where it originates to what the receiver is meant to do with it. A label such as controller, plant, observer, planner, supervisor, or policy loop is only a cue; identify the relation and what each participant does in it before relying on the diagram.

A participating System, local system-role kind, System-classification judgment, assignment, Method, or Work is a separate fact. Add it only when it independently obtains and changes the use of the control-structure result.

A first result can state what the drawing specifies about the participants and the direction and purpose of their exchanges (§5). To describe the installed arrangement, establish the inputs the enabled rule uses in the mode of interest and where its commands can reach. For a particular update, trace the input used and the command that followed. Establish the physical response when the question concerns what that command achieved. A failed actuator can receive a command without acting. A short architecture claim can retain the proposal. Use the note below for an identified control relation and its participants. If the source gives only a label such as `layer`, `level`, `tier` or `stack`, C.30.STRAT helps recover the intended relation.

What goes wrong if C.30.LCA is missed: a control diagram is treated as the control structure, `U.View`, or proof; stratification labels bypass `C.30.STRAT` and carry undeclared scope; and `B.2.5`, E.18 transformation-flow prose, or Layered Control Architecture prose is overread as control adequacy.

Trace which observations could affect the command in this mode and which actually did (§4.1). This lets you say what the drawing proposes, what the installation permits and how far you can account for a particular response. You can keep useful controller, plant, observer, regulator, supervisor, feedback, rate, and control-layer language while recovering a selected control structure, one description episteme, its possible E.17.0 view conformance, and the pattern used to state or test each proof or claim.

When the question is how to construct or change the cooperation of observations, decisions and interventions, use `C.32.LCA`. It develops alternatives with their information, timing, authority and continuation conditions. Supply the recovered control account to that construction; return here when a candidate's description or view needs qualification. An adequate arrangement needing only a clearer account can finish with C.30.LCA.

Do not use C.30.LCA when the issue under repair is generic stratification or source-label repair, only an E.18 transformation-flow path slice, function description, module boundary, measurement head, causal intervention, or safety case. Use `C.30.STRAT`, `C.30.TFS-REL`, `A.6.F`, `A.6.M`, `C.16`, `C.28`, or the assurance or evidence pattern to state or test the claim at issue.

The primary EntityOfConcern for a full C.30.LCA description or view is one selected control `U.Structure`. The description, selected structure, controlled holon, architecture relation, architecture claim, viewpoint, conformance occurrence, control relations and their participants, any participating Systems, classifications, assignments, Methods or Work, diagram, representation, proof claims, and publication remain separate. For a proposal, state what each participant would send and use. For an established relation, the following note can suffice:

```text
ControlStructureViewNote ordinary minimum:
  controlledHolonRef:
  selectedControlStructureRef?:
  structureGap?:
  selectedControlRelationRef:
  controlRelationParticipantRefs:
  feedbackClosureState: closed | oneWay | unclear
  nextPatternUseRef?:
  stopCondition:
```

Use either `selectedControlStructureRef` or a `structureGap`. A positive control claim also names at least one obtaining control relation and its participants. This note is enough when it establishes what the recipient needs to know or do. Its fields do not turn it into a C.2.1 episteme or `U.View`.

Add a described holon, an architecture-relation occurrence or claim, rate bands, control-layer relations, boundaries, view and viewpoint-conformance facts, source return, representation, or publication only when they change the intended use. Add participating Systems, local classifications, assignments, Methods, Work, and F.6 attribution only when those neighboring facts are independently current.

A control diagram can show who receives a reading or sends a command without asserting that anyone performed Work. For each claim of actual Work, establish the performer System, its qualification for the local role and the assignment that held at the time (A.13). Establish the occurrence and the Method followed under A.15.1. A label on a diagram cannot supply these grounds.

What the view displays is a separate choice. Include `assignmentRows` when the view needs to show assignments. Use `actualControlWorkAttributionRefs` for precise attribution of a contribution to an assignment. Resolve each such reference through F.6 to the same assignment established under A.13. Both fields can be absent in a view that relies on independently established Work. Failure to establish an F.6 attribution alone leaves that Work intact. Failure to establish a required performer assignment calls the Work claim itself into question.

If the same finding invalidates an admission premise, recheck that premise and the conclusions that used it. The note or view creates none of these facts.

Use full `ControlStructureView` only when an independently identified architecture-description episteme about the selected control structure satisfies the fixed E.17.0 predicate for one viewpoint. Full use is justified when control-participant meanings, direct relations, rates, recovered control-layer labels, boundary refs, source return, representation or publication, or the patterns used for claims matter beyond the note.

Control can be ineffective or harmful. Describe the command, observation and response, including their delays. To distinguish `oneWay` from `unclear`, find out which signals the active rule could use before the decision. A fixed schedule with no provision for a return signal can establish one-way control for that choice. A missing entry in the log can also result from a recording failure. Leave feedback open if the evidence cannot settle it. A controller whose feedback amplifies a deviation still has feedback. Assess that behaviour for the receiving use. **C.43:4.1.1–4.1.3** connects the description to the control decision. To [explain the response](147-c-43-ex---explain-a-control-response.md#c43ex42---reconstruct-the-choices-at-their-own-rates), establish which signals could have arrived before each decision. Where would the proposed mechanisms issue different commands? [What difference could still be observed](147-c-43-ex---explain-a-control-response.md#c43ex45---follow-the-difference-until-you-can-see-it-or-lose-it) after the other corrections? Bring back any evidence that settles a previously unknown relation. **C.32.LCA** develops a new arrangement when one is needed.

### C.30.LCA:2 - Problem

Control diagrams are persuasive because they look operational: arrows imply feedback, boxes imply responsibility, and recovered control-layer labels imply separation. In practice that is often enough for orientation, but not enough to identify selected structure, make direct relations obtain, admit the description as `U.View`, or establish architecture adequacy. A control-stack description can overclaim stability, safety, evidence sufficiency, gate validity, assurance, or causality; a non-control `layer`, `level`, `tier`, or `stack` label belongs first to `C.30.STRAT`.

Keep control terminology useful for recognition while distinguishing its cues from structure, relation, and proof. Direct control relations, their participant meanings, feedback relations, externality boundaries, and rate separations can enter an architecture structural description. The same episteme is a view only through viewpoint conformance. Systems, local kinds, separate System-classification judgments, assignments, Methods, and Work are optional neighboring facts; use the relevant patterns to state or test authority, responsibility, safety, stability, gates, evidence, assurance, and causal effects.

### C.30.LCA:3 - Forces

* Control terminology helps engineers identify observations, commands, feedback and their participants; preserve it when its local meaning is clear.
* The same source labels can name different things. Once the question concerns control, use §4.1 to identify the proposed or actual control relation, rate band, control layer or `B.2.5` supervisor-subholon relation. For a label whose use is still unclear, start with C.30.STRAT. An assignment is neither required nor sufficient for control; include it only when it independently obtains. A model-use structure is cited only when that independently selected structure changes interpretation.
* Layered and multi-rate control descriptions often need timing and dynamics claims before they can carry stability or safety claims.
* `B.2.5` supplies a compound supervisor-subholon feedback claim grounded in observation, return and coupling facts. A feedback diagram alone establishes none of those facts.
* Mathematical graph descriptions of E.18 `TransformationFlowStructure` values can describe flow, path, crossing, or transformation-flow relations relevant to control, but the selected flow structure, graph expression, and control structure remain distinct.
* Practitioners need one small first output; viewpoint conformance, dynamics, C.29, evidence, assurance, and gate records are used only when the question calls for them.

### C.30.LCA:4 - Solution

Start with what must be controlled and what the recipient wants to decide or establish. If the controlled holon is unclear, take a command or a reading. Trace what the command can affect or what the instrument observes. Follow the use of the reading (§4.1) before calling that quantity the one the controller regulates. For design work, recover the observation, command, reference or supervision relations that the proposed structure specifies, including the meaning of each participant. For a claim about a running loop, establish which of those relations obtained in the named configuration and period. A full structural view also requires the selected control structure, its described-holon trace and the E.17.0 viewpoint conformance. Include an architecture relation only on its C.30 basis. For B.2.5 feedback, retain the compound assertion alongside its base relations.

Add participating Systems, local kinds, separate System-classification judgments, assignment species and obtaining occurrences, Methods, and Work only when the corresponding fact is independently established. Use A.22 to identify the selected structure from its constituents, selected obtaining relation occurrences, applied constraint claims, and receiving-use frame; a note, diagram, list, description, kind, or assignment creates none of them. If a source label is not yet control-specific, apply `C.30.STRAT` first. Then state the supported conclusion and any further pattern needed by the question.

Retain any needed boundary, admissible-use or handoff detail in the existing account. This expanded `ControlStructureViewNote` can organize it:

```text
ControlStructureViewNote:
  architectureRelationOccurrenceRef?: ArchitectureRelationRef
  architectureClaimRef?: U.EpistemeRef constrained to ArchitectureClaim
  describedHolonRef?: U.HolonRef
  selectedControlStructureRef?:
  structureGap?:
  controlledHolonRef:
  selectedControlRelationRef:
  controlRelationParticipantRefs:
  feedbackClosureState: closed | oneWay | unclear
  controlLayerRelationRef?:
  rateBandRef?:
  observationBoundaryRef?:
  actuationBoundaryRef?:
  feedbackBoundaryRef?:
  externalityBoundaryRef?:
  stratificationRepairRef?:
  nextPatternUseRef?:
  admissibleUse:
  nonAdmissibleUse?:
  stopCondition:
```

Use `rateBandRef?`, `controlLayerRelationRef?`, and `externalityBoundaryRef?` only when that object or relation changes the control-structure use. Read the feedback-closure state for the selected return path, operating configuration and interval. One control relation and its feedback-closure state can answer a bounded question; name a further pattern only if its contribution is needed. Generic stratification labels stay with `C.30.STRAT` until a control-specific relation is recovered.

For a control arrangement organized into functional layers, identify the response under study and the operating modes it concerns. To propose a target, follow a change in the controlled system to what it enables or prevents in use. Vary the response and its timing to see where the intended effect would be lost. Check any separately specified limits. Work back to what each layer must supply and when. Trace the same inputs through the proposed split or replacement. Check the response of the whole over the range claimed or prescribed, including the delays and disturbances possible in each mode. A qualified assumption–guarantee contract, a common constraint on the reachable joint states, or evidence that covers the combined behavior can supply the ground. Use `interLayerControlRelationRefs?` for an identified control relation on which the design or assurance claim relies.

**Can the layers rely on each other?** Find which function sets a target or limits for another. Call it the upper layer for this interaction. Take the commands and update rates it can issue together with the disturbances the environment can impose. Check that the lower layer can accept those combinations and supply the required response in time. If each guarantee assumes the other, start before the first response. Identify the initial target, the observation or other input available then and how each layer can start. Follow every allowed joint update, including what can happen between updates. Show why the assumptions of both layers hold throughout every such course ([C.43 §4.1.5](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43415---control-between-plan-updates-multirate-layers-and-internal-feedback)). Two conditional guarantees can each hold even if neither layer can start.

```text
InterLayerControlRelationNote:
  upperLayerAssumptionRefs:
  lowerLayerGuaranteeRefs:
  lowerLayerAssumptionRefs?:
  upperLayerGuaranteeRefs?:
  observationConditionRefs:
  actuationAuthorityRefs:
  latencyBoundRefs?:
  rateEnvelopeRefs?:
  violationFallbackRefs:
  admissibleUse:
  nonAdmissibleUse?:
```

Retain the note where comparison or reuse calls for it. Establish the relation and the grounds for reliance separately. A single control relation may be clear in ordinary wording. For an unresolved layer label start with `C.30.STRAT`.

A full `ControlStructureView` carries the common `ArchitectureStructuralView` content from `C.30.ASV:4.1` plus the control-specific fields below. Here `selectedControlStructureRef` names the same structure as the common `selectedStructureRef`; the full view retains `hiddenOrLostStructure` and includes `viewConstruction?` when the receiving use needs that provenance even though this form does not repeat them.

```text
ControlStructureView ::= ArchitectureStructuralView & {
  viewEpistemeRef: U.EpistemeRef,
  claimGraph: NonemptyClaimContent, byValue, // complete claim content of viewEpistemeRef
  entityOfConcernRef: selectedControlStructureRef,
  effectiveReferenceScheme: EpistemeInterpretationScheme, byValue,
  selectedControlStructureRef: SelectedStructureReference,
  structureKindRef = ControlStructure,

  viewpointRef: U.ViewpointRef,
  viewpointConformanceRelationRef: EpistemeViewpointConformanceRelationRef,
  concernRefs?: FinSet(U.EntityRef),

  describedHolonRef?: U.HolonRef,
  architectureRelationOccurrenceRefs?: FinSet(ArchitectureRelationRef),
  architectureClaimRefs?: FinSet(U.EpistemeRef constrained to ArchitectureClaim),
  claimScope?: U.ClaimScope, byValue,
  modelUseStructureRef?: SelectedStructureReference,
  empiricalGroundingRelationRefs?: FinSet(EpistemeEmpiricalGroundingRelationRef),
  controlledHolonRef: U.HolonRef,

  selectedControlRelationRefs: FinSet(U.RelationRef),
  controlRelationParticipantRefs: FinSet(U.EntityRef),
  observationRelationRefs?: FinSet(U.RelationRef),
  actuationRelationRefs?: FinSet(U.RelationRef),
  referenceProvisionRelationRefs?: FinSet(U.RelationRef),
  feedbackRelationRefs?: FinSet(U.RelationRef), // obtaining base relations, or separately admitted feedback occurrences
  feedbackClaimRefs?: FinSet(U.EpistemeRef), // B.2.5 compound assertions
  controlLayerRelationRefs?: FinSet(U.RelationRef),
  rateBandRefs?: FinSet(RateBandRef),
  interLayerControlRelationRefs?: FinSet(U.RelationRef),
  supervisorSubholonRelationRefs?: FinSet(U.RelationRef), // only independently obtaining relations

  participatingSystemRefs?: FinSet(U.EntityRef constrained to U.System),
  localSystemRoleKindRefs?: FinSet(U.KindRef),
  systemRoleClassificationJudgmentRefs?: FinSet(U.RelationRef),
  assignmentRows?: FinSet({
    assignmentSpeciesRef: U.RelationKindRef constrained under U.SystemRoleAssignment,
    assignmentOccurrenceRef: U.RelationRef constrained to an obtaining occurrence of assignmentSpeciesRef
  }),
  actualControlWorkRefs?: FinSet(U.EntityRef constrained to U.Work),
  actualControlWorkAttributionRefs?: FinSet(U.RelationRef constrained to obtaining performedUnderAssignment relations),

  observationBoundaryRefs?: FinSet(BoundaryRef),
  actuationBoundaryRefs?: FinSet(BoundaryRef),
  feedbackBoundaryRefs?: FinSet(BoundaryRef),
  externalityBoundaryRefs?: FinSet(BoundaryRef),
  transformationFlowPathSliceRefs?: FinSet(PathSliceId),

  stratificationRepairRefs?: FinSet(C30STRATRepairRef),
  sourceToUsePathRefs?: FinSet(PathCitationRecordRef),
  downstreamPatternUseRefs?,
  representationRefs?: FinSet(U.EntityRef),
  publicationOccurrenceRefs?: FinSet(EpistemePublicationRelationRef),
  publicationFormRefs?: FinSet(U.EntityRef),
  carrierRefs?: FinSet(U.EntityRef),
  admissibleUse,
  nonAdmissibleUse?,
  sourceReturnCondition?
}
```

The full view is the same C.2.1 episteme identified by its exact claim graph, selected-control-structure EntityOfConcern, and effective scheme. Its E.17.0 conformance occurrence has exactly that candidate episteme and one viewpoint episteme as participants. It obtains only when the fixed five-part predicate is true, and those participants determine its identity.

Authoring, A.6.3 construction, a `viewpointRef`, query, selection, bundle membership, diagramming, rendering, publication, or current use does not make it obtain.

`controlledHolonRef` names the holon whose state is observed or changed by independently obtaining control relations and may be the described holon or one of its parts. Architecture claims, `ClaimScope`, model-use structure, concern, and empirical grounding remain optional neighboring objects or relations. `modelUseStructureRef` appears only when an independently selected DDD-style bounded-model-use structure changes interpretation or selection.

For publication use, each carrier reference resolves to an independently identified physical or digital entity whose actual state or realization yields the relevant expression. The carrier's domain supplies its identity rule. When the bearing claim needs inspection, recover its `PublicationExpressionBearingRelation` and exact expression under E.24.PUB. A reusable form has its separate conformance relation. A file object, immutable snapshot value and individual copy retain their different identity rules.

For a proposal trace what the design specifies each participant would send or use. For a claim that a control relation obtains in a particular configuration, check the direction and use against the interface and the rule in force. Establish the relation and each participant’s contribution under the relevant pattern (§4.1). Identify any participating System, local classification, assignment, Method, Work, or F.6 attribution independently on its own admitted basis. A classification or assignment establishes neither control nor action.

The description, control note, view record, and diagram create none of these occurrences. Representation, publication occurrence, form, and carrier likewise remain separate from the selected structure and view episteme.

#### C.30.LCA:4.0a - Safety-loss control-structure note

Start with the loss to prevent. In what state and surroundings could the controlled system contribute to that loss? Trace how it could enter or remain in that state. Which commands can affect those transitions, and where is a means of control missing? What could happen if a command were issued, withheld, given at a different time or out of order, or ended too early or too late? What must the controller ensure to prevent that path to the loss? Trace the required control constraint back to the feedback and authority available in the relevant operating modes, including foreseeable misuse. Check when the controller could detect the condition and when its command would take effect (§4.1).

Use the `SafetyLossControlStructureNote` in [C.30.ASV §4.5](71-c-30-asv---architecture-structural-view-adequacy.md#c30asv45---initial-architecture-structure-kinds-and-view-records) if its fields help. Its `claimPatternRefs` carry the references sometimes called `claimPatternUseRefs` here. Establish the control structure and any safety, assurance or acceptance claim under their respective rules.

#### C.30.LCA:4.1 - Interpret control relations and the claims they support

**Control-participant interpretation.**

| Source label | FPF recovery |
|---|---|
| Plant or controlled holon | `U.Holon` whose state evolves; reusable state-evolution claims use `A.3.3`. |
| Regulator or controller | Identify the regulation or control relation and what each participant contributes. For actual control Work establish the performer and assignment under A.13 and the Work and Method under A.15.1. Use F.6 to attribute a particular contribution to an assignment. An assignment alone cannot establish the System's qualification for the role. |
| Planner | Recover the reference-provision, planning, or other direct relation. A planning System and planning Work are separate; for a plan, authority, or allowed-region result, use its own pattern. |
| Observer or estimator | Identify the observation or estimation relation and what each participant contributes. For actual observation or estimation Work establish the performer and assignment under A.13 and the dated Work and Method under A.15.1. Use F.6 for precise attribution to the assignment. A recorded reading can also have come from an earlier observation. |
| Supervisor | Recover the supervision or `B.2.5` supervisor-subholon relation. Use separate patterns for any constraining Work, policy change, authority, responsibility, gate, or control-mode change. |

**Control-specific stratification gate.** `Layer`, `level`, `tier`, and `stack` enter C.30.LCA only after `C.30.STRAT` or the local sentence recovers a direct control relation, inter-layer control relation, rate band, or `B.2.5` supervisor-subholon relation. An assignment alone is insufficient, and the label by itself establishes neither control structure nor separation.

**B.2.5 boundary.** Use `B.2.5` for the compound supervisor-subholon feedback assertion. The description cites its observation and returned-influence base relations in `feedbackRelationRefs` and the assertion in `feedbackClaimRefs`; it does not coerce an episteme into U.Relation. Keep the coupling rule and facts recoverable from the assertion. Use the relevant patterns for stability, safety, causality, evidence, gate and assurance claims.

For dated Work involving an episteme, identify the System and the assignment that held under A.13. Establish the occurrence and the Method under A.15.1. Use F.6 for precise attribution to that assignment. Distinguish publication, supply of the description and actual reliance on it (A.15 §4).

**Transformation-flow boundary.** An `E.18` transformation-flow path slice may supply flow-structure, path, crossing, or transformation-flow-structure input to the control view when that relation is being used. The transformation-flow description may use a mathematical graph expression under `E.18.2`; the description is a `U.View` only when E.17.0 conformance obtains. The expression describes the selected organization. When the controller uses an expression to select a command, find which revision was loaded, which part ran, what it issued and whether the command reached the actuator. Compare with the published revision if there is one. To identify the branch, compare the rule for selecting it with evidence from that run, such as the controller’s execution record. A record of the output can leave the branch open. The publication and the execution can involve different revisions (§5).

**Use of a mathematical model.** A proof can settle the response of the modeled loop for all disturbances and operating conditions covered by its assumptions. To apply that proof to the installed loop, identify the operating mode and check the feedback path, plant response and timing on which the conclusion depends. A successful trial can establish the response in that trial. C.29 handles the transfer, A.3.3 the dynamics, C.27.TA and C.27 the temporal claims, and C.28 a claim about the effect of changing the controller.

**Is the response in time?** Identify what must be detected and when the response must take effect. Trace the observation that can trigger it through the controller to the actuator. Bound waiting for detection, processing, communication and physical response over the allowed disturbances, relative phases and missed updates. Where a response is required, establish that the trigger will occur and the response will follow in time, even if another update intervenes. Where a limit must hold throughout, bound the worst excursion up to that effect.

**Nesting and scale.** Identify the property at issue and which control relations could produce it. A regulator can use feedback while a supervisor supplies a fixed reference. For a claim of supervisory control, show how the reference, limit or operating mode set by the supervisor governs the regulator’s action. For supervisory feedback, also trace the observation returned to the supervisor and how it can affect that setting. Several regulators can produce a joint response through their interactions and shared limits. Trace these when they account for the behavior of the whole. Recover the bounds needed to judge latency, stability, observability, accountability or assurance, and keep a scale-audit reference when the receiving rule calls for it.

**Are these scales or layers?** For each controlled quantity identify the system it describes. If one system is part of another, trace how changing the part could affect the quantity of interest in the whole. Independently group the functions of observing, planning and regulating. What estimate, target or command passes between those groups? Attribute control by one layer over another only where a decision in the first can constrain or redirect a decision in the second. [C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality) connects both accounts to the work actually done.

**What does the diagram establish?** For a claim about an episode, recover what the supervisor observed, the dependence of the decision on that observation under the active rule or judgement, and the influence that reached the supervised system. Could the same command have followed from a schedule alone? Seek evidence of which rule actually operated, even if the commands agree. Then trace the response of the controlled system. To extend the claim to another mode check the observations available in time, the rule then in force and the return path. A safety claim also requires identifying the hazard and establishing what the resulting behaviour does about it (§5).

Use the applicable safety pattern for the safety claim, `B.3` only for a named assurance claim, `A.10` for bounded source-to-use reliance, `G.6` for citable provenance paths, `C.27.TA` for temporal aspects and rate bands, `C.27` for authored temporal-claim adequacy, and `A.3.3` or the applicable dynamics pattern for dynamics or stability.

**When do the layers interact?** For each periodic contribution recover its period and its timing relative to the others. For an event-triggered contribution identify the trigger and what happens between detection and effect. Which observations could reach which decisions? For each possible onset, when would a command take effect? Could a later command replace it before it acts? Follow what the system actually applies. How long could the process run without an effective intervention? Include the possibility that none arrives. Recompute under any change of reference that can affect the timing or response. Use [C.43 §4.5](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4345---connect-choice-to-an-effect-that-can-occur-in-time) for the bound.

Systems, classifications, assignments, Methods, and Work are added only where independently current. A C.30.LCA description establishes no rate adequacy. If the rate relation matters for oscillation, latency, stability, or safety, next use `C.27.TA` for temporal aspect or rate-band structure, `C.27` when an authored temporal-claim adequacy question is under repair, and the dynamics or assurance pattern named by value when that claim kind is being made.

**Who supplied a supervisory intervention?** Locate the participating system on the appropriate side of each observation and returned influence. When the claim requires supervisor–subholon feedback, recover the coupling basis for the compound assertion in B.2.5.

To attribute a change of mode to a particular assignment, establish the performer’s qualification and the assignment that held under A.13. Establish the Work and the Method under A.15.1. Then use F.6 for the attribution. A missing attribution leaves independently established Work intact. A missing entry in this view alone tells you neither whether the assignment held nor whether the mode changed.

Reach separate conclusions on authority, responsibility, gate passage, safety, stability and policy constraints when the receiving decision needs them. For each conclusion ask what the supervisor relation supplies and what other evidence is needed.

**Currentness and smallest reopen.** When a decisive input changes, reopen only the control-structure locus and the use conclusions that depend on it.

- A changed selected control structure or controlled holon reopens the affected `ControlStructureViewNote` or full description and view.
- A changed direct control relation or participant meaning reopens that occurrence and its dependent structure selection.
- A changed classification, assignment, Method, Work, or F.6 attribution reopens only that neighboring fact and any view use that relied on it.
- A changed B.2.5 coupling rule, supervised set or report/return fact reopens the affected pair and interval assertion, its cited base relations where changed, and dependent structure uses.
- For changed rates or control-layer relations, revisit the affected assumptions, response bounds and uses of them.
- For changed view conformance, revisit E.17.0 admission and uses that require it.
- A changed source edition reopens its source-to-use and source-return conditions and any conclusions that used what changed.
- Recheck a changed authority, responsibility, safety, proof, evidence, assurance or gate claim and its dependent conclusions. Revisit the structure where an input to it changed.

A communication break need not end an assignment; reconnection requires new supporting facts.

Update the affected locus, demote full view use to a note or orientation, narrow use, or reopen the control-structure question; unrelated structures and claims stay closed.

### C.30.LCA:5 - Archetypal Grounding

| Archetype | Without C.30.LCA | With C.30.LCA |
|---|---|---|
| System | A plant, controller, or supervisor diagram is treated as if the drawing itself established the controlled system's behavior. | The controlled system, controller, observer, planner, supervisor, boundaries, rate bands, control relations, and selected control structure remain separately recoverable. For a tank with a level sensor, “the shutdown controller samples once a second” states a timing condition. To establish shutdown before overflow, start from a reliable level reading and its uncertainty. Establish that the shutdown threshold will trigger action on the rising trajectories of concern and that the valve will stop inflow within the assumed interval, including sampling, command delay and valve travel. Compare the least free volume consistent with the reading with an upper bound on the increase in stored volume at any time from that reading through shutdown. The final volume alone can hide an earlier peak. Free volume strictly above the bound rules out overflow throughout that interval. |
| Episteme | A control-description publication is read as structure, `U.View`, or proof because it uses familiar control labels. | The description episteme has one selected-structure EntityOfConcern; it is a view only through E.17.0 conformance. Representation, publication, and proof-like claims stay separate. |

“Supervisor S is to send allowed-mode commands to controller C and receive its status.” The drawing can warrant that account of the proposal. To establish how an executable drawing affected the plant, trace the version and branch the interpreter ran (§4.1), the resulting command and its delivery. Establish the response at the plant and check competing explanations for it (C.28). The drawing prepared for review can look the same even if a different revision ran (§4.1).

In a view of control at pump and station scales, identify the pump quantity and the station quantity, which observation and intervention serve each, and how the pump participates in station delivery. One controller may regulate both. In a view of the functional layers regulating one pump, identify the functions grouped for observation, planning or regulation and the estimates, targets or commands they exchange. Name an inter-layer control relation where a decision in one layer can actually constrain or redirect a decision in another. [C.43 §5.7](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4357---what-does-the-station-control) shows how pump pressure can rise with no increase in delivery.

**What does the display show?** A safety note claims that a plant is safe because the supervisor monitors the lower controller. A display can show measurements even while commands run on a timer. For feedback between the supervisor and the lower controller in one episode, establish what the supervisor observed about the lower controller, how the rule or judgement in use depended on that observation, and which resulting influence reached the lower controller. A timestamp can fit both a fixed schedule and an observation-dependent rule. Look for a record of which rule the controller executed or how the supervisor made the decision. Knowing the reading and the resulting command can still leave both rules possible. A claim about the physical effect of that command needs evidence of the plant response. To extend the feedback claim to another operating mode, check the signals available in time, the rule enabled in that mode and the return to the controller. To assess safety, identify the hazard and establish how the response addresses it under the conditions at issue.

**Which update could first affect the drive?** A source calls the arrangement a control stack. For a timing view, record the pressure sensor’s sampling interval, the regulator’s command-update period and the planner’s target-update period when those quantities are periodic. For an event-triggered command, identify the trigger and any specified timing for applying the command at the drive after detection. To find when the command can still take effect in time, work back from when the physical effect is needed. Allow for the delay from application to effect and check whether reaching the limit exactly counts. Follow a pressure change just after sampling. Which sample could first cause the regulator to act, and at which update could the drive use that command? Can a later update replace the request before the drive acts? A target change can alter both timing and response. Check the remaining phases or establish a bound covering them before promising a response time. Compare the two schedules in [C.43 §5.7](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4357---what-does-the-station-control).

**Can we attribute a mode change?** A subsystem is supervised by an external controller System. The C.30.LCA note cites the observation and returned-influence relations together with B.2.5's compound assertion and its coupling basis. Suppose the log identifies the system that changed the mode and the rule it ran. The assignment records are missing for the interval in question. We can trace the intervention to that system. To attribute it to a particular duty holder we still need evidence of which assignment was in force (§4.1).

### C.30.LCA:6 - Bias-Annotation

* **Diagram authority bias.** A neat feedback diagram can look more persuasive than the structure, source-to-use path, work-reliance relation, or claim it supports. Follow a signal on the drawing. Trace the signal from a proposed source through each connection to the operation that could use it. For a command, find the rule that would issue it (§4.1). Name the objects and relations at issue and the pattern that tests each claim.
* **Stratification-label bias.** A `layer`, `level`, `tier`, or `stack` label can hide whether it names a control relation, rate band, aggregation, scale, organization, Work scope, evidence scope, deployment, or publication section. Repair with `C.30.STRAT`; C.30.LCA applies only to the recovered control-specific case.
* **Supervisor anthropomorphism.** A label can make a policy, assignment or dashboard sound as if it supervised the plant. Identify the supervision relation first. For actual Work establish the performer and assignment under A.13 and the occurrence and Method under A.15.1. Use F.6 for precise attribution. Check authority, responsibility, gates, safety and evidence separately.
* **Transformation-flow and LCA conflation.** A transformation-flow graph expression and a control description or view can inform each other, but neither replaces the other. Repair by naming the EntityOfConcern, structure kind, and direct relations for each.

This checklist verifies the preceding guidance after the practitioner has chosen the repair action; it is not a required project control form and not a substitute for the note, description episteme, conformance occurrence, direct control relation, or repair guidance above.

### C.30.LCA:7 - Conformance Checklist

| ID | Check | Why it matters |
|---|---|---|
| CC-LCA-1 | A conforming full description or view has one C.2.1 identity whose EntityOfConcern is one selected control structure; the described and controlled holons and any `ArchitectureRelation` remain separately recoverable. | Prevents a free-floating diagram, claim, or unspecified relation set from being treated as structure or episteme identity. |
| CC-LCA-2 | A conforming use records the direct control relations and participant meanings present: for example, reference provision, regulation or control, observation or estimation, plant or controlled-holon participation, or supervision. Record only the additional facts needed for the view. For any Work it cites, establish the performer and assignment (A.13) and the occurrence and Method (A.15.1), even when the view omits those details. Apply F.6 for precise attribution. | Keeps the view tied to control relations and their participants. |
| CC-LCA-3 | `Layer`, `level`, `tier`, or `stack` wording enters only with a recovered direct control relation, inter-layer relation, rate band, or `B.2.5` supervisor-subholon relation. An assignment alone is insufficient. | Prevents generic stratification wording from standing in for control structure. |
| CC-LCA-4 | A claimed `U.View` names the viewpoint episteme and independently obtaining `EpistemeViewpointConformanceRelation`; bundle membership, viewpoint label, authoring, query, diagram, and publication are insufficient. | Keeps structural description and view membership distinct. |
| CC-LCA-5 | Use the relevant patterns to state or test stability, safety, dynamics, temporal-aspect or rate-band structure, authored temporal-claim adequacy, causal use, empirical grounding, evidence, gate, and assurance claims. | Prevents LCA-as-proof. |
| CC-LCA-6 | Use `B.2.5` to state or test its compound feedback claim; keep that assertion separate from the base relation references. | Keeps the assertion, base relations and stronger stability, safety, evidence, gate and assurance claims distinct. |
| CC-LCA-7 | Use E.18 to identify and test any transformation-flow path slice used by the control view. The slice is not the control structure or actual transformation itself. | Keeps transformation-flow and LCA relations distinct. |
| CC-LCA-8 | Use C.29 for the mathematical-lens portion of cross-domain transfer, prediction, reusable explanation, or assurance input when that lens changes the use. | Preserves mathematical-lens use and representation boundaries. |
| CC-LCA-9 | The account states the supported use and any material limitation. A source-return condition is included when the use depends on hidden source-side distinctions; representation, E.24.PUB publication occurrence, form and carrier remain separate. | Prevents narrowed recognition or publication from becoming unchecked reliance. |

### C.30.LCA:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| LCA-as-proof | The text says the control stack proves safety, stability, or gate readiness. | Keep the control view and use the relevant dynamics, evidence, assurance, gate, or safety pattern for each proof or claim named by value. |
| Control-layer-as-generic-level | `Layer`, `level`, `tier`, or `stack` is used without a direct control relation, inter-layer relation, rate band, or `B.2.5` supervisor-subholon relation. | Apply `C.30.STRAT`; use C.30.LCA only after a control-specific relation is recovered. |
| Agentive episteme, kind, or assignment | A policy, model, dashboard, local system-role kind, assignment or architecture note is said to watch, decide, plan or adapt. | Recover the control relation and participant meanings. Ordinary instrumental wording alone makes no Work claim. For actual Work establish the performer and assignment under A.13 and the occurrence and Method under A.15.1. Apply F.6 for precise attribution. Check publication, supply, reliance, authority, responsibility, gates, safety and evidence separately. |
| Transformation-flow and LCA substitution | A transformation-flow graph expression is treated as control architecture, or an LCA diagram is treated as the transformation-flow graph expression. | Recover both selected structures and description epistemes separately; use E.17.0 only for viewpoint conformance. |
| Hidden rate claim | Multi-rate control is used to claim adequacy, but the timing relation needed by that property is not established. | Trace the required response across the allowed phase offsets and delays (§4.1). Use `C.27.TA` for temporal aspects or rate bands, `C.27` for an action-guiding temporal claim, and the applicable dynamics or control rule for stability or performance. Merely reporting different update periods need not assert adequacy. |

### C.30.LCA:9 - Consequences

Trace a signal to a choice and follow the resulting command to the controlled process. Check whether a response can return in time to influence a later choice. This distinguishes feedback from one-way control and shows where the evidence leaves the distinction open (§§1, 4.1). Practitioners can still say `controller`, `plant`, `supervisor`, `feedback`, and `control layer`, but a full account identifies the selected structure, the boundary between description and view, and the direct relations those words carry; generic stratification labels use `C.30.STRAT` first.

The cost is recovering missing control facts or checking the conformance or property on which the use depends. Reuse an adequate existing account. Recognition can finish with an ordinary sentence; view membership, safety, stability, evidence, assurance or gate passage requires its own basis.

### C.30.LCA:10 - Rationale

Keep the practice cue and recover control-structure content first: selected structure, controlled holon, architecture relation when current, direct control relations and participant meanings, recovered rate or control-layer labels, observation and actuation boundaries, externality boundaries, and next admissible move. Systems, classifications, assignments, Methods, Work, and F.6 attribution are added independently; use their own patterns for authority, responsibility, gate, safety, stability, and evidence.

The full view is one description episteme admitted as `U.View` through E.17.0 conformance; its record represents the relevant content and references. It can cite `C.30.STRAT`, `B.2.5`, E.18 transformation-flow structure, dynamics, `C.27.TA`, `C.27`, `C.28`, evidence, assurance, gates, and C.29, but does not absorb their claim kinds.

This protects subject, structure, episteme, View, representation, and publication boundaries. Several descriptions may have the same selected control structure as EntityOfConcern, and one description may be published repeatedly without changing identity, creating the structure, granting view membership, or making direct relations obtain.

### C.30.LCA:11 - SoTA-Echoing

| SoTA and practice source | What it contributes | FPF adoption stance | Practitioner implication |
| --- | --- | --- | --- |
| Anderson, Doyle, Low, and Matni, "System Level Synthesis" (Annual Reviews in Control, 2019). | Structured controller-synthesis practice treats closed-loop responses, constraints, locality, and distributed implementation as explicit synthesis variables and implementation relations rather than as a box-and-arrow guarantee. | Adopt and adapt: use SLS as a source for explicit control-participant meanings, direct relations, locality, rate, and implementation boundaries; do not import SLS proof claims into C.30.LCA. | A distributed-control diagram can start a control-structure description; for stability or robust-performance claims, use the relevant dynamics or control-proof pattern. |
| Ames, Coogan, Egerstedt, Notomista, Sreenath, and Tabuada, "Control Barrier Functions: Theory and Applications" (ECC, 2019). | Safety-critical control separates a controller structure from a safety property and the mathematical certificate or enforcement method used for that property. | Adopt and adapt: keep safety wording visible as a neighboring safety or proof claim, not as control-view adequacy. | When a sentence says the supervisor or controller makes the plant safe, keep the control description and use the relevant safety, dynamics, evidence, or assurance pattern to state and test that claim. |
| Rawlings, Mayne, and Diehl, *Model Predictive Control: Theory, Computation, and Design*, 2nd ed. (2017). | Planner and regulator distinctions, receding horizon, constraint, update period, and model-boundary distinctions are MPC structure cues. | Adopt as control vocabulary: recover direct control relations and participant meanings, rates, model boundaries, and constraints; add Systems, classifications, assignments, Methods, and Work only when independently current. Handle temporal or rate claims under `C.27.TA`, authored temporal adequacy under `C.27`, and dynamics under `A.3.3`. | A multi-rate or MPC-style note names relation participants, rate bands, and model boundaries before claiming adequacy. |
| Leveson and Thomas, *STPA Handbook* (2018), as systems-theoretic safety-control practice. | Safety analysis treats unsafe control actions, feedback, process models, constraints, and losses as control-structure-relevant distinctions. | Adopt and adapt: trace how the timing, omission or provision of a control action could contribute to a loss (§4.0a) and retain the result in a note when useful, while keeping safety-case verdicts and evidence sufficiency outside C.30.LCA. | A loss-control diagram can organize the description; it does not close the safety case. |
| FPF `C.2.1`, `A.22`, `C.30`, `C.30.AD`, `E.17.0`, and `C.30.ASV`. | These patterns separate selected control structure, architecture relation, architecture claim, description episteme, viewpoint episteme, conformance occurrence, described holon, and controlled holon. | Bind `ControlStructureView` to one selected `U.Structure` and viewpoint conformance; recover every control relation through the pattern that defines it. | A control view can coordinate several relations without becoming the architecture, relation occurrence, or proof. |

### C.30.LCA:12 - Relations

* Builds on `C.30` for direct architecture relations and selected-structure adequacy, `C.30.AD` for description identity and use, `E.17.0` for viewpoint conformance, and `C.30.ASV` for structural-view adequacy.
* Uses `A.22` for structure identity and structure-kind discipline.
* Coordinates with `C.30.STRAT` when layer, level, tier, stack, ladder, rung, block, expert, cache, router, gate, or similar source labels must be recovered before control-specific use.
* Coordinates with `B.2.5` for supervisor-subholon feedback relation recognition.
* Coordinates with `C.32.LCA` for constructing and comparing control arrangements. C.30.LCA supplies the recovered control account and its use limits; C.32.LCA returns explained alternatives whose descriptions can be examined here. Construction and view qualification retain their different results.
* Coordinates with E.18 and C.30.TFS-REL when transformation-flow path slices supply structure input to the control view; use E.18.2 for a mathematical description when that description is at issue.

For neighboring claims, use these patterns:

| Pattern | Claim or use |
| --- | --- |
| `A.3.3` | Dynamics or stability. |
| `C.27.TA` | Temporal-aspect or rate-band structure. |
| `C.27` | Authored temporal-claim adequacy. |
| `C.28` | Causal use. |
| A.10 | Bounded source-to-use reliance. |
| G.6 | Citable provenance paths. |
| B.3 | Only a named assurance claim. |
| A.20 | Internal-constraint validity. |
| A.21 | Gate decisions. |
| A.15 | Work alignment. |
| A.15.6 | Project-Work recovery. |
| E.24.PUB | Publication. |
| C.29 | Representation or transferable mathematical-lens use. |

Use C.30.LCA only for the control-structure description or view-adequacy question at issue.

### C.30.LCA:End
