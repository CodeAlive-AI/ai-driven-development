## G.0 - Define Admissible Comparison and Aggregation for a Frame (CG-Spec)

> **Status:** Stable

**Tag.** Architectural pattern (foundational Standard; constrains G.1–G.5)
**Stage.** *Design time.* Start with the question the recipient needs to answer. Work back to the findings you would need to compare or combine. If someone has proposed an operation, try justifying it with the material available. Locate any missing observation, rule or ground for treating these results as comparable. Use §4.5.1 to derive the basis if it is open. To use an established one, check the subjects, conditions and permitted operations in §§4.2–4.3.
**Primary output.** `CG‑Spec` specifies which comparisons and aggregations a `CG‑Frame` permits, independently of notation. Publish the specification and its edition pins in UTS for downstream reproducibility and RSCR.
**Primary hooks.** `U.ClaimScope` (G), admitted task and object kinds, `entityOfConcern`, `SCP`, `MinimalEvidence`, `CNSpecRef`, `Γ‑fold`, `Φ(CL)` / `Φ_plane` policy pins, `UTS` publication (Name Cards + edition pins).


### G.0:1 - Problem frame

A team defines or evolves a `CG‑Frame` (e.g., a frame for creativity measurement, decision quality, architecture trade‑offs, or selected-set publication). Downstream comparison, aggregation, and publication of CHR‑typed observations (G.1–G.5 and beyond) must be:

* lawful with respect to measurement admissibility (scale/unit/polarity constraints),
* auditable with explicit evidence minima and provenance,
* reproducible via pinned editions and explicit policy ids,
* portable under the explicit correspondence and plane-relation conditions that the receiving use requires.

`CG‑Spec` is the single design-time object that fixes *what comparisons and aggregations are lawful in this frame*, under which pinned assumptions and minimal evidence requirements, so that run-time selection and publication can be audited without inventing new “local legality gates”.


### G.0:2 - Problem

Without a single, frame-level legality standard:

* comparisons and aggregations drift into *implicit assumptions* (hidden scalarisation; silent totalisation of partial orders),
* numeric gates run on “whatever is available” rather than declared evidence minima and lane/carrier requirements,
* cross-context reuse happens without explicit crossing visibility and stated losses,
* selection outcomes become hard to audit because legality, evidence minima, and penalty routing are not pinned and traceable.

### G.0:3 - Forces

* **Pluralism vs. comparability.** Multiple traditions must co-exist while allowing admissible comparison where justified.
* **Expressiveness vs. safety.** Rich comparator sets and aggregators vs. measurement admissibility constraints.
* **Locality vs. portability.** Preserve context-local meanings and establish the correspondences and use conditions needed for transfer, including any justified loss.
* **Assurance vs. agility.** Evidence minima must meet the claim threshold while staying light enough to adopt.
* **Design-time vs. run-time.** Keep legality standards and templates design-time; run-time only cites and applies them.

### G.0:4 - Solution — CG‑Spec as the design-time legality gate

`CG‑Spec` is a **notation-independent** UTS-published object that, for a given `CG‑Frame`, defines:

* the **ComparatorSet** (explicit, finite, typed) permitted in this frame,
* the **ScaleComplianceProfile** (SCP) that constrains lawful operations per characteristic,
* **MinimalEvidence** requirements per characteristic and across the inputs to a comparator (lanes, carriers, any applicable freshness windows or crossing conditions, and failure behavior),
* the frame’s **penalty and trust folding wiring** (by explicit policy ids and edition pins),
* **AcceptanceStubs** as design-time templates (thresholds remain governed by CAL, not by CG‑Spec),
* optional method-family hooks (e.g., illumination/QD or explore↔exploit guards) *as wiring only*, with semantics governed by the corresponding patterns.

`CG‑Spec` constrains downstream gate checks by being *referenced and pinned*; it is not itself an admissibility mechanism.

#### G.0:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part-G core invariants; governing-pattern citation)

**GCoreLinkageManifest (normative).**

Effective obligations/pins/triggers are computed by union expansion of the referenced ids (per `G.Core:4.2`).
Profiles/sets + explicit deltas; `Nil‑elision` applies.

* `CoreConformanceProfileIds :=`
  * `GCoreConformanceProfileId.PartG.AuthoringBase`
  * `GCoreConformanceProfileId.PartG.TriStateGuard`
  * `GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted`
* `CorePinSetIds :=`
  * `GCorePinSetId.PartG.AuthoringMinimal`
  * `GCorePinSetId.PartG.CrossingVisibilityPins`
* `CorePinsRequired :=` *(delta over PinSets)*
  * `UTSRowId[]`
  * `ReferenceMap`
  * `ComparatorSetRef.edition`
  * `SCPRef.edition`
  * `ΓFoldRef.edition?`
  * `MinimalEvidenceRef.edition?`
  * `FailureBehaviorPolicyId?`
