## G.7 - Cross‑Tradition Bridge Calibration Kit (BridgeMatrix → BridgeCards + BCT/Sentinels)

> **Status:** Stable

**Tag.** Architectural pattern
**Stage.** design‑time (calibration + publication) + run‑time (sentinel‑driven telemetry emission; orchestration governed by **G.11**)
**Start here.** State the receiving question if you have one. Start with the given correspondence or choose one for the comparison you need (§4.3). Use the definitions and evidence on both sides to establish exactly what corresponds and by which rule. Show what a reader can still tell apart after applying that rule and what the reader can no longer establish. The first useful result is a bounded calibration statement; its suitability for a receiving use requires that use’s own rule, loss tolerance and reliance. Add the kit fields below when calibrated values or published, refreshable calibration records are needed. For a bounded reuse needing neither, follow the correspondence’s direct rule instead (F.9 for senses, C.3.3 for kinds, or the named plane rule).
**Primary output.** A calibration kit with a `BridgeCalibrationTable (BCT)`, `CalibrationLedger`, `RegressionSet` and `SentinelSet`. Each row cites the exact sense, kind or plane comparison and its status. F.9 rows carry BridgeCards; public naming and real flow/gate crossings add their required UTS or bundle anchors. Sentinel triggers carry the affected references and live scope.

**Working model.** For a particular use, look at what the recipient must establish. Could two cases described alike in one tradition require different answers in the other? Check which words or measurements distinguish them and what the correspondence would lose. An illustrative calibration row can show the reasoning. To establish an actual correspondence, apply its own rule (§4.2.1). For a proposed use, check the evidence and tests that use requires. A commissioning agreement may also require a particular test (E.8).


### G.7:1 - Problem frame

SoTA synthesis (**G.2**) can preserve pluralism by exporting a **BridgeMatrix**: a Tradition×Tradition inventory of “comparable constructs” with preliminary notes (candidate correspondences, likely losses, tentative levels). When the receiving use requires calibrated cross‑Context reuse, downstream patterns (CHR/CAL/selector/logging/shipping) must ensure that the reuse is:

* **recoverable** through the actual correspondence and its source basis, including BridgeCards for F.9 rows,
* **calibrated** with a small procedure whose evidence and conditions are inspectable,
* **published** with the anchors required by the receiving use; UTS and E.18/A.21 harnesses apply to their actual public names and flow/gate crossings,
* **refreshable** through the uses that depend on changed calibration, with path-scoped RSCR where paths are used.

The kit links BCT rows to their correspondence references, regression probes and sentinels for the uses that consume those rows. Later patterns can use it to satisfy the core invariants for cross‑Tradition reuse.

### G.7:2 - Problem

1. Cross-Tradition comparison through informal “synonymy” or an unspecified mapping can hide meaning drift and the relation needed for the comparison.
2. An unexamined plane mismatch (world ↔ concept ↔ episteme, or another `ReferencePlane` shift) can support an unwarranted downstream confidence claim.
3. Calibration changes (CL/CL^k/plane or their policy pins) require rechecks of the uses that depend on them. Unrelated pack contents retain their existing basis.
4. If bridges are involved in QD/illumination or other edition‑sensitive telemetry, **edition pins** must be tracked (otherwise comparisons become irreproducible after a map/distance/policy update).
5. Averaging ordinal row values is inadmissible; even a lawful summary can hide a loss needed by a receiving task. Preserve the cell evidence and use only a summary justified for the stated calibration question.

### G.7:3 - Forces

| Force                                    | Tension                                                                                                                                                                   |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Comparability vs local authority**     | Enable comparisons across Traditions ↔ avoid overriding Context‑local meaning.                                                                                            |
| **Auditability vs authoring throughput** | Require explicit artefacts, losses, and pins ↔ keep the calibration procedure light enough to be used.                                                                    |
| **Targeted refresh vs safety**           | Emit scope-specific RSCR triggers ↔ retain the typed causes and payload needed for audit and planning further work.                                                     |
| **Plane awareness vs “one story”**       | Explicitly surface `ReferencePlane` and plane penalties ↔ avoid turning plane discussion into a second semantics of “sameness”.                                           |
| **QD comparability vs metric drift**     | Enable cross‑context reporting of archive/illumination telemetry ↔ enforce edition‑aware pins for descriptor/distance/policies only when those modes are in use. |

### G.7:4 - Solution — Bridge calibration kit (BCT + BridgeCards + RegressionSet/Sentinels)

#### G.7:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part-G core invariants)

**GCoreLinkageManifest (normative).**

`GCoreLinkageManifest := ⟨
  CoreConformanceProfileIds := {
    GCoreConformanceProfileId.PartG.AuthoringBase,
    GCoreConformanceProfileId.PartG.TriStateGuard,
    GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted
  },
  RSCRTriggerSetIds := { GCoreTriggerSetId.BridgeCalibrationKit },
  CorePinSetIds := { GCorePinSetId.PartG.CrossingVisibilityPins },
  CorePinsRequired := {
    BridgeCalibrationTableId (BCT.id),
    RegressionSetId,
    SentinelSetId,
    FreshnessWindowRef,
    CalibrationLedgerId,
    RowScopeId,
    ReferencePlane(src)?,
    ReferencePlane(tgt)?,
    UTSRowId[]?,
    PathId[]?/PathSliceId[]?
  },
  DefaultsConsumed := ∅,
  TriggerAliasMapRef := ∅
⟩`

* **Expansion rule.** Expand the cited profile and set IDs, then take their union with the IDs listed above to obtain the effective `CoreConformanceIds`, `RSCRTriggerKindIds` and `CorePinsRequired`. Apply the `G.Core` nil‑elision and expansion rule.
* **Conditional pins.**
  * Relation, calibration and policy pins follow the channel/use conditions in G.Core:4.2.3. Source/target planes are required for an actual plane claim or another rule that consumes them; UTS and Path pins follow actual public-name and path uses.
  * `BridgeCardRef.edition` is required iff an F.9 BridgeCard is published as an editioned artefact.
  * When no path references are available, list the watched pattern scopes (`PatternScopeId[]`) in the sentinel. Emit a trigger for each established cause and affected pattern scope, with its `PatternScopeId` (G.Core §4.3).
