## G.Core - Discipline SoTA Kit Invariants, Defaults and Refresh Triggers (Part G)

> **Status:** Stable


**Tag.** Architectural pattern for shared Part G rules
**Stage.** *design‑time*: authoring and stable citation
**Primary hooks.** E.8 (pattern template), E.10 (lexical/ontological rules), E.19 (conformance discipline), A.6.7 (SuiteConditions + suite protocol pins), A.15.2 (edition/reference baseline), A.15.3 (typed planned filling when applicable), A.19.CN (CN‑Spec), G.0 (CG‑Spec), A.19.CHR (CHR suite boundary), C.23 (SoS‑LOG), F.17 (UTS), F.15 (unification SCR/RSCR).

**Normativity.** Normative unless explicitly marked informative

**Use this when** you need to find the rule behind a Part G result, decide which changes call for another check or keep earlier citations usable when moving a rule. Start with what the recipient must establish (§4.2). For a change compare what they depended on before and after it (§§4.3–4.5).

**Pattern placement.** New Part‑G `PatternId`s are permitted when (i) they introduce a new **kit/pack class** (typically in `G.2–G.5`), or (ii) they are required to preserve **one governing pattern per wiring extension** and wiring-only separation. Method/discipline/generator specifics SHOULD default to `GPatternExtension` modules under `G.x:Extensions` (scoped by `PatternScopeId = G.x:Ext.*` and `GoverningPatternId`), rather than adding new Part‑G patterns.

### G.Core:1 - Problem frame

Part G helps a team compare ways of working in a discipline, explain the grounds for its choices and decide when to reconsider them. It covers the setting and rules for a comparison (the CG‑Frame and its CG‑Spec), the evidence, the links between different schools, the tests and the results a team can issue or update. A card, graph or dashboard is one way to make some of that material available.

To read an *invariant* in Part G, find which uses it covers, what can vary between them and what each one still has to deliver or demonstrate. For instance, if a comparison leaves two methods incomparable, report that finding even when the dashboard lists one first. If a further comparison justifies a ranking under an applicable policy, report it separately with its grounds. The reporting rule holds even when the methods, figures and displays change. Whether the two methods remain incomparable after a new measurement is a separate question (§7, `CC‑GCORE‑SET‑1`). Check each invariant against the **suite and its protocols** wherever its stated conditions apply.

*Part‑G‑wide* invariants are governed by `G.Core` so every `G.x` can:

* cite the core invariants rather than restating them, and
* place pattern-scoped specifics in `Extensions`, keeping universal rules, kit surfaces, and descriptions of methods or generators separate.


### G.Core:2 - Problem

Restating shared invariants in several Part G patterns can produce the following inconsistencies:

1. **Shadow governing specs** emerge: downstream patterns restate CN‑Spec / CG‑Spec constraints, accidentally creating “local specs” that can diverge from the canonical governing definitions.
2. **Crossing discipline becomes inconsistent**: “crossing events” and “crossing visibility” are described differently across `G.x`, causing ambiguity about what must be pinned (UTS/Path/policy‑ids/editions) and what triggers refresh/regression.
3. **Guard semantics drift**: tri‑state eligibility and “unknown handling” can be reinterpreted in local prose, producing hidden fourth statuses or implicit coercions.
4. **Hidden scalarization.** A pattern may leave a change undeclared when it collapses a partial order into a scalar or introduces a total order through a numeric summary.
5. **Suite/kit/pack mixing blurs governing-definition assignment**: downstream patterns drift into “governing” what should remain governed by the suite boundary (`A.6.7` and `A.19.CHR`), kit surfaces (each `G.x`), or shipping (`G.10`).
6. **Refactoring breaks public IDs**: CC items and trigger labels become hard to evolve because removing duplicates risks breaking external references.

Part G requires a single place where these invariants and refactoring disciplines live, while keeping Part G patterns modular and method/discipline specifics explicitly separated.

### G.Core:3 - Forces

* **One governing definition vs. usability:** We must centralize universal invariants, but `G.x` must remain readable and pattern-scoped for authors.
* **Delegation-first vs. completeness:** Many norms already have canonical governing definitions such as `A.6.7`, `A.15.3`, `A.19`, `G.0`, `A.19.CHR`, and the relevant Part E patterns. `G.Core` must cite those governing definitions rather than duplicating semantics.
* **Public-id and alias continuity:** Public CC IDs and deprecated trigger labels must remain stable as labels; deduplication must not break citations.
* **Typed change control:** RSCR/refresh must become *id‑based* (catalogued trigger kinds) rather than prose-based “meaning”.
* **Strict distinction:** Keep governing spec refs (CN‑Spec, CG‑Spec), suites, kits/surfaces, policies, planned baselines, audits, and refresh orchestration distinct.
* **Minimal specificity naming:** New IDs must be kind‑suffixed and minimally specific, to reduce semantic lock‑in while remaining precise.
* **Scope discipline:** `G.Core` must not become a container for discipline/method/generator taxonomies; those remain pattern-scoped (`Extensions`) or delegated to their governing patterns.

### G.Core:4 - Solution

Try using a result for the job at hand. Start with one conclusion a reader might draw. Follow it back to the operation that produced it and the rule that allowed that operation on these inputs. Use §4.1 to locate the rule and §4.2 to identify the edition and conditions that apply. When you rely on a default, check the governing rule in §4.4. For a change, use §4.3 to identify what needs another look, and §4.5 to keep earlier citations usable. The catalogues below shorten references to shared rules.

#### G.Core:4.1 - Delegation-first citation for Part‑G‑wide invariants

For each Part G invariant already defined elsewhere, `G.Core`:

1) standardises naming via `SuiteConditions.*` (A.6.7:4.2), and
2) records where the invariant is governed, so downstream patterns cite rather than restate.

**Governing definitions (normative index).**