* `DefaultsConsumed := {DefaultId.GammaFoldForR_eff}` *(governing definition: `CC‑G5.4` per `G.Core.DefaultGoverningDefinitionIndex`)*
* `RSCRTriggerSetIds := {GCoreTriggerSetId.CGSpecGate}`
* `RSCRTriggerKindIds :=` *(delta over TriggerSets)*
  * `RSCRTriggerKindId.EvidenceSurfaceEdit`
  * `RSCRTriggerKindId.PenaltyPolicyEdit`
  * `RSCRTriggerKindId.TelemetryDelta`
  * `RSCRTriggerKindId.TokenizationOrNameChange`
  * `RSCRTriggerKindId.DefaultGoverningDefinitionChange`
* `TriggerAliasMapRef := ∅`

#### G.0:4.2 - CG‑Spec object model (normative)

`CG‑Spec` is authored per `CG‑Frame`. It SHALL:

* be **published to UTS** as a notation-independent object,
* reference CHR characteristics by id (measurement semantics remain governed by CHR packs),
* constrain what comparisons and aggregations are lawful in this frame via explicit comparator specs and SCP bindings,
* declare minimal evidence gates per characteristic and joint requirements in the comparator, including explicit failure behavior wiring,
* cite `CN‑Spec` for normalization/comparability policies (no duplication and no shadow specs),
* publish edition pins and policy ids so downstream selection, parity, shipping, and refresh can be reproducible and RSCR-aware.

#### G.0:4.3 - CG‑Spec conceptual model (normative)

Read the notation below as a description of the information the author has to supply. For example, `SCP` points from a characteristic to the operations its scale permits. Find the entry for the characteristic you want to compare. If the observations are ordered grades, a higher grade can indicate a better outcome without telling you how much better. Check what the receiving question needs before proposing an operation. A field marked `?` can still be required by the conditions of use. See G.Core §4.2.3 for conditional references.

The `Scope` entry groups two declarations. The claim scope answers whether the intended comparison applies under the conditions of a particular use. The task and object kinds specify what may enter the comparison. Test the proposed context slice against the former and the proposed task and object against the latter. C.22 calls the claim-scope field in its TaskSignature `ScopeSlice(G)`.

```
CG‑Spec :=
⟨
  UTS.id, Edition,
  Context, Purpose, Audience,

  Scope := ⟨ClaimScope: U.ClaimScope, Boundary: {TaskKinds, ObjectKinds}⟩,

  entityOfConcern,                     // entity judged, or the identified targets required by the comparison
  GroundingHolon?, ReferencePlane ∈ {world|concept|episteme}, // empirical ground when used, and the reference plane
  WorldRegime? ∈ {prep|live},          // refines ReferencePlane=world only

  ReferenceMap := minimal map{term/id → UTS|CHR|SoTA-pack refs},

  CNSpecRef := ⟨CN‑Spec ref, CNSpecRef.edition⟩,          // A.19.CN supplies the sole definition of the CN‑Spec governance card

  Characteristics := [CHR.Characteristic.id…],          // pointers only; authored in G.3 CHR pack

  // Edition-addressable segments (pins MUST be exposed)
  ComparatorSet := ⟨ComparatorSetId, ComparatorSetRef.edition, [ComparatorSpec…]⟩,
  SCP := ⟨SCPId, SCPRef.edition, map Characteristic.id → SCPEntry⟩,
  MinimalEvidence := ⟨MinEvId, MinimalEvidenceRef.edition?, map Characteristic.id → MinEvidenceEntry⟩,  // min pin: CGSpecRef.edition

  Γ‑fold := ⟨GammaFoldId, ΓFoldRef.edition?,   // pin the actual model/policy when a numerical fold is used
             defaultRef := DefaultId.GammaFoldForR_eff,
             override? := ⟨overrideRef, proof_refs, boundary_notes⟩
           ⟩,

  // Penalty routing and plane policies are by explicit policy ids.
  // For semantics (tri-state, receiving-use loss, model-bound assurance penalties, crossing visibility, comparison and selection results), cite G.Core and its governing definitions. The policy fields below are conditional; supply every reference required by the selected use or model.
  CL‑Routing? := ⟨policy_id, map Bridge.CL → penalty_spec⟩, // when the selected use or model maps Bridge.CL to a penalty
  Φ? := ⟨phi_policy_id?, phi_table_ref?, psi_policy_id?, phi_plane_policy_id?⟩, // when any of these policies is used

  AcceptanceStubs := [AcceptanceStubId…],     // templates only; thresholds remain governed by CAL (G.4)

  // These optional hooks specify wiring. The referenced method patterns define their semantics.
  E/E‑LOG Guard? := ⟨policy_id, pins…⟩,
  Illumination? := ⟨
    Q_refs ⊆ Characteristics, D_refs ⊆ Characteristics,
    DescriptorMapRef.edition?, DistanceDefRef.edition?, DHCMethodRef.edition?,
    InsertionPolicyRef?, PromotionPolicyId?
  ⟩,

  RSCR := ⟨
  RSCRTestId[]?,             // include tests or identify them by reference (CC‑G0‑09). SHOULD cover illegal_op_refusals, unit and scale legality checks, freshness windows, partial-order scalarisation refusals; threshold semantics; declared-model penalty calculations when used (including a selected CL→R_eff model);
                            // and refusal of degrade.order on unit mismatches (MM‑CHR).
    RSCRTriggerKindId[]
  ⟩,

  Naming := UTS Name Cards (designations under F.17/F.18 plus bridge notes),
  PublicIdContinuity := ⟨governing definition, DRR link, applicable refresh triggers, refresh cadence?, decay and aging policy?, deprecations⟩,
  Provenance := ⟨carrier types, SoTA-pack refs, DRR/SCR linkage⟩
⟩
```

