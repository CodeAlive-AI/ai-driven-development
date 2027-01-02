## G.11 - Decide Whether and How to Refresh SoTA Packs and Related Results (Telemetry and Decay)

**Tag.** Architectural pattern (notation-independent)

> **Status:** Stable

**Normativity.** Normative (unless marked informative)

**Stage.** run-time and maintenance-time (selective re-computation, republication, and controlled deprecation)

**Primary outputs, when their use calls for them.** `RefreshQueue`, `RefreshPlan@Context` (a local application name for one `U.WorkPlan`, not a new kind), `RefreshReport@Context` (record of refresh Work or its audit), `DeprecationNotice@Context`, and `EditionBumpLog@Context`. Continued reliance on an already applicable result requires none of these just to certify that refresh was omitted.

**Primary hooks.** `G.Core` (RSCR trigger catalogue, alias docking, and Default Governing Definition Index), `G.6` (EvidenceGraph; `PathId` and `PathSliceId`), `G.7` (Bridge Sentinels; CL, Φ, and plane policy pins), `G.5` (set-returning selection and dispatch), `G.8` (SoS-LOGBundle telemetry hooks), `G.9` (parity reruns), `G.10` (shipping hooks and pack-level telemetry pins), `G.12` (dashboard telemetry pins), `B.3.4` (freshness and decay), `E.18` (GateCrossing and CrossingBundle visibility), `C.18` and `C.19` archive, front, and live-pool policy pins, `C.23` (SoS-LOG branches and their evidence), `C.28` (causal-use support results whose SoTA-sensitive fields can change downstream causal-use results).

`G.11` cites `G.Core` for RSCR trigger-kind meaning, CN and CG admissibility, tri-state guards, penalties, set-return semantics, shipping or harvesting delegation, `RSCRTriggerKindId` values, and default governing definitions.

Refresh plans and reports cite the trigger meanings in `G.Core` and the governing definitions named in its Default Governing Definition Index.

### G.11:0 - Use this when