| Condition | Canonical governing definition(s) | Part‑G note |
| --- | --- | --- |
| `transport_declarative_only` + `cg_spec_cite_required_for_numeric_ops` | A.6.7 + A.19.CN (CN‑Spec) + G.0 (CG‑Spec) + A.19.CHR | Cite the pinned edition of each specification that governs this use (CN‑Spec, CG‑Spec or both). Keep its definition in the governing pattern. |
| `semantic_correspondence_conditions` | A.6.7 + F.9 + C.3.3 + E.18 | A claimed semantic correspondence between different local interpretation bases uses F.9; a kind correspondence uses C.3.3; a plane relation keeps its own predicate. The receiving use, reliance and any authorization remain separate. G.7 calibrates these claims; no CL minimum grants the use. |
| `crossing_visibility_required` | E.18 (CrossingBundle) + A.6.7 | When a named downstream use requires durable E.18 crossing evidence, publish the required **CrossingBundle**. `edition_key` changes on **crossing‑relevant artefacts** (Bridge/CL surfaces, BridgeCards, CrossingBundle registries, and UTS rows for crossing artefacts) are treated as crossing-bundle edits. If the bundle required by that use is missing/non‑conformant, downstream consumers MUST **abstain** from that cross-Context or cross-plane use (no silent crossings). |
| `independent_correspondence_conditions` | A.6.7 + C.3.3 | When a use actually relies on correspondence between distinct kinds, cite the obtaining KindBridge for that direction. To classify a candidate, separately check admissibility and, if admissible, apply the receiving criterion. A changed entity alone establishes no kind or semantic Bridge. |
| `guard_decision_tristate(pass`\|`degrade`\|`abstain)` + `unknown_never_coerces_to_pass` | A.6.7 + C.23 | `GuardDecision := {pass`\|`degrade`\|`abstain}` only; `unknown` maps to `degrade`/`abstain` via explicit SoS‑LOG branch/policy pins. |
| `penalties_route_to_r_eff_only` | A.6.7:4.2(2) | Model-bound penalty condition: apply the named model's result meaning and applicability; loss assessment and numerical assurance penalties follow that governing clause. |
| `no_silent_scalarisation_of_partial_orders` + `no_silent_totalisation` | A.6.7 | Preserve the declared result of the operation. A completed A.19.CPM comparison returns relation or poset tokens. A completed G.5-3 `Select` returns a set of candidates. G.5-6 `DeclareSetResult` identifies members already fixed for a use, including framework editions. Make any totalization explicit under the applicable policy. A scalar summary can guide this comparison only if admitted as a comparator for this use (CC‑GCORE‑SET‑1). |
| `planned_filling_in_workplan` + `actual_launch_facts_and_witness` + `gate_decision_separation` | A.15.2 + A.15.3 + A.19.CHR + A.6.7 + E.18:5.6 | A baseline adopted as planned work is A.15.2 WorkPlan content; A.15.3 applies only to typed planned filling of an independently declared argument or relation position. Preserve the planned values. An actual launch claim requires independently admitted Work and obtaining direct relations or exact application bindings; any FinalizeLaunchValues witness is a separate episteme. GateDecision/DecisionLog semantics remain with their gate governor. |
| `DefaultGoverningDefinitionIndex.single_governing_definition_per_DefaultId` | this pattern | Any default names exactly one governing definition; `G.Core.DefaultGoverningDefinitionIndex` is an index, not a second spec. |

This pattern also governs four pieces of Part‑G‑wide infrastructure that are **not** already governed elsewhere:

* the typed **RSCRTriggerKindId catalogue** (single writer),
* the **Default Governing Definition Index** (one governing definition per DefaultId; index only), and
* the **Δ‑discipline** for ID‑stable deduplication (delegation without public‑ID breakage), and
* the **linkage compression catalogues** (`GCoreConformanceProfileId`, `GCoreTriggerSetId`, `GCorePinSetId`) used to keep `G.x` linkage sections small.

#### G.Core:4.2 - State the applicable G.Core linkage

Each Part-G pattern makes its applicable core conditions, pins, defaults and refresh triggers recoverable. A direct reference with its use conditions is sufficient; `GCoreLinkageManifest` provides a compact representation when several shared sets are used.

Start with what the recipient needs to establish or do. You may need the result yourself. For commissioned work, check which part you have been asked to provide. Follow the result they need back to the contributions, relations and rules it depends on. To supply an existing result, establish which result the recipient needs and the conditions for relying on it. If the work calls for comparison, an author asked for the governing default can finish by locating the rule and establishing that its conditions hold. An author entrusted with designing the comparison can use G.0:4.5.1 to choose its subjects and basis. Distinguish a report of the results actually obtained from a claim about what would satisfy the rule. For the former, check coverage and match results to the versions tested. For the latter, include untested candidates in scope and identify what the rule leaves undecided without a trial. Ranking requires a separate comparison rule. The entries below identify governing definitions for the operations actually used.

**Reading the notation.** A pin identifies the exact version or choice specified for an operation. Check the record of the run to establish what was actually used. A set name can stand for several checks, triggers or pins. Expand it using the catalogues below. Check when each entry applies and include any others the job calls for. In the manifest a question mark after a field name allows its omission under the stated rule. Within a set of pins it marks a reference to include when the object or use calls for it. Check also whether a selected kit or contract calls for that reference (§4.2.3).

* Cite `G.Core` and the governing definitions of the conditions used.
* When using a `GCoreLinkageManifest`, identify the applicable sets or individual ids:

  * `CoreConformanceProfileIds := { GCoreConformanceProfileId… }` and/or `CoreConformanceIds := { CC‑GCORE‑… }`
  * `RSCRTriggerSetIds := { GCoreTriggerSetId… }` and/or `RSCRTriggerKindIds := { RSCRTriggerKindId… }`
  * `CorePinSetIds := { GCorePinSetId… }` and/or `CorePinsRequired := { … }` (list additional pins when pin sets are used)
  * `DefaultsConsumed := { DefaultId… }` (the governing definition is resolved through `G.Core.DefaultGoverningDefinitionIndex`)
  * `TriggerAliasMapRef?` when local trigger tokens need canonical aliases

**Nil‑elision (normative size rule).** Any field whose value is `∅` MAY be omitted; omission means `∅` and leaves each applicable condition in force.

