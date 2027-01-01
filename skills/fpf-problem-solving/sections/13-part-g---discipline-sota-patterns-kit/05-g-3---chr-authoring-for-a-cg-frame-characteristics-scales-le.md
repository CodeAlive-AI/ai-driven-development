## G.3 - CHR Authoring for a CG‑Frame: Characteristics, Scales, Levels, Coordinates

> **Status:** Stable

**Tag.** Architectural pattern (CHR kit; publishes lawful measurement primitives; constrains CAL authoring and selector/dispatch use)
**Stage.** *design‑time* (authoring & publication; enables admissible run-time consumption by `G.4` / `G.5`)
**Primary output.** `CHR Pack@CG‑Frame` — a notation‑independent, UTS‑published CHR bundle that provides typed characteristics, scales and coordinates, levels where required, legality and guard conditions, any published aggregation or comparison rules, RSCR hooks and tests, and provenance pins.



### G.3:1 - Problem frame

**What are we measuring, and which comparisons will the numbers support?** To publish reusable measurements in a comparison frame, start in §4.3 S1 with the result someone needs to distinguish. Use `G.0` for comparison rules, `G.1` when building the generator kit and `G.2` for the contributions of competing traditions. A CHR publication tells users which measurements and operations the frame supports.

* **CAL authoring (`G.4`)** needs typed, admissible operands and guard/legality surfaces to build admissibility and acceptance rules (thresholds and policy cut‑offs remain governed by CAL).
* **Selector/dispatch (`G.5`)** uses CHR definitions and their provenance when selection depends on these quantities. Declaring an already chosen set (`G.5-6`) can require no measurement.
* **Reuse beyond the defining source or use** must name the exact characteristic and scale editions, bearer, scope and any temporal qualification required by the definition or receiving use, reference plane, evidence, and intended downstream use. Cite an `F.9` relation only when it actually obtains between the named `F.17` cells; any claim that relies on the relation for this use remains a separate bounded-use claim under `C.2.1` and `F.9`; its evidence-bearing reliance follows `A.10` and any applicable `B.3` assurance requirement.

The resulting publication is a **CHR Pack** that is **CG‑Frame‑scoped**, **notation‑independent**, and **UTS‑published**, with explicit edition/policy pins sufficient for reproducibility and RSCR.

### G.3:2 - Problem

Numbers alone do not tell a downstream user which measurements and operations are admissible. Common failures include:

* **Meaning leaks** when the same token is reused after its referent or sense, bearer, scope, applicable validity window, evidence basis, or intended use has changed.
* **Illicit arithmetic** (e.g., reading a difference of mean category codes as an amount of improvement, adding numbers in different units without conversion, reversing the direction of preference unnoticed).
* **Hidden normalizations** that silently change scale type, polarity, or admissible transforms.
* **Unreproducible comparisons** (missing edition pins for methods/distances/policies; unclear reference plane).
* **Unscoped reuse** (the characteristic or scale lacks an exact edition, bearer, scope and any required temporal qualification, reference plane, evidence basis, or intended downstream use; any relation needed for reuse is left unstated).
* **Un-auditable aggregation** (no explicit legality surface and guard surface; no proof hooks; unclear governing definition for the Γ‑fold).
* **Refresh chaos** (changes in names/editions/policies do not map to typed RSCR causes).

### G.3:3 - Forces

| Force                                             | Tension                                                                        |
| ------------------------------------------------- | ------------------------------------------------------------------------------ |
| **Pluralism vs comparability**                    | Preserve tradition‑specific meaning ↔ enable admissible cross‑tradition use.       |
| **Expressiveness vs legality**                    | Model rich measurement semantics ↔ block illegal operations “by construction”. |
| **Portability vs honesty**                        | Encourage reuse ↔ forbid implicit crossings and hidden loss.                   |
| **Ease of authoring vs auditability**             | Keep authoring teachable ↔ require explicit pins, provenance, and tests.       |
| **Downstream flexibility vs upstream discipline** | Let CAL/selector choose policies ↔ keep thresholds/policy cut‑offs out of CHR. |

### G.3:4 - Solution — CHR authoring kit and publication surface

#### G.3:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part‑G core invariants; citation/delegation hub)

**GCoreLinkageManifest (normative).**

```text
GCoreLinkageManifest := ⟨
CoreConformanceProfileIds := {
GCoreConformanceProfileId.PartG.AuthoringBase,
GCoreConformanceProfileId.PartG.TriStateGuard,
GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted
},
CorePinSetIds := {
GCorePinSetId.PartG.AuthoringMinimal,
GCorePinSetId.PartG.CrossingVisibilityPins
},

// Pins strengthened for CHR authoring (delta over PinSets)
CorePinsRequired := {
// NOTE: the frame pin inherited from `GCorePinSetId.PartG.AuthoringMinimal` denotes only the exact
// declared CG-frame, which is the framing episteme here; it supplies no universal setting, scope, or reuse authority.
// Identify each measured bearer as the `entityOfConcern`. Inherit `CNSpecRef.edition` and `CGSpecRef.edition` when the kit or receiving use requires them. Each card adds its use-specific pins.
UTSRowId[],                      // required: CHR terms are public ids (Name Cards plus public-id continuity records)
PathId[]?/PathSliceId[]?,        // when G.6 paths are used or required by the receiving contract
ReferencePlane,                  // required: definitional claims are plane-scoped
Φ/Ψ/Φ_plane policy-ids?,         // when the applied loss/assurance model uses them or an applicable rule for the receiving use requires them (G.Core:4.2.3)
ΓFoldRef.edition?                // iff an explicit Γ-fold artefact is pinned (use the DefaultId only in the case below)
// NOTE: method-/discipline-specific pins (e.g., DescriptorMapRef/DistanceDefRef/DHCMethodRef/InsertionPolicyRef)
// are declared only inside Extensions (e.g., `G.3:Ext.QD_OEE_Wiring`) to keep core linkage universal.
},

// consumed iff any published `CHR.AggregationSpec` relies on default Γ-fold (no explicit override pinned)
DefaultsConsumed := { DefaultId.GammaFoldForR_eff },

RSCRTriggerKindIds := {
RSCRTriggerKindId.EvidenceSurfaceEdit,
RSCRTriggerKindId.TokenizationOrNameChange,
RSCRTriggerKindId.CrossingBundleEdit,
RSCRTriggerKindId.ReferencePlaneEdit,
RSCRTriggerKindId.EditionPinChange,
RSCRTriggerKindId.PolicyPinChange,
RSCRTriggerKindId.DefaultGoverningDefinitionChange,
RSCRTriggerKindId.FreshnessOrDecayEvent,
RSCRTriggerKindId.LegalitySurfaceEdit,
RSCRTriggerKindId.BaselineBindingEdit
}
⟩
```

