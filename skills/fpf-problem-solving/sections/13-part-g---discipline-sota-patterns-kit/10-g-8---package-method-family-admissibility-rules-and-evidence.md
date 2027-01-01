## G.8 - Package Method-Family Admissibility Rules and Evidence (SoS-LOG)


> **Status:** Stable

**Use this when** a method selector needs to cite the same C.23 admission rules for a G.5 registry entry that already identifies the methods belonging to the family. State what work the rules cover, which rule editions apply, which G.4 conditions they test and what evidence they require. Cite any findings you have already used. You can publish the bundle before anyone has applied the rule. When the selector does apply it, record the outcome and the evidence used in the ledger.

**Boundary.** Use C.23 to define the rule itself. An ordinary G.5 selection can use the established registry rows directly. Create a G.8 bundle when the selector needs this package of rules and evidence. To find out what an earlier family rating established, start with §4.5.1.




**Policy references.** Cite policy identifiers such as `Φ/Ψ/Φ_plane`, `FailureBehaviorPolicyId`, illumination promotion and E/E‑LOG. Resolve each specification and scope. For introduction and any required history follow F.8:8.1. Keep the definition with its source.

### G.8:1 - Problem frame

Method families compete within a `CG‑Frame`. For lawful dispatch, a selector needs auditable tri-state admissibility decisions and evidence it can cite by ID. Cite any crossings the use depends on, and preserve alternatives in the set returned under a partial order. Rules spread across prose, dashboards and checklists can leave it without the rule edition, threshold source or evidence basis needed for its result.

The **selector-facing, UTS-citable bundle** identifies the applicable C.23 rules and the evidence on which the proposed use relies. It connects these to Acceptance (`G.4`), evidence paths (`G.6`), selection and the registry (`G.5`), and refresh (`G.11`). Those patterns retain their governing definitions.

### G.8:2 - Problem

1. **Selector needs a stable input artefact.** General readiness labels and scattered SoS‑LOG excerpts leave `G.5` to reconstruct the rules or guess their defaults.
2. **Thresholds leak into LOG.** Numeric gates embedded in rule text or evidence descriptions blur the boundary between LOG decisions (`C.23`) and Acceptance thresholds (`G.4`).
3. **Auditability is brittle.** Decisions (`pass/degrade/abstain`) lack stable, citable links to evidence paths (`G.6`) and crossing pins (Bridge/CL/Φ policy ids as required for the stated use), so later re‑checks and RSCR become ad‑hoc.
4. **Telemetry contaminates decision semantics.** Undeclared use of QD/OEE/illumination signals in dominance, or a changed definition edition, can alter outcomes without making the new basis visible.
5. **Refresh is under‑specified.** Bundle evolution (rules, evidence, pins, policies, editions) must be RSCR‑addressable via typed trigger kinds, not by free‑text “reasons”.

### G.8:3 - Forces

| Force                                        | Tension                                                                                                      |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Pluralism vs. dispatchability**            | Preserve multiple method families and partial orders ↔ provide a consumable artefact for `G.5`.        |
| **Auditability vs. authoring friction**      | Fine‑grained pins and citations ↔ keeping authoring lightweight and notation‑independent.                    |
| **Comparison and coverage** | Repeated measurements can establish performance on tested inputs. A question about other inputs, a joint method, or a purchaser’s required classification can require different grounds. |
| **Telemetry richness vs. decision hygiene**  | Rich QD/OEE telemetry ↔ avoid illegitimate promotion into dominance without explicit policy.                 |
| **Design‑time packaging vs. run‑time trace** | Authoring produces stable bundles ↔ run‑time produces branch‑specific path traces and admissibility ledgers. |
| **Interoperability vs. crossing discipline** | Reuse across meanings, kinds or planes ↔ establish the actual correspondence and its receiving-use conditions.                           |


### G.8:4 - Solution — Publish the rules and their evidence for selector use

#### G.8:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part-G core invariants)

**GCoreLinkageManifest (normative).**
*(Canonical shape, Nil‑elision, and Expansion rule are per `G.Core:4.2`.)*

**Method- and generator-specific pins.** Specify method- or generator-specific pins, editions and policies only in the `GPatternExtension` modules of `G.8:5`. The bundle and ledger schemas may list these as optional fields activated by the relevant extension. The core manifest lists only base-kit pins and Part-G-wide links.

```text
GCoreLinkageManifest := ⟨
CoreConformanceProfileIds := {
GCoreConformanceProfileId.PartG.AuthoringBase,
GCoreConformanceProfileId.PartG.TriStateGuard,
GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted,
GCoreConformanceProfileId.PartG.ShippingBoundary
},

RSCRTriggerSetIds := { GCoreTriggerSetId.EvidenceGraphKit },

CorePinSetIds := {
GCorePinSetId.PartG.AuthoringMinimal,
},

CorePinsRequired := {
  // Public ids governed by this pattern (strengthen conditional pins where G.8 publishes UTS publication units)
  UTSRowId[],                    // bundle, ledger and any separately published evidence + any referenced UTS rows
  SoS‑LOGBundleRef,
  SoSLogRuleId[],
  MethodFamilyRowRef,             // exact G.5 <MethodFamilyId, rowEdition>
  RegistrationContext,

  // Closed values for permitted narrower-use modes
  DegradeModeEnum,

  // Sources and separately published findings used by this package
  DirectEvidenceRefs[]?,          // source, locator and supported premise as in §4.4
  AdmissionEvidenceRef[]?,       // editioned; included when the package or decision relies on them

  // Evidence / provenance pins
  A10EvidenceGraphRef?[],        // packaging-time A.10 carriers (when PathId/PathSliceId not yet available)
  EvidenceGraphId?,              // iff resolvable to G.6 EvidenceGraph
  PathId[]/PathSliceId[]?,       // run-time ledgers typically have them

  // Authoring traceability (SoTA-of-description)
  AuthoringMethodDescriptionRefs?[],  // edition-pinned method-description refs
},

DefaultsConsumed := {
DefaultId.PortfolioMode,
DefaultId.DominanceRegime,
DefaultId.GammaFoldForR_eff
},
⟩
```

