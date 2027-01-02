## G.1 - Author a Reusable CG-Frame Generator and Selector Kit

> **Status:** Stable

**Purpose.** Prepare a reusable kit for generating candidates and specifying how to select or return them. Its six linked cards let another user recover the task, the sources of candidates, the selection basis and the result to hand over.
**Normativity.** normative, except sections explicitly marked *informative*
**Stage.** *design‑time* authoring of a generator‑kit with a *run‑time* execution façade (policy‑governed; edition‑aware)
**Primary output.** Publish the six cards `M1…M6` as a reusable CG‑Frame kit. The versioned **kit manifest**, identified by `CGKitId`, binds all six by their card ids.
**Primary hooks.** see **§12 Relations** (notably `G.Core`, `G.0`, `G.2`, `G.5`, `G.10`, `G.11`)
**Working model.** Try the work once from a request a user could receive. Trace where each candidate comes from, what would let the user include or exclude it and what they could return. Explain how the same kit answers the selection question across the jobs it promises to cover (§4.2). Show a run where it helps readers see the connection between the rules and the result. Identify a proposed example as such when there has been no run. Use a formal check when the decision, risk or terms of the order require it (E.8).


**Start here when.** You are authoring a reusable generator, selector, or set-result scaffold rather than a one-off plan, one-off comparison, or tool-specific method recipe. For a single declaration of agreed members, use G.5:4.4b directly.


**Neighboring FPF patterns.** Use `G.2` to gather candidates and `E.8 §11` to establish which solutions are currently undominated for the intended use. Use `G.5` for governed set-return selection, `G.10` for shipping surfaces, `G.11` for refresh wiring, and `F.17` when the result must also land on a human-facing UTS surface.

**Use another pattern when.** For a one-off governed comparison, use `A.19.CPM` to compare an admitted profile pair under an explicit comparator, with `G.0` for comparison legality; use `G.5` for a shortlist. For project alignment, use `A.15`. When authoring a kit, establish which declarations and results each card needs from the others before choosing tools to implement it.

### G.1:1 - Problem frame

You are authoring a **CG‑Frame** and want a **repeatable scaffold** that connects:

* a declared **scope anchor** (`CG‑FrameContext`, `entityOfConcern`, governing spec refs),
* a **local harvest** (`SoTA_Set` in G.2, with scope and provenance, distinct from a judgement about the current front under E.8 §11),
* a **variant pool** (candidate ideas / decision options / method variants),
* a **selector or declaration result** in the form the recipient needs, such as a shortlist or a set agreed for joint use,
* **publication‑ready bindings** into Part‑F artefacts (UTS rows, Name Cards, RSCR tests, worked examples),
* and **refresh readiness** (telemetry hooks + RSCR wiring).

A later user must be able to follow a given selection from its source material and candidates to the applicable rules and the result that was issued. The kit, called a *chassis* below, records the connections among its six cards. The methods and the content of each card come from their governing patterns.

* harvesting semantics are governed by `G.2`,
* selection/dispatch semantics are governed by `G.5`,
* CHR/CAL payload semantics are governed by `G.3` / `G.4`,
* shipping semantics are governed by `G.10`,
* `G.11` governs refresh orchestration.

### G.1:2 - Problem

If the kit leaves these connections implicit, the recipient may have no grounds for one of the following decisions:

* **Unscoped SoTA inputs.** A reader cannot reconstruct which sources belong to the local set.
* **Generation is ad‑hoc**: variant candidates are emitted without a stable trace of why/when/how.
* **Selection is opaque**: eligibility/acceptance and assurance are not pinned to explicit surfaces.
* **Outputs are hard to reuse.** The kit lacks the bindings needed to hand them on to UTS, RoleDescription, Concept‑Sets or RSCR.
* **No kit‑level snapshot**: without a versioned manifest, a later user cannot reliably identify the combination of cards used for the selection.
* **Refresh is unplanned**: there is no canonical wiring from edits/telemetry/decay to RSCR causes along the P2W path.

### G.1:3 - Forces

* **Breadth vs. precision:** harvest wide enough to avoid local dogma, but keep the artefact actionable.
* **Generativity vs. assurance:** encourage novelty while keeping evidence, legality, and trust inspectable.
* **Local meaning vs. portability:** keep meaning local by default; crossing must be explicit and auditable.
* **Expressiveness vs. parsimony:** resist inventing new types/slots; prefer reuse and explicit wiring.
* **Stability vs. evolution:** keep stable IDs and pins while allowing SoTA, policies, and editions to evolve.
* **Didactic clarity vs. normative minimalism:** authors need a concrete scaffold, but universal invariants must not be duplicated outside `G.Core`.

### G.1:4 - Solution

#### G.1:4.1 - G.Core linkage (normative)