*Apply `G.Core:4.2` for conformance profiles, pins, nil-elision and expansion. The manifest names the applicable trigger kinds (`G.Core:4.3`) and uses `G.Core:4.4` to locate the governing definition of each default it consumes.*

#### G.3:4.2 - Output surface: `CHR Pack@CG‑Frame` (normative)

`CHR Pack@CG‑Frame` is the CHR kit payload that downstream patterns cite and pin. Its CN/CG references identify the governing specifications.

**Minimum exported objects (kit surface):**

* `CHR.Characteristic[]`
* `CHR.Scale[]`
* `CHR.Level[]` *(when the scale type requires explicit level sets / order structure)*
* `CHR.Coordinate[]` *(encodings + legality annotations; never an implicit “upgrade” of measurement structure)*
* `CHR.Guards` *(guard macro surface; semantics governed by cited definitions; see `G.Core` and `A.18`)*
* `CHR.LegalityMatrix` *(admissible operations per scale type / unit / polarity regimes)*
* `CHR.AggregationSpecs` *(when published, with typed aggregators or comparators, proof references and applicable editions, §4.3 S7)*
* `UTS` publication bundle: Name Cards with designations under F.17/F.18, public-id continuity notes, and (when applicable) bridge and loss notes
* RSCR artefacts: `RSCRTestId[]`, worked checks, any illustrative examples and their source/proof/measurement provenance, with applicable plane, path and policy pins

**Mandatory provenance pins (conceptual, notation‑independent):**

* `ReferencePlane`
* source/carrier references for worked examples and tests, including `PathId/PathSliceId` when G.6 is used or a receiving contract requires them
* R-anchors to the supporting evidence under A.10. For evidence tagged under KD-CAL, retain its lane under `C.2.2:4.6`. Use G.6 paths when shared path citation or the receiving contract requires them.
* policy pins used by crossings or plane moves (when exercised)
* edition pins for any referenced method or metric definitions that affect interpretation

#### G.3:4.3 - CHR authoring chassis (S1–S8)

**S1 — Charter the measurement scope (scope anchor).**
If the needed characteristics are not established, use `A.19.ECS:4.2` to derive them from the receiving use and consequential success/failure cases. `G.0:4.5.1` connects that construction to the frame’s comparison and evidence requirements.

