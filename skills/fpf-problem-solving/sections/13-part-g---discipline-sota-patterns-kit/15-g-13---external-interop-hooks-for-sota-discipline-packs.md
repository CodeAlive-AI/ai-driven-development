## G.13 - External Interop Hooks for SoTA Discipline Packs (conceptual)

**Use this when.** A SoTA author or downstream consumer needs to derive an FPF input from an external scholarly source. Start at the step where the recipient will use the result. Name the fact, quantity or other input they need. If you already have a source, identify its edition. If you need to find one, look for work where someone obtains this input or records what you could derive it from (G.2 §4.3). Compare what the source records with what the recipient needs to establish. Use §4.3.1 to find out where the same transformation would work again. A sufficient direct source citation needs no interop kit.

Use §4.3 to establish what follows from the source definitions and records. For a reusable mapping, show how to recover the source edition, transformation, outputs and conditions. Publish the required cards and revisions under §4.3.2. Provider-specific ingestion, embedding and entity-resolution methods retain their own grounds; the extensions below identify their required wiring.


**Status.** Stable

**Normativity.** Normative when a `G.13` surface is authored, emitted or consumed. Informative otherwise.



### G.13:1 - Problem frame

External scholarly indexes and discipline repositories supply inputs for SoTA authoring. Examples include concept or dataset registries, paper/claim graphs, taxonomy stores and science-of-science indicator feeds. Their values must retain their source meaning and limits when used in FPF characterization, comparison, selection or reporting.

If the mapping assumptions are unstated, a receiver can miss an edition change or a cross-plane or cross-context use. A receiver may also take an external signal as the governing specification for the receiving claim.

`G.13` provides **registration, alignment and telemetry hooks** for whichever Part-G use needs those sources.

A source may supply G.2 synthesis, G.3 characterization, G.5 selection, G.9 comparison or G.12 reporting inputs. G.10 carries an interop surface when shipping is needed; G.11 reconsiders dependent uses after a relevant change. Choose the uses the receiving task requires.

### G.13:2 - Problem

External sources publish **claim‑adjacent signals** (citations, concept graphs, “task/method” tags, replication links, dataset usage, disruption‑style indicators, benchmark metadata). These signals can support audit and the generation of new inputs, for example by helping to build a palette, explore a declared set result or discover a candidate bridge. The mapping can fail in the following ways:

* **CN/CG spec-ref leakage.** A receiver treats external numeric signals as lawful scores without showing how they are bound to the applicable CHR/CAL/CG definitions.
* **Implicit crossings.** An opaque transformation hides the actual correspondence, its receiving-use grounds or the bundle anchors required by a real flow crossing or gate.
* **Edition drift + refresh brittleness.** Snapshots change, schemas drift, indicator definitions get revised; without edition‑pinned interop surfaces and typed trigger causes, parity and dashboard stability degrade.
* **Evidence disconnect.** A derived feature without recoverable source and transformation grounds cannot be checked or repaired in the receiving use.
* **Format‑as‑norm.** A convenient serialisation (KG export, JSON schema, RO‑Crate, etc.) is taken as the specification, undermining notation independence.

### G.13:3 - Forces

| Force                           | Tension                                                                                                |
| ------------------------------- | ------------------------------------------------------------------------------------------------------ |
| **Notation independence**       | Useful serialisations vs the requirement that conformance is judged on **conceptual** surfaces.        |
| **Pluralism vs parity**         | Diverse scholarly traditions and indexes vs lawful, edition‑aware comparability and reproducibility.   |
| **Interop as generation input** | Interop should speed SoTA authoring. Using it only to illustrate an audit report misses that use.                                |
| **Planes & bridges**            | Cross‑plane/context reuse must remain explicit and auditable rather than implicit in “aligners”.       |
| **Telemetry vs dominance**      | External telemetry should inform exploration and refresh without silently changing selector semantics. |
| **Operational drift**           | Source editions change; typed causes and payload pins must identify the affected inputs and receiving uses.  |

### G.13:4 - Solution — Conceptual interop kit: registered sources, alignment cards, feature derivations, and RSCR‑wired telemetry

#### G.13:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core`.

**GCoreLinkageManifest (normative).**
*(Canonical form, Nil‑elision, and Expansion rule are defined in `G.Core`.)*

```text
GCoreLinkageManifest := ⟨
  CoreConformanceProfileIds := {
    GCoreConformanceProfileId.PartG.AuthoringBase,
    GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted,
    GCoreConformanceProfileId.PartG.ShippingBoundary
  },
  RSCRTriggerSetIds := {GCoreTriggerSetId.SoTAHarvestSynthesis},
  RSCRTriggerKindIds := {RSCRTriggerKindId.BaselineBindingEdit},   // delta: planned‑baseline linkage edits can be interop‑relevant

  CorePinSetIds := {
    GCorePinSetId.PartG.AuthoringMinimal,
    GCorePinSetId.PartG.CrossingVisibilityPins
  },

  CorePinsRequired := {
    // Interop pins (G.13‑specific; avoid duplicating `GCorePinSetId.PartG.CrossingVisibilityPins`)
    ExternalIndexRef.edition,
    ClaimMapperRef.edition?,
    MappingPolicyRef?, SoSFeatureTransformRef.edition?,
    PlaneMapRef.edition?,
    ScaleEmbeddingSpecRef.edition?,

    EvidenceGraphId?,
    InteropSurfaceId?
  },

  DefaultsConsumed := {DefaultId.PortfolioMode, DefaultId.DominanceRegime}
⟩
```