*(RSCR payload pins typically include: `SoS‑LOGBundleRef`, `SoSLogRuleId[]`, `DirectEvidenceRefs[]?`, `AdmissionEvidenceRef[]?`, and `EvidenceGraphId/PathId/PathSliceId?`.
Crossing payload pins follow the actual sense, kind or plane correspondence and receiving use under G.Core:4.2.3; F.9 sense reuse uses `G.8:Ext.BridgeReuseWiring`. Keep the CL and loss-policy pins required for the actual calibration, receiving rule, loss calculation or named assurance use.
Method-/generator‑specific payload pins are listed only inside the relevant `GPatternExtension` blocks in `G.8:5`.)*

Include `DefaultId.GammaFoldForR_eff` in `DefaultsConsumed` **only if** the bundle or ledger exports aggregated `R_eff` summaries. Otherwise apply nil-elision.

#### G.8:4.2 - Kit: objects and naming discipline (LEX heads; twin‑register safe)

**Objects / surfaces (pattern-governed).**

* **`SoS‑LOG.Rule`**
  An executable tri‑state decision schema `{pass | degrade(mode) | abstain}` for `(TaskSignature, MethodFamily)`, cited by a rule id. *(“pass” may be described as “admit” in prose, but the normative tri‑state vocabulary is `G.Core`’s `{pass|degrade|abstain}`.)*
  `C.23` defines the rule. `G.8` packages its ID and the pins that bind it.

* **`SoS‑LOGBundle@Context`**
  A selector‑facing, notation‑independent packaging object published to UTS.

* **`AdmissibilityLedger@Context`**
  A run‑time ledger view that records admissibility outcomes, cited evidence paths, branch tokens, and the pins required for audit/refresh.

* **`MethodFamily.AdmissionEvidenceDescription@Context`**
  An editioned, citable account of what the evidence establishes for the exact family row, claim, conditions and intended use (C.23:4.3). Use `AdmissionEvidenceRef` to cite an account that the recipient needs as a unit. A rule or ledger can cite its sources directly.

**Naming discipline (E.10 + “Spaces ≠ Maps”).**

* Technical heads are normative; Plain twins are didactic only and MUST NOT cross kinds.
* To distinguish `CharacteristicSpace` from `DescriptorMap`, first identify the characteristics used to describe candidates and the scales on which an evaluator reports them. Then trace how a candidate gets its particular description. The same space of possible values can serve several mapping rules. Name the space and the map separately. Before comparing coverage, check that the records cover the same kind of population and identify which entries would qualify under the receiving assignment rule (§6).

  * `DescriptorMapRef` is a **map‑reference** (typically used with QD archives).
  * `CharacteristicSpaceRef` is a **space‑reference** (grid/cell semantics, if used).
* A `CharacteristicSpaceRef` identifies the exact space. When the use depends on its defining episteme, carry `characteristicSpaceDescriptionRef: U.EpistemeRef` separately and resolve the pair under A.19:5.1.1.1. Other required edition pins follow their direct reference patterns; informal names supply no pin.

#### G.8:4.3 - `SoS‑LOGBundle@Context` schema (conceptual; notation‑independent)

A conforming bundle is published to UTS. Its field meanings are fixed, and its internal representation may vary:

```
SoS-LOGBundle@Context :=
⟨
  UTS.id := SoS‑LOGBundleRef,
  Edition,

  // Scope + spec pins (from GCorePinSetId.PartG.AuthoringMinimal)
  CG-FrameContext,
  entityOfConcern, GroundingHolon?, ReferencePlane, // subject of the LOG claim, empirical ground when used, and plane
  CNSpecRef.edition,
  CGSpecRef.edition,

  MethodFamilyRowRef,             // exact G.5 <MethodFamilyId, rowEdition>
  RegistrationContext,

  SoSLogRuleId[],                 // resolve each to the C.23 rule edition used
  ClosedEnums: {DegradeModeEnum},  // UTS-registered set of permitted narrower-use modes
  A10EvidenceGraphRef?[] ,        // packaging-time evidence carriers (A.10 anchors) when paths are not yet stable
  DirectEvidenceRefs[]? ,          // direct sources for findings already relied on (§4.4)
  AdmissionEvidenceRef[]? ,       // separately citable findings relied on by this package, if used

  // Optional: Acceptance wiring (thresholds remain governed by G.4)
  AcceptanceClauseId[]? ,

  // Optional: Evidence wiring (for audit and reconsideration of the decision)
  EvidenceGraphId? ,
  PathId[]/PathSliceId[]? ,

  // Optional: correspondence wiring, under the actual channel/use conditions of G.Core:4.2.3
  BridgeId/BridgeCardId? ,
  CL/CL^k/CL^plane? ,
  Φ/Ψ/Φ_plane policy-ids? ,

  // Optional: selector semantics pins (explicit value or resolved via DefaultGoverningDefinitionIndex)
  PortfolioMode? ,
  DominanceRegime? ,

  // Optional: QD / OEE pins (only when those surfaces are declared)
  CharacteristicSpaceRef? ,
  characteristicSpaceDescriptionRef? , // U.EpistemeRef; exact definition under A.19:5.1.1.1
  DescriptorMapRef.edition? ,
  DistanceDefRef.edition? ,
  EmitterPolicyRef? ,
  InsertionPolicyRef? ,
  // Whenever a generator row is used
  GeneratorFamilyRowRef? ,       // exact G.5 <GeneratorFamilyId, rowEdition>
  // For open-ended use
  EnvironmentValidityRegionId? ,
  CouplerPolicyId? ,
  TransferRulesRef.edition? ,

  // Optional: branch/failure wiring (policy-bound)
  FailureBehaviorPolicyId? ,
  SoSLogBranchId[]? ,

  // Optional: authoring traceability (SoTA-of-description)
  AuthoringMethodDescriptionRefs?[] ,

  Notes
⟩
```