**What should count as one observation?** Trace one request, attempt or exposure from the point at which it qualifies for the measurement. Follow it even if no one can yet judge the result. Check when the result can be judged. Match the events to the same occasion under the counting rule, even if one order produces several attempts or one operation serves several orders. Trace who or what would record it and how, including a possible interruption or retry. This can reveal both missing occasions and duplicate records. Recover the population from the work, the period and the inclusion rule. For a time to completion, trace the interval from the required start to readiness, including waits and allowing for overlap. For total staff time, add the time each person spent on the work. Count that time once even when their work serves several requests. Changing the time unit leaves both questions intact. [Derive what to observe](../09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md#c16531---construct-the-measurement-relation) for the chosen quantity.

Identify the exact declared CG-frame (the framing episteme). For this CHR work, state the bearer or bearers and identify each as an `entityOfConcern`. Also state the scope, any applicable qualification and evaluation windows, `ReferencePlane`, evidence basis, intended downstream use, currentness conditions relevant to that use, and any contested expression whose reuse may require an actual `F.9` relation. Output a design-time `MeasurementCharter` and `KindMap`.
When the receiving use depends on currentness, apply B.3.4 to the exact claim and use. Retain any binding calibration, regulatory or qualification window; use `G.3:Ext.DecayWiring` when pinning a currentness or decay model or policy.
If evidence-lane tags are used, declare the lane regime and its meanings here so downstream evidence discipline can remain lane-pure. `B.3` and `B.3.3` govern the assurance claim, receiving use and selected contributions; `C.2.2:4.6` defines the KD-CAL `TA`/`VA`/`LA` lanes when that regime is selected. Evidence-path representation and audit remain governed by `G.6`; this pattern records wiring.
**Lane docking (wiring‑only; normative).**
If `EvidenceLanes` are used, the charter MUST:
* enumerate the lane tags used and cite the definitions of the selected regime, plus the upstream provenance for their use when available (e.g., `SoTAPaletteDescriptionId` via `G.3:Ext.SoTAPackInputs`);
* expose any lane‑dependent tolerances / proof requirements via explicit pins (policy‑id and/or edition‑pinned refs), not prose;
* treat lane tags as provenance metadata (not Contexts): they MUST NOT be “bridged away” or silently mixed;
* for a cross-lane comparison or aggregation, cite the governing policy that permits this use (typically `G.4`) and the grounds for the operation on these measurements. Retain G.6 paths when used or required.

*If a crossing applies, use `G.Core` for its crossing rules and penalty routing.*

**S2 — Mint or reuse terms (UTS‑first).**
For each candidate characteristic, scale, level, or coordinate term: attempt reuse; otherwise mint via UTS Name Cards under F.17/F.18, with public-id continuity notes. When importing a term across contexts, identify its source-local meaning and the correspondence the receiving use relies on. Cite any required bridge and loss account.

**S3 — Define `CharacteristicCard` (the per-characteristic publication unit).**
A CharacteristicCard is the minimum unit CHR publishes for downstream legality. It SHOULD include (field names are indicative; semantics governed by cited definitions):

```text
CharacteristicCard := ⟨
  UTSRowId,
  CharacteristicRef.edition,
  entityOfConcern,
  ClaimScope,
  ApplicableSliceRef[],
  QualificationWindow?,
  EvaluationWindow?,
  MeasurementMethodRef.edition?,
  MeasurementModelRef.edition?,
  EvidenceRef[],
  IntendedDownstreamUse,
  ReferencePlane,
  ObjectKind,
  Intent,
  Definition (typed),
  ObservableOf := ⟨instrument or determination protocol (cite its source or carrier under A.10), uncertainty treatment when it affects interpretation or use, temporal basis when consumed by the definition or receiving use⟩,
  EvidenceLanes? (tags under the declared regime; supporting evidence refs; G.6 paths when used; cross-lane use under its cited acceptance/evidence policy),
  ScaleRef.edition,
  Polarity ∈ {↑, ↓, ⊥},
  Domain/Range,
  UnitSet,
  Bounds / zero semantics (as applicable),
  CurrentnessBasis? (for a use that depends on currentness; applicable window or decay model/policy under B.3.4),
  Missingness semantics (typed; include a classification/mapping when non‑trivial; downstream tri‑state handling is per G.Core),
  Stability/Reliability notes,
  RoleDecls? := RoleDecl[] (wiring‑only; each role declaration names its governing pattern + required pins; see `G.3:4.5`),
  QD.Role? ∈ {Q, D, QD-score} (interop alias for `RoleDecl` with `GoverningPatternId = C.18`; see `G.3:Ext.QD_OEE_Wiring`),
  Worked checks or references to shared checks, with illustrations as needed (source/proof/measurement anchors; G.6 paths and lane tags when applicable)
⟩
```

Actual C.16 measurement results retain the time stance, measurement Work and interpretation basis required by C.16:5.2–5.5.

`Polarity` gives the preferred direction for `IntendedDownstreamUse`: ↑ means higher-is-better, ↓ lower-is-better, and ⊥ no preferred direction assigned. Use ⊥ for a descriptive measurement. For a target, a range or another preference with no single direction, cite the rule for judging a value in that use (the evaluation predicate) and the Method for applying it. Keep acceptance thresholds in G.4 (CC‑G3‑12); the Scale retains its measurement meaning under A.17/A.18.

Where `RoleDecl := ⟨ roleLabel, GoverningPatternId, EditionPins?, PolicyPins? ⟩` (wiring-only; the value of `GoverningPatternId` names the FPF pattern that governs the role declaration semantics).

Rules (CHR‑governed intent, semantics governed by cited definitions where indicated):

* Scale/unit/polarity legality obligations cite MM‑CHR governing definitions (`A.18` and `C.16`) and must be *checkable* by downstream patterns.
* Missingness must be typed so downstream can apply tri‑state outcomes without silent coercion (tri‑state semantics are governed by `G.Core`).
* When recording `EvidenceLanes`, use the lane tags defined by the selected regime. Cite `G.6` for evidence-path audits and the governing acceptance or evidence policy (typically `G.4`) for any permitted cross-lane use.
* If `RoleDecls` are used, each declaration MUST cite the FPF pattern that governs the declaration, for example `C.18` or `C.19`, and surface the edition and policy pins required by that governing pattern; CHR does not define role semantics locally.
* **Role docking (normative, wiring-only):** if any `RoleDecl` is present with `GoverningPatternId = X`,
  then `G.3` MUST include (or explicitly cite) a corresponding `GPatternExtension` block whose governing definition is `X`
  (or whose `Uses` includes `X`) and that surfaces the required pins for that role family. Otherwise the role
  declaration is non-conformant (it is an undocked semantic fragment).
* **Freshness docking (normative, wiring-only):** if a characteristic’s freshness/half-life is defined via a named
  decay model or policy, the relevant policy or reference MUST be pinned and cited through `B.3.4`
  via `G.3:Ext.DecayWiring`.
* If a characteristic is intended to be *promoted into* `CG‑Spec`, the linkage is explicit and edition‑pinned (wiring lives in an Extension; semantics governed by `G.0`).

**S4 — Define `ScaleCard` and `LevelCard` (lawful measurement).**
Publish the scale type and admissible transforms, plus levels or orders when applicable. Take a comparison someone will actually make. Re-express the readings in another allowed code or unit and convert each threshold on the scale of what it limits. Try to reverse the comparison. One reversal defeats a claim that the scale alone settles the order. To establish such a claim, work out the comparison for an arbitrary allowed change (A.18 §4.2 and S5 below). Cite the MM‑CHR definitions that justify those operations for the frame’s characteristics.

Represent the distinctions needed by the measurement. A scale type may be combined with counting, exposure or cyclic constraints:

* **Nominal / categorical:** equality + counting; transforms are permutations.
* **Ordinal:** use a strictly increasing recoding of totally ordered grades. For a partial order also respect incomparability. Only the order, including ties, is given. Differences between codes alone cannot measure the gaps between grades.
* **Interval:** differences are meaningful. Under x′ = ax + b with a > 0 a difference and its limit scale by a alone. Ratios of differences with nonzero denominator persist. Justify a mean separately.
* **Ratio:** changing the common unit by a positive factor preserves ratios with nonzero denominator. Check units for products and sums. For sums establish additivity and account for overlap.
* **Counts and rates:** define what counts and the exposure or time base. Convert to comparable units. Divide only by positive exposure. Combine counts and exposure on the same basis before computing a pooled rate.

  **Could a change of mix explain a change of rate?** Divide the exposure into disjoint groups covering the population. Each group contributes its rate times its exposure to the total count. Dividing by total exposure gives a sum of group rates weighted by their shares of exposure. Keep the rates fixed and change the shares. Moving a share `s` from group A to group B changes the total rate by `s × (rate B − rate A)`. To compare rates at a common mix, apply the same agreed shares to both sets of group rates. Establish that each rate applies at that mix before predicting the effect of changing the work. Use the actual mix for the rate experienced across the whole population. A group with no observed exposure supplies no rate. It contributes nothing at zero target share. At a positive target share, bound its contribution using any justified limits on the rate. Check whether the comparison holds throughout the remaining possibilities (for proportions, see Library.Reference §1.1.9). If several rates or shares are uncertain, keep their joint constraints, including that the shares sum to one.
* **Cyclic:** state the period and principal interval. Recover from the use whether the direction matters and whether complete turns count. For two readings in the same half-open principal interval and a forward move of less than one turn, subtract the start from the finish and add one period if the difference is negative. To measure a reverse move of less than one turn, exchange the readings and use the same calculation for its length. For shortest separation take the smaller of the forward distance and its complement to one period. The end readings alone leave any extra turns unknown.

**S5 — Define `CoordinatePolicy` (encodings without hidden cardinalization).**
First identify the relation the practitioner can establish in the work. Trace how the measurement represents it and how a program encodes that value. If distinct objects have the same reading, identify what the observation still lets you distinguish about them. Distinct identifiers alone cannot restore a distinction the measurement lost. To use their order, establish how they were assigned. When a numeric encoding or embedding is used for convenience or tooling, CHR MUST publish the following information.

* Which relations the encoding lets a user recover and under what changes (the invariants), such as order alone, ratios, neighbourhoods in a topology or the cyclic order across the end of a period.
* Which operations the user cannot justify with these codes.
* Which proof the user must supply to justify stronger claims about the scale and where to check it.

Use the codes only for operations justified by those relations. A claim to stronger measurement structure needs the proof specified by the governing MM‑CHR definitions.

**Can we still compare two groups on an ordinal scale?** Take two nonempty groups graded by the same rule on a finite, totally ordered scale. Suppose any common strictly increasing numerical coding is allowed. At each grade above the lowest, compare the fractions of each group reaching at least that grade. If A’s fraction is never smaller and is larger for at least one mark, A has the higher mean code under every allowed coding. This is first-order stochastic dominance. If all fractions agree, the distributions agree. If the leads change sides, the ranking by mean code depends on the coding.

**Why these counts suffice.** Give every graded item the lowest code to start with. At each step up, add the gap between successive codes to the running value for every item that reached that step. In the mean this contributes the gap times the fraction of items that reached it. Every gap is positive. This proves the first comparison. Where the leads change sides, keep the other gaps fixed and increase the gap at a mark favouring A until A leads overall. Do the same from the original coding at a mark favouring B. Both rankings are possible. With further restrictions on the gaps, use only the permitted changes. None of these comparisons measures the size of a quality difference. To report this ordinal comparison, give the fractions reaching the marks and the ordering they support. Here we varied hypothetical codes to find out whether the order can change. To report an actual score, establish a scoring rule with its own grounds (A.18 §4.2, E.17 CC-MVPK-4).

**S6 — Publish legality + guard surfaces (Guard Macros + LegalityMatrix).**
CHR publishes a `CHR.LegalityMatrix` and a `CHR.Guards` surface that downstream operators can reference.

Authors may give a guard macro a convenient name. Its definition MUST cite the governing rule for the check. The examples pair illustrative macro names with their governing sources:

* `CSLC_PROOF_REQUIRED(x)` (MM‑CHR legality governing definitions: `A.18/C.16`)
* `UNKNOWN_TRI_STATE(x)` (tri‑state semantics governed by `G.Core`)
* `UNIT_CHECK(x)` (MM‑CHR legality governing definitions)
* `RETURN_SET_FOR_PARTIAL_ORDERS()` follows CC‑GCORE‑SET‑1. For A.19.CPM, retain the returned set of relation or poset tokens. A frontier under C.18:4.4 requires applying dominance to the stated candidate domain. A G.5 selection has its own outcome.
* `METRIC_EDITION_REF(...)` (edition‑pin discipline governed by `G.Core`; metric semantics governed by `C.18`/`C.21` as applicable)

**S7 — Publish `AggregationSpecs` (typed, admissible, reproducible).**
CHR may publish typed aggregation/comparison specs whose admissibility follows from their declared scales, constraints and proof basis, for use by `G.4` and `G.5`. When deriving a characteristic of the whole from measurements of its parts, show that they concern compatible conditions and resolve overlap, justify any addition and identify the joint dependency or bound supporting the aggregate (G.0:4.5.1). A direct measurement of the whole can supply the characteristic on its own measurement basis. For any published spec:

* The legality regime is explicit (scale/unit/polarity constraints + required proof hooks).
* If a contributor folding policy (Γ‑fold) is used and not explicitly overridden, cite `DefaultId.GammaFoldForR_eff` through `G.Core.DefaultGoverningDefinitionIndex`; do not restate the default here.
* If method‑role declarations imply metric‑driven comparisons (e.g., QD roles), the relevant edition/policy pins are surfaced (wiring lives in an Extension; semantics governed by the referenced patterns).

**S8 — Publish, test, and evolve (UTS + RSCR readiness).**
Publish the CHR pack and associated Name Cards to UTS. Attach:

* RSCR tests that check legality and guard coverage and reject illegal ops,
* worked checks and any illustrative examples with recoverable source, proof or measurement grounds; G.6 paths when used or required,
* applicable currentness and refresh conditions, plus deprecations with lexical continuity.

The pack supplies tests, their worked checks, any illustrations and refresh conditions to the RSCR loop. `G.11` governs its orchestration.

#### G.3:4.4 - Interfaces (normative)

| Interface                           | Consumes                                          | Produces                                                         |
| ----------------------------------- | ------------------------------------------------- | ---------------------------------------------------------------- |
| **G.3-1 Charter_CHR** | exact declared CG-frame (the framing episteme), bearer or bearers identified as EntitiesOfConcern, scope and applicable windows, `ReferencePlane`, evidence basis, intended downstream use, and SoTA inputs (`G.2`) | `MeasurementCharter`, `KindMap` |
| **G.3-2 MintOrReuse_Terms** | candidate characteristic, scale, level, or coordinate expressions; their effective scheme, source-local sense, and intended CHR use; UTS registry | reused or minted ids and Name Cards where public ids are needed; exact `F.17` cell refs and `F.9` relation refs only when an actual relation between local meanings is required for the stated reuse and obtains |
| **G.3‑3 Define_Characteristic**     | `MeasurementCharter`, candidate semantics         | `CHR.Characteristic[]` (CharacteristicCards)                     |
| **G.3‑4 Define_ScaleLevel**         | CharacteristicCard + MM‑CHR rules                 | `CHR.Scale[]`, `CHR.Level[]`                                     |
| **G.3‑5 Define_CoordinatePolicy**   | Scale/Level + use‑case constraints                | `CHR.Coordinate[]` + legality annotations                        |
| **G.3‑6 Publish_GuardsAndLegality** | Scale/Level/Coordinate set                        | `CHR.Guards`, `CHR.LegalityMatrix`                               |
| **G.3‑7 Publish_AggregationSpecs**  | CHR set + legality hooks + (optional) metric refs | `CHR.AggregationSpecs` (+ proofs/refs + pins)                    |
| **G.3‑8 Publish_CHRPack**           | all CHR artefacts + tests, worked checks and any illustrations                | `CHR Pack@CG‑Frame` + UTS rows + RSCR tests                      |

#### G.3:4.5 - Extensions (pattern‑scoped; non‑core)

All blocks below are `GPatternExtension` modules (PatternScopeId-scoped; **not** new PatternIds). They store wiring only and cite governing patterns.

**GPatternExtension: SuiteBoundaryLinkage**

* **PatternScopeId:** `G.3:Ext.SuiteBoundaryLinkage`
* **GPatternExtensionId:** `SuiteBoundaryLinkage`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `A.19.CHR`
* **Uses:** `{A.19.CHR, A.15.2, A.15.3}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `CHRMechanismSuiteDescriptionRef.edition?` *(when the suite description is cited as a reproducibility baseline)*
  * `WorkPlanRef` and local baseline locator *(when a planned baseline binds CHR artefacts into WorkPlanning under `A.15.2`)*
  * `CHRMechanismSuiteSlotFillingsPlanItem` in that WorkPlan *(when the plan fills an independently declared operation argument or relation position under `A.15.3`; cite the governing declaration and member designator, and locate the filling row within the plan)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.BaselineBindingEdit, RSCRTriggerKindId.EditionPinChange}`
* **Notes (wiring-only):** `A.19.CHR` governs suite semantics and membership; `A.19.CHR:4.1.2` distinguishes ordinary planned baselines from typed filling.

**GPatternExtension: SoTAPackInputs**

* **PatternScopeId:** `G.3:Ext.SoTAPackInputs`
* **GPatternExtensionId:** `SoTAPackInputs`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `G.2`
* **Uses:** `{G.2}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `ClaimSheetId[]` / operator & object inventory refs (as cited inputs)
  * `SoTAPaletteDescriptionId?` (when palette/traces are cited; used to dock contested‑term inventory and (if present) lane tags/tolerances)
  * `BridgeMatrixId?` (when terms/constructs are imported across traditions)
  * `UTSRowId[]` drafts/aliases from synthesis
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.TokenizationOrNameChange, RSCRTriggerKindId.CrossingBundleEdit}`
* **Notes (wiring‑only):** SoTA pluralism inputs are governed by `G.2`; this module only specifies which synthesis artefacts are cited while authoring CHR. When CHR authoring relies on pack coverage, cite the same `CoverageJudgementRef` and HarvestPolicy basis, retaining the counted population and receiving question. CHR terms or cards do not redefine the counted family unit; lineage plurality remains a separate result.

**GPatternExtension: CGSpecPromotionWiring**

* **PatternScopeId:** `G.3:Ext.CGSpecPromotionWiring`
* **GPatternExtensionId:** `CGSpecPromotionWiring`
* **GPatternExtensionKind:** `InteropSpecific`
* **GoverningPatternId:** `G.0`
* **Uses:** `{G.0}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `CGSpecRef.edition` *(when a characteristic is promoted/linked into `CG‑Spec`)*
  * `CHR.Characteristic.id` pointers included in `CG‑Spec.Characteristics := [...]` *(no shadow ids; CG‑Spec stores pointers, see `G.0`)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.LegalitySurfaceEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange}`
* **Notes (wiring‑only):** `G.0` governs promotion semantics and the legality gate; CHR only pins and cites.

**GPatternExtension: MMCHRLegalityWiring**

* **PatternScopeId:** `G.3:Ext.MMCHRLegalityWiring`
* **GPatternExtensionId:** `MMCHRLegalityWiring`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `A.18`
* **Uses:** `{A.17, A.18, C.16}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * CSLC legality proof anchors/carriers (ids/refs as defined by MM‑CHR governing definitions; cite `A.18/C.16`)
  * Unit coherence references (where units exist)
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.LegalitySurfaceEdit, RSCRTriggerKindId.ReferencePlaneEdit}`
* **Notes (wiring‑only):** This module wires CHR artefacts to MM‑CHR legality proof obligations; legality semantics are governed by the referenced patterns.

**GPatternExtension: DecayWiring**

* **PatternScopeId:** `G.3:Ext.DecayWiring`
* **GPatternExtensionId:** `DecayWiring`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `B.3.4` *(freshness/decay semantics)*
* **Uses:** `{B.3.4, G.6}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * the currentness claim and receiving use, with any applicable `FreshnessWindowDeclRef` or equivalent window pin
  * `DecayPolicyIdRef?` *(policy-bound; if decay model is referenced by id)*
  * references to affected sources, carriers and any worked examples used to show drift. Include `PathSliceId[]` when G.6 paths are used or required.
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.BaselineBindingEdit}`
* **Notes (wiring-only):** Cite the B.3.4 currentness basis and any window/model actually used. A change in relied-on conditions or support can trigger refresh without assigning an expiry time or half-life.

**GPatternExtension: QD_OEE_Wiring**

* **PatternScopeId:** `G.3:Ext.QD_OEE_Wiring`
* **GPatternExtensionId:** `QD_OEE_Wiring`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.18`
* **Uses:** `{C.18, C.19}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum):**

  * `DescriptorMapRef.edition` *(if any Characteristic declares descriptor roles)*
  * `DistanceDefRef.edition` *(if any Characteristic declares distance roles)*
  * `DHCMethodRef.edition?` *(when a C.21 discipline-health measurement definition is actually used; a Q / QD-score role alone does not select it)*
  * `InsertionPolicyRef?` *(when archive insertion semantics are declared for reproducibility)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* **Notes (wiring‑only):** QD/OEE semantics are governed by `C.18 and C.19`. CHR only surfaces method‑role declarations
  (via `RoleDecls` or the interop alias `QD.Role`) and the edition/policy pins required for reproducible archive/front interpretation.