Use this pattern when a changed premise or condition may alter whether a shipped pack or related result supports its receiving use. To check what earlier evidence still supports, start with [B.3.4 §4.1](../08-part-b---trans-disciplinary-reasoning-cluster/19-b-3-4---can-earlier-evidence-still-support-this-use-evidence.md#b3441---locate-the-condition-that-can-change-reliance), even if no update is planned. For the dates that matter and how long the support holds, see [B.3.4 §4.2](../08-part-b---trans-disciplinary-reasoning-cluster/19-b-3-4---can-earlier-evidence-still-support-this-use-evidence.md#b3442---state-what-each-date-bounds). The change can concern evidence, source currentness, telemetry, an edition or policy, bridge calibration, a relied-on base relation definition, the named substrate edition or derivation applicability. The affected result can be an evidence set, dashboard, selected set, archive, front, Q-front, term bridge, descriptor set, parity result or use of an `A.6.RCD` definition.

#### G.11:0.1 - What goes wrong if missed

A team may repeat unrelated work, keep using an unsupported result or report a change without correcting the affected use. Trace which conclusions relied on the changed premise. Check what the team can still use and what review, if any, remains due.

#### G.11:0.2 - What this buys

The practitioner first decides what the available support permits for the receiving use. A shared premise can reopen several dependent results while leaving independent results usable. When upkeep is justified, the refresh plan names that scope, its source and policy basis, and the selected actions. The resulting report records the work performed.

When a source or a condition of reliance changes and you need to find or revalidate its uses, start with `A.10.1` for the bounded search frame, discovery coverage and gaps, exact-use test, the extent of the claims or actions that may need revision, application of the direct subject guidance, and the independently obtained subject result.

Use `B.3.4` to check what earlier evidence still supports. Use `G.11` to decide what needs refreshing and to plan and report that work. A separately established currentness result or subject result can inform that plan.

#### G.11:0.3 - First output

Start with what the recipient wants to rely on now. Trace the grounds for that reliance back to the work, rules or sources that supplied them. If you know only what changed, start there and look for affected uses (§4.3.2). Compare the conditions there with the conditions of the intended use (B.3.4 §4.1). Identify the object whose currentness matters. For example, a change to a benchmark can affect a comparison while leaving a source pack intact. The object may be a source pack, evaluator, benchmark, harness or workflow edition, pattern seed, PFAD/PFR dependency, selected set, archive, front or publication carrier. When a loop, harness, workflow store or DPF seed uses a structured line, it can state currentness, source decay, edition change, telemetry and scoped refresh refs. The subject pattern determines whether the artifact improved.

Check whether the available evidence supports the claim for its intended use. If it does, retain the result. Check separately whether the terms call for another review or a new run. If nothing else is due, reuse by itself calls for no new currentness line, WorkPlan, waiver or certificate explaining why work was skipped.

When a later recipient needs a changed limit or retained reason, keep the minimum useful content with the existing result or publication; a `RefreshCurrentnessLine@Context` can express it when a structured line is useful. Produce a `RefreshPlan@Context` only for selected planned refresh.

For an underlying claim about a selected set, archive, culture, bridge, evidence, dashboard or shipping, obtain that subject pattern's result; currentness does not establish its adequacy.

When a currentness record is needed, include the applicable framework edition pins, source packs, publication-carrier currentness, deprecation, supersession and source-decay conditions.

For a framework currentness record, cite the applicable sources, including `E.4` for the affected framework, `E.4.PFR` for a framework relation, `E.4.PFAD` for the framework architecture decision, the exact source contribution and bounded use, including the `G.2` pack when that route was used, and `E.11` for discovery. For publication, cite `E.17` for a source-backed face and return to source and `E.24.PUB` for the occurrence, form, carrier, audience, bounded use, and availability.

### G.11:1 - Problem frame — Keeping shipped SoTA current without global rebuilds

Part G produces selector-ready publications and records for shipment: packs, bundles, evidence graphs, parity reports, and dashboards. Once shipped, they are exposed to:

* **telemetry** (illumination and archive changes, parity outcomes, dashboard deltas),
* **currentness conditions** (a relied-on premise changes, a justified review becomes due, or an actual qualification or use window ends),
* **edition drift** (descriptor, distance, or transfer rules bump; policy pins evolve),
* **bridge evolution** (CL or plane penalties or calibrations update).

G.11 governs the connection from typed refresh causes and their affected uses to selected plans and execution reports. G.Core supplies cause semantics and the applicable invariants.

### G.11:2 - Problem — Why naive refresh breaks comparability and admissibility

A refresh loop fails when any of the following happens:

1. **Unrelated reruns.** Minor edits (e.g., a single Bridge calibration) trigger pack-wide rebuilds without a traceable scope rationale.
2. **Editionless telemetry.** Telemetry signals are recorded without edition pins, making reruns non-comparable and parity-unreplayable.
3. **Alias-as-semantics.** Treating local trigger aliases as definitions of trigger meaning fragments refresh semantics across patterns.
4. **Silent crossings.** A changed correspondence loses its use conditions or a crossing lacks its required `CrossingBundle`.
5. **Orchestration smuggles semantics.** Refresh introduces new default behaviors (dominance, `PortfolioMode`, or Γ-fold) or coerces partial orders into scalars “for convenience.”

### G.11:3 - Forces — Minimal recomputation under strict invariants

* **Minimal scope vs. completeness.** Include every dependent use that can change, while excluding unrelated work. The resulting closure can contain several slices.
* **Operational urgency vs. auditability.** Actual refresh Work must remain inspectable through the needed pins, references and paths. A currentness decision or an unchanged use must not become a fictitious Work occurrence.
* **Alias stability vs. semantic unification.** Existing trigger labels must remain usable, but each must resolve by id to its governing trigger definition.
* **Modularity vs. orchestration power.** `G.11` must coordinate harvesting, parity, and shipping without re-implementing them or importing discipline-specific method semantics into core.
* **Policy-bound behavior vs. “smart defaults.”** Ordering, priority and budget handling must follow their declared policies rather than hidden universal rules.

### G.11:4 - Solution — RSCR-driven refresh as a P2W-scoped orchestration kit

#### G.11:4.1 - G.Core linkage (normative)

**GCoreLinkageManifest (normative; canonical shape per `G.Core`; Nil‑elision permitted).**

```text
GCoreLinkageManifest := ⟨
  CoreConformanceProfileIds := {
    GCoreConformanceProfileId.PartG.AuthoringBase,
    GCoreConformanceProfileId.PartG.TriStateGuard,
    GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted,
    GCoreConformanceProfileId.PartG.ShippingBoundary
  },

  RSCRTriggerSetIds := {GCoreTriggerSetId.RefreshOrchestration},

  CorePinSetIds := {
    GCorePinSetId.PartG.AuthoringMinimal,
    GCorePinSetId.PartG.CrossingVisibilityPins
  },

  CorePinsRequired := {
    RSCRTriggerKindId,
    RSCRTriggerAliasId?,
    scope: PathSliceId[] | PatternScopeId, // per trigger; carry both forms on separate triggers where needed
    payloadPins{…},

    RefreshPlanId?,
    RefreshReportId?,
    DeprecationNoticeId?,
    EditionBumpLogId?,

    WorkPlanRef[]?
  },

  DefaultsConsumed := ∅,
  TriggerAliasMapRef := G.Core.TriggerAliasMap.G11
⟩
```

Expand the profiles, sets and pin sets in the manifest under the `G.Core` expansion rule. Combine the results with the deltas stated here to obtain the effective conformance ids, trigger kinds and required pins.

**TriggerAliasIds (visible; labels only).** `{G.11:T0…T7}` (resolved through `TriggerAliasMapRef`; `G.Core` defines the trigger meanings).

#### G.11:4.2 - Refresh orchestration kit (subject-qualified; conceptual artefacts)

Use the following artifacts for refresh planning and reporting. `RefreshPlanId` is required on a plan and `RefreshReportId` on a report. The linkage manifest applies to the triggers and actions that occur; retaining applicable support creates no trigger, plan or report merely to fill their pins.

1. **`RefreshQueue` (conceptual queue).**
   Key candidates by the actual dependencies (§4.3.2). One can cover several paths, uses outside the graph, or both.
   Ordering, prioritization and batching use declared policies; every queue item carries canonical trigger kind ids.

2. **`RefreshPlan@Context` (one `U.WorkPlan`).**
   The plan for a refresh is a `U.WorkPlan` episteme under A.15.2. It declares intended Work and establishes no performed occurrence. Keep gate decisions outside the plan. `RefreshPlan@Context` is this pattern's name for that plan. The plan declares:

   * `RefreshPlanId` (UTS-published id; editioned)
   * `EntityOfConcernRef` and `ReferencePlane` pins (by ref; no implicit widening)
   * `TargetScope := (PathSliceId | PatternScopeId)[]`
   * `PlannedTriggers := RSCRTrigger[]` (canonical trigger kind ids, scope, and payload pins)
   * `PlannedActions := RefreshAction[]` (each action delegates to a subject pattern)
   * `RequiredPins`: exact affected source and result editions, policy pins and scope for replayability; UTS pins for public identities used; graph Path pins when the selected scope is graph-expressed or an independently applicable receiving contract requires them.
   * `PlannedFillingRows[]?` as ClaimGraph content kept inside the WorkPlan under A.15.3 when a value must be pinned against a declaration member defined by its own pattern. A row is addressed only through the WorkPlan and has no separate reference or identity.
3. **`RefreshReport@Context` (record of refresh Work or its audit).**
   An execution or audit report that records:

   * `RefreshReportId` (UTS-published id; editioned)
   * `ExecutedActions[]` citing the A.15.1 Work occurrences and the resulting artifacts under their subject patterns, such as a new parity report or pack id. Use A.13 for the System or Systems credited at the scale claimed. Add F.6 when the receiving use attributes a contribution under a particular obtaining assignment.
   * `ObservedDeltas` (telemetry deltas, admissibility changes, evidence-relation or source-relation changes) as refs and pins, not as untyped prose
   * `RSCRRefs[]` (any RSCR or regression harness artefacts invoked)
   * `EmittedNotices[] := DeprecationNoticeId[]` and `EditionBumpLogId[]`
   * the canonical trigger kinds applied, even when an alias was used
4. **`DeprecationNotice@Context` and `EditionBumpLog@Context`.**
   Controlled evolution artefacts that preserve ID-continuity:

   * **DeprecationNotice** explains scope, reason class (canonical trigger kind ids), and which successor applies, or that none is current.
   * **EditionBumpLog** records edition increments and the pins that justify them.

   > `G.Core` governs ID continuity and the use of aliases.

#### G.11:4.2a - Selected-set, archive, and cultural-variant currentness

Use this line when a recipient needs a structured currentness result concerning a selected set, front, Q-front, archive, portfolio lineage, cultural-variant lineage, style or tradition term bridge, path slice, reused `A.6.RCD` predicate definition, or admitted derived relation kind.

```text
RefreshCurrentnessLine@Context:
  governedObjectRef:
  currentnessObjectKind:
  sourceRecordRef:
  editionOrLineagePins:
  affectedPathSliceOrScope:
  subjectPatternLocator:
  receivingUseAndApplicableConditions:
  currentnessConclusion:
  plannedRefreshAction?:
  refreshReportRef?:
```

`currentnessObjectKind` may name, for example, a selected set, `Front`, `Q-front`, `ExplorationArchive`, `Archive`, a cultural lineage, a term bridge, or a reused predicate definition.

Use the line only when its recipient needs this structured currentness result; identify the temporal reference and relevant window within its conditions and pins. `plannedRefreshAction?` is absent when no refresh is selected, and `refreshReportRef?` is absent when no such report exists.

The line states applicability for a use, not that the subject claim is true or adequately supported. Use `G.5` for selected-set declaration, `E.17` and `E.24.PUB` for publication, `C.18` for archive and front relations, `C.19` for pool treatment, `C.36` for cultural-evolution claims, `F.17` for exact local `SchemeSenseCell`s, `F.18` for name settlement, `F.9` for obtaining Bridges, and `A.6.RCD` for a derived relation kind.

Use the existing result or publication for a needed currentness conclusion or limitation. Use `RefreshPlan@Context`, `RefreshReport@Context`, `DeprecationNotice@Context` or `EditionBumpLog@Context` when the corresponding plan, performed work, deprecation or edition change occurs; do not add an empty ticket or notice for unchanged applicability.

Establish the links used together on the substrate and editions the derivation permits. Links valid separately can fail that joint test (A.6.RCD §5.3). For a reusable `A.6.RCD` predicate definition or an admitted derived relation kind, the currentness line pins the exact base definitions, named substrate and edition, authorized derivation operation, and applicability scope. A change to any of them reopens the affected derivation and its dependent uses under `A.6.RCD`; G.11 schedules the bounded refresh but does not redefine the relation or derivation.

#### G.11:4.3 - Orchestration semantics (conceptual; delegating to governing definitions)



Identify what changed (G.11:4.3.1). Follow each change to the conclusions, grounds, actions and required checks it could affect (G.11:4.3.2). Plan the work still needed (G.11:4.3.3), then check what was done and what the results support (G.11:4.3.4). Use the applicable subject method for each action.

##### G.11:4.3.1 - Identify the changes behind each signal
Consume RSCR triggers from:

* telemetry hooks (e.g., `G.8`, `G.10`, `G.12`),
* freshness and decay events (`B.3.4`),
* evidence, bridge, policy, edition, relied-on base-definition, named-substrate-edition, or derivation-applicability edits (from the respective subject patterns' publication faces, forms, or units).

Follow the signal back through the rule that raised it to the recorded condition or source. Compare what you find with what the earlier result relied on. Check for changes in the work, the way it was observed, the rules for using the result and the alert itself. If a summary leaves the change unclear, compare the possibilities it still allows (A.10.1 §4.4). Record an `RSCRTrigger` with canonical kind, scope and payload pins for each applicable cause and scope. Retain any alias used. A joint change of crossing bundle and penalty policy (`G.11:T4`) requires both kinds.

##### G.11:4.3.2 - Trace the affected uses and their dependencies
Start from the changed premise and the receiving question. At each use try applying the new premise in the earlier reasoning. Include any use whose conclusion, grounds, action or required check can change. Then do the same for the results of those uses. Continue until you can account for every such consequence in scope. Leave out unrelated uses. When all the dependencies in scope are accounted for, this gives the minimal dependency closure. A smaller node count or the first slice found can leave a dependent use out. Follow:

* cited evidence and source relations, using G.6 `PathId` and `PathSliceId` refs where those dependencies are graph-expressed;
* declared crossings, including G.7 sentinels and required `CrossingBundle` visibility; and
* pinned editions and policies consumed by the receiving result.

Recover the exact direct use at each step. A common evidence item, causal assumption, calibration or policy can feed several paths and a result that combines them. Include those branches and the combining use before choosing actions. Check their joint effect even if each change alone would leave enough support. If the changed rule could bring back an excluded candidate or study, check what you can recover from the retained evidence. Seek the earlier screening inputs where you need them (A.10.1 §4.4). Check who could now take part and what work could now start (A.10.1 §4.4). See §5 for a shared qualification with different effects on two measurements and a choice that uses both.

Repeated citations to one basis do not make it independent support. G.6 provides the representation and indexes; A.10.1 supplies source-change discovery, direct-use tests and coverage limits when the existing account is insufficient.

Graph reachability alone establishes no dependence. Keep an unresolved branch explicit and continue independently resolved branches.

For a nongraph use, identify the source, receiving use and dependency under `PatternScopeId`. Supply `PathSliceId` where graph-expressed or independently required. When a result combines both, keep both contributions in scope.

Reconsider the dependent conclusions. Some may still hold. If a required check can run only on a larger unit, justify that execution scope separately and evaluate any new evidence before reusing the conclusions it affects.

Apply the subject rules with available evidence. An affected branch may retain the same supported conclusion, acquire a narrower use, need refresh or require suspension; an independent result remains reusable on its own qualified basis.

Use B.3.4 to identify what the trigger changes. When available evidence settles the claim, record the supported answer. Which work, if any, remains due? A date can mark a review, the end of a permission or the last day covered by an assessment. Follow the terms that set the date. Keep any limitation or reason a later recipient needs. If the subject judgement exposes another dependency that can change the conclusion, required grounds, action or check, include it before planning the work.

##### G.11:4.3.3 - Plan the refresh (P2W boundary)
**What changed since we identified the front?** A new edition of a source can leave the solution and the comparison intact. An old source can disclose a limitation we missed. Did we discover another alternative, revise our estimate of a known one or change what the user needs? Follow the answer through eligibility and comparison (E.8 §11, C.18 §4.4.1). A different front can leave the user’s preferred method unchanged. A change of priorities can change the choice even on the same front.

For a scheduled review or rerun, establish who is responsible, which work counts and when it is due. Check what the applicable rule itself permits and whether any separate exception needed for this case has taken effect. For discretionary inquiries, use C.11.DUA to compare the answer already available with what further work can change, including cost, delay and displaced work. C.11 and C.19.2 support that choice. Keep the applicable evidence and authority conditions in force. Produce `RefreshPlan@Context` only for selected refresh work that needs planning. Select the actions that serve the affected use.

* `RerunHarvest` (delegates to the selected harvesting or SoTA method, such as `G.2`; use `G.1` additionally only when its generator-kit cards or wiring must change)
* `RerunParity` (delegates to `G.9`)
* `RecomputeSelectionOrSetResult` (delegates to `G.5`)
* `RebindBridgeOrCrossing` (delegates changes to the obtaining Bridge to `F.9`, calibration-record changes to `G.7`, and crossing visibility to `E.18` and the applicable visibility harnesses)
* `UpdateEvidenceBindings` (updates the provenance representation under G.6 after any changed direct relation or subject result has been established under its own governor)
* `ReshipPack` (delegates to `G.10`)
* `UpdateBundle` (delegates to `G.8`)
* `UpdateDashboardSlice` (delegates to `G.12`)
* `EmitDeprecationNotice` or `EmitEditionBumpLog` (publication units governed by this pattern)

##### G.11:4.3.4 - Execution and audit
When the commission calls for an account of the refresh, record the actual Work or Work-bound audit in `RefreshReport@Context`, with the results and the attribution required for that use. If publication is due, a party authorized to issue the report makes it available to the intended audience under the applicable publication conditions.

Assess the returned subject results for each receiving use, including any result that combines refreshed and retained branches. Reuse sufficient existing observations where applicable; a plan supplies no new observation or performance.

For an admissibility or eligibility guard, record its `G.Core` outcome (`pass`, `degrade` or `abstain`), policy IDs and evidence or source relations. When an A.21 gate applies, establish its separate `GateDecisionResult` under the profile, including any `block` and what it prevents.

#### G.11:4.3a - Causal-use refresh sentinels

When a shipped result consumes C.28, inspect the following changes when they can alter supported or unsupported use, a support-result verdict, its limits or a downstream decision basis:

| Sentinel | Affected result | Refresh pins |
| --- | --- | --- |
| sampling-realizability shift | `CounterfactualSamplingRealizabilityResult` | target distribution, decision Method and any derivation, physical, ethical, operational, and history constraints, required sampling construction or obstruction, unresolved questions, status, supported use, and unsupported use |
| performed sampling or resulting-data shift | dated sampling Work for a performance claim, comparable observations for a data-change claim, A.10 evidence path and empirical data regime | To establish what changed in the data, compare the observations under compatible conditions and identify their provenance and currentness. For a claim that sampling took place, establish the dated Work under A.15.1, with its enacted Method and the time relevant to the claim. Establish which units were sampled and what data resulted when the receiving claim uses those facts. An adequate record may establish that sampling took place even if the sample needed for reanalysis has been lost. Cite the WorkPlan if used. Use A.13 for the performer at the scale credited and F.6 for attribution under a particular obtaining assignment. A finding about the data can stand when the sampler remains unknown. Reassess a dependent conclusion when a premise it uses fails. Feasibility of sampling alone establishes neither its execution nor its resulting data. |
| identification or bound shift | `CausalIdentificationResult` | data-regime refs, assumptions, identifying derivation, bound or failure witness, sensitivity |
| estimate shift | `CausalEstimateResult` | identification or design basis, data, estimator Method, diagnostics, uncertainty, sensitivity, and any live estimation-consistency result |
| target-trial practice shift | protocol and mapping results | question/estimand, protocol-to-data mapping, assumptions, estimate/precision, sensitivity and reporting source edition |
| causal-fairness shift | C.28 support result plus D.5 `BiasAuditReport@Context` | fairness estimand, extra counterfactual-identification assumptions, estimate and consistency result when used, support components and result, affected population, audit limits, and decision |
| causal-representation shift | `CausalVariableRepresentationRecord` | intervention validity, invariance, abstraction fidelity, query preservation, shift and use limits. For each claim relied on, check the actions the variables represent and the outcomes they let the recipient infer. Hold the recorded value fixed and vary what it could stand for, for example the allocation of the same total staff time across shifts (C.28 §4.6). Reopen the affected use if that difference could prevent the intervention, change the answer or undermine its grounds. |
| off-policy or causal-RL shift | `OffPolicyCausalEvaluationResult` | behaviour/evaluation policies, horizon/history, confounding, overlap, endpoints, estimator and uncertainty |
| simulation-validation shift | `simulationResultRef` in `CausalSupportComponentRefs` | model assumptions, validation, sensitivity, supported model use and unsupported realized/interventional use |
| transport-endpoint shift | `CausalTransportabilityResult` | source/target population, domain, environment and data-generating regime, assumptions, windows, formula and unresolved limits |

These are payload distinctions under existing G.Core trigger kinds. Apply §4.3.2 to every result and receiving use that consumes the changed causal basis, including several results sharing an assumption or data source.

#### G.11:4.4 - Extensions (pattern-scoped; non-core)

Discipline-specific refresh strategies and generator-specific wiring use `GPatternExtension` blocks. Queue scheduling uses the policy pins on `RefreshQueue` and `RefreshPlan@Context` described in §4.4a. A.15.2 and A.15.3 keep the WorkPlan and its local content separate from dated Work.



##### G.11:4.4.1 - GPatternExtension — G.11:Ext.TriggerAliases


- **PatternScopeId:** `G.11:Ext.TriggerAliases`
- **GPatternExtensionId:** `TriggerAliases`
- **GPatternExtensionKind:** `InteropSpecific` (alias docking)
- **GoverningPatternId:** `G.Core`
- **Uses:** `{G.Core}` (cites `G.Core.TriggerAliasMap.G11`)
- **`⊑` and `⊑⁺`:** `∅`

**Required pins, edition pins, and policy pins (minimum):**

* `RSCRTriggerKindId[]` (canonical ids recorded on triggers)
* `RSCRTriggerAliasId?` (e.g., `G.11:T0…T7` as labels only)
* `scope: PathSliceId[] | PatternScopeId` per trigger. Combine them in `TargetScope` where both apply.

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.EvidenceSurfaceEdit}`

**Notes (wiring-only):** Keep the labels `T0…T7` and resolve them through `G.Core.TriggerAliasMap.G11`.



##### G.11:4.4.2 - GPatternExtension — G.11:Ext.DecayAndDebt


- **PatternScopeId:** `G.11:Ext.DecayAndDebt`
- **GPatternExtensionId:** `DecayAndDebt`
- **GPatternExtensionKind:** `DisciplineSpecific`
- **GoverningPatternId:** `B.3.4` (use-qualified currentness and interpreted planning debt)
- **Uses:** `{B.3.4, G.6}`
- **`⊑` and `⊑⁺`:** `∅`

**Required pins, edition pins, and policy pins (minimum):**

* The receiving claim/use and the changed premise or applicable review condition, with source references where published.
* `FreshnessWindowDeclRef?`, `DecayPolicyIdRef?` or `EpistemicDebtBudgetRef?` only when the adopted window, deterioration model or planning measure is used. Their source supplies the meaning; no default expiry or debt budget is required.
* Scope under §4.3.2, retaining every required path and any nongraph dependencies. Carrier age alone leaves the affected uses open.

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.BaselineBindingEdit}`

**Notes (wiring-only):** B.3.4 determines what the trigger means for the use. Depending on the grounds, continue, narrow or suspend the use, refresh the affected result, or apply an authorized exception. The trigger neither imposes a Refresh/Deprecate/Waive triad nor automatically downgrades the result. Currentness is not assurance of the underlying claim. Budget and priority logic apply only when their interpreted policies are used.



##### G.11:4.4.3 - GPatternExtension — G.11:Ext.QDRefreshWiring


- **PatternScopeId:** `G.11:Ext.QDRefreshWiring`
- **GPatternExtensionId:** `QDRefreshWiring`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `C.18` (QD semantics; descriptor, distance, and insertion)
- **Uses:** `{C.18, C.19, G.5, G.8}`
- **`⊑` and `⊑⁺`:** `∅`

**Required pins, edition pins, and policy pins (minimum):**

* `DescriptorMapRef.edition`, `DistanceDefRef.edition`
* `CharacteristicSpaceRef` with separate `characteristicSpaceDescriptionRef: U.EpistemeRef` (required when a domain-family coordinate is declared by the QD governing definition; resolve the same-space pair under A.19:5.1.1.1)
* `InsertionPolicyRef`, `EmitterPolicyRef` (policy-bound)
* Archive or illumination scope and `policy-id` for each emitted telemetry trigger: `PatternScopeId` for nongraph scope; `PathSliceId` when graph-expressed or required by an independently applicable parity, evidence or shipping contract.

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange}`

**Notes (wiring-only):** Pin the QD inputs so the reruns can be compared. `C.18` governs their QD meaning.



##### G.11:4.4.4 - GPatternExtension — G.11:Ext.OEERefreshWiring


- **PatternScopeId:** `G.11:Ext.OEERefreshWiring`
- **GPatternExtensionId:** `OEERefreshWiring`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `C.19` (open-ended exploration and exploration-exploitation logistics)
- **Uses:** `{C.19, G.5, G.8, G.9}`
- **`⊑` and `⊑⁺`:** `∅`

**Required pins, edition pins, and policy pins (minimum):**

* `TransferRulesRef.edition`, `EnvironmentValidityRegion` (when OEE is declared by the subject patterns)
* `GeneratorFamilyRowRef = <GeneratorFamilyId, rowEdition>` and `TransferRulesRef` wiring pins (as published by G.5 and the governing definitions); resolve the row edition used by the affected result
* telemetry scope and `policy-id` for each emitted trigger: `PatternScopeId` for nongraph scope; `PathSliceId` when graph-expressed or required by an independently applicable parity, evidence or shipping contract.

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.PolicyPinChange}`