**Expansion rule (normative).** If profile/set ids are used, the effective `CoreConformanceIds` / `RSCRTriggerKindIds` / `CorePinsRequired` are the unions of their expansions plus any explicitly listed ids (see `G.Core:4.2.2`, `G.Core:4.2.3`, and `G.Core:4.3.4.2`). Add any applicable kind missing from a shared set. This lists what to watch. Report the causes established for the particular event.

##### G.Core:4.2.1 - `GCoreLinkageManifest` (canonical shape)

`GCoreLinkageManifest` groups the pattern-local references to `G.Core` without duplicating the governing rules.

A `G.x` MAY render this linkage as prose, a table, or structured notation. Its applicable ids and conditions SHALL remain recoverable:

`GCoreLinkageManifest := ⟨
  CoreConformanceProfileIds?: {GCoreConformanceProfileId…},
  CoreConformanceIds?: {CC‑GCORE‑…},
  RSCRTriggerSetIds?: {GCoreTriggerSetId…},
  RSCRTriggerKindIds?: {RSCRTriggerKindId…},
  CorePinSetIds?: {GCorePinSetId…},
  CorePinsRequired?: {…pin ids…},
  DefaultsConsumed?: {DefaultId…},
  TriggerAliasMapRef?: TriggerAliasMapRef
⟩`

##### G.Core:4.2.2 - `GCoreConformanceProfileId` catalogue (compression primitive)

A `GCoreConformanceProfileId` is a stable identifier for a named set of `CC‑GCORE‑*` items. Citing it in a `G.x` linkage section is shorthand for listing those items.

| GCoreConformanceProfileId | Expands to `CC‑GCORE‑*` (set) | Notes |
| --- | --- | --- |
| `GCoreConformanceProfileId.PartG.AuthoringBase` | `{CC‑GCORE‑CN‑CG‑1, CC‑GCORE‑CROSS‑1, CC‑GCORE‑PEN‑1, CC‑GCORE‑SET‑1, CC‑GCORE‑P2W‑1, CC‑GCORE‑DEF‑1, CC‑GCORE‑TRIG‑1, CC‑GCORE‑TRIG‑2, CC‑GCORE‑TRIG‑3, CC‑GCORE‑TRIG‑4, CC‑GCORE‑ID‑1, CC‑GCORE‑ID‑2, CC‑GCORE‑LINK‑1, CC‑GCORE‑LINK‑2}` | Default baseline for most Part‑G kits. |
| `GCoreConformanceProfileId.PartG.TriStateGuard` | `{CC‑GCORE‑GUARD‑1}` | Add when the kit defines/consumes eligibility/guard outcomes. |
| `GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted` | `{CC‑GCORE‑UTS‑1}` | Add when the kit mints/evolves public ids (UTS rows). |
| `GCoreConformanceProfileId.PartG.ShippingBoundary` | `{CC‑GCORE‑SKP‑1}` | Add when shipping boundaries are in scope for the kit. |

##### G.Core:4.2.3 - `GCorePinSetId` catalogue (compression primitive)

A `GCorePinSetId` is a stable identifier for a named set of **conditions on pinned references** that recur in Part‑G kits. Citing it in a `G.x` linkage section is shorthand for listing those conditions individually.

**Conditional pins (normative).** A pin marked with `?` is required when the pattern’s actual object or receiving use calls for that surface; otherwise it may be omitted. An independently selected kit or receiving contract can require a pin explicitly. Selection of a shared pin set preserves those conditions; it does not create a CG-Frame, comparison specification, WorkPlan or crossing.

| GCorePinSetId | Expands to `CorePinsRequired` (set) | Notes |
| --- | --- | --- |
| `GCorePinSetId.PartG.AuthoringMinimal` | `{CG-FrameContext?, entityOfConcern?, GroundingHolon?, ReferencePlane?, CNSpecRef.edition?, CGSpecRef.edition?}` | Identify what each claim concerns, including the compared targets when its rule calls for them. Name its empirical ground, plane and specification editions as required by the actual kit. A single reference may fill two roles when the entity is the same. Retain required CN/CG pins in a governed comparison. For an earlier kit carrying only ground and plane, use its source claim and frame when they identify the subject uniquely. Otherwise preserve those references and recover the missing subject before using its result. |
| `GCorePinSetId.PartG.CrossingVisibilityPins` | `{BridgeId?/BridgeCardId?, KindBridgeAssertionRef[]?, PlaneRelationRef[]?, BridgeMatrixId?, CL?/CL^k?/CL^plane?, Φ/Ψ/Φ_plane policy-ids?, CrossingBundleId?, UTSRowId[]?, PathId[]?/PathSliceId[]?}` | Activate the channel and receiving-use conditions below. Selecting this pin set alone creates no correspondence, calibration, loss model, publication row or flow/gate crossing. |

**CrossingVisibilityPins activation.** Recover the relation and receiving use before expanding its applicable pins:

| Actual claim or use | Required references |
| --- | --- |
| F.9 semantic correspondence | the obtaining Bridge and its BridgeCard/source basis required by F.9; CL when the use reports or consumes that calibration |
| C.3.3 kind correspondence | exact kind endpoints and KindBridge assertion/basis; CL^k when its governing calibration or receiving rule uses it |
| Separately governed plane relation | its exact relation reference, source/target planes and direct rule; CL^plane only for a defined calibration used here |
| Numerical loss or assurance calculation | the applicable domain model and policy actually used; include Φ, Ψ or Φ_plane references when the model uses them. Any numerical assurance penalty satisfies A.6.7:4.2(2). |
| E.18 flow crossing, A.21 gate, public naming or path-citable reliance | the bundle, gate, UTS and path anchors required by that independently applicable rule; an edition change alone supplies none of these objects |

When more than one channel is used, retain every channel's independently required basis. A no-crossing use has no crossing pins; a same-kind new entity or changed source edition alone creates no Bridge. The conditional marks permit omission only for an inactive condition, not omission of a reference required by a real calibration, assurance or gate claim.

#### G.Core:4.3 - RSCR Trigger Catalogue and docking discipline

`G.Core` defines the canonical Part G trigger kinds.

##### G.Core:4.3.1 - Definitions

* **RSCRTriggerKindId**
  Canonical, stable identifier for a *trigger kind* (a class of “why RSCR/refresh must fire”). Cross-pattern reason code.