### G.3:5 - Archetypal Grounding

**AG‑1 — ML fairness auditing.** To compare deployed classifiers, first distinguish the fairness characteristic to be measured from the audit observations and from the later decision about an acceptable gap.
*System:* deployed classifiers evaluated across cohorts in a CG‑Frame that makes abstention or deferral explicit.
*CHR authoring:* For two groups define which binary decision is observed and how deferrals count. For `DemographicParityGap` take the absolute difference in positive decision rates. For `EqualizedOddsGap` here compare those rates within each binary reference class and take the larger absolute difference. Even equal class-specific rates can yield different overall rates when the mix of classes differs across groups and the positive rates differ between classes. Publish both definitions with:

* explicit ReferencePlane, with deployment population and sampling regime recorded separately as scope and protocol conditions,
* `ObservableOf` (audit protocol + uncertainty model + window),
* the common scale of absolute differences in proportions (zero for equality of the compared rates, at most one, multiply by 100 for percentage points),
* separate treatment of small groups (uncertainty), empty cells (rate undefined) and unreliable reference labels (assess misclassification),
* legality surfaces and guard surfaces that forbid illicit cohort mixing and require explicit proof hooks for aggregation across cohorts.

*Downstream:* CAL acceptance sets thresholds and failure behavior. A classifier can defer a decision in the measured population. Independently, a G.5 selector may return a set or abstain from selecting classifiers when the evidence is inadequate. Keep eligibility and the returned set distinct under `G.Core`.