**Notes (wiring-only):** This module connects OEE refresh triggers to comparable reruns. The governing definition supplies OEE method semantics.

##### G.11:4.4a - Scheduling and priority policy pins

Scheduling strategies (bandit-style allocation, queueing, cadence policies, early stopping, or manual priority rules) may influence the order and budget of refresh work, but they do not define trigger meaning, action semantics, parity semantics, shipping semantics, or Part-G-wide defaults.

`G.11` therefore treats scheduling as policy-bound refresh planning:

* `RefreshPriorityPolicyIdRef` names the policy used to order or prioritize queue items.
* `BudgetDeclRef` names the time, compute, cost, risk, or cadence boundary for the planned refresh.
* `RSCRTriggerKindId[]` comes from `G.Core`; scheduling policy does not mint trigger kinds.
* the plan for refresh is the `U.WorkPlan` locally called `RefreshPlan@Context`; executed refresh is recorded in `RefreshReport@Context` or Work-bound audit.

Use an applicable ordinary queue-order rule when it already settles the scheduling choice. Where the order is still open, work back from when each affected result is needed. Allow time for review, correction and delivery. A shared step may serve several uses. Try a step that is ready to start. Allow for the resources it would use and check which obligations can still be met. With a short list of possible next steps, try each in turn, including waiting when it can help. For a guarantee, choose one move for all cases the scheduler cannot yet distinguish. Apply the same test after each possible report or delay. Suppose one scheduler remembers all prior choices and observations, the possible moves, reports and delays form complete finite lists, and the number of steps is bounded. Establish what can follow each move and which endings meet the obligations in time. If a policy restricts how responses to different reports can be combined, compare permitted plans as wholes. The following backward construction applies when, after each move, you can combine the continuations for different observations freely. Start with the endings that meet all obligations in time. Work back one choice at a time. Only consider moves available on the information then in hand. Reject any that could stall past the deadline or end the work with an obligation unmet before there is another chance to act. For each move left, group the continuing cases by what the scheduler can tell at the next decision, even if no new report arrives. Keep the move exactly when every such group has a continuation that works throughout that group. Save these continuations with the move. If a move fails, try the others, revisiting earlier choices as needed. Include simultaneous starts when available. For separate schedulers or limited memory, check the rules together on all histories that each scheduler still treats alike (C.32.LCA §4.4). A short list at each step alone leaves open whether repeated waiting can prevent completion. Check that every permitted course under the proposed schedule finishes the required work in time (A.10.1 §4.4, C.44 §4.5). If a needed priority or budget rule is missing, resolve that choice under its governing authority before the plan relies on it. Missing required policy pins remain a blocker. A heuristic supplies no policy merely by appearing in a queue.