**Local typing notes (normative, non-exhaustive).**

* `ComparatorSpec` MUST be typed against SCP/CHR constraints. The frame author records the comparators permitted by the governing arrangement. If it leaves a choice open, the party entrusted with that choice can select a comparator. An author commissioned to propose one can return a recommendation for adoption. Examples include dominance where lawful, lexicographic comparison over typed traits, an admissible median for ordinal data, a medoid given justified dissimilarities and a rule for combining them, and explicit weighted sums only when legality is proven and units are aligned.
* `MinimalEvidenceEntry` MUST declare: lane requirements, evidence carriers, freshness window (if any), and explicit failure behavior wiring. The semantics of `{pass|degrade|abstain}` and `degrade(mode=…)` are delegated to `G.Core`.

#### G.0:4.4 - Interfaces (normative)

| Interface          | Consumes                             | Produces / constrains                                                      |
| ------------------ | ------------------------------------ | -------------------------------------------------------------------------- |
| **G.0‑1 Charter**  | CG‑Frame brief, USM scope signals    | `CG‑Spec.Scope`, `entityOfConcern`, `ReferenceMap`                         |
| **G.0‑2 SCP**      | CHR pack refs (G.3), legality proofs | `CG‑Spec.SCP` + bindings to lawful operators/aggregators                   |
| **G.0‑3 Evidence** | SoTA inputs (G.2), source and carrier provenance account (A.10)   | `CG‑Spec.MinimalEvidence`, `Γ‑fold` segment pins, and any `CL‑Routing` or `Φ` ids required by the selected use or model    |
| **G.0‑4 Publish**  | All above                            | Versioned `CG‑Spec@UTS` plus Name Cards, public-id continuity records, and RSCR tests and trigger kinds  |
| **G.0‑5 Expose_CrossingHooks** | `CG‑Spec` + pins required by an applicable E.18 flow crossing or A.21 gate | Inputs for that crossing’s `GateChecks`: the required plane, intent, lane and lexical SD checks |
| **→ G.1**          | `CG‑Spec`                            | Generator guardrails (Comparator/SCP/MinEv pins); degrade/abstain wiring   |
| **→ G.2**          | `CG‑Spec`                            | Harvesting inclusion/exclusion and crossing policy constraints             |
| **→ G.3**          | `CG‑Spec`                            | Required CHR characteristics/scales/operators to exist                     |
| **→ G.4**          | `CG‑Spec`                            | Acceptance templates; evidence minima; Γ‑fold override proof hooks         |
| **→ G.5**          | `CG‑Spec`                            | Eligibility gates and explainability pins (Path/UTS/policy ids)            |
| **→ G.6**          | `CG‑Spec`                            | EvidenceGraph/SCR pinning surface (policy ids + Path/PathSlice discipline) |

#### G.0:4.5 - CG‑Spec authoring chassis (informative)

Begin with the receiving question. Gather what is available about the task, the things to compare, their operating circumstances, what users need from them, any limits set by rules, agreements or authorised allocations, candidate methods and earlier observations. Reuse an adequate frame. If the criteria are still open, work them out below before filling the specification. A first inquiry can tell you which characteristics need developing (G.3) and where to look for evidence (G.2). Use those results to finish the comparison rules. Then check the source selection and measurements against the rules adopted for this use. If a change could admit work left out earlier, reopen the search where it could have been excluded (C.37 §4.5). A later change can reopen either (§4.4).

##### G.0:4.5.1 - Obtain the comparison basis