**AG‑2 — Clinical diagnostics.**

An analyst wants to compare the observed sensitivity in two evaluation cohorts that use the same reference classification and inclusion rule. In cohort A, the system flagged 45 of the 50 reference-positive cases. The report for B says it flagged 30 reference-positive cases and omits the total number of reference-positive cases. The analyst can report A's observed sensitivity as 90% and B's count as 30. For B’s reference-positive total `n ≥ 30`, `30/n > 45/50` exactly when `n < 33⅓`. B leads up to 33, A from 34 on. A bound that puts B on either side of that split settles the ranking. For specificity the comparison uses the reference-negative cases.
*System:* diagnostic pipelines compared in a CG‑Frame as datasets and protocols evolve.
*CHR authoring:* publish `Sensitivity` and `Specificity` as ratio‑scale, dimensionless Characteristics on `[0,1]`, with:

* explicit `ObservableOf` (trial protocol, inclusion criteria, uncertainty model),
* freshness/decay expectations for the stated use,
* legality surfaces that forbid averaging incompatible ordinal labels (e.g., severity grades) and require explicit unit/exposure constraints for any derived rate.

*Downstream:* CAL acceptance governs thresholds and guard-bands; source/proof/measurement references, including G.6 paths when used, identify the basis to reconsider after a relevant change.