### G.11:5 - Archetypal Grounding — System and Episteme (informative)

**What changed in the instrument, its calibration or the published claim?** Check any drift against sensor tolerances and determine which standard and acceptance clause (G.4) apply to each observation. Distinguish a change in the instrument’s behaviour from a correction to what the evidence warrants. For a revised review, locate the claims that used the changed row and assess what those sources now support. Retain valid results, use the applicable triggers to plan any targeted rerun and report what was done when due. A CL revision alone grants or withdraws no use. Republish only where the receiving publication needs correction or renewal. Withdraw a threshold only for the uses in which it has been superseded. Issue the corresponding continuity notices. See the shared calibration below.

**Example of separating support for a claim from a promise to review it.** Only a pack’s export date has changed. The claims, source editions, qualifications and intended use are unchanged and adequately supported. Keep the result. If all the recipient asked about was the effect of the new date, there is no refresh to plan, exception to seek or omission notice to issue.

Now suppose the maintainers have also agreed to check the source editions each quarter. Establish who checked which sources, when and how. Count an earlier review if the agreement accepts that performance for this quarter. Use its findings wherever they apply. If the review remains due, carry it out under the agreement. A check that finds no relevant change can fulfil the agreement while leaving the publication untouched.

**Example of a change that restricts use.** A benchmark provider shortens the period for which it supports comparisons with the reference run. The pack relies on that support. Identify the last period the comparison covers and tell later recipients which uses remain supported. To extend the comparison, determine what new evidence would be needed and whether it can be obtained. Plan the check or update when justified and feasible.