**Payload‑pin note (informative).** When emitting RSCR triggers for interop‑driven changes, payload pins should include the edited edition/policy identifiers, the impacted scope, and the applicable crossing‑visibility pins (per `GCorePinSetId.PartG.CrossingVisibilityPins`) when crossings/UTS/paths are involved.

#### G.13:4.2 - Interop kit objects & surfaces (pattern-governed; notation‑independent)

All objects below are **conceptual**. Any concrete serialisation belongs to Annex/Interop or tooling notes and is not normative for Part‑G conformance.

* **`ExternalIndexCard@Context`** — registration of an external source and its snapshot.

  **Shape (conceptual):**
  `⟨ ExternalIndexId, ExternalIndexRef.edition, ProviderName?, ExternalIndexType, CoverageScope, Licence?, ExternalEdition, FreshnessWindow?, entityOfConcern, GroundingHolon?, ReferencePlane, Notes? ⟩`

  **Intent.** Register the provider snapshot as `ExternalEdition` on a stable, citable source card. Downstream artefacts cite the card edition through `ExternalIndexRef.edition`; they do not copy the provider snapshot id into other cards.

* **`ClaimMapperCard@Context`** — a declaration of the recipe whose application maps an external source into FPF-native inputs.

  **Shape (conceptual):**
  `⟨ MapperId, ClaimMapperRef.edition, ExternalIndexId, ExternalIndexRef.edition, MappingPolicyRef, MappingRule, Applicability, Targets{ClaimSheet|BridgeHints|SoSFeatureSet|UTSProposals}, PlaneMapRef?, ScaleEmbeddingSpecRef?, EvidenceGraphId?, CSLCProofStubs? ⟩`

  **Notes.**

  * The mapper cites the governing definitions (`A.19`, `G.0`, `G.3`, `G.4`) and publishes the pins needed for audit and refresh. It supplies no separate legality gate.
  * When cross-plane or cross-context reuse is implicated, alignment outputs must cite the actual relation and the receiving-use and reliance grounds required by its governor. Carry bundle or gate anchors when an independently applicable `E.18` flow crossing or `A.21` gate consumes the alignment, as required by `CC‑GCORE‑CROSS‑1`.
  * Locate the exact records used in the edition. Cite `ExternalIndexRef.edition`, `ClaimMapperRef.edition`, plus `SoSFeatureTransformRef.edition`, `PlaneMapRef.edition` and `ScaleEmbeddingSpecRef.edition` where used. Keep the source passages, applied transformation and limits recoverable in each result.

* **`SoSFeatureTransform@Context`** — declares how external signals become **CHR‑typed** SoS features (for DHC/dashboard usage and/or SoS‑LOG rule evaluation).

  **Shape (conceptual):**
  `⟨ SoSFeatureTransformId, SoSFeatureTransformRef.edition, Transformation, Applicability, Inputs{ClaimSheetId[] | ExternalSignalsRef}, SoSFeatureSetId, FeatureTypingRefs{CharacteristicId/ScaleId/CoordinateId}, ReferencePlane, EvidenceGraphId?, PathSliceId[]?, ProofHooks? ⟩`

  **Notes.**

  * The derivation records **typing + provenance**; comparator and legality definitions remain with the cited governing patterns. When features are used as DHC measurements, establish or reuse C.16 measurement results. Make the active C.21 `DHCReplayBasis` recoverable for every persisted, compared, aggregated, or published coordinate.

* **`ScaleEmbeddingSpec@Context`** — optional constraints for representation/space alignment used inside an alignment recipe.

  **Shape (conceptual):**
  `⟨ ScaleEmbeddingSpecId, IntendedUse, AllowedTransformFamily, RequiredPins{NormalizationMethodRef.edition?}, ProhibitedCoercions ⟩`

  **Design intent.** State the constraints and pin the edition for each representation alignment. If the transformation introduces a new scale, establish its lawfulness under the applicable scale rules.

  **LEX/UTS note (informative).** `ScaleEmbeddingSpec` is a LEX head. When you mint a public id for one, settle its name under F.18 and publish its F.17 row with the Tech designation and any Plain designation needed for the stated didactic use.

* **`IndexTelemetryPin`** — an emitted refresh input that makes interop changes RSCR‑visible.

  **Shape (conceptual; RSCR‑typed):**
  `⟨ triggerKindId: RSCRTriggerKindId, scope: PathSliceId[] | PathId[] | PatternScopeId, payloadPins{ExternalIndexId, ExternalIndexRef.edition, ClaimMapperRef.edition?, MappingPolicyRef?, SoSFeatureTransformRef.edition?, PlaneMapRef.edition?, ScaleEmbeddingSpecRef.edition?, PathId[]?, PathSliceId[]?, UTSRowId[]?, …} ⟩`

  **Publication.** Emitted to `G.11` as refresh input; recorded with canonical `RSCRTriggerKindId` causes.