**Bundle requirements**

* `SoS‑LOGBundle@Context` **does not introduce** new legality or normalization rules; it cites the pinned references above.
* Thresholds and numeric gates are cited by id from `G.4` Acceptance (no embedding inside the bundle).
* Cite the actual correspondence and receiving-use grounds under G.Core:4.2.3, with F.9 wiring through `G.8:Ext.BridgeReuseWiring` when applicable. Evidence paths are citable when available.

**Binding obligations B1–B5**

* **B1 — Evidence wiring.** At packaging time follow each branch of the rule. Work back from its admission decision to the findings it requires, including evidence needed to stop early or limit use (C.23 §§4.2–4.3). Identify the evidence the rule calls for. Cite direct sources or published evidence accounts for findings already used. At run time retain the source and scope of the premise for the branch reached. Cite `PathId/PathSliceId` when that evidence is addressable under G.6. A direct A.10 source remains usable without constructing a graph.
* **B2 — CL/plane routing pins.** When reuse depends on a sense, kind or plane correspondence, the bundle/ledger MUST cite its obtaining relation and receiving-use grounds under G.Core:4.2.3. An F.9 use keeps its separate bounded-use claim and reliance basis through `G.8:Ext.BridgeReuseWiring`; kind and plane uses retain their direct governing conditions. The bundle/ledger MUST pin the Bridge/CL/Φ/Ψ/Φ_plane references required by that use (reference-only; policy ids resolvable per `F.8:8.1`). Include the pins required by the actual calibration, receiving rule, loss calculation or named assurance account. Any numerical assurance penalty MUST satisfy `CC‑GCORE‑PEN‑1`, including its model applicability and declared-result conditions.
* **B3 — Retention policy and QD fields.** Record `PortfolioMode` and dominance inputs under CC‑G8‑5 and their G.5 definitions. When the bundle or ledger binds a QD or QD-using generator branch, pin the descriptor, distance, insertion and emitter definitions required for that use under CC‑G8‑6. `PortfolioMode=Archive` alone preserves evidence and requires no QD definitions. Any illumination telemetry remains report-only unless a `G.4` governing-pattern policy authorises its dominance contribution and that policy id is recorded in the run-time trace.
* **B4 — Generators.** Bind `GeneratorFamilyRowRef` whenever used. For open-ended use add `TransferRulesRef.edition`, the applicable validity region and any coupler policy. With transfer validity unknown, apply C.23 R0, any applicable R0.QD and R7. Allow `degrade(scope-narrow)` only when the governing rule chooses one declared branch meeting its prerequisites and all restrictions together. Recheck the gates and eligibility for the changed use under R2. Abstain under R3 if none qualifies or the choice remains unresolved. Record the unknown and the grounds for the branch.
* **B5 — Telemetry hooks.** On any material telemetry event (illumination increase, archive insertion, probe accounting update, open‑ended coverage/regret proxy update), the emitted telemetry pins SHOULD include the controlling policy ids plus the relevant edition pins (e.g., `DescriptorMapRef.edition`, `DistanceDefRef.edition`, `TransferRulesRef.edition`) and, when available, `PathSliceId` to keep RSCR planning auditable.

#### G.8:4.4 - `AdmissibilityLedger@Context` (run‑time view; selector‑facing)

A conforming ledger is a UTS-published view (or a view-projection of a Work/Audit artefact) of the branch reached in the run. Its row positions are:

`⟨ MethodFamilyRowRef, GeneratorFamilyRowRef?, TaskSignatureRef, SoSLogRuleId, RuleEdition, EvidenceProfileRef?, ClaimScope?, QualificationWindow?, IntendedAdmissionUse, EligibilityVerdict?, CGSpecVerdict?, AcceptanceVerdictRefs?, PolicyEditionRefs[], GuardDecision ∈ {pass|degrade|abstain}, DegradeMode?/SoSLogBranchId[]?, DirectEvidenceRefs[]?, AdmissionEvidenceRef[]?, AcceptanceClauseId[]?, EvidencePathRefs?, ReportQualifications[]?, CrossingPins?, PortfolioMode?, DominanceRegime?, Edition ⟩`

The bundle, ledger and any separate admission evidence description bind one exact G.5 `MethodFamilyRowRef = <MethodFamilyId, rowEdition>`; a use of a generator row also binds `GeneratorFamilyRowRef = <GeneratorFamilyId, rowEdition>`. Their publication `Edition` does not replace a registry-row edition. Resolve an earlier result against the row edition it cites.

Retain every premise established or validly reused for the branch, with its applicable evidence profile, claim scope, qualification window, intended use and policy editions. Use `ReportQualifications` (C.23:4.2.1) when a basis is missing or a judgement was not reached. Identify the affected premise or judgement, the required reference if known, the reason and the stopping rule. Cite any available basis for that conclusion. Leave the dependent result unfilled. Identify an applicable earlier result as reused. Before reusing a decision check that it answers the present question, its conditions still hold and no fresh decision is required (G.5 §4.4d, `G.5:Ext.SoSLOG`). A finding can still supply a premise for a new decision.

These report qualifications add no guard status. `pass` requires the complete admission basis, and `degrade` requires the permitted branch and its prerequisites.

A `DirectEvidenceRefs` entry binds a branch premise to its A.10 source: identify the observation record, calculation, study or other source, its edition or dated occurrence as applicable, the location of the finding, what that source establishes and the conditions under which the branch uses it. The row’s scope and window can supply shared conditions. When the whole source states the one finding, its reference suffices as the locator. With an editioned, separately published account use `AdmissionEvidenceRef`. Neither form requires a G.6 graph.