**Examples of choosing what to reconsider.** Follow the changed premise to the result that uses it. The examples differ in what changes and how the dependencies are represented.

* For a pump shortlist, the team uses the same two method descriptions, eligibility rule and source edition. The evidence still suffices for the same preliminary selection. Only the age alert has changed. Nothing has expired and no review is outstanding. Retain the shortlist without a new plan or omission certificate.
* **Example of a new eligibility limit.** In a local variation on G.5’s pump example, the two method descriptions and the 24-hour input stay fixed. The time allowed for each review drops from 30 minutes (`PumpReviewBudget-E1`) to 20 (`PumpReviewBudget-E2`). Here a method passes the time criterion if its supported upper bound on review time fits the budget and fails it otherwise. The two bounds are 18 and 25 minutes. Suppose the evidence for each bound covers both budgets, including any effect of knowing the shorter allowance (G.9 §4.3). Both bounds satisfy the old time criterion. Only the first satisfies the new one. The second method could finish sooner, but its current bound cannot assure completion in 20 minutes. While E2 is a proposal the calculation forecasts its effect. When E2 takes effect, update the task signature and eligibility basis for the new selection. Use a new row edition wherever a row fixes the changed limit (G.5 §4.2). For this local result without an evidence graph, use `PatternScopeId=PumpTriageSelection`. If re-selection is chosen, plan the affected comparison through G.5, retaining both budget editions and the applicable task and row references. Report the work performed. Before republishing the change, run or cite the required regression check on the affected selection.
* A shipped QD archive expresses its affected dependencies in `PathSliceId=ArchiveCell-Q7`. A distance-definition change reopens the comparison using that definition. Retain the slice, old/new `DistanceDefRef.edition`, descriptor, insertion/emitter and policy pins, and the applicable G.9/G.10 evidence and shipping requirements. An OEE change to `TransferRulesRef.edition` similarly retains its affected graph slice, exact generator row edition and environment-validity scope. Nongraph support elsewhere does not relax these contracts.