* **RSCRTriggerAliasId**
  Pattern-scoped human label/token kept for ergonomics and alias continuity (e.g., `G.11:T4`, `G.6:H3:lane-tag correction`).

* **TriggerAliasMap**
  Mapping table: `RSCRTriggerAliasId → {RSCRTriggerKindId…}` (1..n). For a label covering several possible causes, give the condition for each mapping.

* **RSCRTrigger**
  Minimal conceptual form (notation-independent):

  ```
  RSCRTrigger := ⟨
    triggerKindId: RSCRTriggerKindId,
    scope: PathSliceId[] | PathId[] | PatternScopeId,
    payloadPins: { …id pins… }
  ⟩
  ```

  Compare the editions, observations or applicable conditions behind the signal. A deadline for using evidence can pass with no change in the evidence itself. Trace each change to the results that depended on the earlier condition, including any selection that excluded a proposal because of it. What could now enter the comparison? If screening each candidate separately under the new rule can only remove entries, the old list may already give you everything you need to check the survivors. Where an earlier exclusion could now matter, look for the missing evidence from before screening. Check whether the change can also affect who comes forward (A.10.1 §4.4). Follow changes together when they affect a common result (G.11 §4). For example, find the comparison that used the earlier test result and check whether it still qualifies under the revised conditions. For each established cause and affected scope, identify the result that relied on what changed. Include in `payloadPins` the pins needed to act on the trigger, such as edition pins, policy IDs, Bridge IDs, evidence pins, and regression-set IDs.

##### G.Core:4.3.2 - Governing-definition model

* TriggerGoverningDefinition := `G.Core`.
* Any new trigger kind SHALL be added to `G.Core` first.
* Other patterns MAY define aliases only (or cite shared alias maps), and MUST map aliases to canonical kinds.

##### G.Core:4.3.3 - Authoring rules

* **No implicit triggers:**
  Any RSCR/SCR/refresh artefact that *records reasons* MUST identify them by their canonical `RSCRTriggerKindId` values. It may also record aliases as labels.

* **No implicit overloading:**
  A local token string (e.g., `T4`) SHALL NOT silently change meaning across patterns; namespace is part of the alias (`G.11:T4` ≠ `A.20:T4`).

* **Granularity discipline:**
  Map a narrower local cause to the applicable canonical kind and retain the local distinction when it changes planning or selection. If a shared use needs a new canonical kind, propose it to the authority responsible for G.Core, or introduce it under the delegated change procedure. Use the new kind as canonical from the edition in which it takes effect.

* **Multi-cause discipline:**
  Record all causes established for the event. A label for a joint change maps to the full set. When a label covers alternatives, inspect what actually changed. Qualify the mapping by that fact. An unresolved label only directs inquiry.

##### G.Core:4.3.4 - Canonical trigger catalogue

Use the canonical kinds defined below to classify refresh causes and interpret the deprecated `G.6:H3` and `G.11:T0…T7` aliases used across `G.0…G.13`.


###### G.Core:4.3.4.1 - Canonical kind definitions (normative, minimal)

Each `RSCRTriggerKindId` SHALL have a short, stable definition in `G.Core` (single-writer) to prevent semantic drift.

| RSCRTriggerKindId | Minimal meaning (cause class) | Typical payload pins (non-exhaustive) |
| --- | --- | --- |
| `RSCRTriggerKindId.LegalitySurfaceEdit` | A legality surface changed (CG‑Spec: ComparatorSet/SCP/Γ_fold/MinimalEvidence, or equivalent legality inputs). | `CGSpecRef.edition`, `ComparatorSetRef.edition`, `SCPRef.edition`, `ΓFoldRef.edition` |
| `RSCRTriggerKindId.PenaltyPolicyEdit` | A penalty / Φ / Ψ / FailureBehavior / SoS‑LOG branch policy changed. | penalty policy ids, `Φ`/`Ψ` policy ids, SoS‑LOG branch id pins |
| `RSCRTriggerKindId.CrossingBundleEdit` | A crossing bundle changed (Bridge/CL routing, crossing-bundle registry cards, crossing policy pins), including `edition_key` changes of crossing‑relevant artefacts (BridgeCards, CrossingBundle registries, UTS rows for crossing artefacts). | `BridgeId/BridgeCardId`, `BridgeMatrixId?`, `CL*` ids, crossing policy ids, `UTSRowId[]`, `PathId/PathSliceId?` |
| `RSCRTriggerKindId.ReferencePlaneEdit` | ReferencePlane or plane-routing surface changed. | `ReferencePlaneId`, plane-policy ids |
| `RSCRTriggerKindId.EditionPinChange` | Any pinned edition relevant to downstream artifacts changed (including **`CNSpecRef.edition`**, `CGSpecRef.edition`, comparator/method/descriptor/distance/etc.). Crossing‑artefact edition_key changes are additionally classified as `CrossingBundleEdit` per multi‑cause discipline. | changed `*.edition` pins, affected `PathSliceId`s |
| `RSCRTriggerKindId.TokenizationOrNameChange` | A published tokenization / naming / alias surface changed in a way that can affect docking, citations, or dispatch (e.g., UTS Name Cards, twin labels, alias maps). | affected `UTSRowId[]`, `NameCardId[]`, alias ids / maps |
| `RSCRTriggerKindId.PolicyPinChange` | A pinned policy id or other explicit configuration value apart from an edition changed. | selection, insertion, emission or refresh policy ids, pinned archive capacity |
| `RSCRTriggerKindId.TelemetryDelta` | A telemetry input that influences a refresh or selection decision changed. Display-only updates fall outside this trigger kind. | telemetry ids/refs, `Audit`-published pins |
| `RSCRTriggerKindId.FreshnessOrDecayEvent` | Time/freshness/decay conditions affecting validity changed (window shift, decay thresholds, freshness policy edits). | freshness window refs/ids, decay/freshness policy ids |
| `RSCRTriggerKindId.EvidenceSurfaceEdit` | An evidence graph, cited finding or its support changed in a way that can affect admission, acceptance or comparison. | evidence references, their scopes, `EvidenceGraph` refs, affected `PathId`s |
| `RSCRTriggerKindId.BaselineBindingEdit` | Selected baseline references or applicable typed fillings changed, opening the affected P2W-use question. | Exact WorkPlan and baseline locator; declared-position row designators only when typed filling applies; changed pins and relevant variance |
| `RSCRTriggerKindId.DefaultGoverningDefinitionChange` | The governing definition of a `DefaultId` (as recorded in `G.Core.DefaultGoverningDefinitionIndex`) changed, or a default row was added, deprecated or removed. | affected `DefaultId.*`, previous and new governing definition references where each exists |