```
// Canonical form: see G.Core (Nil‑elision + Expansion rule for profiles/sets/pin‑sets).
GCoreLinkageManifest := ⟨
  CoreConformanceProfileIds := {
    GCoreConformanceProfileId.PartG.AuthoringBase,
    GCoreConformanceProfileId.PartG.TriStateGuard,
    GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted,
    GCoreConformanceProfileId.PartG.ShippingBoundary
  },

  CorePinSetIds := {
    GCorePinSetId.PartG.AuthoringMinimal,
    GCorePinSetId.PartG.CrossingVisibilityPins
  },

  // Prefer sets; use deltas for pattern‑specific additions.
  RSCRTriggerSetIds := { GCoreTriggerSetId.SoTAHarvestSynthesis },
  RSCRTriggerKindIds := { RSCRTriggerKindId.BaselineBindingEdit },

  // Kit identifiers governed by this pattern (the “six cards”).
  CorePinsRequired := {
    SoTAPaletteDescriptionId,
    SoTA_SetId,
    VariantPoolId,
    ShortlistId?,                        // only for a separately identified shortlist
    CGFrameLibraryId,
    RefreshReadinessCardId,
    CGKitId,

    // Local pointer-map surface for vocabulary + observables-to-CHR anchoring.
    // (May cite `G.0:CG‑Spec.ReferenceMap`; do not duplicate semantics.)
    ReferenceMap,

    // M6 identifies the regression tests (§4.2.6, CC‑G1‑07). Repeat the ids here only if needed.
    RSCRTestId[]?,

    // For a planned baseline, identify the A.15.2 WorkPlan and local locator; add declaration ref, member designator and plan-local filling-row locator when A.15.3 applies.
    WorkPlanRef[]?
  },

  // Consumed defaults (each default cites the governing definition listed in `G.Core.DefaultGoverningDefinitionIndex`).
  DefaultsConsumed := {
    DefaultId.GammaFoldForR_eff,   // governing definition: CC‑G5.4
    DefaultId.PortfolioMode,       // governing definition: CC-G5.23
    DefaultId.DominanceRegime      // governing definition: CC‑G5.28
  }
⟩
```

**Citation rule (normative):** `CC‑GCORE‑*`, `RSCRTriggerKindId.*`, and `DefaultId.*` semantics are governed by their canonical definitions: primarily `G.Core`, and for the defaults above the definitions listed in `G.Core.DefaultGoverningDefinitionIndex`. `G.1` MUST NOT restate or redefine those semantics.

#### G.1:4.2 - Six‑module generator chassis (normative)

**Core artefact:** `CGFrameReadyGeneratorKit := ⟨M1, M2, M3, M4, M5, M6⟩`, where each `Mi` is a **card** with an explicit I/O surface and stable identifiers.
`CGKitId` identifies the versioned **kit manifest** (`CG‑Kit@CG‑Frame`) that lists the six card ids and the minimal wiring pins needed to treat the chassis as a reusable unit (this is **not** a shipping pack; shipping remains governed by `G.10`).

Start with the result users must obtain on successive uses. For a shortlist, work back to what makes a candidate eligible, which source, transformation or generator can supply each needed alternative, and which source claims establish those properties. If the receiving work is only to declare agreed members, use G.5:4.4b to trace their inclusion to the agreement. An agreement can supply the members without generating or shortlisting candidates. In a reusable kit, describe separately any future choice its users will actually make. To find what the kit can fix across jobs, take an input to the inclusion rule, selection or comparison and vary it within the agreed scope. Try a change that could reverse a verdict or undermine its grounds. Repeat for inputs that can change together. Trace each consequential difference to the source that could establish it. A rule or bound for the whole range can let you dispense with a local observation. Identify what has to be supplied afresh and any choice left to the user. Group the jobs by what that user can tell when they must commit. In each group, compare what would qualify on each job. If one alternative suffices, look for one they may use in all those jobs. If the kit must give the exact set, check for a difference in membership. Now go back to when candidates have to be prepared. Which requests can still arrive after that preparation? For a short complete inventory, list for each group the candidates that work throughout it. Use what the selector will be able to distinguish at that later choice. If preparing a different pool can change what the selector learns or what still qualifies, work out the groups and lists for each proposed preparation. To supply one answer when only the prepared pool is available, prepare a pool containing at least one candidate from every such list. A missed list leaves the selector without an answer. If the selector can identify the right list and find a prepared member in time, that member works for the group. If the selections are linked, check that one permitted selection rule can supply a suitable member in every group. To leave the selector every eligible choice, prepare every option due on any request still possible. At the later choice, can the selector tell for each option whether it is eligible? If two jobs still look alike but differ on this point, having the option ready cannot by itself supply that distinction. In either case, check that the same generation plan can supply the pool in time and that preparing it leaves the promised options usable. Where a distinction is needed, show who can obtain it in time, which card carries it and how it affects selection. If it cannot be made, state what the kit can still deliver. When the intended result depends on a combination, identify the candidate at that scale and the conditions under which its parts can work together. Constituents that qualify separately can still form an ineligible combination.