**AG‑3 — Quality‑Diversity / Illumination (MAP-Elites/CMA-ME lineage).**

A composer asks whether an archive offers both sparse and dense rhythms **per beat**, regardless of playback speed. Suppose two phrases each have two note onsets per beat. At 60 and 120 beats per minute they give 120 and 240 onsets per minute respectively. A descriptor that bins by onsets per minute could put them in different cells even though they have identical density for the composer's purpose. The phrases agree on this coordinate. Other descriptors can put them in different archive cells. An editor can use the onset rate to estimate how many cuts a minute might allow. To synchronize them, recover the event times.
*System:* a quality-diversity search system supplies an archive or front. In the CG-Frame, that set is the source for a declared set-result outcome under `G.5`.
*CHR authoring:* declare which Characteristics play Q/D/QD‑score roles and pin the metric definitions (descriptor map, distance definition, method editions) so others can apply the same measurements and identify edition changes that call for refresh. To reconstruct the archive itself, recover its contents or enough to derive them under the retention policy, including the competing variants and any consequential order or tie choices (C.18 §§4.1, 4.3). CHR does not scalarize partial orders; set‑return semantics are pinned through `G.Core`.

**AG‑4 — Library requests.** A reader waits from placing a request until the book is ready. Two staff members can prepare the book and arrange access at the same time. Starting both preparations together can shorten the wait while using the same staff hours. Changing minutes to seconds leaves the unit of observation unchanged. For a report on all requests placed this month, include requests still waiting at the end of the month. The time already spent waiting gives a lower bound on the eventual wait if the request is fulfilled.

**AG‑5 — Grading two batches.** Inspectors have rated one item poor and one good in A, both fair in B. Half of A and all of B reach fair or better. Half of A and none of B reach good. To favour A by mean code, make the upper gap larger. With codes 1, 2, 4 the means are 2.5 and 2. With codes 1, 3, 4 the means are 2.5 and 3. If A’s poor item had instead earned fair, A would tie at the first mark and lead at the second under the same grading rule. Now A would lead under every increasing coding (§4.3 S5). If the purchaser accepts a batch only when every item reaches at least fair, check the lowest grade in each batch.