###### G.Core:4.3.4.2 - Canonical trigger sets (compression primitive)

`GCoreTriggerSetId` identifies a named set of `RSCRTriggerKindId` values. A `G.x` MAY cite trigger sets in `RSCRTriggerSetIds` instead of repeating long `RSCRTriggerKindIds` lists.

| GCoreTriggerSetId | RSCRTriggerKindIds (set) | Notes |
| --- | --- | --- |
| `GCoreTriggerSetId.CGSpecGate` | `{RSCRTriggerKindId.LegalitySurfaceEdit, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.ReferencePlaneEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.FreshnessOrDecayEvent}` | Covers CG‑Spec legality‑gate kits (e.g., `G.0`). |
| `GCoreTriggerSetId.SoTAHarvestSynthesis` | `{RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.TokenizationOrNameChange, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.ReferencePlaneEdit, RSCRTriggerKindId.LegalitySurfaceEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}` | Covers SoTA harvesting/synthesis packs (e.g., `G.2`). |
| `GCoreTriggerSetId.EvidenceGraphKit` | `{RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.ReferencePlaneEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.BaselineBindingEdit}` | Covers EvidenceGraph/SCR kits (e.g., `G.6`). |
| `GCoreTriggerSetId.BridgeCalibrationKit` | `{RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.ReferencePlaneEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.BaselineBindingEdit}` | Covers bridge calibration/CL kits (e.g., `G.7`). |
| `GCoreTriggerSetId.RefreshOrchestration` | `{RSCRTriggerKindId.LegalitySurfaceEdit, RSCRTriggerKindId.PenaltyPolicyEdit, RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.ReferencePlaneEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.BaselineBindingEdit, RSCRTriggerKindId.TokenizationOrNameChange, RSCRTriggerKindId.DefaultGoverningDefinitionChange}` | Covers refresh orchestration (e.g., `G.11`). |

##### G.Core:4.3.5 - Initial alias maps

These alias maps are normative docking artefacts and preserve deprecated alias labels while moving semantics to canonical ids.

**TriggerAliasMap.G11**
Based on the existing trigger catalogue in `G.11` (`T0…T7`).

* `G.11:T0 → { RSCRTriggerKindId.PolicyPinChange }`
* `G.11:T1 → { RSCRTriggerKindId.TelemetryDelta }`
* `G.11:T2 → { RSCRTriggerKindId.EditionPinChange }`
* `G.11:T3 → { RSCRTriggerKindId.EditionPinChange }`
* `G.11:T4 → { RSCRTriggerKindId.CrossingBundleEdit, RSCRTriggerKindId.PenaltyPolicyEdit }` for a joint change. For a change of just one, use that kind.
* `G.11:T5 → { RSCRTriggerKindId.FreshnessOrDecayEvent }`
* `G.11:T6 → { RSCRTriggerKindId.EvidenceSurfaceEdit }`
* `G.11:T7 → { RSCRTriggerKindId.PolicyPinChange }`

For an archived method-family classification event, G.8:4.5.1 describes how to resolve the original label and its evidence before reusing it.

**TriggerAliasMap.G0 (reserved).**
Map any stable deprecated registry-hook labels emitted/recorded by `G.0` to the canonical kinds above (typically `LegalitySurfaceEdit`, `PenaltyPolicyEdit`, `CrossingBundleEdit`, `ReferencePlaneEdit`, `TokenizationOrNameChange`), preserving the original label text as `RSCRTriggerAliasId`. If none exist, `G.0` SHOULD emit canonical `RSCRTriggerKindId` values directly.

**TriggerAliasMap.G6**
EvidenceGraph `H3` example causes → canonical kinds:

* `G.6:H3:freshness/decay change → { RSCRTriggerKindId.FreshnessOrDecayEvent }`
* `G.6:H3:Bridge CL/CL^k or loss update → { RSCRTriggerKindId.CrossingBundleEdit }`
* `G.6:H3:Φ/Ψ policy change → { RSCRTriggerKindId.PenaltyPolicyEdit }`
* For `G.6:H3:lane tag correction` (also written `G.6:H3:lane-tag correction`), use `RSCRTriggerKindId.EvidenceSurfaceEdit` where the correction can affect admission, acceptance or comparison. Keep the label as received.
* `G.6:H3:ReferencePlane correction → { RSCRTriggerKindId.ReferencePlaneEdit }`
* For `G.6:H3:QD/OEE artefact updates (U.DescriptorMapRef.edition/DistanceDef, EmitterPolicyRef, InsertionPolicyRef, archive K-capacity)` map a changed descriptor or distance edition pin to `RSCRTriggerKindId.EditionPinChange`. Use `RSCRTriggerKindId.PolicyPinChange` for changed emitter, insertion or other configuration pins. Check how archive capacity was bound. Record both kinds when applicable.

#### G.Core:4.4 - Default Governing Definition Index

The index below identifies **one governing definition** per `DefaultId`: a CC item, policy-id or TaskSignature rule. Follow that reference for the conditions of use and any permitted override.

##### G.Core:4.4.1 - Definitions

* **DefaultId**
  Stable identifier of a default (a default constant or default rule).

* **DefaultGoverningDefinitionRef**
  A reference to the governing definition of the default (e.g., a CC item id like `CC-G5.23`, or a policy id, or a TaskSignature rule definition).

##### G.Core:4.4.2 - Rules