1. **Find out what the comparison must settle.** Use C.39.RQ:4.1 to work backward from what the recipient must decide or explain using this comparison, and forward from what each proposed way can supply. If the decision affects work performed elsewhere, follow it to the result its recipients need and what has to be in place for them to use it. Inspect any request, relevant commitments or rules and available accounts of actual use. If you lack an earlier success or failure, try the proposed use on paper. Omit a step or delay a delivery. Trace who would first be unable to continue or would have to do extra work. For each difference that matters, find which property of the subject could account for it and what evidence could check that explanation. Trace a binding limit to the applicable rule, agreement or authorised allocation. Check which options that limit excludes. Read each observation against the task and circumstances it actually covered before relying on it here. Use the terms in force to establish any duty of the recipient to accept a result. Where the comparison applies in different circumstances for two uses, retain distinct scope slices.

   **Choose what to compare.** Locate the property that could settle the question. Compare the products for what their users can do with them, the work performed for the effort actually spent, or the methods for what their permitted executions could deliver. Establish which work used which method and produced which product wherever the conclusion relies on those links. A commission that already establishes the subjects and an applicable comparison rule can proceed directly to comparing them.

   **Choose the whole and model for the question.** What could change the required finding, decision or grounds? Keep the properties of the chosen parts fixed and vary how they depend on other parts or on a larger whole. If the answer changes, include the missing participant or account for its effect at the boundary. Trace that dependency separately for the system, its method, the performed work or another kind on which the answer relies. Within a fixed whole, could two admissible arrangements look alike in this model but require different answers? Determine what the model must then distinguish.

   Stop when the grounds suffice for each requested finding and decision over the promised range. A property of each member, a dependency between members and a property of their joint operation have different grounds. In the model, show which activities draw on the same resources, depend on the same conditions or hand work to one another whenever these links could change the answer. Check when they would have to do so. Distinguish the facts and modelling assumptions from the criterion the receiver wants to test. For a bound on actual behaviour, at least one configuration must fit the evidence and assumptions. A bound that settles the decision throughout that range can suffice. See C.37.MM:4.1.1 for choosing and connecting the ranges. For a limit on simultaneous use, combine the demands that can occur together at each instant before taking a bound over time (§5, backup jobs).

   **Set the feasibility criterion for the Method at the scale being judged.** One permitted way of carrying it out that achieves the required result establishes feasibility. To rule out the Method under the stated conditions, show that every way it admits fails, possibly because all need the same missing contribution. B.1.5:4.1 identifies what the whole Method requires and where it allows substitutes. If every successful execution would need a contribution that none of those ways can supply, success of the whole would contradict its own construction. A jointly workable substitute that delivers the required result settles feasibility positively. Separate successes of the constituents still need compatible handovers, resources and operating conditions to establish a way of carrying out the whole. This reasoning applies at each scale where its premises hold. A plan for two jobs describes proposed work. Their number and duration alone do not identify two constituent Methods. To establish that the result is present or was received, use evidence of that result for the subject and time in question. If the commission also specifies a Method, performer or occasion, establish those facts about the execution. An existing report may establish one or more of them. A separately commissioned new execution still has to take place.

   **Which conclusions still follow after a change of model?** Test the argument again. A revised model might rule out a case the original work still permits, admit one that could never occur or give the same answers throughout the intended range. If every success under the concrete conditions would also count as success in the abstract model, ruling out every abstract success rules out every concrete success. To establish concrete feasibility, justify that at least one admissible execution meets the concrete criterion. The abstract model can admit a combination its concrete counterpart rules out. B.5.MR:4.2 tests a claim of model refinement. For actual operating conditions, one genuinely admissible execution that meets the criterion establishes possibility. To rule out feasibility, cover the ways the practitioner is permitted to obtain the result. For instance, if success would force the same quantity to lie above one bound and below a smaller one, no execution can succeed. For a guarantee, establish who chooses the actions and what they can know in time. A promise that every permitted execution succeeds covers each such execution. A promise the operator can fulfil by an authorized policy needs one such policy that succeeds under every condition the other parties or the environment may present. G.5:4.4b develops that distinction for selection. If two defensible readings of a record give different answers, resolve the discrepancy or give the conditional answers. If at least one reading fits and every reading that fits gives the same answer to a question about the facts, report that answer even with the input unresolved. For a promise to act, take the chooser’s point of view. If several readings still fit at the time of choice, look for one action with a suitable continuation on all of them. Repeat with what the next chooser can tell. If you find a different plan for each reading, the information that would let you choose between them may arrive too late. A supported negative answer can complete an order to determine feasibility. An order to deliver the result or develop an alternative calls for further work.
2. **Turn the differences into characteristics.** Apply A.19.ECS:4.2. Start from the difference the recipient needs to establish. Vary a property of the object or its use and trace what changes in the comparison. For an acceptance test, try a case that passes, one that fails and one outside its scope. Account for any outcome that cannot occur. Separate independently required judgements, different object kinds and incompatible scales. Establish each characteristic’s subject, meaning, scale, applicable units and observation procedure through G.3/C.16. Could the retained readings together hide a difference needed for the comparison or its explanation? Restore it or limit the result. Reuse suitable domain definitions and validated procedures. For a missing characteristic or procedure, state what it must establish. If its development is part of the commission, develop it or obtain it from a qualified practitioner. To devise an observation, trace where the cases to be distinguished differ in the work or its results. Identify a signal the difference could produce there or later. Follow it through sampling, measurement and reporting. Could the same reading still result in both cases? Check whether the receiver can tell them apart as accurately and as soon as the use requires (C.16 §5.3.1).
3. **Choose the comparisons the question needs.** For each proposed comparison, state which relation between results the recipient must establish or use. Match that relation to the characteristics’ lawful operations: equality of categories, an order where justified, or a numerical operation whose scale, units and assumptions permit it. Retain separate coordinates when trade-offs have not been resolved. A weighted total requires a justified aggregation and the receiving preference basis. G.0 then enumerates this finite set of comparators and its legality conditions.

   Choose what will count once for that question. A comparison of two procedures on the same jobs and a comparison of the total workloads those procedures would generate answer different questions if either procedure changes which jobs arise. For results from several sources, establish which observations concern the same unit, population and period. Count shared cases as the chosen unit requires. Where matching is incomplete, a bound on the overlap may already settle a threshold. Preserve separate results when the requested comparison still depends on the unknown matches.