For example, a calculation in test report R, revision 2, table 4 bounds latency at 23 ms over the specified load range. For a clause requiring at most 25 ms over that range, retain the report and table, the upper bound and its load range. This settles the latency premise. If a different run stops at R0 because a required evidence profile cannot be resolved, a dated registry lookup can support *that* finding. Record the unresolved profile and “Acceptance not reached after R0” under `ReportQualifications`. The lookup establishes no performance result.

Use `EvidencePathRefs` to cite the relevant `PathId[]` or `PathSliceId[]` when the outcome’s evidence is addressable through a G.6 path or slice. `CrossingPins` retain the correspondence and receiving-use grounds required by G.Core:4.2.3. For `G.8:Ext.BridgeReuseWiring`, these include the F.9 bounded-use claim, reliance basis and applicable Bridge/CL/Φ pins.


#### G.8:4.5 - Publish the evidence used by the rule

Start with the work for which the family might be used. Follow a proposed use of the rule. At each step ask what finding a recipient would need to look up, verify or reuse. For example, where would they otherwise have to repeat a calculation, inspection or search? Identify the finding and its evidence. If the rule has yet to be tried, specify the evidence it calls for and cite only findings already available. Include any finding they are required to report even when it leaves the admission decision unchanged. A `MethodFamily.AdmissionEvidenceDescription@Context` identifies the exact `MethodFamilyRowRef`, any `GeneratorFamilyRowRef` used, evidence profile, claim scope and selected slices, qualification window, reference plane, intended use, finding and its resolvable sources. Cite its edition using `AdmissionEvidenceRef`. Several findings can apply together. The rule and ledger may also cite a sufficient study, observation or calculation directly. The applicable G.4 AcceptanceClause sets the threshold and says how to handle uncertainty.