* Exactly one governing definition per `DefaultId`.
* Any other mention in `G.x` MUST be a citation/delegation to the governing definition, not a competing statement.
* A default may be conditional (default-rule) with explicit applicability conditions.
* The Default Governing Definition Index SHALL contain only defaults. Cite mandatory invariants through `CC‑GCORE‑…` and their governing definitions.

##### G.Core:4.4.3 - Default governing definitions

| DefaultId                       | DefaultGoverningDefinitionRef                                           | Notes |
| ------------------------------ | --------------------------------------------------------- | ----- |
| `DefaultId.PortfolioMode`       | `CC-G5.23`                                                | Retention during selection. A declaration of members already fixed needs no new retention mode. |
| `DefaultId.DominanceRegime`     | `CC‑G5.28`                                                | For a dominance comparison check which dimensions count under the applicable rule and any pinned override. |
| `DefaultId.GammaFoldForR_eff` | `CC‑G5.4` | Model-qualified support composition under B.3/C.2.2; no universal numeric fold. Keep separate support when no common model is justified. |

To add a default, name its governing definition. Use `G.Core` as that definition only for a Part G default not governed elsewhere. Any change in a row (addition, deprecation, removal or a change of governing definition) SHALL be treated as a refresh‑sensitive edit and recorded as `RSCRTriggerKindId.DefaultGoverningDefinitionChange` (payload: the affected `DefaultId.*` and the previous and new governing definition references where each exists).

#### G.Core:4.5 - ID continuity protocol (Δ‑discipline)

When moving universal norms out of `G.x` into `G.Core`:

* existing public CC ids in `G.x` that may be referenced externally SHALL NOT be deleted or renamed;
* such CC items SHALL become **delegation** items that point to the relevant `CC‑GCORE‑…` item(s);
* each affected `G.x` SHALL put exactly one `CC‑Gx‑CoreRef` first in its CC list, delegating the applicable `CC‑GCORE‑…` conditions.

Cite each checklist item exactly as written in its governing edition. For an earlier citation with a different spelling, look it up in the cited edition. Compare the obligation and the circumstances in which it applied with those at the proposed destination. Expand all the references that replace that item, with their conditions of use (§4.2). Look in both directions for circumstances in which the duties differ. For a move with no change of meaning, show that the combined clauses impose exactly the former duties throughout the scope of the citation. Where they differ, state the change and the uses affected. Keep the original citation. If an edition or the intended rule cannot be identified, say which use still lacks a basis. Deprecated trigger labels (e.g., `G.11:T*`, `G.6:H3:*`) are preserved as aliases and MUST map to canonical trigger kinds.

The same Δ-discipline applies to every non-CC public identifier, including `UTSRowId` and `RSCRTriggerAliasId`. Publications MUST preserve earlier ids. Use aliases, deprecation notices and edition changes to express drift (see `F.17 (UTS)`). When downstream use may be affected, emit the applicable canonical trigger kinds (`RSCRTriggerKindId.TokenizationOrNameChange`, `RSCRTriggerKindId.EditionPinChange`).

#### G.Core:4.6 - Explicit non-goals

`G.Core` does not:

* introduce CG‑frame kit entities (e.g., BridgeMatrix/ReferencePlane/Φ registries); those remain in their governing `G.x`;
* introduce method-family taxonomies, discipline packs, or generator orchestration mechanisms; those remain as `Extensions` in their governing definitions (e.g., synthesis/shipping/refresh patterns);
* define refresh algorithms; it defines trigger kinds and docking only.

---

### G.Core:5 - Archetypal grounding


A Part G pattern can present a short normative Core linkage section alongside its pattern-scoped `Extensions`. A direct reference with its use conditions also suffices (§4.2). Authors cite the governing definitions of shared conditions, including `A.6.7`, `A.15.3`, `A.19`, `G.0`, and `A.19.CHR`. Typed RSCR trigger kinds and `DefaultGoverningDefinitionRef` references point to named definitions.

**Which change calls for another examination?**
Suppose an earlier record says `G.11:T4`. Find the references to the material used to transfer the claim and to the policy for adjusting its support. Compare each with its earlier version. Look at the use that depended on them. Which claim or calculation could now give a different answer or need different grounds? A revised bundle with unchanged policy calls for `CrossingBundleEdit`. If its pinned edition also changed, include `EditionPinChange`. If the policy changed too, include `PenaltyPolicyEdit` and check for a change of policy id. The label alone leaves those questions open (§4.3).

**Where is the applicable default defined?**
When selecting portfolios, first check for overrides allowed by the task or policy. Use `CC-G5.23` for the default retention mode and `CC‑G5.28` for the separate default on dominance. Suppose a task overrides retention and neither the task nor the policy overrides dominance. Apply `CC‑G5.28` even though `CC-G5.23` no longer decides the mode. Suppose the archive includes a fast method that needs more memory and a slower one that needs less. Compare the two on speed and memory alone, with faster and smaller preferred. Neither is at least as good on both, so neither dominates the other on those criteria. A display ordered by speed puts the fast one first. That tells us how to find it and leaves open which to use. Keeping a candidate in an archive leaves its role in a dominance comparison open. Cite the governing definition wherever another pattern needs the default.

### G.Core:6 - Bias-annotation (informative)

* **Centralization bias:** One governing hub can become too thick. Mitigation: delegation-first citation; keep only Part‑G‑wide invariants and typed indices here.
* **Over-typing bias:** A trigger catalogue can become overly granular. Mitigation: granularity discipline + scope notes; only add new kinds when planning/selection needs it.
* **Refactor rigidity bias:** Preserving IDs can feel cumbersome. Mitigation: delegation items preserve IDs while enabling deduplication.
* **Default absolutism bias:** Defaults may require conditional rules. Mitigation: Default Governing Definition Index allows conditional default rules with explicit applicability conditions.

* **Pragmatic bias:** adds authoring overhead (linkage sections, alias maps).
  *Mitigation:* For ordinary linkage, cite the clauses and say when they apply directly or use a short linkage section. When moving shared norms from a `G.x` into `G.Core`, put exactly one `CC‑Gx‑CoreRef` first in the affected checklist (§4.5).
* **Didactic bias:** risks “glossy hub prose” that hides missing CC coverage.
  *Mitigation:* enforce CC/Solution coherence (E.19) and keep invariants checkable via `CC‑GCORE‑…`.