### G.3:6 - Bias‑Annotation

CHR authoring is where many biases become “baked in” as measurement choices. Typical risks:

* **Proxy bias:** a convenient observation can depend on several participants’ contributions. Establish how the observable bears on the stated property of this bearer in these conditions. A shorter time to prepare a book may support a claim about the service after it acquired a faster scanner. To establish a gain in the operator’s skill, compare the operator’s own work under comparable support. To attribute a change in service time to that gain, establish how the changed operation affected completion of the service. If scanning still determines the completion time, quicker sorting can improve the operator’s performance without shortening the service. Retain `ObservableOf`, the `ReferencePlane` and examples that make the measurement interpretable.
* **Population and protocol shift:** a change in sampling or protocol can alter the interpretation or applicability of a reported value, or the characteristic’s meaning when that procedure is part of its definition. Retain the population, protocol edition and use conditions, including any applicable validity or freshness window. Reconsider dependent claims when those conditions change. Use the corresponding RSCR trigger for a freshness/decay event or a change to the supporting evidence.
* **Ordinal misuse bias:** ordinal ratings treated as interval/ratio by convenience. Mitigation: publish scale type + admissible transforms; legality matrix + guard macros; reject coordinate upgrades without proof hooks.
* **Cross-tradition meaning bias:** an imported expression erases its source-local meaning or makes a changed bearer, scope, window, reference plane, evidence basis, or intended use disappear. Mitigation: name those values, cite exact `F.17` cells and an `F.9` relation only when it obtains, and keep any downstream bounded-use claim explicit under `C.2.1` and `F.9`, with evidence-bearing reliance governed by `A.10` and any applicable `B.3` assurance requirement. Retain any mapping limitation and any justified penalty under the applicable `G.Core` rule.
* **Metric gaming bias (QD and evaluation):** changing descriptors/distances changes what “diverse” means. Mitigation: edition‑pin metric definitions and make role declarations explicit (wiring via `C.18 and C.19`).

### G.3:7 - Conformance Checklist (normative)

| ConformanceId     | Statement                                                                                                                                                                                                                             |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **CC‑G3‑CoreRef** | `G.3` is conformant only if the applicable `G.Core` obligations declared in `G.3:4.1` are satisfied (effective expansion of profiles/sets + deltas; explicit pins; typed RSCR triggers; defaults with one governing definition).                       |
| CC‑G3‑01          | `CHR Pack@CG‑Frame` is published as a notation‑independent kit payload with the minimum exported objects listed in `G.3:4.2`.                                                                                                         |
| CC-G3-02 | Every `CHR.Characteristic` names its exact characteristic and scale editions, its bearer as the `entityOfConcern`, claim scope and applicable slices, any applicable qualification and evaluation windows, `ReferencePlane`, method or model edition when it affects interpretation, evidence refs, intended downstream use, and a filled `ObservableOf` field (instrument or determination protocol, uncertainty treatment when it affects interpretation or use, and any temporal basis consumed by the definition or receiving use). |
| CC‑G3‑03          | Every `CHR.Characteristic` declares its `ScaleRef`, `Polarity`, and `UnitSet` (or an explicit “unitless” declaration), plus bounds/zero semantics where applicable.                                                                   |
| CC‑G3‑04          | Missingness is typed in the CHR artefacts such that downstream tri‑state handling is possible without silent coercion. *(Tri‑state semantics are governed by `G.Core`; the typing obligation is CHR‑local.)*                              |
| CC‑G3‑05 | `CHR.Scale` and `CHR.Level` artefacts specify the scale type and admissible transforms. Justify each operation on the subject and check that conclusions survive allowed recoding. |
| CC‑G3‑06          | Any published `CHR.Coordinate` includes a `CoordinatePolicy` that states which comparisons or other relations users can recover, what changes leave them intact and which operations the encoding alone cannot justify (§4.3 S5).                                               |
| CC‑G3‑07          | `CHR.LegalityMatrix` and `CHR.Guards` exist and are referenced by downstream operator authoring; semantics are governed by cited definitions (MM‑CHR and `G.Core`), not duplicated locally.                                                        |
| CC‑G3‑08          | `CHR.AggregationSpecs` are typed and legality-constrained, with grounds for combining contributions and accounting for overlap. Where Γ‑fold is required and no explicit override is pinned, cite `DefaultId.GammaFoldForR_eff` through `G.Core.DefaultGoverningDefinitionIndex`. |
| CC‑G3‑09          | If any characteristic is intended for promotion into `CG‑Spec`, the linkage is explicit and edition‑pinned (no shadow ids). *(Governing definition: `G.0`; wiring via `G.3:Ext.CGSpecPromotionWiring`.)*                                             |
| CC‑G3‑10          | UTS Name Cards exist for public ids minted or evolved by the CHR pack (designations under F.17/F.18 plus public-id continuity notes). *(Delegation target: `CC‑GCORE‑UTS‑1` via `CC‑G3‑CoreRef`.)*                                                                      |
| CC‑G3‑11 | Worked checks, illustrative examples and RSCR tests retain their source, proof or measurement basis, with G.6 path citations when used or required. Use tests to cover illegal-operation refusal, unit and scale constraints, polarity invariants and coordinate non-entitlements. Use a worked example where readers need help recognising which check applies. One passage can serve both purposes. |
| CC‑G3‑12          | Thresholds/guard‑bands are not embedded in CHR artefacts; they remain governed by CAL acceptance clauses (`G.4`).                                                                                                                        |
| CC‑G3‑13          | When method‑role declarations are present (via `RoleDecls` and/or `QD.Role` alias), each declaration is **docked** to its governing pattern via a corresponding `G.3:Ext.*` module, and the edition and policy pins required by the governing pattern are surfaced to make downstream interpretation reproducible. *(QD/OEE governing patterns: `C.18` and `C.19`; wiring via `G.3:Ext.QD_OEE_Wiring`.)* |
| CC‑G3‑14 | **Evidence wired.** Each `CHR.Characteristic` cites the grounds of its legality and guard claims through A.10 source/carrier references, or G.6 paths when shared path citation or a receiving contract requires them. The chosen representation preserves the actual claim and support relations. |
| CC‑G3‑15 | The archetypal grounding shows how a reader can derive a characteristic for its intended use, establish its lawful operations and leave acceptance thresholds to CAL. Cover materially different cases where an inference or choice changes. State the derivation and its range in the method so that readers can use it without the examples. |
| CC‑G3‑16 | If `EvidenceLanes` are used, declare their tags with the selected regime’s definitions and pin any lane-dependent tolerances/proof requirements. Cross-lane comparison or aggregation requires both a governing policy that permits the use (typically `G.4`) and grounds for the operation on these measurements. Cite both, with G.6 paths when used or required. |
| CC‑G3‑17          | When CHR outputs are bound into a planned baseline, identify the `A.15.2` WorkPlan and its local baseline locator. If the plan fills an independently declared operation argument or relation position under `A.15.3`, also use `CHRMechanismSuiteSlotFillingsPlanItem` with its governing declaration reference, member designator and plan-local filling-row locator, as governed by `A.19.CHR:4.1.2` (wiring via `G.3:Ext.SuiteBoundaryLinkage`). |
| CC‑G3‑18 | **Use-qualified currentness.** A claim whose receiving use depends on currentness retains its B.3.4 basis and any applicable validity window or decay policy. Named models/policies are pinned through `G.3:Ext.DecayWiring`. Changes to relied-on windows, policies or other support conditions participate in RSCR under `G.3:4.1`. |