**When does the evidence cover the combination?** [Trace each handover](../08-part-b---trans-disciplinary-reasoning-cluster/09-b-1-5-cm---construct-and-qualify-a-composite-method.md#b15cm41---find-and-combine-the-contributions-then-test-what-the-design-would-deliver) in the range of uses claimed. Where several findings must hold for a particular member, check what puts that member within the scope of every finding. A result covering all members applies to any established member. Separate reports of success somewhere in the group may concern different members. What if the rule only asks whether at least one member passes both tests? For a common finite group, count distinct members who passed the first test, then do the same for the second. If the two counts add up to more than the size of the group, at least that excess passed both, since each member contributes at most one to the sum unless it passed both tests. Otherwise the counts alone allow disjoint groups of passes. To choose a qualifying member you still need a way to identify one. Retain any evidence of identity the rule itself requires (§6). Do the operations concern the required subjects, and can the next operation use what the previous one actually supplies under the same conditions? Include the effect of joint demands on shared means. Separate findings can support the whole when the grounds for these connections complete the inference. If the rule requires independent replication of the complete method, locate evidence of that performance. Replicating each part with independently prepared inputs can leave the actual handovers untested.

An existing study covering the whole method can establish the replication if its conditions meet the rule. Evidence for just one operation may suffice for that narrower inquiry.

A purchaser may require a certificate at or above a named class. Resolve the G.4 clause, its classification input and the relevant scheme edition. Check that this assignment covers the subject and period in question. Apply the scheme’s ordering in the required direction. If the classes are incomparable, an “at least” requirement fails. If their ordering is unknown, follow the clause’s rule for uncertainty. If the purchaser needs a particular performance, establish whether the certificate or other evidence supports it. A new input, an expired certificate or a changed test can require reconsidering a decision that relied on it.

##### G.8:4.5.1 - Read an earlier bundle or ledger

Resolve an earlier citation against its published edition, retaining its original field names, values, source references and decision. An earlier `MaturityCardRef` can point to a `MaturityCard` or `MethodFamily.MaturityCardDescription@Context` (interface `Publish_MaturityCard`). Read its `MaturityRungs` and the selected `MaturityRung` or `MaturityRungId` within that edition. The old `G.12:Ext.MaturityLadderPanel` presents those recorded values. A historical `RSCRTriggerKindId.MaturityRungChange` or `G.11:T6` identifies a change to examine under `RSCRTriggerKindId.EvidenceSurfaceEdit`. Retain the original trigger and determine which uses actually relied on the changed assertion.

For a new decision, recover the particular assertion, its sources and its scope. In the published L0–L4 scheme, L0 recorded anecdotal claims, L1 multiple worked examples, L2 independent replication under stated conditions, and L3 repeated wins or parity on severe tests or community baselines. The optional L4 had different grounds for a QD archive and an open-ended generator. Use the grounds for the branch that was evaluated. A larger number supplies neither independent replication nor wider applicability. A missing finding stays open. A historical card may establish the classification a contract calls for if the contract accepts that edition and assessment. Cite an applicable recovered finding directly or with `AdmissionEvidenceRef`. Keep the historical decision available on its original basis.

**Earlier published headings.** The following titles open the edition that defined the older records. Use the interpretation above for a record made under that edition.

> #### [“C.23 - MethodFamily Evidence & Maturity (Method‑SoS‑LOG)”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#c23---methodfamily-evidence--maturity-methodsoslog)
>
> #### [“C.23:4.3 - Maturity ladder (poset, not a scalar; Description, not Spec)”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#c2343---maturity-ladder-poset-not-a-scalar-description-not-spec)
>
> #### [“G.8 - Package Method-Family Admissibility Rules and Maturity Ladders (SoS-LOG)”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#g8---package-method-family-admissibility-rules-and-maturity-ladders-sos-log)
>
> #### [“G.8:4 - Solution — Publish SoS‑LOG bundles and maturity cards as UTS‑citable kit”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#g84---solution--publish-soslog-bundles-and-maturity-cards-as-utscitable-kit)
>
> #### [“G.8:4.5 - Maturity ladder as a citable poset (published card)”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#g845---maturity-ladder-as-a-citable-poset-published-card)
>
> #### [“G.12:4.9.5 - `G.12:Ext.MaturityLadderPanel` — maturity view”](https://github.com/ailev/FPF/blob/eb8dcbf12ca49afacd000b5917c6d939c0e41ea2/FPF-Spec.md#g12495---g12extmaturityladderpanel--maturity-view)

#### G.8:4.6 - Interfaces (minimal I/O standard; conceptual)

| Interface                               | Consumes                                                                                   | Produces                                                                              |
| --------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| **G.8‑1 `Publish_LOGBundle`**           | `MethodFamilyRowRef`, `GeneratorFamilyRowRef` if used, `SoSLogRuleId[]` with rule editions (C.23), pins to Acceptance/Evidence/Crossings (as applicable) | `SoS‑LOGBundle@Context` (UTS row)                                                     |
| **G.8‑2 `Publish_AdmissibilityLedger`** | Bundle and run-time branch, including direct sources and their locators or separately cited findings as used, G.6 paths when addressable, and grounds for an early stop when applicable | `AdmissibilityLedger@Context` (UTS row or UTS‑citable view) |
| **G.8‑3 `Publish_AdmissionEvidence`** | A claim for the specified use, findings, conditions and source or path references | `MethodFamily.AdmissionEvidenceDescription@Context` (optional editioned UTS row) |
| **G.8‑4 `Expose_TelemetryHooks`**       | QD/OEE/archive/open‑ended telemetry signals (when declared)                                | telemetry pins for refresh (`…Ref.edition`, policy‑ids, `PathSliceId` when available) |

### G.8:5 - Extensions (pattern‑scoped; non‑core)

Publish method- or generator-specific requirements in `GPatternExtension` blocks with stable **PatternScopeId**s. The core kit is shared across methods and generators.

#### G.8:5.1 - `G.8:Ext.SoSLOGWiring`

**PatternScopeId:** `G.8:Ext.SoSLOGWiring`
**GPatternExtensionId:** `SoSLOGWiring`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `C.23`
**Uses:** `{C.23}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `SoSLogRuleId[]`
* `SoSLogBranchId[]?`
* `FailureBehaviorPolicyId?` *(when degrade behaviour is policy‑bound)*

**RSCRTriggerSetIds / RSCRTriggerKindIds:** `∅` *(covered by `G.8:4.1`)*
**Notes (wiring‑only):**
* Rule meaning, branch taxonomy, and “probe/sandbox” semantics are governed by `C.23`; this module only binds ids and pins.

#### G.8:5.2 - `G.8:Ext.AcceptanceWiring`

**PatternScopeId:** `G.8:Ext.AcceptanceWiring`
**GPatternExtensionId:** `AcceptanceWiring`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `G.4`
**Uses:** `{G.4}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `AcceptanceClauseId[]`
* `EvidenceProfileId[]?` *(if the ledger/bundle cites evidence profile ids rather than only paths)*
* `PromotionPolicyId?` *(only if telemetry may be promoted into dominance by explicit CAL policy)*

**RSCRTriggerKindIds (optional delta):** `{RSCRTriggerKindId.PolicyPinChange}` *(only if acceptance policies are pinned as ids in the bundle/ledger)*
**Notes (wiring‑only):**
* Thresholds remain governed by `G.4` Acceptance; this module carries only clause ids and policy pins.

#### G.8:5.3 - `G.8:Ext.BridgeReuseWiring`

**PatternScopeId:** `G.8:Ext.BridgeReuseWiring`
**GPatternExtensionId:** `BridgeReuseWiring`
**GPatternExtensionKind:** `InteropSpecific`
**GoverningPatternId:** `G.7`
**Uses:** `{G.7, F.9, A.10, B.3}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum; conditional on the stated use):**

* `BridgeId/BridgeCardId` *(the obtaining Bridge used; a `BridgeCardId` is needed only when that Card is relied on)*
* `CL/CL^k/CL^plane` *(when cited, including whenever required by the calibration, receiving rule or named `B.3` assurance account)*
* `Φ/Ψ/Φ_plane policy-ids` *(references to policy ids and editions required by the calibration, receiving rule, loss calculation or named `B.3` assurance account, resolvable per `F.8:8.1`)*
* `BridgeCalibrationTableId?`, `RegressionSetId?` *(both required when calibration evidence is cited, together with the row locator and active policy pins required by `G.7` `CC‑G7‑SCRLinkage‑1`)*

**RSCRTriggerSetIds:** `{GCoreTriggerSetId.BridgeCalibrationKit}` *(only if the bundle/ledger explicitly binds calibration records by id)*
**Notes (wiring‑only):**
* Present when `SoS-LOGBundle@Context` uses an F.9 sense correspondence. A combined kind or plane use retains its separate relation and receiving conditions under G.Core:4.2.3.
* The wiring MUST keep the obtaining Bridge reference, the separate claim affirming or denying suitability for that use, direction, rule and tolerated loss (F.9 §4.2), and the `A.10` reliance basis citable. A separate named assurance use also cites its exact target claim, receiving use, and `B.3` assurance basis/result. Required CL values, policy editions, and evidence remain mandatory for that account; any numerical assurance penalty satisfies the model applicability and declared-result conditions of `CC‑GCORE‑PEN‑1`. Ordinary supported reuse does not require a CL shorthand, calibration record, loss-policy id, or assurance claim merely to fill the package.

#### G.8:5.4 - `G.8:Ext.QDArchiveTelemetry`

**PatternScopeId:** `G.8:Ext.QDArchiveTelemetry`
**GPatternExtensionId:** `QDArchiveTelemetry`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `C.18`
**Uses:** `{C.18, G.5}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `DescriptorMapRef.edition`
* `DistanceDefRef.edition`
* `EmitterPolicyRef`
* `InsertionPolicyRef`
* `CharacteristicSpaceRef` with separate `characteristicSpaceDescriptionRef: U.EpistemeRef` *(required iff cell boundaries / de‑dup / parity depend on the space definition; resolve the pair under A.19:5.1.1.1)*

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange}`
**Notes (wiring‑only):**
* Archive/illumination signals are telemetry; promotion into dominance is only via explicit `G.4` policy pins.

#### G.8:5.5 - `G.8:Ext.ExploreExploitTelemetry`

**PatternScopeId:** `G.8:Ext.ExploreExploitTelemetry`
**GPatternExtensionId:** `ExploreExploitTelemetry`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `C.19`
**Uses:** `{C.19}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `ExploreExploitBudgetPolicyId?`
* `ProbeAccountingId?`

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.PolicyPinChange}`
**Notes (wiring‑only):**
* When “probe/sandbox” is used, the controlling policy ids are pinned and recorded in the ledger/bundle trace.

#### G.8:5.6 - `G.8:Ext.OpenEndedWiring`

**PatternScopeId:** `G.8:Ext.OpenEndedWiring`
**GPatternExtensionId:** `OpenEndedWiring`
**GPatternExtensionKind:** `GeneratorSpecific`
**GoverningPatternId:** `G.5` *(generator family registry surface; algorithm semantics remain external to Part‑G core)*
**Uses:** `{G.5}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `GeneratorFamilyRowRef`
* `TransferRulesRef.edition`
* `EnvironmentValidityRegionId?`
* `CouplerPolicyId?`

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta}`
**Notes (wiring‑only):**
* Open‑ended coverage/regret (or similar) remains telemetry unless explicitly promoted by a governing-pattern policy.

### G.8:6 - Archetypal Grounding (System / Episteme)

**Which alternatives survive when two criteria favour different choices?**
Suppose two admitted policy families pass the required safety test on the same workload. One misses four designated cases and runs in ten minutes; the other misses six and runs in five. Suppose these are the only eligible alternatives and the rule retains all non-dominated families on missed cases and running time, both to be minimized. Neither dominates the other. A receiving team that needs one family must add its actual decision criterion. A CG‑Frame carries multiple offline/robust decision families (for example, conservative offline RL and transformer-based policy models). The bundle cites `SoSLogRuleId[]` (SoS‑LOG semantics in `C.23`) and cites `AcceptanceClauseId[]` for any floors (governed by `G.4`). The run‑time `AdmissibilityLedger` cites `PathId` for an applicable whole path or `PathSliceId` for the relevant slice (for path-addressable evidence) for each `pass/degrade/abstain`. `G.5` uses the ledger to return a **selected set** under the declared partial order. A scalar winner would discard alternatives that order leaves unresolved.

**Which run qualifies, and what can the archives establish?**
A workshop admits a run if it produced at least one handle within the specified dimensions and capable of carrying the specified load. Suppose the workshop accepts a pass on each of its two tests as evidence of the corresponding property. Production records establish that run B produced a particular handle. Both passes concern that handle. Admit B. A’s archive fills more shape cells. An inherited entry could account for a cell. To admit A, establish both properties for at least one handle A produced. Look for the item identifier in each test and check how it was attached. A lot number alone may leave the question open. Check what each test covered. If every handle in the lot passed the load test, a confirmed dimensional pass on one member suffices to show that at least one handle in that lot passed both tests.

To compare the retained designs, use the archives. To compare what the runs produced, check the origin of the entries and recover discarded designs from the production records where possible. For the population you can establish, take a shape cell occupied in A. In another comparison A might have none. Then there is no occupied cell of A to look for in B. Use the same shape measurements and cell boundaries in B or establish which B entries would fall in that A cell. If a B cell straddles the boundary, inspect the measurements of its entries. Mere occupancy of that B cell can leave coverage of the A cell open. Report a gap only after excluding every B entry from the A cell. Repeat for the other occupied A cells.

To check for a particular shape, inspect the designs themselves. Identify how designs were assigned to shape cells and how entries were generated and retained. The bundle identifies `DescriptorMapRef.edition`, `DistanceDefRef.edition` and the insertion and emitter policies. Here the illumination metric describes the coverage of A and B. For run eligibility, check what the workshop accepts as evidence of the dimensions and load capacity of a single handle. Where passing both tests suffices, establish that some handle produced in the run passed both. Counts for that population can suffice (§4.5). To select a handle, show how to pick one that qualifies. For a claim about performance in use, check that the tests cover the conditions of that use. Use an illumination metric for dominance only when the CAL policy explicitly gives it that role and the admissibility trace identifies that policy.

**Which test result can be used on a changed task?**
A puzzle generator has supplied two evaluation mazes. Assume the fixed solver has been tested successfully on the doorless one; the new maze adds a locked door and has not been tested. For a demonstration on the tested layout, use the successful run if the demonstration rule permits it. For an order that specifies the locked-door layout, report the result for that layout as unevaluated. Offer the doorless demonstration if the narrower use is available under the order.

For an open-ended generator, including POET-style or PAIRED-style regimes, record the rule that would allow a result on one task to carry to another and the conditions in which that rule holds. Here the unresolved condition is the move from the doorless maze to the locked-door layout. The bundle identifies `TransferRulesRef.edition` and the applicable validity region. Use B4 to choose and check a permitted restriction for the demonstration. Without a justified branch, abstain.

If the evidence profile is missing at R0, report that missing prerequisite. Record the later Acceptance judgement as not reached; assigning it `false` would invent a result. Retain any previously established finding that is applicable and was actually reused. Coverage/regret telemetry remains report-only unless its governing policy promotes it into dominance.

Suppose the rule for using a tune-up method at press P4 requires trials on that press. Suppose the cited G.4 evidence profile accepts current signed records that identify P4, the settings tested, the measured results and the applicable tolerance limits. Tuesday’s signed sheet can supply those observations while current. If it is missing, an admissible trial log with the same required grounds can do so. If the profile itself cannot be resolved, abstain at R0 and report Acceptance as unassessed. If those prerequisites were met and the trials show an out-of-tolerance result at the proposed setting, the declared test can return a failure for that use. A supported setting within a narrower range is available for selection only if the rule permits the branch and the proposed use meets its combined limits, R0, any applicable R0.QD and the branch conditions.

### G.8:7 - Bias‑Annotation

A general readiness label can hide which claim was tested and for which work. Keep the rule, row edition, receiving use and evidence together so the next reader can recover the decision.

### G.8:8 - Conformance Checklist (CC‑G8)

* **CC‑G8‑CoreRef (G.Core conformance bridge).**
  A conforming `G.8` SHALL satisfy the **effective** set of `CC‑GCORE‑*` obligations implied by `G.8:4.1` (expanded per `G.Core:4.2`), including required pins, trigger sets, and Default Governing Definition Index citation.

* **CC‑G8‑1 (No thresholds in LOG).**
  The applicable G.4 AcceptanceClause SHALL state the admission threshold or the requirement to meet a specified class under a named external scheme. For a measured value establish its C.16 basis. For an assigned class bind the scheme result under G.4 §4.2. The scheme’s authority defines the class and any comparison the scheme permits. The LOG bundle cites the clause and the external source it relies on.

* **CC‑G8‑2 (Tri‑state discipline; delegated).**
  Guard outcomes SHALL obey the tri‑state domain and unknown handling defined in `G.Core` (delegation to `CC‑GCORE‑GUARD‑1`).
  Any sandbox/probe‑only behaviour SHALL be represented as an explicit `C.23` branch and MUST pin (and record) the controlling policy id (typically an E/E‑LOG policy id via `C.19`), rather than inventing a fourth status or silently coercing unknowns.

* **CC‑G8‑3 (Path citation when evidence is path‑addressable).**
  For each recorded `pass/degrade/abstain` outcome whose evidence is path-addressable under `G.6`, the run-time `AdmissibilityLedger` MUST cite that `PathId/PathSliceId`. Directly cited evidence SHALL retain its source, locator and supported premise under §4.4, including the basis actually available for an early `abstain`. At packaging time, the bundle SHALL identify the evidence required by the rule and provide resolvable references for any findings already relied on. An untried rule supplies no result for a future run.

* **CC‑G8‑4 (Crossing visibility and penalty routing; delegated).**
  Any cross-Context or cross-plane reuse asserted by the bundle/ledger SHALL satisfy the core crossing visibility and penalty routing invariants (delegation to `CC‑GCORE‑CROSS‑1` and `CC‑GCORE‑PEN‑1`).

* **CC‑G8‑5 (PortfolioMode/dominance hygiene; delegated).**
  The bundle/ledger SHALL treat `PortfolioMode` and dominance fields as pinned inputs and SHALL cite the governing definition for each omitted default through `G.Core.DefaultGoverningDefinitionIndex` (delegation to `CC‑GCORE‑DEF‑1` and `CC‑GCORE‑SET‑1`; governing definitions include `CC-G5.23` for `DefaultId.PortfolioMode` and `CC‑G5.28` for `DefaultId.DominanceRegime`). It MUST NOT restate default values locally.
  If the bundle/ledger records telemetry that could influence dispatch (e.g., illumination/QD/OEE/open‑ended proxies), such telemetry SHALL remain report‑only unless explicitly promoted by a `G.4` governing-pattern policy id that is pinned and recorded in the run‑time trace.

* **CC‑G8‑6 (QD/OEE edition discipline).**
  When QD/OEE surfaces are declared, the bundle/ledger MUST pin the relevant editions and policies (`DescriptorMapRef.edition`, `DistanceDefRef.edition`, insertion/emitter policies, and `TransferRulesRef.edition` when applicable).
  The exact `CharacteristicSpaceRef` and separate `characteristicSpaceDescriptionRef: U.EpistemeRef` are **required iff** cell boundaries / de‑dup rules / parity depend on the space definition. Resolve the pair under A.19:5.1.1.1; neither substitutes for `DescriptorMapRef.edition`.

* **CC‑G8‑7 (Evidence for the admitted use).**
  The package SHALL bind the findings it relies on to their sources and covered use, directly or by editioned `AdmissionEvidenceRef`. An external class used by an AcceptanceClause retains its applicable input declaration, subject, scope, scheme edition, assessment basis and comparison rule.
  When a finding, its applicability or a governing rule changes, identify which uses depend on it. Recheck the affected premises for those uses, keeping earlier decisions on their original basis.

* **CC‑G8‑8 (Spaces ≠ Maps).**
  `CharacteristicSpace` and `DescriptorMap` SHALL remain distinct kinds; naming and twin‑register discipline must be respected.

* **CC‑G8‑9 (Notational independence).**
  The bundle, ledger, and any separate admission evidence description SHALL remain notation‑independent (per `E.5.2`); any serialization choice is non‑normative and belongs outside Part‑G core.

* **CC‑G8‑10 (MOO cross‑reference).**
  When a LOG bundle is used to drive or justify a produced selected-set outcome, the record of the producing Work, or the audit artefact, SHOULD cite the controlling mechanism ids (e.g., parity/shipping/refresh artefact ids) and relevant policy pins.

* **CC‑G8‑11 (SoTA‑of‑description trace).**
  If authoring methods (e.g., discovery, clustering, summarisation) materially shaped rule text or the published evidence description, its publisher SHOULD cite their method description refs (edition‑pinned) to support cross‑stance traceability.

### G.8:9 - Common Anti‑Patterns and How to Avoid Them

* **Anti‑pattern:** Embedding thresholds inside SoS‑LOG rules or evidence descriptions.
  **Repair.** Find the applicable thresholds in `G.4` Acceptance. If one is missing, have it set there by the responsible party. In the bundle cite the clause ids and leave the thresholds with their source.

* **Anti‑pattern:** Treating illumination/QD telemetry as a hidden scalar score that changes dominance.
  **Repair.** Keep telemetry report‑only unless explicitly promoted by a governing-pattern policy pin.

* **Anti‑pattern:** Publishing a bundle that implies a correspondence or receiving-use conclusion without its required grounds, or omits CL/Φ pins required by the actual calibration, receiving rule, loss calculation or named assurance use.
  **Repair.** Retain the actual channel and receiving-use grounds under G.Core:4.2.3, using `G.8:Ext.BridgeReuseWiring` for F.9 reuse. Missing required grounds block the dependent use.

* **Anti‑pattern:** Re‑defining `PortfolioMode`/`DominanceRegime` defaults in the bundle text.
  **Repair.** Cite each default's governing definition through `G.Core.DefaultGoverningDefinitionIndex`.

* **Anti‑pattern:** Recording RSCR “reasons” as prose labels only.
  **Repair.** Emit canonical `RSCRTriggerKindId` values per `G.Core`.

### G.8:10 - Consequences

* **Positive:** `G.5` receives a stable, citable, selector‑facing artefact without importing rule semantics or threshold logic.
* **Positive:** Pins, crossing references, evidence paths and trigger kinds tell an auditor what grounded the decision and help identify the uses whose checks may need to be reopened.
* **Positive:** The same evidence can be sufficient for one use and leave another undecided. A reader can tell which work was admitted and on what grounds.
* **Negative:** Requires stricter authoring discipline (UTS publication, pin completeness, explicit wiring).
* **Negative:** Without maintained G.6 paths, a later reader may need more work to recover the cited evidence. Evaluate the resolvable A.10 sources for the stated use. A direct source can still establish the finding. If a required basis cannot be recovered, abstain from the dependent use.

### G.8:11 - Rationale

`C.23` defines the rules, `G.4` defines Acceptance and its thresholds, `G.6` supplies path-addressable provenance, and `G.5` defines selection and registry use. A project can cite all four in one auditable package for dispatch without maintaining competing definitions.

### G.8:12 - SoTA-Echoing

What must a selector be able to recover to reconsider admission? Start with the rule for the proposed work. Identify the findings it needs and what would establish that they apply together (§§4.4–4.5). When the rule calls for several properties of one member, preserve the grounds for attributing them to the same member. In §6, separate passes on dimensions and load could concern different handles. Evidence that every member of the lot passed one test can also connect the findings if the item that passed the other belongs to that lot. Compare ways of retaining the necessary grounds, including a reference to an accessible record. The argument establishes what the recipient needs to recover. It leaves open which storage method meets that need at least cost.



### G.8:13 - Relations

**Builds on:** `G.Core`, `C.23`, `G.4`, `G.6`, `G.5`, `C.22`
**Uses:** `A.10` (anchors), `F.8` (policy-id resolvability), `F.9` (cross-semantic relation and bounded-use claims), `F.17`/`E.17` (crossing publication surfaces), `G.7` (when calibration is used), `B.3` (when a separate named assurance use is made), `G.11` (refresh planning/trigger consumption), `G.10` (shipping boundary; if bundled artefacts are shipped), `E.10` (LEX twin registers), `E.5.2` (notation independence), `E.18` (crossing visibility when a selected transformation-flow structure is in use), `A.21` (gate decisions under an applicable profile); optional `C.18` (QD) / `C.19` (E/E‑LOG) when those surfaces are declared.
**Publishes to:** `UTS` (bundle, ledger and any separately cited admission evidence), `G.5` (selector/registry consumption), `G.11` (refresh via typed triggers and pinned telemetry)
**Constrains:** any SoS‑LOG packaging that claims FPF conformance for selector‑facing dispatch across method families.

### G.8:14 - Author’s quick checklist (informative)

* [ ] Can the selector recover which task and family the evidence covers, and the C.23 rule editions applicable to that admission? Resolve each ID in `SoSLogRuleId[]` to the edition used.
* [ ] Any numeric gates/thresholds are `G.4` Acceptance artefacts cited by id (no thresholds embedded in LOG or evidence descriptions).
* [ ] Evidence is citable: at run time use `PathId/PathSliceId` when available; at packaging time identify required evidence and provide resolvable references for the findings already used.
* [ ] Every actual sense, kind or plane correspondence retains its relation and receiving-use grounds under G.Core:4.2.3. For F.9 reuse, `G.8:Ext.BridgeReuseWiring` keeps the Bridge, separate bounded-use claim and reliance basis citable. `CL/CL^k/CL^plane` and `Φ/Ψ/Φ_plane` ids and editions are pinned when required by the calibration, receiving rule, loss calculation or named assurance account. Policy ids resolve under `F.8:8.1`.
* [ ] `PortfolioMode` and dominance defaults are not restated: cite each default's governing definition through `G.Core.DefaultGoverningDefinitionIndex` (governing definitions live outside `G.8`, typically `G.5`).
* [ ] When the bundle binds a QD use, its required descriptor, distance, insertion and emitter definitions are edition/policy pinned (`DescriptorMapRef.edition`, `DistanceDefRef.edition`, insertion/emitter policies); the exact space and its separate description-episteme reference are pinned iff cell boundaries/de-dup/parity depend on the space definition. Distinguish the space of possible values from the rule for assigning values (§4.2). Where you rely on an entry, check how it got its values. `PortfolioMode=Archive` alone does not activate these QD fields.
* [ ] Pin any `GeneratorFamilyRowRef` used. For open-ended use add `TransferRulesRef.edition`, the applicable validity region and coupler policies. With transfer unresolved, use B4 to select and recheck a jointly feasible restriction or abstain. Report unavailable grounds and skipped judgements under C.23:4.2.1.
* [ ] The findings address the work the rule can admit. For a required class resolve the G.4 input declaration, scheme edition, subject, validity and permitted comparison.
* [ ] RSCR triggers are emitted as canonical `RSCRTriggerKindId` values (no prose-only “reasons”).
* [ ] Notation independence (`E.5.2`) and twin‑register discipline (`E.10`) are respected for all published heads/ids.
* [ ] If authoring tools materially shaped the rule or evidence description, cite `AuthoringMethodDescriptionRefs?[]` (edition‑pinned) for cross‑stance traceability.

### G.8:End