### G.Core:7 - Conformance checklist (normative) — **CC‑GCORE**

The following conformance items retain their stated applicability conditions. Each Part-G pattern cites the items it uses, directly or through its linkage manifest.

| ConformanceId        | Statement |
| -------------------- | --------- |
| **CC‑GCORE‑DEL‑1**   | A conforming `G.Core` SHALL be delegation-first: if a norm is already governed by `A.6.7`, `A.15.3`, `A.19`, `G.0`, `A.19.CHR`, or a relevant Part E pattern, `G.Core` cites that governing definition rather than duplicating semantics. |
| **CC‑GCORE‑CN‑CG‑1** | A Part-G use governed by CN‑Spec or CG‑Spec SHALL cite the applicable specification and edition. No Part-G pattern introduces a shadow specification; apply `SuiteConditions.transport_declarative_only` and `SuiteConditions.cg_spec_cite_required_for_numeric_ops` under their governing conditions. |
| **CC‑GCORE‑OBL‑1**   | A conforming `G.Core` SHALL treat the names of conditions in `A.6.7:4.2` as the canonical naming surface for conditions shared across Part G and SHALL NOT introduce competing names for the same norms. |
| **CC‑GCORE‑CROSS‑1** | A Part-G pattern SHALL apply A.6.7's correspondence and visibility conditions only to the actual relations and receiving uses defined there. An F.9 correspondence, C.3.3 kind correspondence and separately governed plane relation keep their own bases; an actual E.18 flow crossing or A.21 gate keeps its required bundle/gate anchors. Changes to crossing-relevant artefacts trigger RSCRTriggerKindId.CrossingBundleEdit and, for a changed edition pin, EditionPinChange under multi-cause discipline. A changed entity, context/plane label or edition alone creates neither Bridge nor crossing. |
| **CC‑GCORE‑GUARD‑1** | A Part‑G pattern SHALL treat `GuardDecision := {pass`\|`degrade`\|`abstain}` as the only admissibility/eligibility decision domain (`SuiteConditions.guard_decision_tristate(pass`\|`degrade`\|`abstain)`); `unknown` SHALL NOT silently coerce to `pass` (`SuiteConditions.unknown_never_coerces_to_pass`); “sandbox/probe‑only” SHALL be expressed via SoS‑LOG branch pins (policy/FailureBehavior) (see `C.23`), not as an extra decision value. |
| **CC‑GCORE‑PEN‑1**   | A Part-G pattern SHALL apply A.6.7:4.2(2) to its loss and assurance-penalty claims (`SuiteConditions.penalties_route_to_r_eff_only`), including that clause's model-bound applicability and separation from legality, invariant and claim-scope judgments. |
| **CC‑GCORE‑SET‑1** | A Part‑G pattern SHALL preserve the result type of the admitted operation under a partial order and SHALL prohibit silent scalarization or totalization. A completed A.19.CPM `Compare` returns a set of relation or poset tokens in `ComparisonResultSlot`. `CompareEligibility` returns a separate guard decision. On abstention the comparison has no returned binding. A completed G.5-3 selection returns its candidate set. G.5-6 may declare exact members under an existing inclusion decision. An abstention or handoff has its own grounds. Any scalar summary SHALL remain report-only unless admitted as a comparator for this use (`SuiteConditions.no_silent_scalarisation_of_partial_orders`, `SuiteConditions.no_silent_totalisation`). |
| **CC‑GCORE‑SKP‑1**   | A Part‑G pattern SHALL preserve the suite/kit/pack distinction (A.19.CHR) and SHALL keep shipping concerns governed by their canonical governing patterns (e.g., G.10) rather than embedding shipping semantics into unrelated kits or core invariants. |
| **CC‑GCORE‑P2W‑1** | When a Part-G use adopts an edition/reference baseline as planned work, identify its A.15.2 WorkPlan and local content locator. A.15.3 typed planned filling applies only to an independently declared argument or relation position, with its own meaning and binding rule. Final launch values and actual bindings remain enactment claims; gate decisions keep their own governor. Ordinary source or edition citation alone does not assert planned work. |
| **CC‑GCORE‑LINK‑1** | Each `G.x` makes its applicable core conditions, pins, defaults and trigger kinds recoverable under `G.Core:4.2`, through direct references or a `GCoreLinkageManifest`. When a field is omitted for `∅`, apply the same conditions as for an explicitly empty field. |
| **CC‑GCORE‑LINK‑2** | A `CC‑Gx‑CoreRef`, when used, delegates to the relevant clauses and when they apply, including clauses supplied by the cited profiles. Direct delegation suffices for ordinary linkage. For migration use §4.5. |
| **CC‑GCORE‑UTS‑1**   | If a Part‑G pattern mints, deprecates, or evolves any public identifier, it SHALL publish/update the corresponding UTS entries and cite them via `UTSRowId` pins, delegating UTS semantics (Tech and applicable Plain designations, alias/deprecation discipline, edition pins) to its canonical governing definition `F.17 (UTS)`. |
| **CC‑GCORE‑ID‑1**    | When deduplicating, existing public CC ids in `G.x` SHALL NOT be deleted/renamed; they SHALL become delegation items to relevant `CC‑GCORE‑…` items. |
| **CC‑GCORE‑ID‑2**    | Publications SHALL preserve non-CC public ids, including `UTSRowId` and `RSCRTriggerAliasId` tokens (e.g., `T0…T7`). Express changes through aliases, deprecation notices and new editions. An old id SHALL NOT be reused or redefined. When downstream behaviour can change, the change SHALL emit a canonical `RSCRTriggerKindId` (e.g., `TokenizationOrNameChange`, `EditionPinChange`). |
| **CC‑GCORE‑TRIG‑1**  | A conforming `G.Core` SHALL define the canonical `RSCRTriggerKindId` catalogue and SHALL be its single writer. |
| **CC‑GCORE‑TRIG‑2**  | Any `G.x` that uses local trigger tokens SHALL provide (or cite) a `TriggerAliasMap` mapping each alias to canonical `RSCRTriggerKindId`. |
| **CC‑GCORE‑TRIG‑3**  | Any artefact that records RSCR/SCR/refresh reasons SHALL record canonical `RSCRTriggerKindId` (aliases may be recorded as labels only). |
| **CC‑GCORE‑TRIG‑4** | `TriggerAliasMap.*` SHALL preserve resolution of deprecated trigger labels. For a changed mapping emit `RSCRTriggerKindId.TokenizationOrNameChange` and revisit dependent uses. Record additional kinds for established changes to their subjects. Correcting how a label is interpreted alone leaves the underlying policies intact. |
| **CC‑GCORE‑DEF‑1**  | A conforming `G.Core` SHALL maintain a Default Governing Definition Index for Part‑G defaults, ensuring each `DefaultId.*` names exactly one governing definition (a CC item, policy id or TaskSignature rule). All other patterns SHALL cite the governing definition and SHALL NOT state competing defaults. Any governing-definition change MUST be recorded as `RSCRTriggerKindId.DefaultGoverningDefinitionChange`. |