* **CN/CG note.** `CC‑GCORE‑CN‑CG‑1` is included via `GCoreConformanceProfileId.PartG.AuthoringBase` and applies when a specification governs the use. Cite each applicable edition (`CNSpecRef.edition`, `CGSpecRef.edition`). The penalty/guard policy ids (`Φ(CL)`, `Ψ(CL^k)`, `Φ_plane`) are policy pins, not governance cards or legality gates.

*(payload pins, minimum: affected members of the effective `CorePinsRequired` (after expansion) plus any pins introduced by active extensions (e.g., QD parity pins), scoped to the watched `PathSliceId[]`/`PathId[]`/`PatternScopeId[]`.)*

#### G.7:4.2 - Kit objects (surface governed by this pattern)

When a calibration kit is needed, G.7 defines its records, references and links for publication, regression checks and sentinel triggers. **F.9** governs `BridgeCard` and CL. When the kind channel is used, **C.3.3** governs `KindBridge` and `CL^k`.

**(A) BridgeCalibrationTable (BCT) — object.**
A `BridgeCalibrationTable` is a per‑Tradition‑pair registry of calibrated bridge entries.

Minimal fields (conceptual):

`BridgeCalibrationTable := ⟨
BCT.id, TradPairId, FreshnessWindowRef,
RowEntries[]
⟩`

**Provenance of G.2 rows.** For a BCT derived from a G.2 BridgeMatrix, publish the `BridgeMatrixId` and the row references through `G.7:Ext.MatrixIntake`. Include `BridgeMatrixRef.edition` when the matrix is editioned. G.2 defines the source rows.

Where each `RowEntry` minimally binds:

`RowEntry := ⟨
RowEntryId, ComparableConstructId, RowScopeId,
BridgeCardId[]?, KindBridgeAssertionRef[]?, PlaneRelationRef[]?,
RowCL_min?, RowCL_k_min?, RowCL_plane_min?, CalibrationBasisRef,
LossNoteRef[]?, CounterExampleRef[]?, CounterExampleAbsenceRef?, ReceivingUseClaimRef[]?, ReceivingPolicyRef[]?, WaiverRef[]?,
RegressionSetId, SentinelSetId,
PolicyPins?: { Φ(CL)?, Ψ(CL^k)?, Φ_plane? },
PlanePins?: { ReferencePlane(src), ReferencePlane(tgt) },
ExtensionPins?: { [GPatternExtensionId]: { …ids… } }
⟩`

**(B) CalibrationLedger — object.**
For each calibrated row, the `CalibrationLedger` identifies the calibration, its losses and the artefact or policy references a reader can check.

Minimal fields:

`CalibrationLedger := ⟨
LedgerId, TradPairId,
Entries[]  // cite RowEntryId, relation/card refs, calibration basis and supported summaries, losses, counterexamples or search disclosure, UTS rows and any regression-run/delta refs; keep receiving-use/policy claims and a policy exception distinct
⟩`

**(C) RegressionSet — object.**
A `RegressionSet` contains a small set of checks that can run against BCT entries. The checks can reveal calibration drift after changes in bridges, policies, planes or edition pins and supply evidence for RSCR triggers.

Minimal fields:

`RegressionSet := ⟨ RegressionSetId, TradPairId, TestCaseId[], ExpectedOutcomesRef?, RegressionRunRef? ⟩`

##### G.7:4.2.1 - Interpret calibration and assess a receiving use separately

**Calibration question.** State which correspondence, direction, scope, source editions and evidence the row assesses. Keep an F.9 sense correspondence, a C.3.3 kind correspondence and an applicable plane relation under their separate predicates. A record or favourable summary makes none of them obtain.