* **`InteropSurface@Context`** — a selector-facing or dashboard-facing summary of what interop publications and records exist and how they are pinned.

  **Shape (conceptual):**
  `⟨ InteropSurfaceId, ExternalIndexId, ExternalIndexRef.edition, MapperId?, ClaimMapperRef.edition?, MappingPolicyRef?, SoSFeatureSetId?, SoSFeatureTransformRef.edition?, EvidenceGraphId?, PathSliceId[]?, PlaneMapRef.edition?, ScaleEmbeddingSpecRef.edition?, UTSRowId[] ⟩`

  **Publication.** Published to UTS with twin labels as applicable.

#### G.13:4.3 - Use external sources to construct the needed input

Start with the input required by the receiving method and records from the external source. Reuse an adequate mapping recipe. To construct or revise one, establish the transformation and its limits before publishing its card and routing its outputs.

##### G.13:4.3.1 - Construct and check the mapping

1. **Recover the required output meaning.** Read the receiving operation’s input definition and conditions. For a G.2 ClaimSheet, this includes the claim, its subject, scope and source support; for a CHR feature, the subject, characteristic, scale, units and observation basis come from G.3/C.16. For a Bridge hint, preserve the two local meanings and the proposed relation for F.9 to examine. Select only the outputs needed by the receiving question.
2. **Recover what the available source fields denote.** Inspect actual records together with the provider’s definitions for that edition: the counted or described object, population, inclusion rules, units, dates/windows, missing-value conventions and identifiers. Follow a record’s citation to the underlying source when its metadata does not contain the claim or conditions needed. Use the definition to interpret the field. Check how the provider applies it. If more than one reading is supported, determine whether the difference changes the required output. Resolve it through the provider or the source passage when it does. If every supported reading gives the required answer, give that answer with its grounds. A separately commissioned account of exactly what the field means still requires the distinction to be settled.
3. **Connect each required output to its basis.** Take a value, passage or combination of records from the source. State in words what the provider says about which subject and try using that statement at the receiving step. If the entry you need is absent, check what the provider would have recorded had the condition held (§4.3.1, step 4). Check the definition, units and scope. For a conversion use the lawful scale operation. For a Bridge hint, state what suggests the relation. To rely on it, establish the correspondence, the bounded use and its grounds separately under F.9. If the result relies on correspondence between kinds, apply C.3.3. A plane relation needs its own basis (G.Core §4.2.3). For a measurement use C.16 and G.3. A claim extraction keeps the subject, conditions and contrary evidence under G.2. For a category change, compare the membership rules over the same domain. Establish each inclusion you need, using the union of the new categories if the source split a class. A broader source class can supply candidates. To assign one to a narrower class, establish its additional property. Where membership requires a step in every successful path, check for success and then for success avoiding that step (A.6.RCD §4.2 and §6 below).

   **For a count, what does one record tell you about one eligible object?** Define the unit, scope and inclusion rule. Check how the source identifies objects, including equivalent ones where the rule groups them. Several records can describe the same object and one record can describe several. What could have entered by another path or left no record? Compare the source’s inclusion process with the population definition. Use an independent enumeration, a coverage argument or a bound on omissions. If identity, eligibility or coverage is uncertain, count distinct qualifying objects in each account consistent with the evidence, or derive bounds that cover them all. Give an exact count when at least one account is possible and all such accounts give that count. They can disagree about which records go together. Establish individual identities where the task needs them. A threshold may be settled sooner (G.12:4.2).

   If no conversion is known, hold the supplied fields fixed and vary the source facts they leave open. Different required outputs identify a distinction to recover from another field or source. If the output is determined but its construction is missing, work back from its definition to the terms an available operation can supply (C.39:4.3). If you can develop the missing operation within your remit, justify it from the subject matter. Otherwise identify the contribution you need and seek a supplier. Check each correspondence at the next operation.
4. **Check the transformation at the reach claimed for it.** Use actual records to establish how the published definition applies and to notice conditions the recipe might have omitted. Vary a condition on which the derivation depends. For an answer about a single record, its source and the obtaining mapping can suffice. For a repeatable recipe, establish which records, editions and cases the rule covers and how to obtain the requested fact, quantity or other input from those records and why the derivation works across that range. A disagreement on one in-scope record can expose a fault. A matching value can illustrate the derivation. Give the derivation for the class of records separately so the next user can apply it to a new input. When a recipient must replay a delivered result, retain the source passage, record and relevant value or a reference that retrieves them, together with the derivation actually applied. Missing values support zero, false or a negative claim only where the source meaning and derivation warrant that result.
5. **Return the input or identify what prevents obtaining it.** A mapped result carries its source edition, applicable scope and transformation basis. When several sources contribute, identify the edition and contribution of each. Show why their inputs can be combined, accounting for overlap and shared evidence (G.2 §4.3). A failed compatibility condition supports rejection of that mapping. An unresolved field definition, relation, measurement procedure or source claim prevents only the outputs that depend on it. Identify what source, observation or method construction could settle the gap and what can already be used. When the receiving contract requires a complete bundle, retain that unmet condition rather than treating a partial mapping as the bundle.