4. **Obtain the evidence minima from the claim.** Follow each required characteristic and comparator back to what would establish its inputs and applicability: for example, a traceable observation under the relevant operating conditions, an exact proof for a formal claim, or a justified transfer from a different population. Reuse the applicable domain qualification, measurement or acceptance method. If observations must come from one run or cover the same population, bind that joint condition to the comparator. Specify the carriers, conditions and checks it requires, and the consequence when they are missing or fail. G.2 can recover missing source support; G.4 carries the acceptance policy. A currentness window is needed when the claim’s use depends on it; a numerical support fold needs its actual model under B.3/C.2.2.
5. **Return the supported frame and its limit.** The available material may establish all required criteria, disqualify an operation, or leave a particular criterion, authority, measurement procedure or transfer premise unresolved. Keep those outcomes separate. Identify the source, responsible authority, observation or method construction that could settle an unresolved premise, and which comparison must wait for it. A descriptive comparison can remain useful when a required acceptance judgement is unavailable; it must retain that receiving-use limit.

For a construction from a request, a deadline and a resource allowance, see the backup jobs in §5. There a guarantee and a possible schedule need different grounds.

##### G.0:4.5.2 - Bind and publish the established basis

1. **Charter the frame.** Declare `Context`, `Scope`, `entityOfConcern`, boundary examples/non-examples and `ReferenceMap` from the receiving question and established conditions. For an earlier kit use G.Core:4.2.3 to recover the subject. A test stand can supply data about a component on it or the method used to inspect that component.
2. **Bind ComparatorSet, SCP and characteristics.** Enumerate the permitted comparator forms obtained above. Bind each to the CHR characteristics it uses and their scale, unit, polarity and other legality conditions. Include required links between observations. Identify each guard bound to a comparator by its reference or pin. Cite existing characteristic ids or publish new ones under UTS discipline.
3. **Declare MinimalEvidence.** For each characteristic, bind the required lanes/carriers, any applicable freshness window or crossing allowance, and explicit failure behavior (tri-state semantics delegated to `G.Core`). Keep unresolved prerequisites visible with the operations they prevent.
4. **Pin the support-composition basis.** Cite `DefaultId.GammaFoldForR_eff` for the model-qualified rule. When using a numerical fold or loss, pin its receiving model, compatible inputs, dependency assumptions and references that justify it; monotonicity and boundedness alone are insufficient. When no common aggregate is justified, the referenced rule retains separate support and a bounded synthesis. Publish any actually used Φ/CL policy ids; keep acceptance thresholds in G.4.
5. **Publish and register regression tests.** Publish `CG‑Spec@UTS` with edition-pinned segments; register RSCR tests for the frame’s legality surfaces and evidence minima. Preserve public-id continuity and deprecation notes. State the refresh triggers and any cadence justified by the frame’s use; emit canonical trigger ids when their conditions obtain.

#### G.0:4.6 - Extensions (pattern-scoped; non-core)

All blocks below are `GPatternExtension` modules (PatternScopeId; not new PatternIds). They store wiring only and cite governing patterns.

**GPatternExtension: SpecRefSurfaces**

* **PatternScopeId:** `G.0:Ext.SpecRefSurfaces`
* **GPatternExtensionId:** `SpecRefSurfaces`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `A.19.CN`
* **Uses:** `{A.19.CN}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `CNSpecRef.edition` (and any CN-side policy ids referenced by `CG‑Spec` fields)
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.LegalitySurfaceEdit}`
* **Notes (wiring-only):** `CG‑Spec` SHALL cite CN‑Spec; it SHALL NOT restate normalization/comparability semantics.

**GPatternExtension: BridgeAndCLWiring**

* **PatternScopeId:** `G.0:Ext.BridgeAndCLWiring`
* **GPatternExtensionId:** `BridgeAndCLWiring`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `F.9`
* **Uses:** `{F.9, G.7}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `BridgeCardId/BridgeId` (when the use relies on the corresponding semantic bridge)
  * the references for each actual correspondence and plane relation under G.Core §4.2.3, including `CL`, `CL^k` or `CL^plane` where used and the policy ids used by the loss model (`Φ`, `Ψ` or `Φ_plane`)
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.ReferencePlaneEdit}`
* **Notes (wiring-only):** Crossing semantics and penalty routing are delegated to `G.Core`; this module only lists the required pins used by `CG‑Spec` entries.

**GPatternExtension: SoTAPaletteInputs**