For a stated F.9 correspondence, optional CL shorthand means: `0` contradicted, `1` weakly comparable, `2` bounded support with explicit counterexamples, and `3` matched stated invariants with no current material counterexample. Read the definition of the proposed relation (F.9 §§6.1–6.2). Identify what the definition says must hold across the admitted cases and which cases it says must exist. Test each part under the stated interpretation of both senses. Check any inference that the relation warrants from one practice to the other throughout its scope. For an inclusion, give the direction in which membership on one side implies membership on the other. For strict inclusion also establish a case admitted only on the broader side. It defeats the unrestricted reverse implication on that domain ([F.9 §12.0](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/14-f-9---relate-local-meanings-across-contexts.md#f9120---two-display-glossaries)). Cite the actual calibration basis. A kind-channel value follows C.3.3; a plane-channel value requires its own declared calibration rule. One channel cannot raise or replace another.

**Summary meaning.** Use `RowCL_min` only when a non-empty set of cells shares the declared ordinal scale and calibration question and the receiving report needs its weakest calibrated level. Cite that cell set and keep each loss recoverable. Apply the same condition independently to kind or plane summaries. An empty set has no minimum. Report mixed bases separately. If some levels on the same basis remain open, distinguish a missing rating from an unresolved minimum. An established rating at the bottom of the scale settles the minimum for a fixed set even when other ratings are unknown. Retain the gaps for the other cells. A minimum is a calibration summary, not an admissibility result, and ordinal values are not averaged.

**Counterexamples and search evidence.** Preserve actual counterexamples and losses. If a counterexample defeats a condition defining the correspondence, record that failure. Do not rely on the failed correspondence. If it defeats only the proposed use, preserve the correspondence and reject that use. Level 2 needs a cited counterexample to extending the supported comparison; level 0 identifies the contradiction. When evidence is weak or incomplete, disclose that limitation instead of reporting it as a discovered counterexample. At level 3, when none is cited, supply a citable search/absence account stating what was examined and that none was found or is currently known. This reports the search basis, not universal absence. A loss-noted row cannot be presented as free substitution.

**Receiving use.** For an F.9 use, check whether the Bridge suits that use in the proposed direction under the correspondence rule and loss tolerance. If the comparison leaves suitability open, identify the missing ground and withhold reliance on that use. For a supported affirmative or negative judgement, state the claim separately. To rely on it, recover the A.10 evidence-provenance path and direct-relation basis for that same bounded use. Apply the ordinary `RelianceDisposition` or, for an actual named assurance claim, the matching B.3 `AssuranceResult` under F.9:4.2, retaining the supported use, narrowing or stop that the applicable result warrants. For a C.3.3 use that also classifies a candidate, check admissibility under the receiving rule. For an admissible candidate, report `unknown` if the available grounds do not settle the classification. Authorization, when required, follows its own rule. No CL level supplies these results.

A receiving policy may impose an additional threshold for one named use. Cite that use, the policy's justification and authority, and its other necessary premises. The threshold is an additional policy condition, not F.9's general law. A `WaiverRef` identifies an authorized exception to that policy only: it supplies no missing correspondence, target fact, suitable-use claim or evidence. Preserve any narrower allowed use and its independently supported conditions.

**Plane and loss policies.** When a receiving use relies on a plane relation, name the source and target planes, its predicate, calibration basis and applicable policy. Missing required plane information leaves that use unresolved. Keep any downstream `abstain` or policy-bound `degrade` under its receiving guard. Plane evidence does not rewrite CL or CL^k; a numerical loss requires its own receiving model and policy.

**(D) SentinelSet & BridgeSentinel — object.**
A `SentinelSet` identifies downstream uses to watch and links calibration changes to RSCR triggers for those uses.

Minimal fields:

`BridgeSentinel := ⟨
SentinelId,
watchedRowEntryIds: RowEntryId[],
watchedRelationRefs: exact references to the correspondences assessed by those rows,
watchedScope: PathSliceId[] | PathId[] | PatternScopeId[],
payloadPins: { BCT.id, RegressionSetId, FreshnessWindowRef, affected RowEntryId[], watchedRelationRefs, PolicyPins?, PlanePins?, UTSRowId[]? }
⟩`

`SentinelSet := ⟨ SentinelSetId, BridgeSentinel[] ⟩`

#### G.7:4.3 - Minimal calibration procedure

When a practitioner must choose what to calibrate for a particular comparison, start at the receiving end. Take a result the recipient needs to justify. Trace it back through the rule or calculation they use. Vary the inputs and conditions within their allowed ranges, including combinations. Which changes could alter the result or its grounds? A common conclusion can suffice if it holds throughout the range. To find a candidate correspondence, follow each practice from what it observes to what it reports about the same subject or the analogous work. Apply each practice’s own definitions and rules to what its practitioners have in time. Which distinctions follow, and which cases could still produce the same report? To say which distinction someone actually used, look for evidence in their work. A rule about every member of a collection and a summary of the collection may concern the same members yet support different conclusions. For a known total equal to the sum over disjoint groups covering the population, subtract an upper bound on the other groups’ combined contribution to get a lower bound for this group. Subtract a lower bound to get an upper one. Before calling either limit attainable, check that the contributions can occur together (§5). Look for cases the proposed source description treats alike. If the target question requires different answers or grounds, look for a finer distinction, combine the report with another established premise or limit the transfer to what all cases covered by that description support. For a choice, group cases by everything the recipient can tell in time. Could the same action work in every case in the group? If it could, show how to find it. For a promise to keep several options open, check each promised option from the same preparation (G.5 §4.4b). Show which source conclusions warrant which target conclusions. Reverse use needs grounds in that direction. A correspondence commissioned for calibration in its own right can start at its given endpoints.

For each selected correspondence, grouped by Tradition pair and comparable construct:

1. **Recover the correspondence being calibrated.** For an F.9 row, resolve the exact F.17 sense cells and profile. Use the BridgeCard mode matching the finding (`actual`, `candidate` or `negative`). Only `actual` cites an obtaining Bridge. A kind-channel row cites the C.3.3 kind endpoints and assertion; a plane row cites its own relation and rule. A coarser source label must be resolved to those actual endpoints before calibration.
2. **Record row scope and losses.** Assign a `RowScopeId` and give each loss a citable reference, such as a `LossNoteRef`.
   Record the calibration basis and any meaningful channel summary under §4.2.1. For a proposed or rejected correspondence, state any intended use conditionally. Assess actual reuse only after establishing the relation. For that use cite its separate suitability or classification and reliance results. Cite a waiver only for its exact authorized policy exception; it does not repair missing evidence.
3. **Resolve any plane claim.** If the row or receiving use consumes a plane relation, record its exact reference, source and target planes, governing rule and any plane policy applied. A kind-only or sense-only row creates no plane claim.
4. **Identify the policies used.** Record policy and model references for a named threshold, exception, numerical loss or assurance calculation. Calibration without such a receiving use needs no invented Φ/Ψ/Φ_plane policy. Apply the loss and model-qualified assurance conditions of `CC‑GCORE‑PEN‑1` to the actual use.
5. **Summarize only a common calibration basis.** Use the minimum only under §4.2.1's conditions for a non-empty cell set, shared scale, shared calibration question and a report that needs the weakest level. If those conditions do not hold, report the separate cell results or the unresolved basis. In either case retain each loss and counterexample.
6. **Regression and sentinel wiring.** For the `RegressionSet`, start with the calibration question (§4.2.1). Try changing a condition in a source case. Derive from the definitions and evidence what should still follow and what remains open. For a proposed use, try varying the conditions in the receiving rule as in the opening of §4.3. Follow the descriptions on both sides. If the recipient needs to detect a difference, look for an omission, a merged category or a changed rule that would hide it. Where possible, pair a use that can proceed without that difference with one that needs it. Derive the expected answer for each from the source and the receiving rule. For the `SentinelSet`, vary one basis of the calibration or one condition of use at a time, and consider changes that can matter only together. Which conclusions, grounds for reliance, required checks or decisions could change? Link those uses to the changes that warrant reassessment. Any calibration change that can affect downstream audit (CL/CL^k/plane pins, relevant policy ids, edition pins for involved telemetry surfaces, freshness window) emits typed RSCR triggers (canonical ids; scope + payload pins).
   If the regression harness is run, record a citable `RegressionRunRef` (or equivalent run/delta reference) and attach it to the relevant ledger entries (pin‑first; no narrative-only deltas).

#### G.7:4.4 - Publication surfaces (UTS + GateCrossing harness)

A conformant G.7 publication:

* publishes the exact correspondence references for each row, including BridgeCards for F.9 rows and UTS identifiers when the naming/publication rule requires them,
* makes an independently governed E.18 crossing or A.21 gate checkable through its applicable harness, preserving lexical, lane and required-pin constraints,
* emits RSCR triggers using canonical `RSCRTriggerKindId` and attaches the minimum payload pins listed in §4.1.
* keeps SCR/Evidence citations complete for the use they support: include the row locator, exact correspondence basis and `{BCT.id, RegressionSetId}`, plus the policy/model pins consumed by the reliance or assurance claim. Representation follows G.6/SCR when that surface is used.

#### G.7:4.5 - Worked mini-examples (row scopes and loss notes)

Where two receiving questions depend on different distinctions, keep the calibration of the same correspondence fixed and apply §4.3 to each use. In [§5](09-g-7---cross-tradition-bridge-calibration-kit.md#g75---archetypal-grounding-system--episteme), compare the two uses of `VehicleTransportOrder` and the records needed for each channel.

#### G.7:4.6 - Extensions (pattern‑scoped; non‑core)

> Extensions carry *wiring only* (pins/editions/policy‑ids + which governing patterns are applied). They MUST NOT redefine core invariants or defaults.

**GPatternExtension: MatrixIntake**

* **PatternScopeId:** `G.7:Ext.MatrixIntake`
* **GPatternExtensionId:** `MatrixIntake`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `G.2` *(BridgeMatrix semantics and comparable-construct inventory)*
* **Uses:** `{G.2, F.9}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `BridgeMatrixId` (and, if editioned: `BridgeMatrixRef.edition`)
  * `BridgeMatrixRowRef[]` *(row‑level anchors for intake; defined by the governing pattern; e.g., `PatternScopeId` / `UTSRowId` / row ids)*
  * `ComparableConstructId[]` *(row keys; if the source does not supply a stable id, `G.7` mints one while preserving `BridgeMatrixRowRef` as the provenance anchor)*
  * `LossNoteRef[]?` *(if exported by `G.2`; otherwise authored in `G.7` and cited from the `CalibrationLedger`)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.EditionPinChange}`
* **Notes (wiring‑only):** This module binds “row candidates” from G.2 to the BCT/Ledger intake without copying G.2 semantics into G.7.

**GPatternExtension: DHCAccounting**

* **PatternScopeId:** `G.7:Ext.DHCAccounting`
* **GPatternExtensionId:** `DHCAccounting`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `C.21` *(DHC metric semantics, including AlignmentDensity)*
* **Uses:** `{C.21}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**

  * `AlignmentDensityMethodRef.edition?`
  * `DeclaredUnitsRef?` *(the C.21 Unit for the reported quantity; AlignmentDensity uses `obtaining_relations/100_compared_cells`)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EditionPinChange}`
* **Notes (wiring‑only):**
  * G.7 records the counts and their declared units. C.21 defines what the counts mean and which operations are admissible.
  * When reporting AlignmentDensity, follow C.21's declared F.17 cell set and count only exact obtaining directed F.9 relations. Preserve each counted relation's orientation and admitted-use qualifier, and keep observed loss in its evidence account. CL values neither change that count definition nor grant substitution; `CC‑G7‑DHC‑Units‑1` checks the report's units and cited method.

**GPatternExtension: QDParityPins**

* **PatternScopeId:** `G.7:Ext.QDParityPins`
* **GPatternExtensionId:** `QDParityPins`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `C.18` *(QD artefact semantics; uses C.19 for exploration/logging pins as needed)*
* **Uses:** `{C.18, C.19}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**

  * `DescriptorMapRef.edition`
  * `DistanceDefRef.edition`
  * `InsertionPolicyRef` *(policy id or pinned policy ref, per governing definition semantics)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* **Notes (wiring‑only):** These pins identify the editions and policies needed to reproduce cross‑Context archive or illumination comparisons. C.18 governs the QD artefacts and C.19 supplies exploration or logging rules when needed.
  The pins from this module should be attached via `RowEntry.ExtensionPins[QDParityPins]` (or an equivalent extension‑pin map) and included in `BridgeSentinel.payloadPins` whenever the watched scope consumes QD telemetry.

**GPatternExtension: SoSLogClauses**

* **PatternScopeId:** `G.7:Ext.SoSLogClauses`
* **GPatternExtensionId:** `SoSLogClauses`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `C.23` *(SoS‑LOG rule and branch semantics)*
* **Uses:** `{C.23, G.6}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `SoSLogRuleId[]` *(or governing definition‑equivalent ids)*
  * `FailureBehaviorPolicyId?` *(policy id, when degrade behavior is bound)*
  * `PathId/PathSliceId` for a cited or required G.6 path
  * `BridgeCardId[]` for F.9 reuse, the relevant assertion or relation refs for kind and plane uses
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.CrossingBundleEdit}`
* **Notes (wiring‑only):** For a cross‑Tradition reuse decision cite the applicable C.23 SoS‑LOG clauses and their sources, including any cited or required G.6 paths.

**GPatternExtension: AcceptanceHooks**

* **PatternScopeId:** `G.7:Ext.AcceptanceHooks`
* **GPatternExtensionId:** `AcceptanceHooks`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `G.4` *(Acceptance/threshold/unknown handling; G.7 does not define thresholds)*
* **Uses:** `{G.4}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `AcceptanceClauseId[]` *(or governing definition‑equivalent ids)*
  * `AcceptancePolicyId?` *(policy id when acceptance behavior is pinned)*
  * `BridgeCardId[]` for an F.9 input, the applicable kind or plane references for other calibration inputs
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.BaselineBindingEdit, RSCRTriggerKindId.LegalitySurfaceEdit}`
* **Notes (wiring‑only):** When bridges are used as selector gates, thresholds and unknown-handling remain governed by Acceptance; this module only pins the linkage and refresh relevance.

**GPatternExtension: AdvancedCalibrationProcedures**

* **PatternScopeId:** `G.7:Ext.AdvancedCalibrationProcedures`
* **GPatternExtensionId:** `AdvancedCalibrationProcedures`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `G.7` (calibration-result interface)
* **RequiredPins/EditionPins/PolicyPins:** the selected domain calibration method and edition, its required inputs, and any policy used in the returned calibration.
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.ReferencePlaneEdit}`
* **Use.** When the minimal procedure cannot establish the calibration needed by the receiving question, select a domain procedure that supplies that inference, such as an uncertainty estimate under its stated model. Apply its prerequisites and retain the returned limitations. Where the procedure or a required input is unavailable, identify what remains open and retain any conclusions the existing basis still supports.

### G.7:5 - Archetypal Grounding (System / Episteme)

**Row scopes and losses (§4.5).**

> The first four comparisons identify what to calibrate and where comparison stops. No calibration minimum is inferred. Each receiving use has a separate rule and loss tolerance.

1. **Preference‑learning objective (Method; RowScope = “training‑objective‑intent”).**
   *Compare* the training objective of `RLHF@Context‑A` separately with those of `DPO@Context‑B` and `IPO@Context‑C`.
   *Loss notes.* Choose one pair of responses to the same prompt and follow the preference judgement into each training rule. In the [formulations compared by Gheshlaghi Azar and colleagues, §§2–5](https://proceedings.mlr.press/v238/gheshlaghi-azar24a/gheshlaghi-azar24a.pdf), the RLHF procedure fits a reward model first. Direct preference optimization (DPO) uses a preference likelihood and identity preference optimization (IPO) uses a squared loss in its sampled training rule. Check how each accounts for uncertain preferences and how the reference policy affects the update. Suppose these are the only possible responses and all comparisons in the sample favour the same one. Keep those judgements fixed. Hold the reference policy fixed and vary the candidate policy. Both policies give each response positive probability. For each policy divide the probability of generating the preferred response by that of generating the other. Write `h = ln(candidate odds / reference odds)`. For fixed `τ > 0`, the DPO model assigns probability `1/(1 + exp(−τh))` to the event that a judge prefers the response that won in this sample. This probability increases with `h`, so its negative logarithm falls (Eq. 4). The sampled IPO loss `τ(h − 1/(2τ))²` is smallest at `h = 1/(2τ)` and rises beyond it (Algorithm 1 and §5.3.1). This comparison concerns the objectives. A fitted model can have further restrictions. Check separately what limits the fitted reward in RLHF. A shared preference for the same response leaves those differences open.
   *Proposed use:* a didactic comparison of objective intent. Its separate claim must limit the comparison to that intent and retain the listed differences; method eligibility and acceptance require their own rule.

2. **Robustness evaluation (Measurement; RowScope = “metric‑family‑intent”).**
   *Cells:* `Accuracy@IID` ↔ `Robustness@ShiftBench` (for example, a declared distribution-shift benchmark)
   *Loss notes:* shift taxonomy differs; comparability depends on pinned protocol editions and window selection; “robustness” is not a scalar substitute for accuracy.
   *Receiving question:* an archive recognizer scored 96 correct pages out of 100 clear pages. The curator asks about faded pages. The curator can cite 96/100 for these clear pages. To estimate faded-page performance, use observations on comparably faded pages or a supported estimate of how fading changes recognition under the same scoring rule.

3. **Quality‑Diversity archive comparability (Measurement; RowScope = “DescriptorMap‑only”).**
   *Compare* how the same descriptor is assigned to a cell in the `MAP‑Elites` grid, the `CVT‑MAP‑Elites` tessellation and the specified `CMA‑ME` archive. Establish the grid-to-tessellation and grid-to-archive mappings separately.
   *Loss notes:* discretisation vs centroidal tessellation. Recheck cell assignment after a distance change and retention after an insertion policy change.
   *Proposed use:* cross-reporting only the named descriptor-map relation under explicit edition pins and an affirmative bounded-use claim with passing reliance. Edition pins alone do not make the telemetry comparable.

4. **Open‑ended transfer semantics (Method; RowScope = “transfer‑rule intent”).**
   *Cells:* `POET-class transfer rule` ↔ `Enhanced-POET-class transfer rule`
   *Loss notes:* environment validity region differs; transfer timing and selection pressures differ; pinning transfer rule editions is mandatory for audit.
   *Receiving question:* one benchmark tests immediate transfer to a new puzzle. Another permits practice first. For immediate unassisted transfer check that the solver's first attempt on that puzzle was unassisted and used its state from before any practice or hint. For assisted transfer match the help to the intended use (C.22.1). A post-practice result alone answers only the question about performance after that allowance.

**Paired receiving case — Vehicle to TransportUnit.** Build a row from the two correspondences in [C.3.3 §9.1](../09-part-c---kernel-extension-specifications/17-c-3-3---kindbridge-and-cl-k-correspondence-between-distinct.md#c3391---vehicle--transportunit-manufacturing). Keep the exact source and target kind declarations, scheme editions, `registryAPI v1.4` and selected time window. In row `VehicleTransportOrder`, record both established KindBridges. Every PassengerCar is a Vehicle. In the receiving catalogue every PassengerTransportUnit is a TransportUnit. A search by the broader category can include the narrower one in each catalogue. Battery-electric and combustion-only passenger cars both map to PassengerTransportUnit. That category also leaves the condition of a particular battery unknown. This combination of matching inclusion and collapsed subkinds fits the *medium* description in [C.3.3 §8.3](../09-part-c---kernel-extension-specifications/17-c-3-3---kindbridge-and-cl-k-correspondence-between-distinct.md#c3383---rating-clk-rules-of-thumb). This is the kind channel; an F.9 sense Bridge is added only if the receiving claim separately relies on one.

For a G.5 shortlist of independently admitted Methods for a transport review, suppose the applicability criterion asks only whether a search for transport units can include passenger transport units under that rule. It explicitly ignores propulsion. The row can support that narrow applicability comparison once the receiving use is admissible, the stated eligibility of the vehicles is established under the target classification rule, and the evidence supports reliance for this use. An existing classification can supply this ground when it covers those vehicles and this use. The Methods' other eligibility criteria remain applicable.

For a battery-health review whose Method-selection rule needs EV/battery information, the same correspondence fails that use because the required distinction is lost. A favourable CL value or a waiver cannot supply the battery premise. The correspondence and calibration can stay unchanged while these two use conclusions differ. If the task calls for the original test records, [which batches would cover the vehicles](../09-part-c---kernel-extension-specifications/17-c-3-3---kindbridge-and-cl-k-correspondence-between-distinct.md#c3391---vehicle--transportunit-manufacturing)? A missing test still needs separate attention.

Use these two questions as a paired RegressionSet probe when this row is reused: check the inclusion of passenger transport units in the first and expose the missing battery information in the second. If either definition, its evidence or the receiving rule changes, check again which units qualify and what you can establish about the battery from these sources.

In [C.3.3 §9.3](../09-part-c---kernel-extension-specifications/17-c-3-3---kindbridge-and-cl-k-correspondence-between-distinct.md#c3393---adultpatient-across-jurisdictions-clinical), AdultPatient requires a minimum age of 18 and AdultPerson_Y a minimum of 21. Record the distinction lost when the only age information available is a pass on the lower threshold for the same date. If both 20 and 22 are possible at the target date, a waiver leaves the age test for 21 unresolved. An admitted lower bound of 22 settles it. Check any other target conditions separately.

**Choose pins for the actual use.** These cases apply the same conditions to a compact result and to the fuller kit:

| Use | What the result must retain |
| --- | --- |
| VehicleTransportOrder kind-only calibration | both C.3.3 kind relations, endpoints, assertions, the two class inclusions, basis for the qualitative rating in C.3.3 §8.3, battery-health loss, row/freshness and kit references; when no path is available a live sentinel identifies its scope by PatternScopeId. No sense Bridge, plane relation or loss policy follows from this row. |
| F.9 sense-only calibration | exact F.17 sense endpoints, BridgeCard with its claim mode, obtaining Bridge for actual reuse and any reported CL basis; add neither a kind correspondence nor a plane claim without its own basis. |
| Plane-only calibration | the independently governed plane relation, planes and calibration rule/basis; add a numerical loss policy only if that receiving model is used. Plane change alone supplies no F.9 Bridge. |
| A G.2 harvest with no crossing, or a suite contract reused on another entity of the same kind | ordinary source/edition and applicability information; no crossing pin set is instantiated merely from the harvest, entity change or a new declaration edition. |
| A use relying on both a sense and kind correspondence | both independently established relations and their receiving conditions; neither channel replaces the other. |
| A safety-assurance comparison using an F.9 calibration, a defined plane-loss model and an A.21 gate | the exact Bridge/Card and row, BCT/regression/freshness evidence, actual plane relation and model/policy pins, matching A.10/B.3 reliance and assurance grounds, and every required gate anchor. A required missing pin leaves that use unresolved; favourable calibration alone grants no permission. |

**System case:** *Cross-standard comparison of safety claims about one physical system.*
A team must compare a safety assurance claim across two regulatory Traditions (e.g., a “functional safety case” tradition and an “ML system testing” tradition) for the *same physical system scope*. Where the comparison relies on a correspondence between the different local meanings of “hazard”, “evidence carrier” or “pass criterion”, the team establishes the corresponding F.9 relations and uses G.7 to calibrate them. It records losses and any plane relation used in the comparison, then watches the affected uses so a protocol-edition change reopens their dependent claims under G.11.

Consider two local test rules for the same station and time window. Rule A asks whether pump P17 ran. Rule B requires P17 to run and the station to deliver the stipulated outlet flow. For the pump question, the reviewer can use a supported pass under B as evidence that A's condition held because B requires that very pump to run in that window. A pass under A leaves the station flow open. If a later B edition permits the standby pump to supply the flow while P17 is idle, its pass no longer settles the P17 question. Whether the receiving authority accepts this evidence remains governed by its own rule.

**Episteme case:** *Benchmark protocol pluralism.*
An archive researcher wants to compare transcription results from two evaluation Traditions. Both score each complete line as correct or incorrect and test the same 50 printed lines. The second protocol also tests 50 handwritten lines and reports only its combined total of 90 correct lines. Can the researcher use 90% as the result **on the printed lines**? The second result is consistent with 50 printed lines and 40 handwritten lines correct, or with 40 printed lines and all 50 handwritten lines correct. Under the second rule, at most 50 handwritten lines can be correct, so at least 40 printed lines are correct. The range 80%–100% settles a requirement of at least 80% under that rule. For comparison, first establish a common scoring rule. If the original rules agree, a first score below 80% settles the order. Within the range, recover enough information to distinguish the outcomes the question needs. The second printed-line count suffices. If the rules differ, check what carries over or rescore the relevant responses. For the mixed collection its published score is 90%. G.7 records the scope of each supported correspondence, the distinctions lost and the protocol editions used. Cite the BridgeCard for each F.9 relation. If a scoring rule changes, G.11 reopens its dependent uses.

### G.7:6 - Bias‑Annotation

A favourable calibration summary can hide a missing distinction required by the receiving task. Keep the calibration basis and that task’s premises separate, as in the paired transport and battery-health uses.

### G.7:7 - Conformance Checklist (normative) — **CC‑G7**

| ConformanceId             | Requirement                                                                                                                                                                                                                                                                               | Purpose                                                                        |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **CC‑G7‑CoreRef**         | `G.7` is conformant only if it satisfies the effective `G.Core` obligations declared by the `GCoreLinkageManifest` in **§4.1** (after nil‑elision and expansion of profile/set/pinset ids), including any explicit deltas listed there. | Use the G.Core definition of each shared invariant by reference.       |
| **CC‑G7‑BCT‑1** | An active calibration kit has a BCT with its freshness basis, exact row scope, relation/card references, calibration basis and applicable evidence, regression and sentinel references. Channel summaries and policy/plane pins are present only under their declared calibration or receiving-use conditions. | Make the calibration and its use independently recoverable. |
| **CC‑G7‑BridgeCard‑1** | An F.9 BridgeCard resolves its exact F.17 endpoint senses and relation profile. A kind-channel assertion follows C.3.3 and cites its exact kind endpoints; a plane claim cites its own governor. Keep the channels distinct. | Preserve the subject of each correspondence. |
| **CC‑G7‑UTS‑1** | When G.7 mints or publishes a public identifier, apply CC‑GCORE‑UTS‑1 and expose the resulting UTS rows in the consuming BCT/Ledger or crossing bundle. Include a BridgeCard or GateCrossing row only when that actual object is used; a kind-only calibration creates no F.9 BridgeCard. | Make public names citable without inventing relations. |
| **CC‑G7‑RowScope‑1**      | Every BCT row **MUST** declare its `RowScopeId` (which correspondence or difference is being calibrated), and any loss notes **MUST** be recorded as citable artefacts (refs/ids), not only narrative text.                                                                                                 | Show which correspondence a later use relies on and what it can lose.                                         |
| **CC‑G7‑CLRegime‑1** | Every reported CL summary satisfies §4.2.1's calibration meaning and aggregation conditions. Actual losses, counterexamples and required search/absence disclosures remain citable. The receiving use has its own rule, tolerance and reliance; a threshold or waiver cites its policy use, justification, authority and additional premises. | Calibration evidence supplies no automatic permission or receiving classification. |
| **CC‑G7‑SCRLinkage‑1** | A calibration cited in SCR/Evidence surfaces MUST identify its exact sense, kind or plane correspondence, row locator and `{BCT.id, RegressionSetId}`. Add BridgeCard/UTS anchors for the actual F.9/public-name use and policy/model pins for the actual reliance, numerical loss or assurance calculation. | Preserve the evidence consumed by the claim without fabricating another channel. |
| **CC‑G7‑SoSLOG‑Pins‑1**   | When `G.7:Ext.SoSLogClauses` is in use, G.7 outputs **MUST** expose the cited SoS‑LOG rule ids and the evidence used, with `PathId/PathSliceId` for cited or required graph paths; any change in those pins **MUST** be RSCR‑relevant per `CC‑GCORE‑TRIG‑1…TRIG‑4`.                                               | Keep cross‑Tradition reuse explainable without embedding C.23 semantics.        |
| **CC‑G7‑Acceptance‑1**    | When `G.7:Ext.AcceptanceHooks` is in use, G.7 outputs **MUST** expose the Acceptance clause ids/policy ids used as gates; thresholds/unknown handling remain governed by Acceptance; any change **MUST** be RSCR‑relevant per `CC‑GCORE‑TRIG‑1…TRIG‑4`.                                           | Keep thresholds and unknowns out of bridges while preserving auditability.     |
| **CC‑G7‑RowBottleneck‑1** | Use a minimum only when the report needs the weakest level of a non-empty cell set sharing the declared ordinal scale and calibration question. If the conditions for the minimum do not hold, report separate results or the gap. Keep the constituent evidence and losses in either case. | Avoid averaging ordinal evidence or treating its minimum as a use decision. |
| **CC‑G7‑PolicyPins‑1**    | G.7 outputs **MUST** publish the *policy id pins* required to audit penalty routing and plane effects (ids only), as required by `CC‑GCORE‑LINK‑1/2` and `CC‑GCORE‑PEN‑1`. G.7 MUST NOT duplicate policy tables or redefine penalty semantics.                                           | Keep penalty routing auditable while preserving single‑governing-pattern policy semantics. |
| **CC‑G7‑GateCrossing‑1** | An independently governed E.18 flow crossing or A.21 gate that consumes calibration MUST retain its required harness, pins, lexical constraints and lane checks. A calibration relation alone is not that flow crossing or gate. | Make actual crossings and gates checkable. |
| **CC‑G7‑Sentinels‑1**     | G.7 **MUST** register `BridgeSentinel` entries for bridges used by live scopes and **MUST** emit typed RSCR triggers (canonical `RSCRTriggerKindId`; see `CC‑GCORE‑TRIG‑1…TRIG‑4`) on calibration‑relevant edits, for each affected scope under G.Core §4.3, with the minimum payload pins from §4.1. | Identify the uses affected by a calibration change.                          |
| **CC‑G7‑QD‑Pins‑1**       | When `G.7:Ext.QDParityPins` is in use, G.7 outputs **MUST** include `{DescriptorMapRef.edition, DistanceDefRef.edition, InsertionPolicyRef}` and treat any change to those pins as RSCR‑relevant per `CC‑GCORE‑TRIG‑1…TRIG‑4`.                                                          | Prevent silent QD telemetry drift.                                             |
| **CC‑G7‑DHC‑Units‑1** | When AlignmentDensity is reported, G.7 outputs **MUST** count the exact obtaining directed F.9 relations in the declared F.17 cell set under C.21, include the declared units, and cite the active DHC method and replay basis. Related DHC accounts use their own exact C.21 definitions. CL labels grant no substitution and do not redefine the counted relation set; G.7 MUST NOT invent arithmetic over ordinal or otherwise inadmissible surfaces. | Keep dashboards and discipline-health readings faithful to their measurement definitions and bounded-use claims. |

### G.7:8 - Common Anti-Patterns and How to Avoid Them

* **Bridge‑by‑prose (“they have the same sense”).**
  **Repair.** Establish the exact sense relation and its endpoints, then cite its calibration basis and row scope. Publish BridgeCards and UTS rows under their applicable kit and naming rules.
* **Scope or sense relation used as a kind bridge.**
  **Repair.** State the channel in `RowScopeId` and use its direct governor. A C.3.3 correspondence needs its ordered kind endpoints. Check receiving admissibility and classification when applying it to classify a candidate. Cite CL^k and any loss policy only when that calibration or reliance account uses them.
* **Plane blindness (“concept = world”).**
  **Repair.** For a claim about a system made from its description, show how the description was checked against that system. For any move between planes identify the actual relation, rule and evidence. Record any policy pins the use needs. Keep plane effects separate from CL and CL^k.
* **CL smoothing / averaging.**
  **Repair.** Take a minimum only for a nonempty set with a common scale and calibration question when the report needs the weakest level. Retain the counterexamples and losses, and keep the receiving decision separate.
* **Pack‑wide refresh on a local bridge edit.**
  **Repair.** Register sentinels for the watched path or pattern scopes and emit typed RSCR triggers with the changed basis and affected-use scope. G.11 follows the actual dependencies.
* **QD metric drift by unpinned artefacts.**
  **Repair.** Enable `G.7:Ext.QDParityPins` only when needed and require edition/policy pins when enabled.

### G.7:9 - Consequences

* **Auditable pluralism.** Cross‑Tradition reuse becomes explicit, loss‑aware, and checkable.
* **Targeted, edition-aware refresh.** Calibration drift identifies the dependent uses to reconsider, including path-scoped RSCR where paths are used.
* **Reuse in selection, logging and shipping.** Each can cite the bridges and policy references it uses. They can use the G.Core crossing rules without defining local alternatives.

### G.7:10 - Rationale

* **Why publish a kit?** Several consumers can use the same calibration. They use `CN‑Spec` for the governing comparison rules and `CG‑Spec` for the legality gate. The kit supplies calibration without creating a second governance card or gate.
* **Why BCT + RegressionSet + SentinelSet?** A regression test can expose a change that alters an answer it checks. Sentinels identify downstream uses that may need reassessment even while those answers hold.
* **Why declare the row scope?** Two constructs may be comparable for one question and fail another. The scope identifies the correspondence or difference the row calibrates, so a reader can check the intended use.

### G.7:11 - SoTA-Echoing — calibrate a correspondence for its receiving use

**Practice question.** When a correspondence has a favourable calibration, what must an engineer check before reusing it for a different task? The adopted line for this question keeps the exact relation, its justification and source versions recoverable, then tests the receiving task's required distinctions. A benchmark-based alternative selects an alignment by its reference-benchmark score and carries that favourable score into downstream use.

[SSSOM 1.0's mapping model](https://mapping-commons.github.io/sssom/1.0/spec-model/) supplies the first line's concrete separation of endpoints, relation predicate and justification. Its [mapping FAQ](https://mapping-commons.github.io/sssom/1.0/faq/) distinguishes relation precision from confidence and explains why source versions and justification matter. **Adopt** that separation for the BCT row's exact correspondence and calibration basis in §4.2. These sources address exchangeable ontology mappings; they do not establish an F.9 Bridge, a C.3.3 kind correspondence or permission for an FPF receiving use.

The [OAEI 2025 Conference evaluation](https://oaei.ontologymatching.org/2025/results/conference/eval.html) provides the benchmark comparator: its precision/recall measures assess generated correspondences against stated reference alignments and populations. That is useful for choosing a matcher on that question. **Reject** carrying its aggregate success, or one CL value, as a substitute for a different task's premises. This is a limit of the inference, not a claim that OAEI promises such transfer.

**Adapt** the mapping-and-justification line in §4.2.1 and procedure steps 2/6: retain direction, scope and losses, and use a small regression pair whose required distinction changes. In §5, `VehicleTransportOrder` matches one class inclusion to another. The receiving category still leaves battery health unknown. The same calibrated relation can therefore support the stated transport comparison and fail the battery-health question. Keeping that distinction prevents a concrete erroneous use that a single favourable summary cannot detect.

At comparable effort, both alternatives start with the same relation row and existing calibration evidence. The selected line adds one named use condition and a small counterexample or regression pair that can change the answer. That is extra effort accepted for reuse across task boundaries; ordinary one-off correspondence handling remains with its direct sense, kind or plane rule when a calibration kit adds no value. SSSOM and OAEI provide the compared technical approaches, not empirical validation of this kit. Reopen when a new receiver needs a distinction outside the row's stated preservation/loss basis, or when a cheaper rule can distinguish those same allowed and failed uses with equivalent support.

### G.7:12 - Relations

**Builds on:** `G.Core`, `G.2`, `F.3`, `F.7`, `F.9`, `F.17`, `B.3`, `E.10`, `E.18`, `A.21`, `G.6`, `C.21`; `C.3.3` when the kind channel is used.
**Optionally uses via Extensions:** **G.4** (Acceptance hooks), **C.23** (SoS‑LOG clauses), **C.18 and C.19** (QD/OEE pins).
**Used by / prerequisite for:** In uses that consume this kit's calibration, **G.5** (cross‑Tradition eligibility/selection), **G.11** (refresh orchestration), **G.9** (parity across Traditions where bridges are required), **G.10** (shipping surfaces that must cite bridge calibration ids), **G.12** (DHC dashboards when bridge counts/units are surfaced).
**Publishes to:** **UTS** (bridge and crossing rows; twin labels as applicable) and emits RSCR‑ready telemetry/trigger payloads for **G.11**.
**Constrains:** Any downstream consumer that relies on this kit's calibration claims or records must use the corresponding calibrated bridge artefacts/pins surfaced by this kit (governing G.Core crossing invariants apply).

### G.7:End