The chassis inventories the cards and their connections so readers can view them together. The specifications it cites define CN, CG, CHR, CAL and selection semantics.

**What M4 records.** A kit can describe this card before anyone selects candidates. M4 carries the outcome of `G.5` under its own kind. For G.5-3 selection, identify the grounded method or generator rows behind the candidates. Other proposals can enter a pool without qualifying for that operation. Distinguish a returned set, a handoff, abstention and a justified escalation (G.5 §4.4b). When the recipient needs a declaration of members already agreed for joint use, retain the `JointUseSet` designation and its inclusion basis.

Give the M4 card a stable identity in the kit. Add `ShortlistId` when a delivered shortlist needs its own identity. Preserve the rationale and the audit references required for the receiving use (`SCRId` for a G.5 audit, `DRRId` or `PathId/PathSliceId` when applicable). Add assurance records for a named assurance claim. When reproducibility depends on a front or an archive, retain the applicable ε-front parameters or archive snapshot (C.18) with the G.5 result. Cite any C.19 policy it relies on. Section G.1:4.2.4 describes the shortlist branch.



##### G.1:4.2.1 - M1 — CG‑FrameContext Card (scope anchor)


**Governs (kit surface):**

* `CG‑FrameContext` and its **binding pins**:

  * `entityOfConcern`, the entity or targets judged, with the `GroundingHolon` and `ReferencePlane` required by the frame (`PartG.AuthoringMinimal`); a test site can ground claims about different targets.
  * `CNSpecRef.edition`, `CGSpecRef.edition` *(pin set: `PartG.AuthoringMinimal`)*
  * `ReferenceMap` *(cite `G.0:CG‑Spec.ReferenceMap`; do not duplicate semantics)*
  * any declared crossing/policy pins *(pin set: `PartG.CrossingVisibilityPins`)*

**Purpose:** give every downstream card the same scope anchor. If the receiving criteria or comparison basis are not yet established, obtain them through `G.0:4.5.1` before binding M1; reuse an adequate existing frame.

**Notes:** any spec-legality content is **cited** via `A.19.CN (CN‑Spec)` and `G.0 (CG‑Spec)` (delegation target: `CC‑GCORE‑CN‑CG‑1` via `CC‑G1‑CoreRef`); this card does not introduce a local “mini‑spec”.



##### G.1:4.2.2 - M2 — SoTA_Set@CG‑Frame (harvester output card)


**Governs (kit surface):**

* `SoTAPaletteDescriptionId` and `SoTA_SetId` bound to `CG‑FrameContext`
* explicit provenance anchors for the set (via `A.10`), and any published UTS stubs/rows when applicable

**Governing pattern.** `G.2` defines the harvesting discipline and the SoTA-pack payload.
M2 binds the harvested set to the chassis. When a use relies on coverage, cite G.2's `CoverageJudgementRef` with its HarvestPolicy basis, counted units and receiving question. M2 supplies no alternative family count.



##### G.1:4.2.3 - M3 — VariantPool (candidate inventory + emitter trace)

**Where could a first candidate come from?** Choose a task the kit must cover. Work back from a required result to an operation that would supply it. Look in the accounts from M2 for a practice that already supplies this or part of it. Trace the proposed way forward through the local conditions of use. If a step is missing, look for another contributor or change where the work passes from one participant to the next (C.38 §4.1). For a missing operation use C.39.INV §4.1. Try the whole proposal on the original task and any earlier uses the change could disrupt. Check the terms still in force. Describe the way of generating candidates separately from the inventory below (§4.4).