### G.3:8 - Common Anti‑Patterns and How to Avoid Them

* **Hidden cardinalization.** Use the ordering rule to find which grade is higher, whether they tie or whether they are incomparable. Publish that rule in the coordinate policy and rule out arithmetic that would require knowing how far apart the grades are. For comparisons justified by the order alone see §4.3 S5.
* **Unit laundering.** Don’t add or average quantities with incompatible units; do force explicit unit discipline and legality checks via MM‑CHR governing definitions.
* **Polarity drift.** Don’t rely on “higher is better” implicitly; do publish polarity explicitly and make downstream use auditable.
* **Threshold leakage into CHR.** Don’t embed policy cut‑offs in CHR; do keep thresholds in CAL acceptance artefacts.
* **Unpinned semantics.** Don’t cite “the metric” or “the distance” without edition pins; do require edition‑pinned references when semantics affect interpretation.
* **Unscoped reuse.** Don’t reuse a characteristic or scale beyond its defining source and use on token continuity alone. Name the exact editions, bearer, scope and applicable window, reference plane, evidence, and intended downstream use; cite `F.9` only when an actual relation between the named local senses is needed and obtains.

### G.3:9 - Consequences

* **Legality becomes checkable.** Downstream patterns can reject illegal operations and rely on explicit legality surfaces rather than implicit conventions.
* **Comparability without semantic flattening.** Plural traditions remain representable because CHR preserves local meaning while making lawful relations explicit.
* **Reproducible downstream behavior.** Edition and policy references let a reviewer check which rules changed. To explain a changed result, check the inputs and the work that used those rules as well.
* **Authoring overhead.** The pattern shifts effort to up‑front authoring: explicit cards, pins, and tests are non‑optional when CHR becomes a public kit surface.

### G.3:10 - Rationale

CHR authoring states which measurements and operations downstream reasoning may use. By making scale/unit/polarity explicit, publishing legality and guard surfaces, and requiring provenance pins, CHR authoring prevents downstream mechanisms from silently inventing their own legality assumptions.

Using shared rules from `G.Core` keeps tri-state guards, penalty routing, set-return semantics and RSCR trigger kinds consistent across Part G. Its default index points to the pattern that defines each default. CHR defines the frame’s measurement kit.

### G.3:11 - SoTA‑Echoing

[Larroulet Philippi, §2](https://doi.org/10.1086/714873) gives the dominance criterion for comparing means under every increasing recoding. S5 derives it for a finite scale. A narrower family of conversions can support other comparisons. Establish the additional restriction from the measurement before relying on it.

The pattern connects these evaluation practices to measurement authoring:

* treating abstention/defer and set‑valued outcomes as first‑class design objects (as in selective prediction and set-valued reporting),
* keeping multiobjective and archive‑based reasoning set‑returning rather than silently scalarizing (as in QD/illumination and open-ended evaluation),
* making evaluation semantics reproducible through explicit edition/policy pinning so users can recover how a reported metric was evaluated,
* modularizing method‑family specifics (QD/OEE, explore‑exploit) via explicit wiring and governing-definition assignment rather than embedding method semantics into universal measurement admissibility.

### G.3:12 - Relations

**Builds on:** `G.Core`, `G.0` for comparison rules, `G.1` when building a generator kit, `G.2`, `G.6` when EvidenceGraph/Path citation is used or required, `A.19.CHR`, `A.15.2` (WorkPlan baselines), `A.15.3` (planned fillings of independently declared positions), `A.17–A.18/C.16` (MM-CHR), `F.0.1` (source-local meaning), `F.1` (source selection), `F.9` (actual relations between local-sense cells), `F.17` (scheme-sense cells), `F.18` (naming settlement), `C.2.1` (bounded-use claims), `B.3` / `B.3.4`, `A.10`, `E.10`, `E.5.1–E.5.3`.
**Uses (via Extensions):** `G.0` (promotion/linkage to `CG‑Spec`), optional `C.18 and C.19` (QD/OEE wiring).
**Publishes to:** `G.4` (typed measurements, their permissible operations, any published aggregation or comparison specs, guard macros and applicable freshness pins), `G.5` (role declarations and pins for reproducibility), `UTS` (Name Cards and public-id continuity notes), RSCR tests and hooks.
**Constrains:** any CAL/LOG/selector usage that consumes CHR (must treat CHR artefacts as typed/legal surfaces, not as prose hints).

### G.3:End