**Shared calibration, different branch outcomes.** Continue G.6:5.5's constructed case. A correction to calibration qualification K establishes that its uncertainty statement applies only in the low-vibration condition. P1 and P2 both consume K, and selection S uses their acceptance results; P3 uses another calibration. The complete affected scope includes P1, P2 and S, while P3 retains its independent basis.

The inspection team checks the existing configuration records. The records show that M1 was obtained in the qualified condition, so the cited uncertainty statement still applies to M1. On the unchanged measurement and acceptance rules it still supports V1. M2 was obtained outside that condition; the old uncertainty statement cannot support V2 for the proposed use. Preserve the actual measurement history while returning its changed qualification to C.16 and the acceptance question to G.4.

Reconsider S under G.5 because it used V2. For example, suppose the triage rule keeps all candidates with a supported positive acceptance finding and sets the rest aside. V1 supplies such a finding for the first candidate. Acceptance of the second remains unresolved. Retain the first candidate alone for this use. If the task instead calls for a comparison that requires V2, report what can still be compared and what remains open. If a G.5 selection depends on that missing comparison, the team cannot deliver the triage shortlist in its place. Under G.5 §4.4b, return `AbstainOutcome` for the missing grounds, or `EscalationOutcome` if the case warrants a specified decision or inquiry by another party.

For a later decision that requires V2, the team compares using a qualified independent measurement already available, obtaining a new calibration or measurement, narrowing the planned use and deferring it.

In this case, an available independent measurement covers the required conditions and its assessment fits the decision window; a full repeat campaign would arrive too late and adds no needed coverage. The team selects assessment of that measurement under the subject rules. If the assessment settles acceptance either way, reconsider S with that verdict. If acceptance remains unresolved, keep the shortlist for triage alone. Report what still prevents the decision that requires V2. Defer or escalate only when warranted and permitted. Record a new observation or performed refresh only when it occurs; the plan and the available measurement remain distinct.

### G.11:6 - Bias-Annotation (informative)

* **Arch bias (toward explicit wiring).** Risk: authors feel “over-pinned.” Mitigation: keep the minimum pin set small; push scheduling sophistication into extensions and policies.
* **Gov bias (toward audit over speed).** Requiring a queue, plan or report for every unchanged result adds paperwork. To avoid it, create queue, plan and report content only for the corresponding need; retain applicable support without an omission certificate, while preserving warnings a later receiver needs.
* **Onto and Epist bias (toward one governing definition for trigger meaning).** Risk: teams try to localize trigger meaning for convenience. Mitigation: alias docking is allowed, but semantics stay in `G.Core`.
* **Prag bias (toward minimal recomputation).** Risk: the first affected slice is mistaken for complete reach. Mitigation: follow the shared basis to every dependent use under §4.3.2 and preserve the coverage limits.
* **Did bias (toward readable, reusable artefacts).** Risk: an example can hide a condition that matters for another use. Mitigation: recover the receiving question and qualifications of that use before applying the example.

### G.11:7 - Conformance Checklist (normative)