* **PatternScopeId:** `G.0:Ext.SoTAPaletteInputs`
* **GPatternExtensionId:** `SoTAPaletteInputs`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `G.2`
* **Uses:** `{G.2}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `SoTA-Pack@CG‑Frame` refs used to justify comparator admissibility, evidence minima, and crossing allowances (e.g., claim sheets, operator inventory, bridge matrix ids)
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* **Notes (wiring-only):** Any SoTA palette/tradition semantics are governed by `G.2`. `G.0` only requires that `CG‑Spec` entries cite the needed SoTA artefacts for auditability.

**GPatternExtension: QDAndExplorationHooks**

* **PatternScopeId:** `G.0:Ext.QDAndExplorationHooks`
* **GPatternExtensionId:** `QDAndExplorationHooks`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.18`
* **Uses:** `{C.18, C.19, C.23}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `DescriptorMapRef.edition?`, `DistanceDefRef.edition?`, `InsertionPolicyRef?`
  * `FailureBehaviorPolicyId` / SoS‑LOG branch policy id when `degrade(mode=…)` is used
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* **Notes (wiring-only):** `CG‑Spec` may declare QD/exploration hooks. The referenced method patterns define their semantics.

### G.0:5 - Archetypal Grounding — Tell–Show–Show; System / Episteme

**Worked construction — backup jobs.** A team must compare compression methods for a specified archive batch on one host. The available request says “choose a method that fits the backup operation”; the maintenance allocation gives a 15-minute window and a 2 GiB memory allowance, while the archive policy calls for lossless recovery. The batch inventory and host configuration establish the scope. Working backward exposes three required properties: recovery identity, elapsed time and peak memory. Recovery identity is tested by comparing the recovered contents with the original batch; time and memory use the stated measurement procedures and units. Check recovery against that policy and compare elapsed time and peak memory with the allocation. Among passing alternatives, an additional request to reduce storage permits comparison by compressed size; without a preference for trading time against size, the frame retains those coordinates separately.

A report that tested recovery on the same batch supplies the observation for the method and run it covers. A report giving a 12-minute mean on a different host needs a justified transfer or a measurement on the receiving host. That mean does not establish a guarantee of fitting the allocated window. To guarantee completion within the allocation, bound elapsed time for the specified batch on that host across the permitted operating range. An upper bound within 15 minutes suffices. A looser bound leaves fit open unless other evidence settles it. One permitted run taking longer defeats a guarantee covering every such run. If the allocation is absent, the team can compare observed times and memory but must obtain the applicable allocation before claiming acceptance. For a question about storage alone, with no deadline for execution, set aside the 15-minute gate. Compare the space required for the specified batch at the required recovery fidelity. Check which reports supply those observations.

If the same backup requires two nine-minute jobs to finish in fifteen minutes, they must overlap for at least three minutes. Each job peaks at 1.2 GiB of private memory. Assume only these private allocations count against the allowance. Add the amounts in use at each instant and compare the largest total with 2 GiB. The sum of the two individual peaks, 2.4 GiB, is only an upper bound on that total because the peaks may occur at different times. If each needs 1.2 GiB throughout its run, the necessary overlap cannot fit. If both jobs are free to start anywhere they fit, try the shortest possible overlap. Start one job immediately and subtract the other's duration from the deadline to find its latest start. This gives starts at minutes 0 and 6. If the jobs can run together using 0.6 GiB each throughout minutes 6 to 9, run alone otherwise and still finish in nine minutes each, this schedule fits. A guarantee under other permitted schedules needs grounds covering them.

#### G.0:5.1 - Archetype 1: System comparability under mixed evidence and unit constraints

Two laboratories each test a candidate electric drive on the same specified duty cycle. They want to rank the two drives by energy efficiency. One reports electrical energy in kWh, the other in MJ. The useful output for this comparison is mechanical work delivered at the shaft. Some records are incomplete.

The team averages an ordinal safety rating, mixes units (“kWh” vs “MJ”), and silently treats missing lanes as zeros. Cross-lab reuse also leaves any differences in measurement meaning and their effects unexplained.

Start with the efficiency question. At the agreed input and shaft boundaries, express useful shaft work and positive electrical input over the specified duty cycle in the same energy unit. At one kilowatt, 1,000 joules are supplied each second. An hour has 3,600 seconds, so one kilowatt-hour is 3.6 megajoules. Check that each report measures the same kind of energy at the boundary it claims. Divide work by input for each drive. The higher ratio indicates greater efficiency. Pair work with input from the same drive and cycle or justify the substitution. With uncertain pairing use bounds covering all supported pairings. Leave a ranking open if it depends on the pairing. If both drives delivered the same positive useful work, smaller input suffices to rank them. If only input is known, equal consumption is compatible with different useful outputs. A ranking by efficiency then needs another ground.

A conformant `CG‑Spec`:

* specifies the comparator justified for each characteristic, including order comparisons for ordinal safety ratings,
* declares the `MinimalEvidence` lanes and carriers for each characteristic, together with the freshness windows used in this lab comparison,
* declares explicit failure behavior wiring (tri-state semantics delegated to `G.Core`),
* exposes Bridge and bounded-use pins when reuse projects between different local meanings under A.19.CN/F.9; unit conversion within the declared comparison basis follows CN-Spec and SCP,
* publishes the pinned editions so parity/refresh can detect drift.

#### G.0:5.2 - Archetype 2: Epistemic comparability for selected-set publication across traditions

A team selects an R&D set using multiple evaluation traditions: safety assurance, cost models, and readiness heuristics. Where eligibility depends on these assessments, compare the grounds they supply. Identify the claim each one supports, the projects and period it covers and the evidence it uses. Two assessments can use one test to support different claims. Count the test once when checking a requirement for independent tests. Use the resulting eligibility findings when comparing project sets.

The team collapses partial orders into a single score, hides the threshold policy in code, and cannot explain why cross-tradition penalties changed between runs.

A conformant `CG‑Spec`:

* defines a comparator bundle for the decision. If safety assurance sets an eligibility condition, apply the declared policy before comparing eligible sets on cost and readiness. When one eligible set is cheaper and another readier, Pareto comparison alone can leave both available. Use a priority between the characteristics only when the decision policy gives it. Otherwise, return the trade-off to the chooser,
* pins `CNSpecRef.edition` and the editioned segments (`ComparatorSetRef.edition`, `SCPRef.edition`, `MinimalEvidenceRef.edition`),
* makes `AcceptanceStubs` explicit as templates while locating thresholds in CAL (G.4),
* ensures RSCR triggers are emitted when comparator or policy pins change.

### G.0:6 - Bias-Annotation

`CG‑Spec` can encode (and therefore amplify) biases if authored carelessly:

* **Tradition favoritism.** Comparator choices may privilege a tradition’s evidence style; mitigation: declare evidence minima and any justified crossing loss, and require grounds for cross-tradition aggregation.
* **Metric gaming and Goodhart effects.** A single score can conceal trade-offs. Report how the candidates compare under the stated rule, including ties or incomparability. Report the selector’s actual outcome separately. Give the returned candidates, the terms of a handoff or the grounds for abstention or escalation as applicable (G.5). State the authority and basis for a scalar ranking used in a decision.
* **Hidden thresholds and opaque safety policy.** Embedding acceptance thresholds in prose or code hides value judgments; mitigation: keep thresholds in CAL acceptance clauses and pin policy ids.
* **Scope creep.** A comparison may be reused for a different entityOfConcern or reference plane. Retain `entityOfConcern` and `ReferencePlane` pins, and apply the governing rule for any plane relation the comparison uses. Include E.18/A.21 crossing or gate pins when that use applies.

### G.0:7 - Conformance Checklist (normative)

| ConformanceId | Statement |
| --- | --- |
| **CC‑G0‑CoreRef** | `G.0` is conformant only if the applicable core obligations listed in `G.0:4.1` are satisfied (delegation to `CC‑GCORE‑*`; no shadow specs, no competing defaults, typed RSCR triggers, explicit pins). |
| CC‑G0‑01 | `CG‑Spec` is published as a notation-independent UTS object with explicit `Edition`, `Context`, `Scope`, `entityOfConcern`, and a minimum `ReferenceMap`. For a newly designed or revised frame, these choices and the comparisons it permits can be justified from the receiving work, including the grounds for treating observations as comparable. An existing frame can be used directly within its established conditions. |
| CC‑G0‑02 | `CNSpecRef.edition` is present and identifies the edition of the external governance card cited by `CNSpecRef` (no local redefinition of CN semantics). *(Delegation target: `CC‑GCORE‑CN‑CG‑1`.)* |
| CC‑G0‑03 | `ComparatorSet` is explicit and finite; each comparator is typed and bound to `SCP` and referenced CHR characteristics; **anything not enumerated MUST be treated as illegal/abstain by default** (no implicit comparator defaults). |
| CC‑G0‑04 | `SCP` declares, per characteristic, the lawful operation regime needed for each referenced comparator (scale/unit/polarity constraints and any required proofs/refs). |
| CC‑G0‑05 | `MinimalEvidence` is declared per characteristic and includes explicit lane/carrier requirements, freshness window references (if any), and explicit failure behavior wiring (tri-state semantics delegated). The comparator specifies and tests any joint requirements. If freshness windows are used, a stable reference making the applicable window recoverable (e.g., a `PathSliceId` with its declared time window) MUST be pinned for audit. |
| CC‑G0‑06 | The edition-addressable Γ-fold segment **MUST** cite `DefaultId.GammaFoldForR_eff` at `G.5 CC‑G5.4`. Pin any numerical model/policy actually used, with its receiving quantity, input meanings and scales, dependencies, operation and proof/justification refs as required by that governing rule and B.3/C.2.2. With no justified numerical fold, retain the separate support permitted by the governing rule; the segment is not a demand for a score. |
| CC‑G0‑07 | If crossing penalties are used, all policy ids used by the selected model are explicit and auditable (exposed as pins/refs, including applicable `CL‑Routing` and `Φ` entries) **and are required pins for downstream SCR publication on penalised claims** (see `G.6`). |
| CC‑G0‑08 | `AcceptanceStubs` in `CG‑Spec` are templates only; any context-local thresholds/acceptance policies are governed by CAL acceptance artefacts (G.4) and are cited, not duplicated. |
| CC‑G0‑09 | RSCR tests and triggers for edits to legality surfaces and evidence minima are present and use canonical `RSCRTriggerKindId`s. The RSCR test set SHOULD cover at least: illegal_op_refusals; unit and scale legality checks; freshness windows; partial-order scalarisation refusals; threshold semantics; declared-model penalty calculations when used (including a selected CL→`R_eff` model); refusal of `degrade.order` on unit mismatches (MM‑CHR). |
| CC‑G0‑10 | `PublicIdContinuity` identifies the governing definition, DRR link and deprecations. State applicable refresh triggers and any use-justified cadence or aging policy. Deprecations preserve lexical continuity (Δ-discipline; delegated to `CC‑GCORE‑ID‑*`). |
| CC‑G0‑11 | *(Conditional)* If `Illumination` / QD hooks are present, `DescriptorMapRef.edition`, `DistanceDefRef.edition`, and any `InsertionPolicyRef` / promotion policy ids are pinned (or explicitly marked absent) and are recorded in provenance/audit pins. |
| CC‑G0‑12 | *(Conditional)* If freshness windows influence gating/selection, they are published and enforced, and references making the relevant windows recoverable (`PathSliceId` with a declared time window, or equivalent) are recorded in SCR/audit pins. |
| CC‑G0‑13 | **Pre-flight numeric gates.** Any numeric comparison/aggregation declared in `ComparatorSet` has associated `GateChecks` for unit legality, scale legality, pinned SOP/editions, and declared comparability assumptions; failing any check requires refusing the operation or returning an `abstain` guard result (tri-state semantics delegated). |
| CC‑G0‑14 | **GateCrossing hook exposure.** When an export is consumed by an independently applicable `E.18` flow crossing or `A.21` gate, provide its required `Expose_CrossingHooks` inputs. Failure of an applicable check blocks that crossing or the publication that requires it. |
| **CC‑G0‑Φ** | An actually used numerical Φ(CL) or plane-loss policy has a justified receiving quantity, scale, input interpretation, assumptions, and derivation or calibration under B.3/C.2.2. Publish the policy ids and any required table. Preserve the model's loss direction and bounds; monotonicity, boundedness, or clipping alone does not establish a valid loss model. |
| **CC‑G0‑Unknowns** | *Delegated.* Unknown handling MUST follow the tri-state guard semantics `{pass`\|`degrade`\|`abstain}` with no silent coercions. (See `CC‑GCORE‑GUARD‑1`.) |
| **CC‑G0‑CSLC** | Scale/unit/polarity legality MUST be proven before any aggregation; illegal arithmetic on ordinal/nominal values is nonconformant. (Governed by the relevant legality patterns; `G.0` only binds and cites.) |

### G.0:8 - Common Anti-Patterns and How to Avoid Them

* **Anti-pattern: shadow legality gates in downstream code.** Avoid by requiring downstream to cite `CG‑Spec` segments by id+edition.
* **Anti-pattern: “one number to rule them all”.** Report the pairwise relation when the order asks about two candidates. Identify a frontier under the dominance rule for its candidate domain. For a selection apply the declared selection rule. Combining several criteria into a scalar requires an explicit, lawful operation. Comparing a single measured size can use its own scale directly.
* **Anti-pattern: thresholds inside CG‑Spec or CHR.** Avoid by keeping thresholds and acceptance logic in CAL and citing from `CG‑Spec` only via stubs/templates.
* **Anti-pattern: unqualified cross-context reuse.** Expose the correspondence, calibration, loss-policy and reference-plane pins required by the receiving use (`G.Core:4.2.3`).

### G.0:9 - Consequences

* **Lawful comparability.** The frame enumerates the comparisons and aggregations it permits and the constraints on each.
* **Auditable selection.** Downstream selectors can justify outcomes via pinned legality surfaces and explicit evidence minima.
* **Explicit transfer conditions.** Cross-context reuse exposes the correspondence, receiving conditions and any justified loss on which it relies.
* **Lower drift under evolution.** Identify the changed rules, evidence or edition pins and the comparisons that relied on them. Record each applicable cause (§4.1) and use G.11 to decide what needs another check.

### G.0:10 - Rationale

`CG‑Spec` centralises frame-level comparability constraints so that:

* CHR authorship (G.3) remains about *measurement meaning* rather than implicit thresholds,
* CAL (G.4) governs context-local acceptance/threshold policies and proof ledgers,
* selectors and dispatchers (G.5) remain policy-governed and auditable rather than encoding hidden legality assumptions,
* refresh (G.11) can treat legality edits and pin changes as explicit causes with canonical trigger ids.

### G.0:11 - SoTA‑Echoing

The pattern connects the following evaluation and governance practices:

* treating abstention or deferral as an evaluation outcome, for example when the available evidence does not warrant the requested judgement (as in selective prediction),
* preserving the declared result of a multiobjective comparison, including established incomparability, and a frontier or archive when the receiving operation calls for one,
* versioning and pinning the evaluation surfaces and publishing the policy identifiers so the evaluation can be reproduced,
* making evidence minima explicit and auditable (a conceptual analogue of modern reproducibility/robustness checklists and evaluation protocols),
* keeping method-family specifics modular (e.g., QD/archives, open-ended exploration budgets) via explicit wiring to governing patterns rather than embedding method semantics into the universal legality gate.

### G.0:12 - Relations

**Builds on:** `G.Core`, `A.19.CN (CN‑Spec)`, `A.10 (evidence-provenance account)`, `A.17–A.19 / C.16 (MM‑CHR legality)`, `A.18 (CSLC)`, `B.3 (trust / Γ‑fold family)`, `F.* (contexts, bridges, CL, UTS)`, `E.10 (lexical rules)`, `E.5.* (notation independence discipline)`.
**Used by:** `G.1` (generator guards), `G.2` (harvesting constraints), `G.3` (required CHR), `G.4` (acceptance templates / proof hooks), and `G.5` (eligibility gates); `G.6` when the represented claim depends on CG-Spec, and parity/shipping/refresh where that specification is pinned.
**Publishes to:** `UTS` (Name Cards + editioned `CG‑Spec` segments).

### G.0:End