### G.Core:8 - Common anti-patterns and how to avoid them

* **Anti-pattern:** Restating CN‑Spec/CG‑Spec rules inside a `G.x` “for convenience”.
  **Repair.** Cite the applicable specification (`A.19.CN`, `G.0` or both) through `CC‑GCORE‑CN‑CG‑1`.

* **Anti-pattern:** Adding a fourth guard status (“unknown”, “maybe”, “probe-only”) as a separate decision value.
  **Repair.** Use `pass`, `degrade` or `abstain`. When an input is unknown, apply the rule for this case in the specified policy (§4.1). Missing information alone gives no permission to proceed. Where only a probe is permitted, record which rule and branch apply in the audit record.

* **Anti-pattern:** Treating mandatory invariants as “defaults” to centralize them.
  **Repair.** Cite mandatory invariants through their `CC‑GCORE‑*` items and governing definitions. Reserve the Default Governing Definition Index for defaults, including constants and conditional default rules.

* **Anti-pattern:** Turning partial orders into scalar ranks silently.
  **Repair.** Report what the declared comparator established about its operands. To obtain a frontier, apply the dominance rule to the candidate domain (C.18). Use G.5-3 to select candidates or G.5-6 to declare members already fixed for this use. Use an explicit policy for a total order. To rank by a scalar summary, establish that the comparator is admitted for this use (CC‑GCORE‑SET‑1).

* **Anti-pattern:** Competing defaults scattered across multiple patterns.
  **Repair.** Use the Default Governing Definition Index. Refer each duplicate to the one governing definition.

* **Anti-pattern:** Local trigger tokens without canonical mapping.
  **Repair.** Supply or cite a `TriggerAliasMap` with namespace‑qualified aliases.

* **Anti-pattern:** Breaking public CC ids during dedup.
  **Repair.** Keep each public CC ID. Make its entry point to every `CC‑GCORE‑…` item that governs the check (§4.5).

### G.Core:9 - Consequences

* **Positive:** Part‑G patterns cite `G.Core` to find the governing definitions of shared invariants; refactors become safer and easier to audit.
* **Positive:** A shared reason code lets reviewers trace where a change matters. They still need the scope and facts behind each recorded cause.
* **Positive:** When two instructions give different defaults, the reference under `DefaultId` shows where to check which rule applies. Resolving an actual disagreement can still require a ruling or a correction.
* **Negative:** Authors must identify the core conditions their `G.x` uses. A dedicated linkage section adds work when that form is chosen. Moving shared norms into `G.Core` entails the checklist changes in §4.5.
* **Negative:** Requires careful governance of the trigger catalogue to avoid excessive fragmentation.

### G.Core:10 - Rationale

Citing one governing definition lets authors change an invariant without maintaining competing statements across Part G. Stable trigger kinds make refresh causes comparable across patterns. The Default Governing Definition Index lets an author resolve a default to its rule and applicability conditions.

### G.Core:11 - SoTA alignment (informative)

The following approaches inform Part G authoring:

* **Selective prediction / abstention** informs tri‑state guard discipline: abstaining or degrading is a first-class outcome, not an error coerced into a scalar.
* **Set-valued / conformal methods** motivate set-return semantics: when comparability is partial or uncertainty is structural, sets or regions can preserve alternatives that a single answer would conceal.
* **Multiobjective optimization and quality-diversity** reinforce declared set-result and `Archive` semantics instead of forced “best single scalar”.
* **Monotone constrained modelling** (where used) supports “legality-first” scoring/aggregation: constraints and admissibility precede optimization, mirroring CG‑Spec gate discipline.
* **Schema evolution and contract testing** motivate id-stable conformance points and typed trigger catalogues: stable identifiers + regression hooks are the practical mechanism for safe refactoring.

### G.Core:12 - Relations

* **Builds on:**

  * `E.8` pattern template and section discipline
  * `E.10` lexical/ontological rules (strict distinction; twin naming; kind‑suffix discipline)
  * `E.18` CrossingBundle (crossing visibility bundle)
  * `E.19` conformance discipline
  * `A.6.7` SuiteConditions + suite protocol pins (delegation support)
  * `A.15.2` WorkPlan content for the edition/reference baseline; `A.15.3` only for applicable typed planned fillings
  * `A.19.CN` CN‑Spec governance card
  * `G.0` CG‑Spec legality gate
  * `A.19.CHR` CHR suite boundary and "governance cards and legality gates are cited as pins, not copied locally" discipline
  * `C.23` SoS‑LOG (tri‑state branches; sandbox/probe‑only)
  * `F.17` UTS (identifier registry; alias/deprecation discipline)
  * `F.15` static and regression conformance checks for unification slices

* **Used by:**

  * `G.0…G.13` patterns cite `G.Core` for the clauses they use (§4.2). A `Builds on: G.Core` entry can name that dependency. For checklist changes when a shared norm moves into `G.Core`, see §4.5.

* **Constrains:**

  * Part‑G authoring: no shadow specs, no silent scalarization, tri‑state guards, penalties routing, typed RSCR causes, defaults with one governing definition, and ID‑continuity refactors.

### G.Core:End