| ID | Conformance criterion | Purpose and Notes |
| ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **CC‑G11‑CoreRef**                                    | A conforming `G.11` artefact **MUST** satisfy the **effective** core conformance set implied by the `GCoreLinkageManifest` in `G.11:4.1` (profile expansion plus explicit deltas; delegated to `G.Core`).                                                                                                                                       | `G.11` is conformant only if the relevant `G.Core` invariants and trigger discipline are satisfied. |
| **CC‑G11.1 (Slice-scoped planning).** | A `RefreshPlan@Context` **SHALL** give the canonical `RSCRTriggerKindId` for each cause. Include all affected `PathSliceId` and `PatternScopeId` references under §4.3.2. Account for shared premises and combining uses. Justify any larger execution unit separately. | Check both omitted uses and unnecessary work. |
| **CC‑G11.2 (Edition discipline; QD and OEE wiring).**     | When QD, OEE, or both are active, a conforming `RefreshPlan@Context` and `RefreshReport@Context` **SHALL** satisfy the required pin, edition, and policy wiring of the applicable extension blocks: `G.11:Ext.QDRefreshWiring`, `G.11:Ext.OEERefreshWiring`, or both. **`.edition` SHALL apply only on `…Ref`.** Missing required pins **SHALL** block publication. | Keeps replayability strict while keeping method-specific pin lists inside the applicable extension blocks.                  |
| **CC‑G11.3 (Telemetry-metric admissibility).** | A refresh **SHALL** retain the metrics and pins required by the applicable subject method and receiving contract. Any Q, D, QD-score, coverage or regret it publishes **SHALL** be published as telemetry metrics, and any published IlluminationSummary as a telemetry summary. These values **SHALL** be excluded from dominance unless a CAL policy explicitly promotes them, and the promoting policy id **SHALL** be recorded in SCR-visible evidence bindings through the cited subject patterns. | Preserves required telemetry and prevents covert scalarisation. |
| **CC‑G11.4 (Bridge penalties).** | Any refresh reacting to a sense or kind correspondence change or to a change in an independently governed plane relation **SHALL** satisfy `CC‑GCORE‑PEN‑1`. It **SHALL** check each affected relation under its own governing rule. For each relation relied on, it **SHALL** cite the established relation, any applicable calibration basis and losses, and the separate receiving-use and reliance claims consumed by the refreshed result. It **SHALL** publish the `CL`, `CL^k`, `CL^plane` values and policy/model pins required by the actual calibration or receiving use, including any required `Φ`, `Ψ` and `Φ_plane` policy ids. Any numerical assurance penalty **SHALL** satisfy the model applicability and declared-result conditions of `CC‑GCORE‑PEN‑1`. | Keeps the actual relation, calibration and assurance grounds recoverable during refresh. |
| **CC‑G11.5 (Selector invariants).** | Re‑selection or a set or archive update **SHALL** satisfy `CC‑GCORE‑SET‑1` and cite its governing definition. For G.5 preserve the declared outcome, including the set kind, handoff, abstention or escalation. If the operation uses a comparator, cite the admitted edition and disclose any change in comparison basis. | Keeps the meaning of the outcome and any ordering. |
| **CC‑G11.6 (Crossing visibility).** | Refresh actions that touch cross-context reuse **SHALL** satisfy `CC‑GCORE‑CROSS‑1` under the obtaining relation's direct governor, retaining its relation reference and the separate receiving-use and reliance grounds required by that governor. An independently governed E.18 flow crossing or A.21 gate that consumes the refreshed content **SHALL** retain its required harness, pins, lexical constraints and lane checks. Missing required grounds or pins **SHALL** block the affected publication. | Makes reuse and actual flow crossings or gates checkable under their own requirements. |
| **CC‑G11.7 (Use-qualified currentness).** | A freshness or decay trigger SHALL be interpreted under B.3.4 for the claim, use and affected dependencies. Retain adequate support. The trigger alone imposes no refresh, deprecation, waiver, WorkPlan or omission certificate. Identify what still calls for review or performance under the applicable terms. Verify the authority, scope and effect of an exception before relying on it. A later recipient SHALL receive the limitations and reasons needed for the conclusion, its justification or the action with the result or publication. Publish `DeprecationNotice@Context` only for actual deprecation. | Keeps warnings useful and distinguishes a supported conclusion from fulfilment of a review undertaking. |
| **CC‑G11.8 (No default smuggling).**                  | A conforming `G.11` refresh artefact **SHALL NOT** introduce new defaults for `PortfolioMode`, dominance, Γ-fold, or guard behavior. If orchestrated steps rely on defaults, the artefact **SHALL** cite each default's governing definition through `G.Core.DefaultGoverningDefinitionIndex` and the applicable subject patterns rather than restating defaults inside `G.11`.                                                                                                                                            | Protects default definition-citation discipline under orchestration pressure.                                                     |
| **CC‑G11.9 (Targeted RSCR before republication).** | Before changed refresh content is republished downstream, run or cite the required targeted RSCR or regression check for its affected scope. Keep the reference in the existing result/publication or corresponding `RefreshReport@Context`. Reuse a current matching result for unchanged content; no new execution report is required solely to repeat that reference. Keep any `degrade` or `abstain` guard outcome for a missing required check. An A.21 gate applies its own profile to the missing check, which may require `block`. Neither outcome supplies the check required for republication. | Keeps actual republication checks while separating their evidence from unnecessary repeated work. |
| **CC-G11.10 (Causal-use refresh sentinels).**          | When a refreshed publication or output consumes `C.28`, a conforming `RefreshPlan@Context` **SHALL** include causal-use sentinel payload distinctions when sampling, changes in the data, transport endpoints, counterfactual realizability, counterfactual-data identification and bounding, target-trial reporting, causal fairness, causal representation validation, off-policy and causal-RL evaluation, or simulation validation can change supported use, unsupported use, support verdict, assurance, parity, or downstream selection. | Keeps moving causal SoTA from silently invalidating shipped causal-use results while preserving `G.Core` trigger governance. |
| **CC-G11.11 (Relation-derivation dependency refresh).** | When a reused `A.6.RCD` predicate definition or admitted derived relation kind depends on base definitions, a named substrate edition, an authorized derivation operation, or an applicability scope, the refresh plan **SHALL** pin those dependencies and reopen the affected derivation and dependent uses when one changes. The plan uses existing canonical trigger kinds; it does not mint a relation-specific trigger kind. | Prevents a once-valid derivation from surviving a changed semantic or substrate basis. |

### G.11:8 - Common Anti-Patterns and How to Avoid Them (informative)

| Anti-pattern                       | Symptom                                                           | Why it fails                                             | Repair                                                                            |
| ---------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------- | --------------------------------------------------------------------------------- |
| **Full-rerun mania or first-slice stop** | An edit reopens every result or only the first located slice. | The scope follows storage or discovery order instead of actual dependence. | Follow §4.3.2 through every affected branch and combining use; retain independent results and coverage limits (CC‑G11.1). |
| **Editionless telemetry**          | Telemetry lacks `…Ref.edition`                                    | Reruns are non-comparable; parity breaks                 | Block publication on missing pins (CC‑G11.2)                                      |
| **Alias-as-semantics**             | `T*` labels are treated as meaning                                | Trigger meaning fragments; regressions become untestable | Dock aliases through `G.Core.TriggerAliasMap.G11`; record canonical ids               |
| **Silent crossing during refresh** | Cross-context or plane reuse lacks required relation/use/reliance grounds, or an actual flow crossing or gate lacks required visibility pins. | The reuse or crossing cannot be checked against its governing rule. | Restore the missing grounds; apply E.18/A.21 harnesses to independently governed flow crossings or gates. Block the affected publication when required grounds or pins are missing (CC‑G11.6). |
| **Default smuggling**              | Refresh introduces “helpful” default dominance or `PortfolioMode` behavior | Competing defaults appear; downstream arguments drift    | Cite governing definitions through `G.Core.DefaultGoverningDefinitionIndex` (CC‑G11.8)                              |
| **Lost currentness warning** | A later recipient relies beyond the supported condition or window because the changed limitation was omitted. | The old result can no longer support that receiving use. | Keep the warning or reason needed for the later use with the existing result. Issue a deprecation notice only for actual deprecation. An unchanged immediate use needs no skip-refresh record (CC‑G11.7). |

### G.11:9 - Consequences (informative)

* **Selective, replayable upkeep.** The practitioner can retain a sufficient result or trace selected refresh from its changed premise through dependent uses to performed work and its results.
* **Stable semantics with flexible operations.** Trigger meaning is centralized (`G.Core`), while scheduling sophistication can evolve as policy-bound extensions.
* **Governing definitions.** Refresh coordinates actions under their existing rules. For example, `G.10` governs shipping and `G.5` governs selection.
* **Cost: pin discipline overhead.** Authors carry the ids, editions and policies needed to make refresh comparable and to recover its dependencies.

### G.11:10 - Rationale (informative)

G.6 makes a cited basis and its paths recoverable; G.11 connects the affected reach to a supported continuation. A shared premise can require several local judgements, while independent results remain usable. The connection separates three concerns:

* The refresh loop coordinates reruns and republishing; `G.Core` governs trigger meanings and invariants and identifies the governing definition for each default.
* The kit is split across the **P2W planning-to-work boundary** so that the `U.WorkPlan` and its declaration-local planned-filling rows remain planning content while dated Work remains independently established.
* Alias stability is maintained by allowing trigger aliases (`T0…T7`) while prohibiting them from becoming semantic authorities.

### G.11:11 - SoTA-Echoing — Post‑2015 practices aligned (informative)

Each entry follows: **claim → practice → source → alignment → adoption status**.

**0. Which survey supports a claim about current QD practice?**
   Practice: current QD work is surveyed as approaches, applications, and challenges, with archive, diversity, descriptor, and evaluator-currentness concerns still live.
   Source: `A survey on Quality-Diversity optimization: Approaches, applications, and challenges`, Swarm and Evolutionary Computation 2026, DOI `10.1016/j.swevo.2025.102240`.
   Alignment: `RefreshCurrentnessLine@Context` may name selected set, `Front`, `Q-front`, `ExplorationArchive`, `Archive`, portfolio lineage, descriptor or distance edition, and path-slice scope, while `C.18`, `C.19`, and `G.5` keep archive, pool, and selected-set meanings.
   Adoption: **Adopt and bound** (cite the survey for the practice claim it supports. Assess a particular archive or comparison under its own rules).

**0a. Open-ended engineering outputs need source and evaluator currentness.**
   Practice: self-improving-agent, AlphaEvolve-style, and DeepEvolve-style lines use generated variants, external knowledge, evaluators, tests, archives, and empirical validation.
   Source: Darwin Godel Machine `arXiv:2505.22954`, AlphaEvolve `arXiv:2506.13131`, and DeepEvolve-style deep-research augmentation `arXiv:2510.06056`.
   Alignment: G.11 refresh records carry source, evaluator, descriptor, policy, edition, lineage, and report refs; generated method text, evaluator success, and archive update keep their subject patterns.
   Adoption: **Adopt and adapt** (refresh tracks currentness and complete affected scope; generated text, gate passage and performed work retain their different subject claims).

1. **Deployed evaluation needs monitoring and justified refresh conditions.**
   Practice: production ML teams monitor data and model behaviour, relate staleness to prediction quality, and use observed changes to decide when to update.
   Source: Breck et al., [*The ML Test Score*](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/) (IEEE Big Data, 2017), Model 4 and Monitor 4; Amershi et al., [*Software Engineering for Machine Learning: A Case Study*](https://www.microsoft.com/en-us/research/publication/software-engineering-for-machine-learning-a-case-study/) (ICSE-SEIP 2019), §II.B.
   Alignment: G.11 uses typed causes, edition and policy pins, and the receiving-use comparison in §4.3 to select a replayable response.
   Adoption: **Adopt and adapt** the monitoring and update-decision practices to affected-use refresh; retain sufficient applicable support.

2. **Non-stationarity requires explicit drift and decay handling, not ad-hoc updates.**
   Practice: continual learning emphasizes non-stationarity as a first-class maintenance condition.
   Source: Parisi et al., *Continual Lifelong Learning with Neural Networks* (`arXiv:1802.07569`, 2019); De Lange et al., *A Continual Learning Survey* (`arXiv:1909.08383`, 2021).
   Alignment: `B.3.4` supplies use-qualified currentness. `G.11` interprets changed conditions and justified review signals before planning an affected-scope refresh; elapsed time alone implies neither truth decay nor deprecation.
   Adoption: **Adapt** (refresh of conceptual artefacts and evidence closures, not untracked model mutation).

3. **Quality-Diversity requires archive semantics and comparability under descriptor and distance evolution.**
   Practice: QD methods treat the archive as the primary result and track changes under policy and edition conditions.
   Source: contemporary QD families such as CMA-MAE (`arXiv:2205.10752`) and differentiable QD (`arXiv:2106.03894`).
   Alignment: QD-specific meaning lives with the subject patterns; `G.11:Ext.QDRefreshWiring` ensures edition pins and scope pins exist so targeted archive refresh is admissible.
   Adoption: **Adopt** (set and archive preservation; no covert scalarization).

4. **Open-endedness co-evolves environments and agents; transfer rules must be versioned.**
   Practice: POET-class open-ended systems require explicit transfer rules and environment validity constraints.
   Source: Wang et al., POET (`arXiv:1901.01753`, 2019); later generator-family claims require a named `G.2` SoTA pack or exact current source.
   Alignment: `G.11:Ext.OEERefreshWiring` requires `TransferRulesRef.edition` and scope pins so refresh reruns remain comparable and auditable.
   Adoption: **Adopt and adapt** (adapted to Part G pin and UTS publication discipline).

5. **Efficient orchestration benefits from bandit and early-stopping scheduling, but scheduling must not redefine trigger, action, parity, shipping, or Part-G-wide default semantics.**
   Practice: modern hyperparameter and experiment scheduling uses bandit-style resource allocation and asynchronous early stopping.
   Source: ASHA (`arXiv:1810.05934`) and BOHB (`arXiv:1807.01774`) as representative post-2015 scheduling practice.
   Alignment: scheduling is expressed as `RefreshQueue` and `RefreshPlan@Context` policy pins (`RefreshPriorityPolicyIdRef`, `BudgetDeclRef`) so core semantics remain stable and the `U.WorkPlan` stays separate from dated Work.
   Adoption: **Adapt** (useful practice, but quarantined outside core norms).

### G.11:12 - Relations

**Builds on:** `G.Core` (Part‑G invariants; RSCR trigger catalogue; alias docking; Default Governing Definition Index), `G.6` (EvidenceGraph, `PathId` and `PathSliceId`), `G.7` (Bridge sentinels; CL, Φ, and plane pins), `G.5` (selector and set-return), `G.8` (bundle telemetry hooks), `G.9` (parity), `G.10` (shipping hooks), `B.3.4` (freshness and decay), `E.18` (GateCrossing visibility).

**Coordinates with:** `A.10.1` for source-change discovery, direct-use tests and affected reach; `C.11.DUA` for choosing worthwhile inquiry or a sufficient present answer; `G.12` for dashboard telemetry pins; `A.6.RCD` for reopening reused predicate definitions and derived relation kinds when their base definitions, named substrate edition, authorized derivation operation or applicability changes; `C.18` and `C.19` for archive, front and live-pool policy pins; `C.32.P2S` when telemetry, decay or freshness reopens architecture problem-to-structure carry-through; `C.23` for SoS-LOG branches and their evidence; `C.28` for causal-use support results, verdicts, supported and unsupported uses, and causal-use sentinel payloads; `F.15` for RSCR harness publications when present.

**Publishes to:** UTS (refresh plan, refresh report, deprecations, edition bumps), and to the relevant subject patterns’ publication faces, forms, or units through delegated actions.

### G.11:End