[Follow the article count and claim extraction in §6](15-g-13---external-interop-hooks-for-sota-discipline-packs.md#g136---archetypal-grounding).

##### G.13:4.3.2 - Publish and use the established recipe

1. **Resolve the source editions.** Use the `ExternalIndexCard@Context` for each relevant external source snapshot, including its `ExternalEdition` and `entityOfConcern` plane anchor. Author or revise the card when the necessary source account is missing or has changed, or a new edition is commissioned.
2. **Resolve the mapping recipe.** Use the applicable `ClaimMapperCard@Context` for the transformation and its limits. When authoring or revising it, identify the produced artefacts and applicable policy/spec references. Include `PlaneMapRef` or `ScaleEmbeddingSpecRef` when the transformation uses them.
3. **Supply FPF-native inputs.** Reuse a mapped result whose source edition, scope and transformation answer the question. Apply the recipe when a new mapping is needed or its execution is separately commissioned. Route the resulting inputs to the receiving operation, for example:

   * `G.2` harvesting (ClaimSheets / operator & object inventories / candidate bridge hints),
   * `G.3` CHR typing (when numeric signals are formalized as CHR characteristics/scales/coordinates),
   * `G.4` acceptance/threshold policies (when a downstream decision requires explicit CAL policy rather than telemetry),
   * `G.12` dashboards (when derived SoS features support DHC readings; measurement claims consume C.16 results with the C.21 replay basis required by their use).
4. **Use the resulting inputs under the receiving rules.** Open only the applicable branch:

   * When selection or a selector-facing declaration is needed, `G.5` consumes the applicable grounded inputs and returns its declared outcome: a set result, narrowed handoff, abstain or escalation.
   * When a reproducible parity report is needed, `G.9` consumes the pinned editions and windows under its comparison plan.
   * A `G.10` pack can cite an interop surface. When shipping it, include the mapper edition and policy alongside the source edition and the other references required by `G.10:Ext.InteropCitation`. If a required mapping is missing, identify the gap before issue.
5. **Emit telemetry and refresh causes.** For each source, mapper, feature transform, policy, plane map or embedding specification change subject to monitoring or notification, emit each applicable cause and scope. Keep earlier results tied to their source editions and conditions. State whether the earlier source can still be consulted when replay matters. Where continued access is due, establish who can provide it with the necessary rights and means. Report an unavailable prerequisite if it prevents delivery. Include:

   * a canonical `RSCRTriggerKindId` (per `G.Core`),
   * the affected scope (`PathSliceId[]`, `PathId[]` or `PatternScopeId`). Resolve paths to the affected slices for G.11. Retain any related nongraph uses as well,
   * payload pins (editions, policies and UTS rows).

   With these pins, `G.11` can identify dependent uses and decide whether their changed basis calls for further work.

#### G.13:4.4 - Interfaces — minimal I/O standard (conceptual; kit‑only)

| ID   | Interface   | Consumes  | Produces   |
| ---- | ----------- | --------- | ---------- |
| **G.13‑1 `Register_ExternalIndex`**  | Register `ExternalIndexCard@Context` | Provider metadata, scope, **ExternalEdition**, freshness, entityOfConcern anchor   | `ExternalIndexCard@Context` (+ UTS row when published)   |
| **G.13‑2 `Map_ClaimsToFPF`**   | Apply `ClaimMapperCard@Context`   | Source records and passages, exact index and mapper card editions, `MappingPolicyRef`, optional `PlaneMapRef`/`ScaleEmbeddingSpecRef`, optional EvidenceGraph hooks | Requested outputs among `ClaimSheet@Context`, `BridgeHints`, `SoSFeatureSet@Context` and UTS proposals |
| **G.13‑3 `Derive_SoSFeatures`**  | Produce CHR‑typed SoS features  | ClaimSheets / external signals refs, exact transform and limits, CHR typing refs, legality proof hooks | `SoSFeatureSet@Context` (CHR‑typed; provenance pinned)   |
| **G.13‑4 `Publish_InteropSurface`**  | Publish interop summary | outputs of G.13‑2/‑3, UTS refs | `InteropSurface@Context` (+ UTS rows/twins) |
| **G.13‑5 `Emit_IndexTelemetryPin`** | Emit refresh input  | edition/policy changes + scope + payload pins  | telemetry to `G.11` (typed causes + payload pins)   |
| **G.13‑6 `Wire_To_SoTA_Pack`** | Provide shipping hook  | `InteropSurface@Context` + citations to upstream artefacts  | `G.10` pack hooks (as cited payload; no serialisation mandated)  |

### G.13:5 - Extensions (pattern‑scoped; non‑core)

Use `GPatternExtension` blocks with stable **PatternScopeId**s for provider- and method-specific requirements. The blocks identify the required pins, editions and policies. Cite the governing pattern and the provider or method that supplies the meaning or transformation used.

#### G.13:5.1 - `G.13:Ext.ExternalIndexProviderWiring`

- **PatternScopeId:** `G.13:Ext.ExternalIndexProviderWiring`
- **GPatternExtensionId:** `ExternalIndexProviderWiring`
- **GPatternExtensionKind:** `InteropSpecific`
- **GoverningPatternId:** `G.13` (source registration and refresh wiring)
- **Uses:** `{G.13}`
- **⊑/⊑⁺:** `∅`

**RequiredPins/EditionPins/PolicyPins (minimum):**

* `ExternalIndexType`
* `ExternalEdition` *(as published on `ExternalIndexCard@Context`)*
* `Licence?`
* `CoverageScope`
* `ProviderChangePolicyId?` *(if provider‑specific “schema drift” handling exists)*

**RSCRTriggerSetIds / RSCRTriggerKindIds:** `∅` *(covered by `G.13:4.1`)*

**Notes (wiring-only):**

* Provider‑specific ingestion choices (e.g., OpenAlex‑class, Crossref‑class, ORKG‑class, discipline repositories) **must not** become Part-G-wide norms. This module only records which provider cards exist and which editions/policies are pinned.

#### G.13:5.2 - `G.13:Ext.EmbeddingBasedAlignment`

- **PatternScopeId:** `G.13:Ext.EmbeddingBasedAlignment`
- **GPatternExtensionId:** `EmbeddingBasedAlignment`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `G.13` (mapping interface); the selected alignment method governs its transformation and qualification.
- **Uses:** `{G.13, A.19, E.5.2}`
- **⊑/⊑⁺:** `∅`

**RequiredPins/EditionPins/PolicyPins (minimum):**

* `ScaleEmbeddingSpecRef.edition`
* `NormalizationMethodRef.edition?` *(when a declared normalization/representation transform is used)*
* `MappingPolicyRef`
* `EvidenceGraphId?` *(when evidence paths for alignment decisions are published)*

**RSCRTriggerSetIds / RSCRTriggerKindIds:** `∅` *(covered by `G.13:4.1`)*

**Notes (wiring-only):**

* A search by similarity can suggest records worth examining. Establish the relation from the sources independently of the proposed matches. Compare its conditions with the rule. A pair that meets one criterion but fails the other disproves equivalence. A derivation in both directions over the intended range settles it. For observed performance, compare the matches with independent judgements. Include cases on the same topic that differ in the claim, its direction or the conditions of use. To estimate omissions when the relation and rule leave them open, use an existing suitable sample or take one from the source collection without using the search results. Judge relevance from the records, then check which relevant ones the search missed. Limit the finding to the cases examined unless you can justify extending it. Give the transformation and the grounds for using it for this relation. Cite that method and its edition with the applicable `ScaleEmbeddingSpec` and `NormalizationMethod` references. For sensitivity to evidence, hold the claim fixed. Can an admissible change in its support alter the warranted verdict? If so, use that contrast. Otherwise give the grounds for stability or identify what still prevents a comparison. For the comparison you can make, trace what reaches the rule in each case. If the inputs are identical and no one verdict is acceptable in both cases, the rule cannot guarantee a correct answer. Where several verdicts may be acceptable, look at all cases giving that input. Which verdicts would be sound throughout? Different pairs may have different answers in common. For a proposed rule, check the verdict it actually prescribes against the whole group. Where the inputs differ, follow both through the rule and compare its conclusions with what the evidence warrants. For actual responses or unaided discovery, use evidence of performance (§12).

#### G.13:5.3 - `G.13:Ext.EntityResolutionAndAliasDocking`

- **PatternScopeId:** `G.13:Ext.EntityResolutionAndAliasDocking`
- **GPatternExtensionId:** `EntityResolutionAndAliasDocking`
- **GPatternExtensionKind:** `InteropSpecific`
- **GoverningPatternId:** `G.13` (mapping interface), `F.18` (naming), `F.17` (UTS); the selected entity-resolution method governs the identity judgement.
- **Uses:** `{F.17, F.18, E.10}`
- **⊑/⊑⁺:** `∅`

**RequiredPins/EditionPins/PolicyPins (minimum):**

* `UTSRowId[]` *(for externally‑sourced entities that become publicly citable)*
* `ExternalIdAliasSetId?` *(keep the provider’s identifiers in their namespace and cite the F.17 rows for FPF public names)*
* `TokenizationPolicyId?`

**RSCRTriggerSetIds / RSCRTriggerKindIds:** `∅` *(covered by `G.13:4.1`)*

**Notes (wiring-only):**

* Establish source-entity identity through the selected resolution method before docking its external identifiers as aliases. Preserve the basis for identifying two records as one entity, or leave that identity unresolved; publishing an alias does not establish it.

### G.13:6 - Archetypal grounding

**Worked mapping.** Suppose a review needs the number of distinct research articles in a named collection first published during 2025, and source-grounded ClaimSheets about their methods. The available index supplies records with `work_id`, `year`, `record_type`, a citation and an abstract. In this illustrative provider contract, `year` means first publication year, `work_id` identifies a work across duplicate records, and `record_type = research_article` is the relevant inclusion class.

Filter the collection by year and class, group qualifying records by `work_id` and count the groups. Three qualifying records with `work_id` values `w1, w1, w2` establish two works in that slice. One further qualifying work outside it raises the lower bound to three. An exact total needs complete coverage or evidence accounting for the remainder. A DHC measurement also requires the C.16 result and C.21 replay basis.

For the ClaimSheets, the citation leads to the article text. The reviewer extracts the method claim with its tested population and conditions under G.2; an abstract that omits those conditions leaves an extraction gap to settle from the article. The count and metadata alone supply no performance claim.

If `work_id` instead identifies an index entry, two distinct entries can still describe a single work. Follow the citations to the publications. Compare the works and their version histories using the review’s rule for counting revisions. Check which matches can hold together. Suppose two entries describe different works and a third duplicates one of them. The three entries represent exactly two works even if the match is unknown. If the third could also describe a new work, the count for these entries is two or three. To settle the exact count, establish whether the third entry describes a different work.

If `year` records ingestion, search across ingestion years. Follow each citation to the publication history, apply the review’s rule for which version counts as the first publication, and check its date. If the history starts with a revision, seek the earlier publication or keep that date unresolved. Keep the same coverage limit. The ingestion field alone dates the records, not the articles.

**System.** *Software architecture portfolio design.*
A cache study reports lower latency on a read-only workload. Keep the tactic for investigation. Can the service adopt it when records also change? Cite the index and study editions. In the ClaimSheet retain the workload and tested performance. Use G.3 to type those features. Establish performance under the intended mix of reads and updates or leave that claim open. Include the tactic for deployment with this gap only if the deployment rule allows this evidence gap and the proposal meets every other applicable criterion for use on that workload. For a G.5 selection or declaration, give the warranted outcome and its basis. A shipped pack cites the interop surface.

**Episteme.** *Science‑of‑science discipline dashboard.*
A research editor wants the number of completed replication attempts. Suppose an external index includes a project when its replication protocol is registered. The registration entries identify protocols and their declared targets. Suppose five registrations each concern one distinct attempt and the records establish that three of those attempts were complete by the counting date. This establishes at least three completions. Exactly three follows if the other two are known to be incomplete at the counting date and those five are the whole target population.

C.21 §4.1 defines `ReproducibilityRate` for a nonempty set of tested claims. Link attempts to claims and apply the protocol for counting each claim once. Three completions could concern a single claim and leave its replication outcome open (C.21 §6.1). For DHC coordinates use C.16 results and the active C.21 `DHCReplayBasis`. For a series order comparable results by window. For audience publication use G.12 §4.2, Stage C. Cite the index and mapper editions, policy and any feature transformation used. For monitoring and notification apply §4.

**OEE/QD.** *Open‑ended environment generation.*
A teacher needs puzzles that require opening a door. An index splits its barrier tasks into ‘wall only’ and ‘includes a door’. Use the latter tag to find candidates. Suppose a solution is any permitted sequence of moves reaching the goal. Using A.6.RCD §4.2, establish solvability. Exclude every move that opens a door and keep the other rules fixed. Include keys held, moves remaining and any other relevant history in the state. Find a route to a goal or justify why none can remain. An unsuccessful search alone leaves necessity open. A route that avoids doorways can still open a door. Inspect the actions along the route. Only a solvable task with no successful route avoiding the action qualifies. A provider rule establishing both solvability and the need to open a door can suffice. Apply the same test to tasks from the older edition.

Register the old and new editions of an external task taxonomy on their index cards. In a generator-family registry, compare the rules for inclusion under the old and new labels. Check in both directions whether every eligible task under one rule also qualifies under the other. If the old category covers several new ones, compare it with their union. Cite the mapping and its limits, and give the source that justifies a door-specific assignment. Coverage and regret describe the search in this example. Neither establishes that a particular puzzle requires opening a door. When the taxonomy edition changes, use G.11 to assess the mappings and downstream uses that depend on it; realign those whose basis no longer suffices.

### G.13:7 - Bias‑Annotation (informative)

* **Vendor/tool bias.** The kit names conceptual surfaces only; it avoids vendor‑specific file formats or tooling claims.
* **Metric‑authority bias.** External indicators are treated as *inputs* that must be typed, pinned, and evidenced; they are not authority by default.
* **Representation bias.** Cite the exact representation or embedding specification and edition. Keep the grounds for identifying a match. A similar title can lead to a paper that disputes the claim.
* **Discipline bias.** Interop supports pluralism by preserving explicit crossings and versioned alignments instead of forcing a single canonical external ontology.

### G.13:8 - Conformance Checklist (CC‑G13; applies when G.13 surfaces are used)

1. **CC‑G13‑CoreRef.** *(normative)* `G.13` implementations **MUST** satisfy the *effective* `G.Core` obligations declared by `G.13:4.1` (`GCoreLinkageManifest`), including trigger typing, Default Governing Definition Index citation, and crossing‑visibility pin discipline.

2. **CC‑G13‑InteropIsNotASpecRefSurface.** *(delegated)* Interop surfaces cite the CN‑Spec/CG‑Spec/CHR/CAL definitions and pins applicable to their transformation and receiving use. They MUST NOT introduce separate legality or comparability gates.
   → delegate to `CC‑GCORE‑CN‑CG‑1`.

3. **CC‑G13‑CrossingsAreExplicitWhenInteropTouchesPlanesOrContexts.** *(delegated)* For reuse across planes or contexts, the alignment **MUST** identify the obtaining relation and the receiving-use and reliance grounds required by its governor. An independently applicable E.18 flow crossing or A.21 gate **MUST** retain its required visibility anchors.
   → delegate to `CC‑GCORE‑CROSS‑1`.

4. **CC-G13-PlanePenaltyPoliciesArePinned.** *(local; governing-definition citing)* When a receiving use applies a numerical plane loss, interop surfaces **MUST** publish the relevant model and policy-id pins under the crossing-visibility discipline, and those policies **MUST** satisfy the constraints governed by `CG-Spec` (cite `CC-G0-Φ`). A `PlaneMapRef` alone supplies no loss model or penalty. Interop surfaces **MUST NOT** define interop-local penalty functions.

5. **CC‑G13‑SetReturnPreserved.** *(delegated)* Interop **MUST NOT** introduce hidden scalarisation or forced single‑winner selection.
   → delegate to `CC‑GCORE‑SET‑1`.

6. **CC‑G13‑DefaultClaimsAreCitationsOnly.** *(delegated)* Any mention of defaults (e.g., dominance regime, `PortfolioMode`) is a **citation** to the default's governing definition through `G.Core.DefaultGoverningDefinitionIndex`, not a local default statement.
   → delegate to `CC‑GCORE‑DEF‑1`.

7. **CC‑G13‑EditionDisciplineForInteropCards.** *(local)* `ExternalIndexCard@Context` and `ClaimMapperCard@Context` **MUST** expose edition pins (`ExternalIndexRef.edition`, `ClaimMapperRef.edition`). Any interop surface published to UTS **MUST** cite the relevant `…Ref.edition` values (incl. `PlaneMapRef.edition?`, `ScaleEmbeddingSpecRef.edition?`) when present.
   FPF edition keys **MUST** appear only on `…Ref.edition` pins when a reference is present. Provider snapshot labels (e.g., `ExternalEdition` on `ExternalIndexCard@Context`) may exist on the source card, but **MUST NOT** be copied into downstream artefacts as free‑floating “edition fields”; downstream artefacts cite the corresponding `…Ref.edition` pins instead.


8. **CC‑G13‑SoSFeaturesAreCHRTypedAndLegal.** *(local; governing-definition citing)* If `SoSFeatureTransform@Context` is used, produced SoS features **MUST** be CHR‑typed via `FeatureTypingRefs{CharacteristicId/ScaleId/CoordinateId}` (governed by `G.3`) and any legality/units obligations must be satisfied via CSLC/CG governing definitions (cite `A.18` / `G.0` / `G.4`; do not invent interop‑local legality gates). When those features serve as DHC measurements, the use **MUST** consume C.16 measurement results; every persisted, compared, aggregated, or published coordinate **MUST** make its active C.21 `DHCReplayBasis` recoverable.

9. **CC‑G13‑TelemetryEmitsCanonicalTriggerKinds.** *(delegated)* For an interop change covered by a monitoring or notification duty (source, mapper, feature transform, policy, plane map or embedding spec), the responsible party **MUST** emit canonical `RSCRTriggerKindId` causes with scope and payload pins.
   → delegate to `CC‑GCORE‑TRIG‑1`, `CC‑GCORE‑TRIG‑2`, `CC‑GCORE‑TRIG‑3`, `CC‑GCORE‑TRIG‑4`.

10. **CC‑G13‑IDContinuityForExternallySourcedIdentifiers.** *(delegated)* Interop publication **MUST** follow Δ‑discipline: no “renaming by meaning”; use aliases/deprecations as required.
    → delegate to `CC‑GCORE‑ID‑1`, `CC‑GCORE‑ID‑2`.

11. **CC‑G13‑NotationIndependence.** *(local)* Conformance is judged on the conceptual objects in `G.13:4.2`. Any serialisation is non‑normative and must not redefine semantics.
   *(Cites `E.5.2` for notation independence.)*

    For a new or revised mapping, follow the required output meaning through the actual transformation under :4.3.1. The source and recipe may warrant a result for one record, a repeatable derivation throughout stated conditions, or a bounded answer that holds under several field readings. Deliver the one commissioned when the grounds support it.

Interop transforms **MUST NOT** perform illicit arithmetic on ordinal/compare‑only scales (e.g., averaging or subtraction); any aggregation must be via lawful CAL operators with explicit scale legality (cite `A.18` / `CC‑G0‑CSLC`).

### G.13:9 - Common Anti‑Patterns and How to Avoid Them

* **Anti‑pattern: “Format == spec”.** Treating an export schema (KG dump, JSON, RO‑Crate, etc.) as the normative definition.
  **Remedy:** Keep `ExternalIndexCard` / `ClaimMapperCard` / `InteropSurface` as the conceptual specification; treat serialisation as an appendix/tooling concern.

* **Anti‑pattern: Hidden scale invention.** An embedding similarity becomes a “score” without explicit typing/binding.
  **Remedy:** Require `ScaleEmbeddingSpecRef` + edition pins and bind any derived features through CHR/CAL governing definitions.

* **Anti‑pattern: Implicit plane/context reuse.** Using an external concept mapping without its actual relation and receiving-use grounds.
  **Remedy:** Establish the actual sense, kind or plane relation under its governing rule and retain the receiving-use grounds. Publish the bundle or gate anchors required by any actual E.18/A.21 use.

* **Anti‑pattern: Edition‑free dashboards.** Feeding externally derived rows into dashboards without pinned editions/policies.
  **Remedy:** Pin `ExternalIndexRef.edition`. For a mapping include `MappingPolicyRef` and `ClaimMapperRef.edition`. For a feature transformation add `SoSFeatureTransformRef.edition`. Keep the active C.21 basis for DHC measurements. Emit the required RSCR triggers under CC‑G13‑TelemetryEmitsCanonicalTriggerKinds.

* **Anti‑pattern: Interop asserts defaults.** “Interop decides dominance regime / `PortfolioMode`.”
  **Remedy:** Treat defaults as citations only (the relevant governing definition is cited through `G.Core.DefaultGoverningDefinitionIndex`).

### G.13:10 - Consequences

* **Changes become locatable.** Monitored or notifiable source and transformation changes produce typed RSCR causes with scope and payload pins for reconsidering dependent uses.
* **External material supports construction.** External claims and features can support SoTA synthesis, candidate exploration and audit with their source basis recoverable.
* **Recoverable source meaning.** Source and mapper cards, with their edition pins, help keep a provider, tool or format from changing how the result is interpreted.
* **Cross‑tradition reuse becomes auditable.** The alignment exposes the relation used across planes or contexts and its receiving-use grounds. An independently applicable flow crossing or gate retains its required visibility anchors.

### G.13:11 - Rationale

An interop kit lets authors use external scholarly sources while keeping comparisons, editions and transformations visible.

`G.13` connects source meanings and records to receiving inputs through :4.3, then makes the transformation and source editions citable. Its cards and surfaces retain the applicable provenance and refresh inputs. Extensions bind provider or method details used by that transformation.

### G.13:12 - SoTA-Echoing (informative)

* **Scholarly claim graphs & open indexes.** Research knowledge graphs and scholarly indexes can supply claim representations and concept taxonomies as mapping inputs. Treat these as *sources* registered via `ExternalIndexCard`, not as governing patterns.

* **Neural representations for scientific text.** Scientific encoders, such as SciBERT-class and citation-aware SPECTER-class representations, are candidates for alignment heuristics whose suitability must be established for the receiving question. [Singh et al., SciRepEval](https://aclanthology.org/2023.emnlp-main.338/) compared scientific document representations across task formats. Qualify a match for the task it must support. For an inference from a paper, inspect the relevant evidence. [Ho et al., SciClaimEval, §3.3](https://aclanthology.org/2026.lrec-1.864.pdf#page=4) varied the evidence associated with a fixed claim. For a specified procedure, follow the comparison into its decision rule (§5.2). For a claim about actual behaviour, look first for comparable runs. As a separate exercise, make a copy of a table in which the claim depends on one comparison. Exchange the two values under the same headings and units. Check that the claim now calls for a different judgement. Derive both verdicts. If observed sensitivity is still at issue, compare the procedure’s answers and the evidence it used. A change alone need not follow the right comparison. For unaided extraction, use runs with the whole paper and the task, without marking either passage. Check which claim and evidence the procedure finds. To learn how often it finds relevant papers, examine retrieval separately. In FPF terms, the encoders belong behind `ScaleEmbeddingSpec` + pinned editions/policies (see `G.13:Ext.EmbeddingBasedAlignment`).

* **Schema matching and entity resolution.** Candidate approaches include deep entity matching, contrastive representation alignment and graph alignment. Select a mapping procedure for the stated relation and evidence, then record its use and limitations through the applicable extension.

* **Systematic-review reporting.** PRISMA-style records make source selection and exclusions inspectable. They can supply provenance and coverage inputs; G.2 still judges coverage for the receiving question. Preserve source editions and windows when consuming those records.

* **QD / Illumination and OEE declared set results.** When a QD or OEE use consumes an external taxonomy or environment corpus, expose its edition and mapping basis. Coverage and regret remain telemetry unless the applicable governing rule explicitly promotes them into the decision criteria.

### G.13:13 - Relations

**Builds on:** `G.Core`.

**Imports:** `G.2`, `G.3`, `G.4`, `G.5`, `G.6`, `G.7`, `G.9`, `G.10`, `G.11`, `A.19`, `A.18`, `G.0`, `F.17`, `F.18`, `E.5.2`, `E.18`.

**Publishes to:** UTS (twin labels where applicable); refresh inputs to `G.11`; shipping hook surfaces to `G.10` (as cited publications or records).

**Relates to:** `G.12` (dashboards), `G.8` (SoS-LOG bundle surfaces) when interop-derived publications or records are consumed there.

### G.13:14 - Author’s quick checklist (informative)

1. Establish the needed input and mapping from source definitions and actual records under :4.3; register each source snapshot with its `ExternalEdition`.
2. Reuse or establish the applicable `ClaimMapperCard@Context` with the `MappingPolicyRef` and required edition pins.
3. If you derive SoS features, declare a `SoSFeatureTransform@Context` and cite CHR typing refs and provenance hooks.
4. For an `InteropSurface@Context`, publish the summary with all active `…Ref.edition` values and UTS rows. For shipment include the additional references required by `G.10:Ext.InteropCitation`.
5. For a monitored or notifiable source, mapper, feature transform, policy, plane map or embedding change, emit each canonical RSCR cause with its scope and payload pins.
6. Keep provider and method conditions with the applicable extension and its cited procedure.

### G.13:End