**What if all the proposals fail for the same reason?** Take a use the kit must serve. Where would the work first stop without the rejected means? [Look for another source of the effect needed there](../09-part-c---kernel-extension-specifications/128-c-40-nu---search-neighboring-uses-and-means.md#c40nu42---search-from-more-than-one-direction-when-it-can-change-the-answer). Can the user capture it where an earlier step already produces it? Could [one action serve across all the situations](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need) that the blocked step was meant to distinguish? Check whether the distinction itself is owed. Check the alternative together with the rest of the work. For repeated use, show how the kit can supply such an option and how the user can recognise when it applies. One option can cover several requests that the user cannot tell apart in time. A promise to return every eligible option requires recovering the differences in membership too.


**Governs (kit surface):**

* `VariantPoolId` bound to `CG‑FrameContext`
* source, applicable edition and grounds for including each candidate in the pool. For a candidate generated for this pool, also retain the actual emitter, `EmitterPolicyRef` and applicable method or generator references. To replay a selection retain the exact pool or enough to regenerate it, including inputs, consequential ordering and random choices. Recover the selection rule and its other inputs separately (§4.4.2). For an imported proposal, distinguish its origin, where known, from the work of selecting it for this pool. Attribute a choice to a particular participant on evidence of that participant’s contribution.
* optional, per‑candidate **assurance preview pointers** (e.g., `PathSliceId?` and/or `SCRId?` when early assurance is recorded) and optional **QD/Open‑Ended scaffolding stubs** (only when introduced by explicit `GPatternExtension` blocks)

**Guardrails (via G.Core):**

* tri‑state eligibility handling, penalties routing, crossing visibility, and set‑return constraints are not defined here; they are enforced via `G.Core` conformance.

**Governing pattern for method payload:** method‑specific emitter semantics remain in their governing definitions, cited through `Extensions` (e.g., the relevant `C.17`, `C.18`, and `C.19` definitions).
The M3 core MUST remain a method‑agnostic inventory.




##### G.1:4.2.4 - M4 — Shortlist (selector output)

Use this branch of M4 when the recipient needs a shortlist. A completed selection may return an empty shortlist under its criteria. If an entry gate or another required condition blocks selection itself, report the grounds for abstention with no selection result. If authorized to narrow the task, check all grounds still needed for that use and retain the restriction (G.5 §4.2, S3). One or several candidates may also qualify. Pin `ShortlistId` when the delivered shortlist is independently identified. For another selector outcome or a declaration for joint use, use the M4 conditions in G.1:4.2.



##### G.1:4.2.5 - M5 — CG‑FrameLibrary (published bindings index)


**Governs (kit surface):**

* `CGFrameLibraryId` bound to `CG‑FrameContext`
* an index of referenced CG‑Frame artefacts ready for reuse:

  * CHR/CAL/LOG bundles (by their ids; semantics governed by `G.3`, `G.4`, `G.8`)
  * published identifiers (UTS rows, Name Cards) per Part‑F governing definitions
  * additional Part‑F binding surfaces (e.g., RoleDescription templates, Concept‑Set rows) by ids locating those surfaces under their governing definitions
  * RSCR test identifiers (e.g., from `F.15`) and worked examples (where applicable)

**Boundary:** M5 is a **kit/library surface**, not shipping. If a shipped pack is needed, governing-definition assignment is `G.10`.



##### G.1:4.2.6 - M6 — RefreshReadiness Card (telemetry hooks + wiring)


**Governs (kit surface):**

* `RefreshReadinessCardId` bound to `CGFrameLibraryId` (and thus to `CG‑FrameContext`)
* `CGKitId` identifies the versioned kit manifest that binds `M1…M6` into a single reusable unit. The manifest MUST enumerate the card ids and MAY cite deprecations or edition changes issued under the governing definitions.
* declared telemetry hooks (what signals are observed, with what pins)
* the changes to watch and the checks they could reopen. Start from a rule, finding or input a selection, generation step or declaration could depend on. Include what might have kept a candidate out of the pool. Try a revision that could alter the result or its grounds. Trace it to the affected uses. Record the corresponding `RSCRTriggerKindId` values under G.Core §4.3 with the minimum required payload pins. For a planned baseline, include the `A.15.2` WorkPlan reference and its local baseline locator; filling an independently declared position under `A.15.3` also requires the governing declaration reference, member designator and plan-local filling-row locator.

**Boundary:** orchestration semantics are governed by `G.11`.
M6 prepares *refresh‑readiness metadata* and wiring stubs; it does not define scheduling/priority heuristics.

#### G.1:4.3 - Minimal I/O surface (normative)

| Module | Consumes                                                                    | Produces                                                                               |
| ------ | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| M1     | CG‑Frame brief + `entityOfConcern` + `CNSpecRef/CGSpecRef` (edition‑pinned) | `CG‑FrameContext` + context pins                                                       |
| M2     | discovery inputs + inclusion criteria *(via G.2)*                           | `SoTA_SetId` (+ provenance anchors; optional UTS stubs/rows)                           |
| M3 | `SoTA_SetId`, local constraints, sources of imported candidates and generating methods, inputs and policy pins for generated candidates *(via Extensions)* | `VariantPoolId` with candidate provenance and, where applicable, method payload via Extensions |
| M4 | For selection, the grounded pool and other S3 inputs (§4.4.2). For a declaration, the established members and their inclusion basis | G.5 outcome in its own kind with the applicable references. Include `ShortlistId` for an identified shortlist. |
| M5 | References to reusable cards, applicable CHR/CAL/LOG bundles and UTS names. For a reported run, link the actual result | `CGFrameLibraryId` for the published bindings. |
| M6     | M1–M5 references, including the library id, telemetry hooks, applicable freshness and decay policies, and RSCR tests                 | `CGKitId` + `RefreshReadinessCardId` (wiring to `G.11`; no orchestration governance)    |

#### G.1:4.4 - Extensions (pattern‑scoped; non‑core)

All method/discipline/generator specifics MUST be expressed as `GPatternExtension` blocks.

> Guard: `G.1:Ext.*` are **PatternScopeId** values (internal, pattern‑scoped), not new patterns and not new `PatternId`.



##### G.1:4.4.1 - GPatternExtension — `G.1:Ext.HarvesterWiring`


**PatternScopeId:** `G.1:Ext.HarvesterWiring`
**GPatternExtensionId:** `HarvesterWiring`
**GPatternExtensionKind:** `GeneratorSpecific`
**GoverningPatternId:** `G.2`
**Uses:** `{G.2}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `SoTAPaletteDescriptionId`
* `SoTA_SetId`
* `CoverageJudgementRef` and its `HarvestPolicyRef` when coverage is consumed
* `ClaimSheetId[]` / `BridgeMatrixId` *(as referenced by the chosen G.2 pack form)*
* `CNSpecRef.edition`, `CGSpecRef.edition` *(required here by M1 under `GCorePinSetId.PartG.AuthoringMinimal`)*

**RSCRTriggerSetIds:** `{GCoreTriggerSetId.SoTAHarvestSynthesis}`
**Notes (wiring‑only).** `G.2` defines harvesting semantics, including living-review funnels, inclusion policy families and SoS indicator families.



##### G.1:4.4.2 - GPatternExtension — `G.1:Ext.ShortlistWiring`


**PatternScopeId:** `G.1:Ext.ShortlistWiring`
**GPatternExtensionId:** `ShortlistWiring`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `G.5`
**Uses:** `{G.5, G.4}`
**⊑/⊑⁺:** `∅`

**RequiredPins/EditionPins/PolicyPins (minimum):**

* `ShortlistId` for an identified shortlist. On abstention preserve the reason in the audit instead.
* `SCRId` for a G.5 audit. Include assurance only for a named assurance claim under B.3.
* `DRRId?` *(only when a decision‑rationale artefact is minted)*
* for `G.5-3 Select`, the exact `TaskSignatureRef`, candidate row refs and effective S3 inputs for replay (G.5 §4.2)
* for that selection with G.4 gates, the matching `TaskMapRef` and its clause references. For an already established set use `G.5-6` with its own inclusion basis.
* any explicit selector policy pins *(policy‑id/ref; defined by the governing pattern)* when not defaulted (the omitted default cites its governing definition through `G.Core.DefaultGoverningDefinitionIndex`)

**Notes (wiring‑only).** M4 binds its output to the `G.5` selector/dispatcher kernel.



##### G.1:4.4.3 - GPatternExtension — `G.1:Ext.CreativityCHR`


**PatternScopeId:** `G.1:Ext.CreativityCHR`
**GPatternExtensionId:** `CreativityCHR`
**GPatternExtensionKind:** `DisciplineSpecific`
**GoverningPatternId:** `C.17`
**Uses:** `{C.17, G.3}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `CHRPackId?` *(if creativity characteristics are published/typed)*
* edition/policy pins required by the chosen creativity characteristic set (governed by `C.17`)

**Notes (wiring‑only):** `G.1` only records which creativity characteristics are used for M3/M4 wiring; legality/typing lives in the CHR governing definitions.



##### G.1:4.4.4 - GPatternExtension — `G.1:Ext.NQD`


**PatternScopeId:** `G.1:Ext.NQD`
**GPatternExtensionId:** `NQD`
**GPatternExtensionKind:** `MethodSpecific`
**GoverningPatternId:** `C.18`
**Uses:** `{C.18, C.19}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `DescriptorMapRef.edition`
* `DistanceDefRef.edition`
* `InsertionPolicyRef` *(policy id / ref, as defined by the governing definition)*
* `TaskSignatureRef?` *(when QD is enabled via TaskSignature flags/traits rather than by an external switch)*
* `DHCMethodRef.edition?` *(when illumination/coverage summaries are pinned to a method)*
* `EmitterPolicyRef` *(policy‑id/ref; identifies the chosen emitter policy under its governing definition, e.g., `C.19` when E/E‑LOG is used)*

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`

**Notes (wiring only).** For quality-diversity search, use `C.18` for the generation account, archive and front and `C.19` for the live pool policy. Use the generator’s own method to produce variants. Recover the actual candidates and grounds for the shortlist. Repeating generation itself requires the operative inputs and choices, including any dependence on order.



##### G.1:4.4.5 - GPatternExtension — `G.1:Ext.OpenEndedFamilyWiring`


**PatternScopeId:** `G.1:Ext.OpenEndedFamilyWiring`
**GPatternExtensionId:** `OpenEndedFamilyWiring`
**GPatternExtensionKind:** `GeneratorSpecific`
**GoverningPatternId:** `G.2` *(family semantics are governed by SoTA cards; this block only wires pins; selector-side wiring is governed by `G.5`.)*
**Uses:** `{G.2, G.5, C.19, C.23}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `GeneratorFamilyId[]`, with exact `GeneratorFamilyRowRef[]` for G.5 selection
* `TransferRulesRef.edition` *(mandatory when Open‑Ended is enabled)*
* `EnvironmentValidityRegionRef?`
* `CoEvoCouplerRef[]?`
* `SoSLogBranchId[]?` *(when validity of generated tasks is gated by explicit branches)*

**RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`

**Notes (wiring‑only).** Open-ended selection concerns `{environment, method}` pairs. Bind each environment to the method actually supported there. Preserve the family rows (`G.5:Ext.OpenEndedFamilyWiring`).



##### G.1:4.4.6 - GPatternExtension — `G.1:Ext.RefreshWiring`


**PatternScopeId:** `G.1:Ext.RefreshWiring`
**GPatternExtensionId:** `RefreshWiring`
**GPatternExtensionKind:** `GeneratorSpecific`
**GoverningPatternId:** `G.11`
**Uses:** `{G.11}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `RefreshReadinessCardId`
* `RSCRTestId[]`
* canonical `RSCRTriggerKindId[]` to watch. For an actual event record the established causes and their scope and pins (G.Core §§4.2–4.3). Keep aliases as labels.

**RSCRTriggerSetIds:** `{GCoreTriggerSetId.RefreshOrchestration}`
**Notes (wiring‑only):** M6 declares readiness and wiring; orchestration semantics (queueing, prioritisation, cadence) are governed by `G.11`.



##### G.1:4.4.7 - GPatternExtension — `G.1:Ext.ShippingWiring`


**PatternScopeId:** `G.1:Ext.ShippingWiring`
**GPatternExtensionId:** `ShippingWiring`
**GPatternExtensionKind:** `GeneratorSpecific`
**GoverningPatternId:** `G.10`
**Uses:** `{G.10}`
**⊑/⊑⁺:** `∅`
**RequiredPins/EditionPins/PolicyPins (minimum):**

* `CGFrameLibraryId`
* `SoTAPaletteDescriptionId`, `SoTA_SetId`
* `CHRPackId?`, `CALPackId?`, `SoS‑LOGBundleId?`, `ParityReportId?` *(as present in the library index)*
* `EvidenceGraphId?`, `BridgeMatrixId?`, `BridgeCalibrationTableId?` *(when cited by the shipped artefacts)*
* `UTSRowId[]?` *(when any public ids are minted/published)*
* `WorkPlanRef[]?` with local baseline locators *(when a planned baseline is cited by the shipment surface under `A.15.2`)*; include the governing declaration reference, member designator and plan-local filling-row locator when `A.15.3` applies

**Notes (wiring‑only).** When shipping any of the kit’s artefacts, record the minimum wiring from the chassis/library index to `G.10` for that shipment.

### G.1:5 - Archetypal Grounding — Tell–Show–Show (informative)

Start with the work the kit must support on its next use. Try the same procedure on a different job. Check which rules still apply and which depend on local terms. Look for a change in the work that affects eligibility under an unchanged rule. That can reveal a fact the new user will have to supply. The six cards describe a reusable design. Reconstruct a particular decision from its actual inputs, candidates and selection. The manifest identifies the cards of the kit edition.

**Which procedures can be used to digitize these originals?** A consortium wants a kit for deciding which imaging procedures a collection may use. In the first job the sheets are robust, and both a feeder and contactless photography can capture every page by the deadline under the collection’s handling rules and other agreed terms. A second job differs only in the fragility of the originals. Under the applicable handling rule the feeder is forbidden on fragile sheets, while contactless photography remains admissible. The first job admits both procedures and the second only the contactless one. To list all eligible procedures the kit needs to distinguish these jobs. The custodian’s assessment can supply that distinction.

* **M1:** state the decision, the physical collection under consideration, the deadline and the local information the selection requires, including the relevant handling condition. Pin the comparison specifications and reference plane.
* **M2:** maintain the qualified handling rule and the sources that support each procedure’s claimed capabilities. Record the edition and applicability of each source in the SoTA set under `G.2`.
* **M3:** retain the procedures in the candidate pool with their provenance. When only the feeder is proposed for fragile sheets, look for what it contributes and another way to deliver it (C.40.NU). Follow one sheet through the feeder. Moving it past a sensor lets the sensor capture its surface. Try holding the sheet still and exposing its surface to the camera instead. This gives a candidate that avoids the feeding operation. Test it against the whole job. Record generator policy for generated candidates and inclusion grounds for imported ones. If QD is used, follow `G.1:Ext.NQD` for descriptor and distance editions.
* **M4:** where the answer depends on fragility, use the custodian’s assessment of these sheets or equivalent accepted evidence to check which procedures the handling rule permits. Apply that condition along with the other acceptance clauses from `G.4` and use the selection specified in `G.5`. A fragile collection excludes feeding under this rule. Photography works for either condition. Suppose these are the only two procedures in scope. To list all eligible procedures, find out whether feeding is allowed. For a request for just one workable procedure, the handling rule and the other findings already justify photography. The outcome for this job belongs with its decision.
* **M5:** index the reusable CHR/CAL/LOG and UTS contributions and the tests that depend on them.
* **M6:** if a procedure gains a qualified new capability, find jobs on which it had been ruled out for lacking that capability. Check also which earlier comparisons relied on its former performance. If the handling rule changes, trace it to uses that relied on it, including jobs no one could start under the old rule. Identify the causes under `G.Core` §4.3 and connect them to the reassessment in `G.11`.

**Which protocols meet this ward’s evidence rule?**

Suppose two protocols in the pool meet the other eligibility requirements. Only A has documented validation for the measure available on this ward. Under a rule requiring that evidence for review, shortlist A and retain B in the pool with its own validation record for a different measure. New validation or a transfer accepted under the rule can reopen eligibility without generating a new protocol. Track that trigger in M6. Match the new evidence to the proposal and edition in M3 (§4.2.3), retain its source and any generator and policy used, and revisit the affected shortlist in M4. If both qualify, choosing one requires a further decision rule.

### G.1:6 - Bias‑Annotation (informative)

* **Recency bias.** To counter “newest paper wins”, apply the stated inclusion criteria under `G.2` and follow any update cadence the review requires.
* **Novelty bias:** over‑rewarding novelty at the expense of legality/assurance (mitigate by making acceptance and assurance pins explicit and governed).
* **Algorithmic favoritism:** baking a preferred generator into “the chassis” (mitigate by keeping M3 method‑agnostic and putting method‑specific wiring into Extensions).
* **Scalarisation bias:** collapsing a partial order or selected set into a single score. Follow G.Core for the comparator’s result and retain the actual selector outcome when selection is commissioned.
* **Hidden‑crossing bias:** unqualified reuse across contexts (mitigate by retaining the correspondence and receiving-use pins required by `G.Core:4.2.3`).

### G.1:7 - Conformance Checklist (normative)

| ConformanceId     | Statement   |
| ----------------- | ----------- |
| **CC‑G1‑CoreRef** | The pattern MUST satisfy the **effective** `CoreConformanceIds` implied by `G.1:4.1` (`GCoreConformanceProfileId` expansion + deltas), per `G.Core` expansion rules.   |
| CC‑G1‑01 | The reusable kit has six identifiable cards `M1…M6` and a versioned manifest `CGKitId` that binds them. It identifies its `CG‑FrameContext`, `SoTAPaletteDescriptionId`, `SoTA_SetId`, `VariantPoolId`, `CGFrameLibraryId` and `RefreshReadinessCardId`. The connections must support the generation, selection or declaration actually commissioned. M4’s card identity identifies the design. Pin `ShortlistId` when publishing an identified shortlist, and carry any other G.5 outcome under its own kind. |
| CC‑G1‑02          | `M1` MUST bind the kit to a single `CG‑FrameContext` and MUST expose the required pins from `GCorePinSetId.PartG.AuthoringMinimal` (including `entityOfConcern` and `CNSpecRef/CGSpecRef` editions). `M1` MUST also expose (or explicitly cite) a `ReferenceMap` surface and MUST NOT restate its semantics (cite `G.0:CG‑Spec.ReferenceMap`).  |
| CC‑G1‑03          | `M2` MUST be wired to `G.2` (or explicitly cite the `G.2` artefacts governed by cited patterns) and MUST be reconstructible as a scoped set, including `SoTAPaletteDescriptionId` + `SoTA_SetId` (not free‑floating prose). Provenance MUST be anchored via `A.10` for the emitted set.  |
| CC‑G1‑04 | `M3` MUST preserve candidate provenance via `A.10`. For an imported candidate, identify the source, applicable edition and reason for inclusion. For a generated candidate, record the emitter, `EmitterPolicyRef` (policy id/ref), edition pins and provenance anchors. Check how a needed variant can actually be generated. For a later replay retain the pool or the means to regenerate it, including any order and random choices that could change the result (§4.2.3). Introduce method-specific fields only via `GPatternExtension` blocks. |
| CC‑G1‑05 | For `M4` preserve the G.5 outcome kind and any set family. For selection retain the exact task signature, row refs, other S3 inputs and any required G.4 task map. Exclusion of all candidates by the entry gates calls for abstention. Only a completed selection can return an empty selection. A G.5 audit requires its `SCRId`, directly or by reference. Include assurance for a named assurance claim. Cite `DRRId` where a decision rationale is issued. |
| CC‑G1‑06          | `M5` MUST publish a library/index surface that points to referenced CHR/CAL/LOG artefacts and to any minted public ids (`UTSRowId[]`, Name Cards) via the canonical governing definitions (Part F), without introducing shadow specs (delegation target: `CC‑GCORE‑CN‑CG‑1` via `CC‑G1‑CoreRef`).    |
| CC‑G1‑07          | `M6` MUST publish `CGKitId` and expose refresh-readiness wiring: canonical `RSCRTriggerKindId[]` applicability, minimal payload pins and RSCR test ids. Planned baseline references MUST follow `G.1:4.2.6`, including the additional references required when `A.15.3` applies; orchestration semantics MUST be cited to `G.11`. |
| CC‑G1‑08          | Any method/discipline/generator specificity in `G.1` MUST be located in `G.1:4.4` as `GPatternExtension` blocks with `PatternScopeId`, `GPatternExtensionKind`, and `GoverningPatternId`. If QD/illumination or Open‑Ended generator families are declared, the corresponding extension blocks MUST be present and MUST carry the edition and policy pins required by the governing pattern. |

### G.1:8 - Common Anti‑Patterns and How to Avoid Them (informative)

* **Anti‑pattern: “Shadow CN/CG spec inside the chassis.”**
  *Repair.* Cite the governing CN and CG specifications and refer to their definitions by the applicable edition pins.

* **Anti‑pattern: “Chassis hard‑codes a favourite algorithm.”**
  *Repair.* Keep M3 independent of the method. Add algorithm families only through Extensions with explicit governing patterns and edition pins.

* **Anti‑pattern: “Shortlist = one winner.”**
  *Repair.* Return the selected set even if it has one member. Choosing one among several selected candidates requires an explicit downstream decision rule.

* **Anti‑pattern: “Refresh plan described as prose triggers.”**
  *Repair.* Record the canonical `RSCRTriggerKindId` and payload pins. Use a local alias only as a label with its declared mapping.

* **Anti-pattern: “Packaging implies shipping governance.”**
  *Repair.* Use M5 as a library index and M6 to declare what is ready for refresh and how to trigger it. Ship only via `G.10`.

### G.1:9 - Consequences (informative)

* **Repeatable authoring:** CG‑Frame work becomes reconstructible: what exists, what it depends on, and how it is refreshed.
* **Method pluralism with discipline:** multiple generator/selector families can coexist without turning the chassis into a shadow method spec.
* **Better reuse:** the kit identifies which outputs are ready for publication. Check actual availability separately under E.24.PUB.
* **Lower refactor cost:** method-wiring changes localise to Extensions; core invariants remain stable under their governing definitions.

### G.1:10 - Rationale (informative)

* **Six cards** keep scope, harvesting, generation, selection, publication and refresh separately inspectable and changeable.
* **Why “kit/index” rather than “pack”?** A CG‑Frame authoring effort must stay modular; shipping is a separate governing boundary (`G.10`).
* **Why put method-specific wiring into Extensions?** It prevents conflating (i) universal invariants, (ii) frame‑specific kit surfaces, and (iii) method/generator families.
* **Working models and micro-examples** let authors check pins, names and boundaries before deeper formalisation.

### G.1:11 - SoTA‑Echoing (informative)

The following practices connect to the chassis through its governed modules:

* **Evidence synthesis:** systematic and living reviews use explicit selection criteria and source-selection reporting; living review also needs an update policy. M2 obtains these through `G.2`. PRISMA-style reporting can make the source selection inspectable.
* **Quality‑Diversity and archives:** QD families (MAP‑Elites‑class, CMA‑ME‑class, and related archive‑based exploration) fit as M3/M4 extensions (`C.18`/`C.19`) because they require explicit descriptor/distance/insertion pins and preserve set‑valued outcomes.
* **Open‑ended exploration:** open-endedness systems (POET‑class, paired/adversarial environment generation lines, and curriculum-generation approaches) fit when treated as generator‑family wiring (governed elsewhere) rather than as chassis semantics.
* **Set‑valued decision outputs:** multi-objective and set‑valued evaluation practices align with the `G.Core` set‑return discipline, preventing hidden scalarisation.
* **Governed traceability:** pinned policies and editions make the selected mechanisms and provenance inspectable across module boundaries.

### G.1:12 - Relations

**Builds on:** `G.Core`, `E.8`, `E.10`, `E.19`.
**Uses:** `A.10 (Provenance Anchors)`, `A.15.2` (WorkPlan baselines), `A.15.3` (planned fillings of independently declared positions), `A.19.CN (CN‑Spec)`, `G.0 (CG‑Spec)`, `G.2 (SoTA Synthesis Pack)`, `G.3 (CHR Pack@CG‑Frame)`, `G.4 (CAL Pack@CG‑Frame)`, `G.5 (Selector & Dispatch)`, `G.10 (Shipping)`, `G.11 (Refresh Orchestration)`, and (via Extensions) `C.17, C.18, and C.19`.
**Publishes to / consumes from:** Part‑F publication surfaces (UTS, naming, RSCR tests, Role/Concept artefacts) as cited by their governing definitions.

### G.1:End
