## G.5 - Method-Family Registry, Dispatch and Selected-Set Result Declaration

> **Type:** General (G)
> **Status:** Stable
> **Normativity:** Normative

**Intent.** Help engineers and framework authors register and dispatch rival method families, and declare selector-facing sets from a selection or an already established membership basis. A set can retain alternatives for later choice or include all its members for one named use. Preserve that plurality when reporting the result. A hidden scalar winner would change its meaning.



### G.5:0 - Use this when
Start with what the recipient needs to find out or do. If at least one member is listed, try leaving it out of the proposed use. Check what the rule or agreement requires. Does it leave a choice, include every member in that use or require you to report the full list of eligible alternatives? If you only have a problem and need a method, [look for one](../11-part-e---the-fpf-constitution-and-authoring-guides/37-e-11-find---find-a-pattern-for-your-work.md#e11find4---solution) or [develop one](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394---solution) first. Use `G.5` to tell the recipient which candidates remain for later choice, which members are all included for one named use, or why selection stopped (§4.4b). Identify the members of any set returned. The criteria can leave just one candidate, or even none. The members may be method candidates or other identified objects, such as framework editions; the applicable branch below preserves that distinction. State the outcome kind, ordering status, applicable use, basis pins and next use. Give the details for that outcome (§4.4c). The declaration does not prove that any member improved, that work occurred, that a local choice has been made, or that the result is available to an audience.

Use `Shortlist` or `RankedShortlist` for alternatives retained for later choice. Use `JointUseSet` only when every named member is included for one bounded use. This joint-use branch consumes exact member identities under their own rules; it does not require `MethodRef`, a method-family registry row, or Method classification for framework editions or other non-Method values.

When an earlier choice or another current inclusion basis has fixed the members, use `G.5-6 DeclareSetResult`. Supply their exact refs, named use for `JointUseSet`, inclusion or selection conditions, ordering, next use and sufficient basis pins. Declaring the set neither registers method families nor runs `G.5-3 Select`. For a `JointUseSet` over non-Method members, it is the required branch (CC-G5.46).

For ordinary method-family dispatch, open `G.5` when two or more already admitted Methods are live under grounded selector rows for the same declared task and the current question is the selector-facing set result: which candidates remain admissible, whether the admitted comparison orders them, and whether the result must be a shortlist, narrowed handoff, abstention, or escalation. For one local choice among available options, first identify the chooser and apply the choice rule (C.11 §4.2). State what that rule warrants, including what remains open if it cannot settle a single choice. Reuse existing grounded method-family rows. Create a new reusable row only when the grouping itself must recur, carry family-level policy, be versioned, or be published. Use the crossing, evidence/reliance, assurance, stable public identity and publication branches when their conditions apply.


For Method dispatch, resolve each exact A.3.1 Method and the row's independent grouping basis under S1 (§4.2). For generator dispatch, resolve each generator under its subject pattern and the row's grouping basis and signature under S1′. An unresolved member or grouping basis blocks its row. For actual selection, use S3 to recover the application and its bindings. Apply its Work-admission conditions when the account asserts dated Work or the receiving contract requires it. A result declaration alone establishes neither occurrence. S5 governs any separately needed result episteme, public identity and publication claim.



#### G.5:0.1 - What goes wrong if missed

- rival families are compared under silent comparator drift, hidden baseline changes, or unspoken crossing costs
- the selector hides its choice of a single winner even when only a partial order is admissible
- an upstream record in `C.11`, `C.19`, or `C.24` leaves the selector result implicit: downstream users cannot tell which upstream choice, pool treatment, or call plan or checkpoint result G.5 consumes or which set it declares
- a selector adopts an exploration, open-ended, or specialization policy for architectural convenience without declaring that choice

#### G.5:0.2 - What this buys

- one registry that keeps rival method families distinguishable and dispatchable
- one selector result form that uses the closed `SelectorOutcomeKind` rules in §4.4b and the closed `SetResultFamily` set when the result is set-shaped
- a trace with basis pins that DRR and SCR records can address, making the selection rationale recoverable
- one declared selector outcome with its kind, applicable public label, ordering, next use and basis pins. Give the members or keyed entries for a set, the named use for joint inclusion, the content of a handoff, or the condition for abstention or escalation.

Registry and dispatch remain the primary concern. A set declaration can communicate their outcome or identify already established members for downstream use. The declaration neither registers families nor dispatches them.

#### G.5:0.3 - First-minute questions

- Start with the work the grouping will serve. Check any request or prior decision. Identify which members, if any, are already fixed for this use and what establishes their inclusion.
- Check what each recipient may still decide under the applicable rule or agreement. Are the listed members alternatives for a later choice, or are all designated for one named use?
- Locate the comparisons that warrant putting one alternative ahead of another. Leave pairs unordered where no such comparison warrants a ranking.
- For a new selection apply the eligibility and evidence rules for the task (§4.2 S3). For an established set check the basis for its membership (§4.4b). For a promised menu or combination, try the choices the recipients can make together against the resources and time they share (§4.4b).
- Use §4.4c to state the result you can hand over. Compare what the recipient can recover with what §4.4c calls for in this outcome. Supply any omitted content already established. For a conclusion or choice still open, trace it back to the comparison, evidence or permission it needs.
- Does the current question additionally claim actual selection, composition, a relation between meanings, public identity or publication? Open only the applicable branch in §4.2.

#### G.5:0.4 - First output

State the outcome and next use under §4.4b. Use the quick card in §4.4c. When declaring an established set, identify the members and what settles their inclusion and ordering. If selecting, carry the actual inputs and audit basis of S3 (§4.2).

A prior C.11 choice, C.19 pool-policy result, C.24 call plan or checkpoint return or another governed inclusion basis can supply the inputs. G.5 states the resulting membership or handoff. Exact framework editions retain their own identities and use `G.5-6 DeclareSetResult`; E.4.PFR governs their dependency or compatibility claims. Add a stable public identity only when needed. For audience availability, use E.17's source-backed face and E.24.PUB's publication conditions through S5.

#### G.5:0.5 - Minimum ordinary slice and bounded non-use

**Situation.** The pump team has established which vibration reviews meet `PumpVibrationTriage-T1`. Its current `PumpTriageEligibility-E1` decision covers both rows below under the same reference scheme. Each Method can review the specified 24-hour series within 30 minutes. The decision retains both alternatives and supplies no preference. The planner needs the result of that decision. Use `G.5-6 DeclareSetResult`. To decide eligibility afresh under a CG-Frame, use S3 with the inputs of §4.4.


The existing rows identify the admitted A.3.1 Methods. The declaration cites those exact editions and the decision.

```text
GroundedCandidateRows = [
  { methodFamilyRowRef = <ThresholdTrendReview-local, R3>,
    MethodRef = [ThresholdTrendReviewMethod-E2],
    groupingBasis = PumpTriageCandidateGrouping-E1 },
  { methodFamilyRowRef = <SpectralResidualReview-local, R2>,
    MethodRef = [SpectralResidualReviewMethod-E1],
    groupingBasis = PumpTriageCandidateGrouping-E1 }
]

SelectorOutcome(

  selectorOutcomeKind = SetResultOutcome,
  setResultFamily = Shortlist,
  members = [<ThresholdTrendReview-local, R3>, <SpectralResidualReview-local, R2>],
  ordering = unordered,
  task = PumpVibrationTriage-T1,
  inclusionConditions = [24_hour_input, review_within_30_minutes],
  basisPins = [<ThresholdTrendReview-local, R3>,
               <SpectralResidualReview-local, R2>,
               PumpTriageEligibility-E1],
  auditRefs = [DRR-PumpTriage-01, SCR-PumpTriage-01],

  nextUse = maintenance_method_handoff

)
```

**What changes in practice.** The planner can recover the two alternatives and their conditions. Choosing between them still needs a criterion. If the input or deadline changes, recheck the decision for the changed task (S2–S3 for a new selection). Revise a registry row under S1 if its own basis changes.


**Near misses and non-use.** Do not use `G.5` merely because several names appear in one list.

- If the Method-dispatch candidates are only labels, descriptions, cards, or unresolved references, require A.3.1 and C.2.1 before dispatch.
- If the current question is one local choice among already available options, use `C.11`; if it is the policy for retaining or retiring live candidate lines, use `C.19`; use A.15.2 for intended work, `C.24` for planning tool or service calls once the action is fixed and the applicable A.15/A.6 patterns for actual Work and operation applications.
- If the current object is only a composition sketch, keep the S4 template; use B.1.5 only for a qualified composite Method and A.22 only for an independently selected Structure.
- Use `G.5` for a registry, dispatch, composition template, selection telemetry or result declaration (§4.4). A list of names alone needs none of these.
- For a relation between local senses, use F.9. Use A.10 for evidence relied on, B.3 for assurance, S1 or S1′ for a registry, F.17 for UTS identity and E.24.PUB for actual availability. A same-scheme declaration can use existing identities and the agreed membership directly.

#### G.5:0.6 - Reuse a local grouping, then register it publicly when needed

A handoff can name the retained alternatives using their existing rows. Define a grouping of its own when later selections need to reuse that membership or its selection basis. The pump team in §0.5 can hand over R3 and R2 as an unordered shortlist. For recurring triage runs it can define:

```text
MethodFamilyRowRef = <PumpReviewCandidates-local, R1>
MethodRef[] = [ThresholdTrendReviewMethod-E2, SpectralResidualReviewMethod-E1]
GroupingBasis = PumpTriageCandidateGrouping-E1
EligibilityBasis = PumpTriageEligibility-E1
TaskSignatureRef = PumpVibrationTriage-T1
ComparisonBasis = no admitted ordering; retain admissible alternatives unordered
```

The grouping criterion is “these admitted review Methods are candidates for pump vibration triage using the stated 24-hour input and 30-minute budget.” This project-local row fixes those exact members and basis; changed membership or a policy change affecting selection or the comparison basis makes R2 here. It requires neither a UTS row nor an AssuranceProfile when this ordinary use has no assurance gate. A later real gate still consumes its required evidence and follows its unknown/fail behavior.

If the team instead intends a stable public registry entry, its proposed public continuation can be `<PumpReviewCandidates, P1>`, linked by an explicit naming/continuity mapping to the local R1 grouping. P1 retains the same exact Method refs and grouping criterion, adds the typed `EligibilityStandardRef` for the pump task and an `AssuranceProfileRef` stating expectations for its declared uses, and satisfies UTS naming/publication requirements under S1 and CC‑G5.6. Registration is complete only when those public-contract obligations are met. For this P1 example, `PumpTriageEligibilityStandard-E1` states the two Methods' required 24-hour series and 30-minute budget, with unknown when a required input cannot be determined. `PumpTriageAssuranceProfile-E1` names the evidence expectations and failure behavior for the declared triage uses; `UTS-PumpReviewCandidates-P1` supplies the public name and continuity mapping to R1. P1 registration consumes these completed declarations and that UTS entry alongside the unchanged exact member/grouping basis. A missing one leaves public registration incomplete. The assurance profile supplies no B.3 result.

R1 itself completes through RegisterFamily with the six values shown above: neither AuthoringBase nor AuthoringMinimal is activated because this local grouping has no CG-Frame use. P1 adds the three public references just described and activates UTSWhenPublicIdsMinted. Now suppose a later G.5-3 Select use is governed by `PumpTriage-CG-E1`, whose MinimalEvidence clause requires a valid sensor calibration for the cited vibration series. Its CN/CG editions and frame pins are required. If the calibration input is missing, the evidence predicate is unknown and this example's gate rule returns abstain; neither successful local R1 registration nor completed public P1 registration makes that selection pass.

Making local R1 available to the project audience may itself be an E.24.PUB publication occurrence when that pattern's conditions obtain. Conversely, the intention or declaration of P1 establishes no availability. Neither branch creates a Method or an ontic family relation. Non-Method joint-use members continue through `DeclareSetResult` with their existing identities and inclusion basis.

### G.5:1 - Problem frame


For dispatch using a generator kit, the exact `CG‑Frame` card from **G.1** and `SoTA Synthesis Pack@CG‑Frame` from **G.2** name the frame, `EntityOfConcernRef`, ReferencePlane, source rows, and rival internally coherent **method families** (and sometimes **generator families**) that may address the same declared task. If their breadth is used as a premise, cite G.2's pack `CoverageJudgementRef` and its HarvestPolicy basis. Registration does not recount cards as families; a combined method/generator coverage result does not establish method-only coverage for dispatch.

When the task requires measurement or acceptance gates, the scale and coordinate definitions from **G.3** and the typed operator-argument and result declarations from **G.4** specify admissible calculi and acceptance clauses. They supply grounds for formulating *eligibility*, *assurance*, and *admissibility* constraints. Choosing one method from the alternatives also needs a selection basis.

You need a **notation‑independent** way to:

1. register method families and generator families as *auditable, versioned* entries,
2. select, compose, or fall back among them at run time for a concrete task instance,
3. declare stable selected-set results, including retained-alternative and all-member results, and publish stable identities to UTS when required, and
4. emit RSCR‑relevant triggers and pins without inventing new “shadow specs”.

### G.5:2 - Problem

How to design a **general, auditable dispatcher** that:

* preserves **pluralism** (families from competing Traditions retain their distinct assumptions and grouping bases) while remaining **dispatchable** (selection is possible and explainable);
* does **not embed algorithmic dogma** in the core selector kernel;
* when selection relies on a correspondence between distinct F.17 source-local meanings, requires the complete crossing path—exact local senses, an obtaining F.9 Bridge, a separate bounded-use proposition, and the appropriate reliance or assurance branch—while treating pins as audit references rather than as the crossing facts;

* produces **set-valued outcomes** when only partial orders are admissible or when every named member is included for one bounded use, without confusing those meanings; when exact non-Method members already have a current inclusion basis, it declares that result without routing them through method-family selection;
* distinguishes:

  * **selector object set and components** (registry, selector boundary, and result-declaration records),
  * **universal Part‑G invariants** (carried by `G.Core`),
  * **method-specific and generator-specific semantics** (carried only through `Extensions` blocks).

### G.5:3 - Forces

* **Pluralism vs. forced totalisation.** Many selection regimes are inherently partial-order; forcing a scalar winner often creates inadmissible semantics.
* **Evidence realism vs. hard gates.** Eligibility and acceptance frequently depend on incomplete evidence; selection must remain auditable under tri-state unknowns.
* **Reuse vs. leakage.** Reuse across distinct source-local meanings remains valuable, but it starts from exact F.17 cells and an obtaining F.9 Bridge, then keeps the proposed use, direction, rule, tolerated loss, reliance or assurance, and actual selector use separate. Bridge, CL, loss, registry, bundle, or policy pins cannot silently re-ground semantics.

* **Exploration vs. exploitation.** Dispatch sometimes must probe alternatives under explicit policy envelopes and risk envelopes, but probing must not become an implicit fourth status.
* **Evolvability vs. churn.** Registries evolve (new families, deprecations, edition bumps); continuity must not be broken by “rename by meaning”.

### G.5:4 - Solution
#### G.5:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part‑G core invariants; Default Governing Definition Index citation)

**GCoreLinkageManifest (normative).**
For the operation in use, expand the applicable profile and set ids by union with its explicit deltas (per `G.Core:4.2.1`). The activation conditions below select those ids before expansion; `Nil‑elision` does not waive an activated obligation. `Select` retains its exact task, row editions and DRR/SCR-addressable audit result. `DeclareSetResult` instead consumes its exact result family, identified members, inclusion basis, ordering and named use where required; it acquires no TaskSignature, Method or registry row merely by declaring that set.

Select profile activation before expanding the G.Core sets. RegisterFamily always retains S1's immutable row edition, exact admitted members, grouping criterion and applicable eligibility/comparison basis. A project-local row without a CG-Frame activates neither AuthoringBase nor AuthoringMinimal; it still satisfies those S1 obligations. For a MethodFamily, intentional public registration adds EligibilityStandardRef, AssuranceProfileRef and UTS obligations even without a CG gate. Public generator rows follow S1′. When a real CG-Frame registry or Select use is current, both authoring sets apply in full; omitting their required CN/CG pins is a failure, not nil-elision.

For crossing-aware selection, `CorePinsRequired` below lists the crossing pins individually. Each conditional pin is mandatory when its stated condition holds. When consuming `G.7` calibration records or a named `B.3` assurance account, retain all pins, editions, and evidence required by that account, including `CC‑G7‑SCRLinkage‑1` for cited calibration evidence.

* `CoreConformanceProfileIds :=`

  * `GCoreConformanceProfileId.PartG.AuthoringBase` *(when the current operation authors a registry in a selected CG-Frame or performs G.5-3 Select within that frame)*
  * `GCoreConformanceProfileId.PartG.TriStateGuard` *(when evaluating eligibility or acceptance predicates)*
  * `GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted` *(when public identities are minted or evolved, including intentional public registration under S1/S1′ and CC‑G5.6; a reusable project-local row alone does not activate this profile)*
  * `GCoreConformanceProfileId.PartG.ShippingBoundary` *(when an output is shipped)*
* `CorePinSetIds :=`

  * `GCorePinSetId.PartG.AuthoringMinimal` *(for the same CG-Frame registry-authoring or G.5-3 Select use; local registration or a set declaration alone does not activate it)*
* `CorePinsRequired :=` *(additions to the PinSets; identify pins and refs by id only. When a use makes an optional pin mandatory, state that change. Prefer referencing inherited pins to repeating them)*

  * `TaskSignatureRef` *(the C.22 TaskSignature edition for `Select`; see `G.5:4.2`, S2)*
  * `TaskMapRef?` *(exact G.4 map edition, only when this selection uses G.4 CAL gates)*
  * `MethodFamilyRowRef[]` *(exact `<MethodFamilyId, rowEdition>` values when method-family rows are consumed or registered)*
  * `MethodRef[]` *(exact A.3.1 Methods resolved from every method-bearing registry row consumed or registered)*
  * `SelectedStructureRef[]?` *(exact independently selected A.22 Structures consumed only when their organization changes this selector use)*

  * `GeneratorFamilyRowRef[]?` *(exact `<GeneratorFamilyId, rowEdition>` values when generator families are in scope)*
  * `PathId[]?`, `PathSliceId[]?` *(when audit or evidence citations use a G.6 graph, or an independently applicable gate or shipping contract requires those citations)*
  * `UTSRowId[]?` *(when the operation mints, evolves or consumes a public identity; intentional public registration activates S1/S1′ and CC‑G5.6 obligations)*
  * `FailureBehaviorPolicyId?` *(only when degrade or abstain behavior is explicitly policy‑bound)*
  * `SoSLogBranchId?` *(when a C.23 branch governs that behavior, including any escalation branch used)*
  * `BridgeId/BridgeCardId?` *(the obtaining Bridge used by this selection; a Bridge Card is cited only when that Card is relied on)*
  * `BridgeMatrixId?` *(when this selection uses a BridgeMatrix)*
  * `CL/CL^k/CL^plane?` *(the applicable values when cited or required by the calibration in use, receiving rule, loss calculation or named assurance account)*
  * `Φ/Ψ/Φ_plane policy-ids?` *(the applicable policy ids and editions when required by the calibration in use, receiving rule, loss calculation or named assurance account, or when crossing or plane penalties are applied)*
  * `CrossingBundleId?` *(when the selector cites a CrossingBundle or its named downstream use requires one under `E.18` or `CC‑G5.27`)*
* `DefaultsConsumed :=`

  * `DefaultId.GammaFoldForR_eff`
  * `DefaultId.PortfolioMode`
  * `DefaultId.DominanceRegime`
* `RSCRTriggerSetIds :=`

  * `GCoreTriggerSetId.RefreshOrchestration`
    *(payload: exact changed source and affected-use scope; `SCRId`, `DRRId`; `TaskSignatureRef`, `CGSpecRef.edition` and `CNSpecRef.edition` for a `Select` result; the exact `MethodFamilyRowRef[]` and/or `GeneratorFamilyRowRef[]` consumed; and the applicable `TaskMapRef?`, `AcceptanceClauseId[]?`, `SoSLogBranchId?`, `FailureBehaviorPolicyId?`, `DescriptorMapRef.edition?`, `DistanceDefRef.edition?`, `TransferRulesRef.edition?`, `InsertionPolicyRef?`, `PathId[]?`, `PathSliceId[]?`, `RSCRTestId[]?`. Nongraph scope uses the existing G.Core `PatternScopeId` branch.)*

#### G.5:4.2 - Dispatcher and Registry object set (notation‑independent)

G.5 defines the **object-set components** below. Their purpose is to make dispatch **possible and auditable** without embedding any method-family semantics in the selector kernel.

**S1 — `MethodFamily Registry` (design-time; project-local or within a selected CG-Frame).**
When forming a reusable grouping, start with the work the group will serve. Trace the result to the point where the recipient needs it. Identify what must be available by then, in what form and on what grounds. From the inputs available in time, work out whether each candidate can deliver that result with those grounds, in that form and by then. In the pump example, either review may use the same input and meet the same deadline. If the next task calls for a result before a pump restarts, a method requiring observations after restart cannot deliver that result in time. Keep the useful grouping and distinguish eligibility for the new task, or form a different grouping when the required work itself defines membership. An observation about one member can support the others only across the variations covered by its grounds. For a declaration of members already agreed, the agreement can provide the entire inclusion basis.

A reusable row represents one declared grouping. Choose its registry-identity contract: project-local reuse, or intentional registration under a stable public registry identity. This distinction concerns the identity contract, not who can see the row. Both branches fix these replayable values:

* `Identity and continuity`: `MethodFamilyId` names the continuing row lineage; `rowEdition` names one immutable edition; `MethodFamilyRowRef := <MethodFamilyId, rowEdition>` designates that edition. Lineage and Tradition notes and `UTSRowId` remain descriptive or publication values.
* `Exact method members`: non-empty `MethodRef[]`, each resolving to one `U.Method` already admitted under A.3.1.
* `Grouping basis`: exact claim, criterion, or direct relation reference that justifies this row's grouping for the current selector use; if no ontic family or membership relation is directly governed, the basis is explicitly project-local and creates none.

One exact row edition fixes its method members, grouping basis, and every selection-changing pin. Changing any of those values creates a new `rowEdition`; retain the `MethodFamilyId` only while the declared grouping remains the same continuing row lineage. Old `MethodFamilyRowRef` values continue to resolve their old editions. Add task, eligibility, policy, scheme, source, `ClaimScope`, validity, or intended-use pins only when they change selection or a named receiver needs them; none replaces the members or grouping basis.

* `Eligibility and comparison basis`: the actual rule and applicable editions used for this selection, including whether any comparison justifies ordering. A local row may cite its existing project rule; it need not manufacture a public eligibility artifact.
* `Assurance expectations`, only when the local use requires them, with the applicable evidence, unknown and failure rules. A real assurance or minimal-evidence gate keeps every input required by its governing clause.

**Public-registry continuation.** Intentional registration under a stable public identity additionally requires `EligibilityStandardRef` as a typed predicate record (identify the CHR/CAL terms, applicable editions and how predicate findings feed the G.Core eligibility guard), `AssuranceProfileRef` for declared evidence-lane expectations and assurance-lane pins, and the UTS naming/continuity obligations of CC‑G5.6. The AssuranceProfile states expectations; it is not a B.3 assurance result. The public contract retains the same immutable members and grouping basis. The remaining fields below apply when their subject conditions hold in either branch.
* `AdmissibilityBindings`: when the row is authored for an actual CG-Frame or consumed by its gate, cite its single governance card and gate (`CNSpecRef`, `CGSpecRef`) and every required admissibility constraint, such as scale/unit conditions for a measurement use. An ordinary local grouping with no such use adds no CN/CG reference.
* `EvidencePins`: cite what supports the asserted claim about the registered members. When applicability varies with the task, identify the supported member–task combinations and any grounds for transfer under C.23:4.2. An ordinary grouping can continue to list candidates while their applicability is being investigated. Cite `G.6` `PathId` or `PathSliceId` values when that support is represented in a graph or an independently applicable receiving contract requires those citations.
* `CrossingAllowance`: references to the exact F.17 endpoint senses, one obtaining F.9 Bridge, the separate C.2.1 bounded-use proposition, and the current A.10 or B.3 reliance basis, plus CL or observed-loss evidence when material, **only** when expressions with distinct recovered source-local meanings are actually related for this selector use. These are audit references; the field makes none of the referenced facts obtain.

For a selector use relying on a relation between source-local meanings, first resolve both exact F.17 `SchemeSenseCell` endpoints and establish the two-participant F.9 Bridge under its own predicate profile. Then identify a separate C.2.1 episteme whose exact `EntityOfConcern` is that Bridge and whose ClaimGraph states the proposed use `u`, direction `d`, use-specific rule `r`, tolerated loss `t`, and polarity. For ordinary reliance require the matching current A.10 evidence-provenance path and local `RelianceDisposition`; when an actual named assurance claim is current, use B.3's separate assurance branch. A consequential use without one retains its direct governing rule. Observed loss and CL are evidence, defeater or assurance-policy material, not Bridge participants or permission. Authorization and the actual `Select` application remain with their subject patterns. A Bridge id, `CrossingAllowance`, registry row, policy pin, `CrossingBundle`, DRR or SCR entry cannot substitute for any step.

* `PolicyHooksRef?`: optional pointers to policy records (not defined here; wired via Extensions).

Here “a registry row represents a family” means that the row is the auditable selector-facing record for one declared grouping. The family id preserves that row lineage; the row ref selects one immutable edition for replay. Neither value identifies the grouped Methods, makes a membership relation obtain, or turns a common label, shared description, lineage note, eligibility rule, admission evidence, or policy into a method-family fact. Changing a row edition changes the registry artifact; it changes a Method or a separate family relation only when that object's direct identity rule or the relation's predicate independently says so.


**S1′ — `GeneratorFamily Registry` (design‑time; optional; per CG‑Frame).**
A reusable row groups generators of tasks and environments, which may co-evolve solver families. It uses the same local/public identity-contract distinction as S1 while retaining its own generator member and signature rules:

* `Identity and continuity`: `GeneratorFamilyId` names the continuing row lineage; `rowEdition` names one immutable edition; `GeneratorFamilyRowRef := <GeneratorFamilyId, rowEdition>` designates that edition. `UTSRowId` is required by intentional public registration; project-local reuse does not require it.
* `Exact generator members`: non-empty references, each resolving to a generator already identified under its subject pattern.
* `Grouping basis`: the independently established classification, membership relation, or explicit project-local criterion that groups those generators for this selector.
* `GeneratorSignatureRef`: conceptual input and output semantics plus budget semantics.
* `EnvironmentValidityRegionRef?`: pinned constraints for generated environments or tasks.
* `TransferRulesRef.edition?`: required when the Open-Ended mode is enabled (semantics come from the cited extension refs).
* `CouplerRefs?`: exact `MethodFamilyRowRef[]` values that may be coupled with this generator-row edition.

Both branches also fix the applicable eligibility/comparison basis and every selection-changing source or policy pin; assurance expectations are conditional on the use. Changing generator members, grouping basis, or another selection-changing pin creates a new generator `rowEdition`; old `GeneratorFamilyRowRef` values continue to resolve their old editions. Intentional public registration activates CC‑G5.6 naming, continuity and UTS obligations, with the applicable generator signature and use contracts. It does not import A.3.1 Method membership into generator rows.

**S2 — C.22 `TaskSignature` input and conditional G.4 map.**
C.22 constitutes the `TaskSignature` episteme and defines its edition rule. G.5 consumes its `TaskSignatureRef` and does not reconstruct it from a task, CAL pack, or map. Before relying on that input for this task, check that the declaration was adopted for this problem and use and that its conditions hold (C.22 §5.2). Replaying an earlier selection uses its original basis.

When this selector uses G.4 CAL gates, it also consumes one exact `TaskMapRef`. Resolve that immutable map edition, require its `taskSignatureRef` to equal the C.22 `TaskSignatureRef` supplied to this selector, and follow its exact `CALCharterRef` and edition-bearing clause, operator, flow, and evidence-profile refs. The map carries references, not a duplicate TaskSignature or clause thresholds. If no G.4 gate is current, omit `TaskMapRef`; an ordinary selector does not need a CAL pack merely to return a truthful bounded result.

For the G.4 safety example, G.5 receives `TaskSignatureRef=SafetyPortfolioTaskSignature-E4` and `TaskMapRef=<SafetySelectionMap, E4>`. The map resolves `CALCharterRef=<SafetyCALCharter, E2>` and the cited gate declarations. A different signature ref or an unresolved charter or component blocks only that gated selector use.

**S3 — `Selection kernel boundary` (run‑time; policy‑governed).**
A notation‑independent selector that:

* consumes `TaskSignatureRef`, exact method- or generator-family row refs, pinned CN/CG editions, evidence, comparator inputs and effective criteria, and an exact matching `TaskMapRef` only when G.4 CAL gates are current,
* applies the declared eligibility conditions and any assurance gates required for this use (tri-state),
* recovers enough comparisons for the requested choice and preserves any ordering they justify,
* returns an outcome under §4.4b over exact candidates admitted by its method- or generator-family rules, preserving the declared ordering and `PortfolioMode` (per `DefaultId.PortfolioMode` and explicit overrides). The kernel's `JointUseSet` branch is limited to admitted Methods; non-Method joint inclusion uses `DeclareSetResult` under CC-G5.46,
* emits audit records with pins addressable by DRR and SCR records.

When `TaskMapRef` is present, resolve its exact immutable G.4 map edition before applying any cited gate. Its `taskSignatureRef` must match this selector's C.22 `TaskSignatureRef`; its `CALCharterRef` must recover the CG frame, EntityOfConcern, ReferencePlane, specification editions, and assumption envelope; and each cited clause, operator, flow, and evidence profile must resolve at its exact edition. Carry the exact map ref among the result basis and refresh pins. Do not copy thresholds or acceptance semantics into G.5.

If a cited gate consumes R, resolve the quantity and support model under `CC‑G5.4` before evaluating its threshold. Keep formal and empirical inputs, required premises, complementary support, dependence, scope, and counterevidence distinguishable. No common model means no invented aggregate: retain a qualified synthesis, and apply the clause's unknown behavior only where that missing quantity is actually required. The ordinary selector result in §0.5 is not an assurance claim and needs no new R calculation.

For every `MethodFamilyRowRef` consumed here, resolve the exact immutable row edition and then its A.3.1 `MethodRef[]`, grouping basis, and selection-changing pins before admitting the candidate. For every `GeneratorFamilyRowRef`, resolve its immutable edition, generator refs under their subject patterns, grouping basis, signature, and selection-changing pins under S1′. The selector may compare or return exact row refs as auditable selector-facing addresses, but row selection neither creates its members nor proves that every listed member belongs, is admissible, is selected, or will be enacted. An unresolved member reference or missing grouping basis blocks that row's use; it is not repaired by a label, description, UTS identity, policy, or evidence pin.

When a selector consumes an organization among Methods, cite an exact `SelectedStructureRef` only after A.22 has independently identified the `U.Structure` from exact constituents, exact already-obtaining relation occurrences, applied constraints, and one named use frame. G.5 neither supplies those discriminators nor selects the Structure by listing it. If the organization instead constitutes one composite Method, consume the exact A.3.1 Method only after B.1.5 has qualified that candidate from its independent parts and whole-forming basis.

**Can selection proceed?** Apply the gates to each candidate. A triage rule may retain just those with positive findings. If the task requires a comparison with a candidate whose eligibility remains open, excluding it changes the task (G.11 §5). Establish authority for a reduced use and cover all comparisons it still requires. Evaluate `SelectEligibility` on the actual proposal under A.19.SelectorMechanism. Its `abstain` blocks `Select`. On `degrade` retain the permitted restrictions. Recover each A.6.1 application separately with its effective arguments and result. To choose the candidate set, check that the comparisons cover the pairs the criteria need. Apply the choice rule to those results, keeping every survivor the rule calls for. Even a total order needs a rule for how many to keep (A.19.SelectorMechanism). Preserve the returned set in `SelectionSlot`.

When the account asserts dated selection `U.Work`, or the receiving contract requires that identity, establish the Work under A.15.1 from its performance history, enacted Method, temporal extent and containing-System relation. Identify under A.13 each System credited at the scale of the claim. The commission’s decision can be established from its dated proceedings while authorship of a particular proposal remains open. Apply F.6 when the receiving use requires attributing a contribution under its obtaining assignment.

A compact Work account may omit an assignment identifier unused by its receiving claim; it retains every criterion, classification, assignment, admission or attribution fact the claim consumes. Holder equality or overlapping times alone does not establish the F.6 relation.

Replay upstream CPM applications through their own declaration-local bindings. Separately admitted comparison or selection Work is required when that Work is asserted or consumed. Evidence use, A.10 reliance/provenance, B.3.4 currentness and a C.2.1 result episteme retain their independent grounds when asserted or consumed by the receiving use.

**S3.A — `TaskFamilySpecializationProfile@Context` (run‑time; conditional).**
When the selection question is whether or how candidates can acquire usable specialization on a declared task family, the selector may emit one `TaskFamilySpecializationProfile@Context` for each candidate, one `SpecialistHandoff`, or one narrowed handoff plan. Here `profile` means one selector-time comparison record for bounded specialization, not a new U-kind and not a generic narrative profile. Use the adaptation-signature fields defined by `C.22.1` for this comparison. Identify who performed the operation and which help was available in the check and will be available in the receiving work. For a claim about transfer, establish what the participant did on the other task and what was supplied there. State which capability that evidence supports in the receiving conditions. The work can establish mastery of the original operation while transfer remains open.

The profile should therefore cite one `AdaptationSignatureRef` or equivalent pinned field set carrying the declared `TaskFamilyRef` or `TaskSignature`, the work-measure threshold target, prior exposure declaration, time-to-threshold, budget-to-threshold, post-threshold efficiency when relevant, any declared transfer or retention claim, any downside cost or downside on adjacent tasks, and any specialization-entry baseline, specialization-entry evidence, or stepping-stone evidence item that materially affects comparison.

Admission rule for `SpecialistHandoff`: use that handoff kind only when the truthful declared result is one heterogeneous handoff bundle whose members occupy different specialization positions that still need to travel together. Do not use it when a `SetResultOutcome` with `Shortlist`, `RankedShortlist`, or `JointUseSet`, or a `HandoffOutcome` with another admitted handoff kind, already states the result more precisely.

When the declared task family is heterogeneous, the selector may return one `SpecialistHandoff`, one other narrowed handoff plan, or one `SetResultOutcome` with an admitted `SetResultFamily` that preserves rival specialists rather than declaring a single winner without grounds. Apply the same task profile, evidence and policy conditions to candidates whether their way of working is familiar in human practice or differs from it. When the comparison itself concerns overlap with a human practice, establish the reference set and correspondence under C.22:5.2.1.

**S4 — `Composition and fallbacks` templates (design‑time).**
A library of composition shapes—`preconditioner -> solver -> verifier`, cascades, and meta-selectors—remains available **as design-time templates**, admissibility-checked and pinned. A template is a description or policy-bound arrangement for possible composition; its existence, diagram order, registry placement, or selection does not create a Method, `methodPartOf` occurrence, obtaining relation, or selected Structure.

**Will a fallback still be available?** [Work back from the result](../08-part-b---trans-disciplinary-reasoning-cluster/09-b-1-5-cm---construct-and-qualify-a-composite-method.md#b15cm41---pattern-use-unfolding) to what the alternative needs at the switch. Follow the first attempt up to the moment someone could recognise the need to switch. What will be left then, including time, usable inputs and authority? Allow for the work of stopping or reversing the attempt. If a switch would come too late, [return the forecast to the initial choice](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions). What would have to be reserved, started or observed earlier? Check that the preparation still permits the first attempt to succeed where it should. Require one plan for the branches it promises to cover, with each [participant able to choose](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) on the information available to that participant in time.

If exact A.3.1 Methods, exact B.1.5 `methodPartOf` occurrences, all other required whole-forming claims and constraints, whole semantics, interface boundary, and reidentification rule qualify one already identified candidate as a composite `U.Method`, consume that exact Method through the B.1.5 branch. If independently identified Methods and already-obtaining relations are instead organized for one use without constituting one Method, consume an independently selected A.22 `U.Structure` only after its exact constituents, selected obtaining relation occurrences, applied constraints, and named selection-use frame are present. `MethodRelationStructure` may remain a local readable designator for that actually selected Structure; it is not a U-kind, relation kind, Method holon, registry-row identity, or generic `@BoundedContext` object.

A C.2.1 episteme may describe either governed object. A.3.2 applies only when the episteme's `EntityOfConcern` is one already admitted Method and its claims substantively describe that Method; an episteme whose concern is the selected Structure is not thereby a `U.MethodDescription`. Concrete strategy semantics stay in the referenced method families; G.5 only carries the composition template, selector relation, registry row, exact consumed Method or Structure reference, or selected-set result. None of those G.5 artifacts supplies the B.1.5 or A.22 construction facts.

If selection uses a model, try changing how the work is done while holding the model’s inputs fixed. Could that change which methods qualify, their order, the grounds for choosing or what the recipient could still do? When transferring the result, check the same dependence in the receiving work. [C.29 §4.1](../09-part-c---kernel-extension-specifications/60-c-29---mathematical-lens-use.md#c2941---construct-and-test-the-correspondence) helps establish how the representation relates to the work and which inferences carry over. An adequate local calculation or representation may be used directly.


**S5 — `Result, public identity, and telemetry` record boundary (run-time).**
Declare the following S5 outputs:

* `DRR` (decision rationale) and `SCR` (evidence and confidence citation) with explicit pins,
* declared selector and selected-set records produced either by `G.5-3 Select` over grounded method- or generator-family rows or by the already-grounded-member `G.5-6 DeclareSetResult` branch,
* telemetry pins to refresh orchestration (`G.11`), without governing orchestration.

S5 governs the selector-facing record boundary, not truth or actuality by record existence. A DRR, SCR, selected-set record, shortlist id, telemetry event, refresh cue, policy pin, or result label does not create dated Work, an actual operation application, the selected-set binding, a domain result, an evidence-provenance relation, assurance, authorization, or publication availability. Persist a selector-result claim as its own C.2.1 episteme when another use must rely on it; connect evidence through A.10, assurance through B.3, authorization through its direct governor, and actual availability through E.24.PUB only when each claim has its independently established basis.


Use §4.4b for outcome kinds and §4.4c for conditional public-identity fields.

**S6 — `Governance and evolution` declaration boundary (design-time).**
State how to version or retire a row while preserving its lineage and earlier editions. For public registration include the UTS obligations in S1 or S1′. These changes use the existing Part-G types.

#### G.5:4.3 - Selector head and narrower selector families

Selection and dispatch stay one generic selector head. Narrower selector families may refine it, but they do not redefine the universal invariants pinned through `G.Core`, do not add new mandatory inputs to inherited `Select`, and do not mutate inherited SlotKinds. Required policy and edition refs use the declared input meanings.

Method- and generator-specific pressures such as `QD` archives, open-ended declared sets, explore and exploit lenses, or preference comparators do not become part of the selector head. They arrive only through explicit extension declarations and the pins those extensions require.

#### G.5:4.4 - Selector Relation Fields

| Selector relation                 | Consumes                                                                                                                                                     | Produces                                                                                                                                                                                                                                                   |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **G.5-1 RegisterFamily** | declared local or public registry-identity contract; continuing MethodFamilyId and new immutable row edition; nonempty exact admitted A.3.1 MethodRef[]; obtaining grouping relation or explicit grouping criterion; eligibility/comparison basis; selection-changing source, policy and CHR/CAL/CN/CG pins as applicable; public-continuation fields when selected | One immutable MethodFamilyRowRef = <MethodFamilyId, rowEdition>, resolving the members, grouping, eligibility/comparison basis and applicable pins. Public registration additionally fixes EligibilityStandardRef, AssuranceProfileRef and UTSRowId under S1/CC‑G5.6. A local row retains conditional assurance expectations without requiring a public UTS entry. Neither branch creates Methods or grouping facts. |
| **G.5-2 RegisterGeneratorFamily** | declared local or public registry-identity contract; continuing GeneratorFamilyId and immutable row edition; nonempty exact generator refs under their subject patterns; grouping basis; GeneratorSignatureRef; applicable eligibility/comparison, source and policy pins, including TransferRulesRef.edition when required | One immutable GeneratorFamilyRowRef = <GeneratorFamilyId, rowEdition>, resolving those members, basis, signature and applicable pins. Intentional public registration additionally meets S1′/CC‑G5.6 naming, continuity and UTS requirements. Local reuse retains the same replayable member/basis core; neither branch creates generator identity or membership. |
| **G.5-3 Select**                  | `TaskSignatureRef`; exact matching `TaskMapRef` when G.4 CAL gates are current; exact `MethodFamilyRowRef[]` and/or `GeneratorFamilyRowRef[]` for the candidate rows in scope; each immutable method row resolves non-empty exact A.3.1 `MethodRef[]` under S1, and each generator row resolves non-empty exact generator refs under their subject patterns and its signature under S1′; every row resolves its grouping basis and selection-changing pins; pinned `CNSpecRef` and `CGSpecRef` editions; effective criteria, applicable policies, evidence and comparison inputs; sufficient audit basis refs, with `PathId` or `PathSliceId` only for actual graph citations or an independently applicable gate or shipping contract | For admitted selection: the actual `CandidateSet` return, its result binding and the declared selector outcome and next use, with `PortfolioMode`, exact row/map refs and sufficient DRR/SCR basis pins. For abstention: `AbstainOutcome` with the failed or unknown condition and no SelectionSlot binding. An actual empty-set return retains its criteria and scope; a justified further inquiry or action may supply an `ActionHint` or `EscalationOutcome`. |
| **G.5-4 Compose**                 | `CandidateSet`, composition template refs, pinned admissibility constraints                                                                                       | Composite strategy template (template-level; admissibility-checked; pinned)                                                                                                                                                                                      |
| **G.5-5 Telemetry**               | run outcomes, citations, and policy or edition pins                                                                                                               | refresh cues (typed RSCR causes and payload pins), parity deltas (if parity harness is in use), telemetry pins (selector-side; orchestration governing definition is `G.11`)                                                                                              |
| **G.5-6 DeclareSetResult**        | one exact `SetResultFamily`; exact already identified `memberRef[]`; `namedUse` for `JointUseSet`; ordering; next use; inclusion or selection conditions; and sufficient `basisPins` to the already current choice, pool treatment, accepted decision, or other governed inclusion basis | one `SelectorOutcome` with `SelectorOutcomeKind = SetResultOutcome` and the exact membership form required by that family. For `JointUseSet`, it emits keyed unique `memberEntries`, `ordering = unordered`, the named use, inclusion conditions, and basis pins without a method-family row or `Select` pass. |

`RegisterFamily` and `RegisterGeneratorFamily` produce only the local or public registry row selected under S1 or S1′, respectively. They create neither member identities nor independently governed membership facts. `Select` may address candidates through those rows only after their exact members resolve under the applicable method- or generator-family rule and their grouping bases resolve; its returned candidate or selected-set value does not retroactively ground a row member.

`Compose` produces only the pinned template named in its output column. It neither qualifies one composite Method under B.1.5 nor selects one A.22 Structure. When a later selector use consumes either governed object, the exact Method or Structure reference is an independently grounded input rather than a result inferred from this template.

`DeclareSetResult` begins only after its exact members and inclusion or selection basis are current. An upstream C.11 `ChoiceResult`, C.19 pool treatment, accepted decision, or another governed basis may appear among `basisPins`; the G.5 branch does not repeat or perform that decision. It declares the selector-facing set-result content and stops. It creates no member identity or relation, method-family row, `Select` application, dated selection Work, persisted C.2.1 result episteme, assurance or authority claim, or E.24.PUB availability occurrence.

#### G.5:4.4a - Worked selector slice

To reconstruct a selection, start from the record of that run. If it is missing, look for the request, the versions in service at the time and the reply received. Recover the actual alternatives, their eligibility, the selection rule and any preferences used. Identify the comparisons the selector actually used. Trace each back to the candidates and the inputs that produced it (A.19.SelectorMechanism §4.1). Recover the outcome actually returned. To repeat the calculation use the same inputs, including the policy state and realised random choices (CC-G5.2). If several such choices fit the record, check which candidates would survive in each. An unchanged set may still leave the reason for retaining a member unknown. To attribute the choice, establish which system made it. If the claim concerns work under an assignment, establish that link separately. [Follow the catalyst search in §5](07-g-5---method-family-registry-dispatch-and-selected-set-resul.md#g55---archetypal-grounding) to distinguish the selection from its attribution.

- When one upstream `C.19` pass has already narrowed the live pool to one internal retained subset over registered families, `G.5-6 DeclareSetResult` may declare that result as one `Shortlist` with explicit basis pins when the recipient needs that declaration and no ordering is asserted. Add a `ShortlistId` when stable public identity is needed. Until that declaration occurs, the internal retained subset is not yet one G.5 shortlist result.
- When one upstream `C.11` pass has already fixed one local choice over one declared source set, `C.19` has fixed one retained pool treatment, an accepted decision has fixed all-member inclusion, or `C.24` has produced one enactment-facing narrowed handoff, use `G.5-6 DeclareSetResult` when selector-facing set-result content is now the question. Until that declaration occurs, the `ChoiceResult`, `PoolPolicyResult`, accepted inclusion basis, `CallPlan`, or `CheckpointReturn` is not itself that G.5 result. A `JointUseSet` over non-Method members uses `DeclareSetResult` and does not pass through `RegisterFamily` or `G.5-3 Select`; ordinary generator selection retains the S1′/S3 branch.

#### G.5:4.4b - Declared selected-set result and closure rule

State the selector-facing outcome and the information its kind requires, so the recipient can use it without reconstructing it from a selector trace, comparison note, or local choice.

For method- or generator-family dispatch, that result closes selector work over grounded rows. For a `JointUseSet`, it records already identified members that are all included for one named use. It does not replace registry maintenance, comparison rules, the upstream choice or inclusion basis, or the patterns that identify the members and their relations.

The admissible selector outcome families here are:

- `SelectorOutcomeKind = SetResultOutcome`, whose closed `SetResultFamily` value set is `Shortlist` when alternatives are retained for later choice and the result does not order them, `RankedShortlist` when the result orders those retained alternatives, and `JointUseSet` when every named member is included for one named use;
- `SelectorOutcomeKind = HandoffOutcome`, with `HandoffKind = SpecialistHandoff` or one other narrowed handoff plan when heterogeneity is the truthful downstream result;
- `SelectorOutcomeKind = AbstainOutcome` when required grounds are missing or no candidate is admissible and selection cannot proceed; and
- `SelectorOutcomeKind = EscalationOutcome` when a blocked selection warrants a specified further inquiry, decision or action by another competent receiver.

`G.5-3 Select` uses grounded candidates and the applicable eligibility/comparison basis. An admitted Select may return an empty candidate set under its declared criteria; a corresponding empty `Shortlist` retains that actual return, criteria and scope. An abstention instead records the failed or unknown condition and has no Select result binding. `G.5-6 DeclareSetResult` emits `SetResultOutcome` from exact already identified members and a current inclusion basis; it does not perform that upstream choice.

When the recipient asks which members were agreed for joint use, the agreement can settle their membership. To recommend a feasible combination, establish that the members meet their uses together under the shared constraints. If several recipients may choose independently from menus, combine each permitted choice for one recipient with every permitted choice for the others. Exclude a combination only on grounds such as an agreed restriction on concurrent orders. Compare simultaneous demand with available capacity, allowing for shared preparation as well as competing uses. A bound for all permitted combinations can avoid listing them. A promise to honor them all needs one jointly feasible way for the participants to act. For a promised proportion or risk limit, check that condition over the agreed cases and retain any individual guarantees. Each participant must act alike in situations they cannot yet distinguish when they commit, within their own authority (C.11:4.2 and C.43:4.1.1). For a claim that the recipients actually used the members, establish the relevant Work.

A `JointUseSet` uses this bounded representation:

- `namedUse` states the one joint use;
- `memberEntries` contains one keyed entry per included member;
- every entry has one exact `memberRef`; the membership result adds no per-member contribution or basis field;
- each exact `memberRef` occurs at most once, and entry order has no semantic effect;
- if a serialization also emits top-level `members`, it is only the unique set projection of `memberRef` values from `memberEntries`, never a second maintained list;
- `ordering`, inclusion conditions, and sufficient top-level `basisPins` remain explicit; and
- candidate-pool membership and excluded candidates stay separate from emitted joint-use membership.

Exact content, claims about a member's use or contribution, and direct relations keep their own governed records. When one supports the membership result, cite that existing record among `basisPins`; `memberEntries` creates neither the cited content nor a new contribution relation.

For framework use, `memberRef` may name an exact already identified edition under its existing identity rules. Do not populate `MethodRef`, create a registry row, or classify that edition as a Method merely to emit the result.

Every outcome identifies its kind and basis, any applicable public label, its ordering and its `nextUse`. Record `none` when there is no next use. Preserve a relevant partial order with the comparisons that support it. A display sequence supplies no further ordering.

A retained-alternative result, abbreviated here by omitting the exact task and selection conditions:

```text
SelectorOutcome(
  selectorOutcomeKind = SetResultOutcome,
  setResultFamily = Shortlist,
  members = [family_A, family_C],
  shortlistId = shortlist_17,
  ordering = unordered,
  basisPins = [pathSlice_41, scr_22],
  nextUse = downstream_comparison
)
```

A compact joint-use result may look like:

```text
SelectorOutcome(
  selectorOutcomeKind = SetResultOutcome,
  setResultFamily = JointUseSet,
  namedUse = cohort_review,
  memberEntries = [
    { memberRef = FPF@C },
    { memberRef = Domain@D },
    { memberRef = Local@L }
  ],
  ordering = unordered,
  inclusionConditions = [all_three_editions_required_for_cohort_review],
  basisPins = [choice_result_12, edition_basis_7],
  nextUse = cohort_review
)
```
Use §4.4c to check the applicable fields. The cohort cannot drop a member in the way a recipient can narrow a shortlist.

#### G.5:4.4bb - Public labels over archive, front, and style source sets

When a selector consumes a declared `ExplorationArchive`, `Archive`, `Front`, or `Q-front`, keep that object as a source-set family or source-set reference; it is not the emitted G.5 outcome. The emitted result states one admitted `SelectorOutcomeKind` and, for a set result, one admitted `SetResultFamily`. `StyleShortlist` and `TraditionShortlist` may be public domain labels over an admitted set-result family after their local meaning and any required term Bridge are established; they do not extend either closed set.

```text
SelectedSetResultLabelLine@Context:
  selectorOutcomeKind:
  setResultFamily?:
  sourceSetFamily?:
  sourceSetComposition?:
  publicSelectedSetLabel?:
  namedUse?:
  memberEntries?:
  membersOrHandoff?:
  derivedViewKind?:
  basePaletteOrArchiveRef?:
  ordering:
  basisPins:
  nextUse:
```

Earlier records may keep `membersOrHandoff`. Read it as `members` for `Shortlist` or `RankedShortlist` and as `handoffContent` for a `HandoffOutcome`. It cannot replace keyed `memberEntries` in a `JointUseSet`; if it also lists joint-use members for compatibility, that list is only the unique set projection of the entry keys.

Use `sourceSetFamily` for a single immediate source and `sourceSetComposition` for a composition, under §4.4e; retain a primary family when the receiving use distinguishes one.

`sourceSetFamily` may name a declared `Front`, `Q-front`, `ExplorationArchive`, `Archive`, current pool subset, or derived tradition view. For retained alternatives, `publicSelectedSetLabel` normally names `Shortlist` or `RankedShortlist` and may use a domain label such as `StyleShortlist` or `TraditionShortlist` only when its local meaning and any required term Bridge are established. `JointUseSet` is not a shortlist label: it names an all-member result and therefore uses `namedUse` plus keyed `memberEntries`. G.5 does not create the archive, compute the comparison, govern the pool policy, decide the cultural-evolution case, establish member identity or relations, or repair the term bridge. Use `C.18` for archive formation, `A.19.CPM` for comparison, `C.19` for pool policy, `C.36` for cultural-evolution claims, each member's own identity and relation patterns for those facts, and `F.17`/`F.18`/`F.9` for local meanings, naming settlement, and any obtaining term Bridge.

#### G.5:4.4c - Result-declaration quick card

Use the outcome definitions in §4.4b and fill only the applicable fields:

| Field | When and what to state |
| --- | --- |
| `selectorOutcomeKind` | Every result: the admitted set, handoff, abstain or escalation kind. |
| `setResultFamily`, `members` | For retained alternatives: the admitted shortlist family and exact surviving refs; preserve a justified order for `RankedShortlist`. For a selected method set state the exact task and selection or inclusion conditions (CC-G5.12). |
| `setResultFamily`, `namedUse`, `memberEntries`, `inclusionConditions` | For joint inclusion: `JointUseSet` and its §4.4b keyed membership declaration. For a selected Method set also state the exact task (CC-G5.12). |
| `handoffKind`, `handoffContent` | For a handoff: `SpecialistHandoff` or another admitted narrowed handoff and the content the next receiver needs. |
| `blockingPins` | State what blocked selection. For escalation, identify the justified inquiry, decision or action and who can take it. |
| `ordering` | Unordered, ordered (include the justified comparisons even when partial), or inapplicable. |
| `basisPins`, `nextUse` | The supporting basis and next use boundary; `none` when there is no next use. |
| `PortfolioMode`, S3 audit refs | For selection, state the effective mode and preserve the inputs and grounds for replay (CC-G5.2, CC-G5.23). |
| `publicId` | Only for stable public identity. `ShortlistId` is specific to a shortlist. |

See §0.5 for a complete shortlist, and §4.4b for joint inclusion and an abbreviated shortlist. Actual selection also requires S3.

#### G.5:4.4ca - Derived tradition-view result stays derived over one declared palette

When the source is `TraditionFront` or `TraditionArchive`, keep its base `SoTAPaletteDescription` recoverable. State `SourceSetFamily`; add `DerivedViewKind` when it changes interpretation or later publication and `SourceSetComposition` only when several declared source sets were actually composed. Cite the derivation's declared Q, reachability or coverage rule among the DRR/SCR or equivalent basis pins. The view qualifies the source; §4.4b still defines the emitted outcome.

#### G.5:4.4d - Worked result-declaration closure slice

What can the recipient still decide? Check whether the result leaves alternatives open, supplies a justified order or calls for joint use. If the list is empty, did an admitted `Select` return an empty set, or did selection stop before it could return a set? [Compare the declarations in §5](07-g-5---method-family-registry-dispatch-and-selected-set-resul.md#g55---archetypal-grounding).

The following extensions apply only when their corresponding mode is active. Their declared `Uses` and pins cite the governing semantics.

**GPatternExtension block: `G.5:Ext.EELog`**

* `PatternScopeId`: `G.5:Ext.EELog`
* `GPatternExtensionId`: `EELog`
* `GPatternExtensionKind`: `MethodSpecific`
* `GoverningPatternId`: `C.19`
* `Uses`: `{C.19}`
* `⊑` and `⊑⁺`: `∅`
* Required pins, edition pins, and policy pins (minimum):

  * `EELensPolicyRef` *(or equivalent lens or policy id carried by `C.19`)*
  * `RiskBudgetRef?`
  * `ProbeAccountingRef?`
  * `FailureBehaviorPolicyId?` *(if degrade behavior is governed by policy)*
* `RSCRTriggerKindIds`: `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* `Notes (extension discipline; semantics cited):`

  * Use this block for dispatch under an exploration and exploitation policy.
  * Examples include bandit-style or Bayesian selection under explicit risk budgets, adaptive probing, and exploration with policy-bound abstain or degrade behavior.

**GPatternExtension block: `G.5:Ext.SoSLOG`**

* `PatternScopeId`: `G.5:Ext.SoSLOG`
* `GPatternExtensionId`: `SoSLOG`
* `GPatternExtensionKind`: `MethodSpecific`
* `GoverningPatternId`: `C.23`
* `Uses`: `{C.23}`
* `⊑` and `⊑⁺`: `∅`
* Required pins, edition pins, and policy pins (minimum):

  * `SoSLogRuleId[]`
  * `SoSLogBranchId[]` *(including escalation branches, if used)*
  * `FailureBehaviorPolicyId` *(if degrade behavior is made explicit)*
  * `DirectEvidenceRefs[]?` *(the source, locator and premise under G.8:4.4 when the selector uses a finding directly)*
  * `AdmissionEvidenceRef[]?` *(separately published findings used by the selector; sources already recoverable through a cited ledger row need no duplicate entry)*
  * `AdmissibilityLedgerRef?` *(when the selector relies on a recorded branch; match its task, family row, evidence, use, qualification window and governing clause editions to the present decision)*
* `RSCRTriggerKindIds`: `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit}`
* `Notes (extension discipline; semantics cited):`

  * The pinned ids identify the rule and branch that governed each dispatch decision. For a new admission, apply the C.23 rule and G.4 clauses governing the present case. Earlier findings may supply premises within their scope. Reuse an earlier decision when it answers the present question, its conditions still hold, and a fresh decision is not required.

**GPatternExtension block: `G.5:Ext.NQD`**

* `PatternScopeId`: `G.5:Ext.NQD`
* `GPatternExtensionId`: `NQD`
* `GPatternExtensionKind`: `MethodSpecific`
* `GoverningPatternId`: `C.18`
* `Uses`: `{C.18, C.19}`
* `⊑` and `⊑⁺`: `∅`
* Required pins, edition pins, and policy pins (minimum):

  * `DescriptorMapRef.edition`
  * `DistanceDefRef.edition`
  * `InsertionPolicyRef`
  * `TaskSignatureRef` *(when QD is enabled via TaskSignature flags or traits)*
  * active fields from C.21's DHC replay basis *(only when this telemetry consumes a C.21 DHC coordinate; carry exactly the fields that coordinate used)*
* `RSCRTriggerKindIds`: `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* `Notes (extension discipline; semantics cited):`

  * G.5 core remains QD‑agnostic; QD semantics are governed by `C.18`.
  * Examples include MAP-Elites-class QD, CMA-ME-class hybrids, and illumination or coverage telemetry whose descriptor and archive policies affect replay.

**GPatternExtension block: `G.5:Ext.OpenEndedFamilyWiring`**

* `PatternScopeId`: `G.5:Ext.OpenEndedFamilyWiring`
* `GPatternExtensionId`: `OpenEndedFamilyWiring`
* `GPatternExtensionKind`: `GeneratorSpecific`
* `GoverningPatternId`: `G.2`
* `Uses`: `{G.2, C.19, C.23}`
* `⊑` and `⊑⁺`: `∅`
* Required pins, edition pins, and policy pins (minimum):

  * `GeneratorFamilyRowRef[]`
  * `TransferRulesRef.edition` *(mandatory when Open‑Ended is enabled)*
  * `EnvironmentValidityRegionRef?`
  * `CoEvoCouplerRef[]?`
  * `SoSLogBranchId[]?` *(when validity of generated tasks is gated by explicit branches)*
* `RSCRTriggerKindIds`: `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
* `Notes (extension discipline; semantics cited):`

  * Open-ended selection concerns `{environment, method}` pairs (C.22, C.23 R7). Evidence for one member in an environment may leave the others unqualified.
  * Examples referenced through G.2 family cards include POET-class and other open-ended or co-evolutionary regimes whose transfer policies and validity gates must be edition-pinned.


#### G.5:4.4e - Source sets, operating modes and comparison policy

Use §4.4b for the emitted outcome and §4.4bb–ca for its source and public-label interpretation. An actual `SelectionSlot` binding carries the by-value selected candidate set; it is separate from G.5's declared `SelectorOutcome`. `ChoiceSet` remains an ordinary mathematical set gloss, not an additional public result kind.

| Declaration | Meaning and applicable condition |
| --- | --- |
| `Front` | The non-dominated source set under the declared `DominanceSet`. |
| `Archive` | The exploration set retained under its policy. |
| `PortfolioMode` | How the selector operated. The default `Archive` retains exploration evidence; it establishes neither an emitted Archive nor a different result family or DominanceSet. |
| `SourceSetFamily`, `SourceSetComposition` | State the family of a single immediate source. For a composition, identify each contributing source and family and how its members contribute, for example a front and an archive used through their union. Retain a primary source and its family only when the receiving use distinguishes one, under `A.19.SOURCE-SET-SPACE-SUBSTRATE:4.7`. |
| `DerivedViewKind`, `BasePaletteRef` | Qualify an actual derived view under §4.4ca; the latter is a reference, not a kind. |
| `PromotionPolicy` | Required when tie-break or telemetry signals are promoted into dominance. |
| `SubjectKind`, `RetentionIntent=steppingStone` | Qualify the relevant declaration or retention policy; neither names another emitted set result. |

Use controlled tokens, cited ids or already declared head labels for these fields. CostToProbe, ValueOfInformation, ValueOfComputation, explore_share, graduation conditions and sequencing pressure belong to the surrounding choice doctrine when they affect the decision; a result field does not establish them. All-member membership and candidate/exclusion records retain the separation in §4.4b.

#### G.5:4.6a - Causal method dispatch declarations

Start from the question the comparison must answer. Predicting what will happen under ordinary practice, estimating what would happen if a procedure changed and investigating what would have happened to this particular case in light of its history can require different evidence (C.28 §4.1). When method dispatch compares causal uses, the entry for each Method declares its causal question/rung and whether it is being used as an observational predictor, intervention optimizer, counterfactual strategy, causal fairness estimator, causal-RL policy, or simulation-only Method.

```text
MethodFamily.causalUseDispatchSpec?:
  causalUseQuestionRef?: CausalUseQuestionRef
  targetCausalityLadderRung: CausalityLadderRung
  causalUseClaimKind: CausalUseClaimKind
  causalActionPolicyClass?: CausalActionPolicyClass
  causalSupportComponentRefs?: CausalSupportComponentRefs
  causalUseSupportResultRef?: CausalUseSupportResultRef
  causalMethodUseClassification:
    observationalPredictor |
    interventionOptimizer |
    counterfactualStrategy |
    causalFairnessEstimator |
    causalRLPolicy |
    simulationOnlyMethod
  supportedUse
  unsupportedUse
```

`CausalUseQuestionRef` identifies the question content used by C.28; it is not a durable root U-kind. `causalMethodUseClassification` describes the Method's proposed selector-facing use and supplies no system-role assignment, responsibility, authority, or causal certification.

A simulation-only Method cites `simulationResultRef` inside its support components and states bounded model use plus unsupported realized/interventional use. G.5 declares the dispatch result; C.28 supplies the causal-support result. A selector may still abstain even when a C.28 result is supported.

### G.5:5 - Archetypal Grounding

**Attributing a choice in a catalyst search (§4.4a).**

- A catalyst-search team is choosing among three method families for the same declared `TaskSignature` and `C.22.1` adaptation signature.
- For each of the first two families the team tests a research setup using the member it would choose for each task. The setups start below the common threshold, with comparable prior exposure, the same check schedule and budget, and the same assistance available in testing and in the intended work. By the first scheduled check, the first setup passes and the second still falls short. The second passes at a later check. On the adjacent tasks the second setup performs better under the same test conditions.
- The first two pass the gates. The third fails `MinimalEvidence`. The project values passing the first scheduled check and higher performance on adjacent tasks. Under Pareto dominance each eligible family gains on one criterion and loses on the other. This triage keeps both in an unordered `Shortlist`. Record the trade-off in the DRR and SCR. For attribution of transfer to training see C.22.1:8.
- **Who made that selection?** For `CatalystFamilySelectionAction-17`, A.13 identifies `CatalystSelectorSystem-17 : U.System`. `CatalystSelectorBoundary-17` includes the deployed runtime, effective policy state and registry/evidence interfaces. The rows, `TaskMap`, result records, assignment and containing team are outside. The system applied the selector to the three families in `CatalystFamilySelectionClaimScope-17`, `CatalystSearchSelectionSituation-17`, 2026-07-30 from 10:00 to 10:08 UTC. Recover `CatalystTaskSignature-17`, row and map editions, evidence, comparison policy and adaptation signature.
- A.2 membership in the local agential kind `CatalystMethodSelectorSystemRole` requires stable family selection regulated under `CatalystSelectionAdmissibilityNorm-17`. Apply current gates, retain eligible non-dominated alternatives and abstain or escalate when none qualify. `CatalystSelectorDecisionTrace-17` records the exclusion, retained pair and absence of a scalar winner. Boundary and runtime records establish how the selector responds as conditions change. Together they ground the system’s classification independently of the assignment or Work (A.10).
- For `CatalystSearchSelectionSituation-17` the task fell to `CatalystSelectorSystem-17` in the role `CatalystMethodSelectorSystemRole` for `CatalystTaskSignature-17`. That assignment (`CatalystSelectorAssignment-17`) continued without a break throughout the stated window in this scope and situation. `CatalystSelectorAssignment` is a direct species of `U.SystemRoleAssignment`. Its predicate states when the holder has this role for the task signature. Use A.2.1 §4.3 to establish how long this assignment remained in force.
- With that performer established, A.15.1 admits `CatalystSelectionWork-17 : U.Work` from the action history, enacted `CatalystFamilySelectionMethod`, time extent and containing relation to the independently identified `CatalystSearchTeamSystem`. Recover the candidate, criteria and A.19 `SelectionSlot` bindings of `CatalystSelectApplication-17` separately.
- For F.6 attribution, the selection record directly links this Work to that assignment. The holder matches and the assignment covers the Work. Another assignment covering the same period for this holder would need its own link.
- A persisted shortlist assertion is a separate C.2.1 episteme; its DRR or SCR references do not by themselves prove the exclusion facts, warrant the result, authorize downstream action, or make that episteme available to an audience.

**Which declaration completes the work (§4.4d)?**

| Receiving situation | Complete result and changed action |
| --- | --- |
| The pump decision in §0.5 retains both Methods, with no admitted ordering. | Emit its unordered `Shortlist`; the receiver still has a choice to make. |
| The team retains family_B and family_A for a later choice and its declared comparator orders B before A for the handoff. | Emit a `RankedShortlist` with `[family_B, family_A]`, the comparator and supporting basis pins, and the handoff use. A request for an order alone supplies no comparator. |
| The cohort decision includes `FPF@C`, `Domain@D` and `Local@L` together. | Emit the §4.4b `JointUseSet` with all three editions and the conditions under which the cohort is to use them. |
| Required selection grounds are missing, or the established gates exclude every candidate and prevent selection. | Emit `AbstainOutcome` with the respective unknown or failed condition and its basis. Use `EscalationOutcome` only for a justified further inquiry or action. If an admitted Select application instead returns an empty set under its declared criteria, preserve that actual result and explain its scope. |


The selector-bearing **System** selects among rival families under the declared measurement, crossing and evidence conditions. When a result **Episteme** is needed, it keeps the comparison basis, audit pins and refresh conditions recoverable. A joint-use declaration states that all its named members are included for its stated use. Describing them as alternatives would leave any one of them optional.

**When the surviving alternatives have no justified ranking.**
A `CG-Frame` includes multiple decision-theoretic families with different admissibility assumptions. Evidence for some CHR traits is incomplete.
S1 supplies the registered families. The triage prescribed for this `TaskSignatureRef` admits only families meeting the stated evidence conditions. The comparisons establish which eligible alternatives are non-dominated. S3 returns them in an unordered `Shortlist` with its `basisPins`. Keep the actual comparisons. If the commission requires comparison of every family, the evidence gap can instead block selection.

**When a recipient needs and can justify a ranking.**
A bounded-specialization comparison keeps two method families live under a pinned admissible comparator that orders them, and downstream handoff needs that ordering.
Declare one `RankedShortlist` with that ordering and comparator among its basis pins, `ShortlistId` when public identity is needed, and handoff-facing `nextUse`. If no admissible comparator supplies an order, keep the unordered `Shortlist` for any permitted use and report the ranked handoff as blocked.

**When the selection cannot proceed.**
Here one admissibility gate and one minimal-evidence gate for the selection as a whole fail together.
The failed gates block selection. Report the blocking pins and the next downstream-use boundary. Abstain, or escalate when a further inquiry or action is justified. An unexplained empty shortlist would hide the difference between this stop and an admitted selection that returned an empty set under its criteria.

**When the task needs all the named editions together.**
A training cohort needs `FPF@C`, `Domain@D`, and `Local@L` together. The editions are already identified under their own edition rules; they are not Method candidates or registry rows. An accepted cohort decision supplies the exact members and basis. `G.5-6 DeclareSetResult` emits one unordered `JointUseSet` with one keyed entry per edition, the named cohort-review use, inclusion conditions, and sufficient top-level basis pins. Direct dependencies and pairwise compatibility claims remain with E.4.PFR; publication and access remain with E.17/E.24.PUB and the applicable access-carrier pattern. The G.5 result declares membership but does not perform the choice, make those neighboring claims obtain, or create a contribution relation.

**When additional evidence conditions determine a Method’s eligibility.**

Keep the exact admitted Methods, row editions, and grouping basis from §0.5. In a gated variant, the matching G.4 task map makes `AC_InputConditionGate-E1` from G.4 §5 applicable to `ThresholdTrendReviewMethod-E2`. Consume that clause's value and threshold rather than define either in G.5. For the two-condition case there, the returned `fail` excludes that row from the assurance-gated set. Replacing its joint probability with minimum would wrongly retain it. Suppose triage keeps all rows with positive eligibility findings and requires at least one. Retain any others that qualify. If none do, report the stop as in §4.4b.

At the same 0.85 threshold with only the two marginals, both outcomes are possible. Apply the clause's `unknown` rule. The lower bound already suffices to establish P(A ∩ B) ≥ 0.8 (G.4 §5). High F supplies no missing dependence premise. In the ordinary, non-assurance question of §0.5, both grounded rows still form the unordered `Shortlist`. A formal proof, a limited complementary study, and an overlapping contrary result can remain separate support with their limitations; neither weak additional evidence nor the absence of an unjustified common score automatically removes a Method. A defeated necessary premise still changes the eligibility that actually relies on it.

**Why the same correspondence can serve one use and fail another.**

Use the `VehicleTransportOrder` row constructed in [G.7 §5](09-g-7---cross-tradition-bridge-calibration-kit.md#g75---archetypal-grounding-system--episteme) from the two correspondences in [C.3.3 §9.1](../09-part-c---kernel-extension-specifications/17-c-3-3---kindbridge-and-cl-k-correspondence-between-distinct.md#c3391---vehicle--transportunit-manufacturing) to select among independently admitted Methods for a transport review. For this comparison every passenger car counts as a vehicle in the original catalogue. In the receiving catalogue every passenger transport unit counts as a transport unit. That inclusion is all the task needs from the correspondence. The comparison explicitly ignores propulsion. When receiving admissibility, classification of the vehicles under the current receiving criterion, the bounded comparison conditions and matching reliance pass, that row can support Method eligibility under the task's other rules. Keep those premises with the result.

For a battery-health review, the imported category can describe either a battery-electric car or one with only a combustion engine. Even identifying the electric car leaves its battery’s condition open. Look for a test of the battery installed in that car at the relevant time (C.3.3 §9.1). Return the missing battery premise through the existing unknown/abstain or evidence-request branch. Raising a scalar summary or citing a waiver does not restore that distinction. G.7 reports the correspondence; the exact TaskSignature and receiving rules decide each selection use.

### G.5:6 - Bias-Annotation

These biases can affect dispatch:

* **Monoculture bias (single Tradition dominance by default).** Mitigation: rows retain an explicit eligibility basis and conditional assurance expectations; public registration adds its stronger records; selection follows its declared outcome contract under partial orders; identify method-specific policies by their pins instead of hard-coding them as defaults.
* **Hidden scalarisation bias.** G.Core preserves the comparator result and the commissioned selector outcome. Identify the governing dominance regime and any applicable ranking policy.
* **“Tool equals method” bias.** Mitigation: notation independence and prohibition of tool keywords in core registry and eligibility fields; tool choices are outside the core.
* **Cross-sense leakage bias.** Mitigation: when a selector relies on a correspondence between distinct source-local meanings, require exact F.17 endpoint senses, an obtaining F.9 Bridge, a separate C.2.1 bounded-use proposition, and the matching A.10 or B.3 reliance branch; keep loss and CL visible where material. Crossing pins and bundles remain audit or publication references and cannot make an implicit crossing admissible.

* **Survivorship bias in refresh.** Compare the original candidates with those whose results can still reach the selector. Trace exclusions and losses of contact. A revised gate may now admit a candidate that stopped reporting. Where the relevant outcome cannot be recovered, check what it could change. Use the canonical RSCR trigger ids for changes in freshness, decay and telemetry.

### G.5:7 - Conformance Checklist (normative)

| ConformanceId   | Statement |
| --------------- | ----------|
| `CC‑G5‑CoreRef` | **Core conformance bridge.** `G.5` is conformant only if the **effective** `G.Core` obligations referenced by `G.5:4.1 (GCoreLinkageManifest)` are satisfied (after profile and set expansion plus explicit deltas). |
| `CC‑G5.0`       | Core standards **SHALL** remain notation‑independent; vendor or tool keywords are forbidden in registry, eligibility, assurance, or selector‑kernel obligations (`E.5.*`). |
| `CC‑G5.1` | Every reusable MethodFamily row **SHALL** fix its exact members, grouping basis, eligibility/comparison basis and selection-changing pins in one immutable edition. Intentional public registration additionally declares EligibilityStandardRef using CHR/CAL terms and applicable edition pins. Both branches remain notation-independent. |
| `CC-G5.2`       | Selection **SHALL** be a pure function of `TaskSignatureRef`, exact method- and generator-family row refs, any conditionally current exact `TaskMapRef`, pinned policy and specification editions, effective evidence, comparison inputs and policy state. Include in that state the random choices needed to reproduce the result. To reconstruct a tie-break by lot, for example, recover the draw and how it selected from the candidates in that run. A fresh draw can give another answer. With those inputs fixed, limit side effects to emitting DRR and SCR pins, telemetry triggers, and RSCR triggers (no hidden mutation of constraint-bearing spec refs). |
| `CC‑G5.3`       | **Delegated (ID‑continuity) plus F.9 use boundary.** When a selector use relates expressions with distinct F.17 source-local meanings, it **MUST** resolve the exact cells, an obtaining F.9 Bridge, a separate C.2.1 `<u,d,r,t,polarity>` proposition, and the matching A.10 or B.3 reliance branch. G.Core crossing visibility and penalty-assignment semantics still apply. **Delegation targets:** `CC‑GCORE‑CROSS‑1`, `CC‑GCORE‑PEN‑1`. Pins alone **MUST NOT** establish the Bridge, use, reliance, or actual selector application. |
| `CC‑G5.4` | **Governing rule for** `DefaultId.GammaFoldForR_eff`. An R or R_eff composition **MUST** use a justified receiving quantity, input meanings and scales, dependency model and operation under B.3/C.2.2; cite contributors and pin the actual model/policy. Neither a universal minimum/maximum or best-source cap, an ungrounded F-to-R conversion, nor monotonicity and boundedness alone supplies that model. Without a justified common model, retain separate support and a bounded synthesis. If an actual G.4 gate requires the missing quantity, follow that clause's unknown behavior; a calculated threshold failure remains a failure. G.4 owns acceptance conditions and thresholds. Ordinary selection with no assurance condition remains usable without a new R calculation. |
| `CC-G5.5`       | The selector **MUST NOT** average ordinal grades or subtract one grade from another. It can compare the fractions reaching each grade under a justified rule (G.3 §4.3 S5). Any aggregation or comparison must respect CHR scale typing and admissibility constraints, including CSLC where applicable. |
| `CC‑G5.6` | **Public registration.** Intentional registration of a MethodFamily or GeneratorFamily under a stable public registry identity **SHALL** publish that identity to UTS with the applicable naming and lexical-continuity discipline. Project-local reusable rows keep the immutable member/basis contract of S1/S1′ without this added duty. Visibility alone does not select the public identity contract; actual audience availability is a separate E.24.PUB occurrence. |
| `CC‑G5.7`       | **Conditional.** If `G.5:Ext.EELog` is present, exploration **MUST** be budgeted under the pinned exploration and exploitation log policy; probe outcomes **MUST** feed refresh through canonical RSCR trigger kinds. |
| `CC‑G5.8` | **Actual CG-Frame gate enforced.** When selection uses a CG-Frame gate, retain its pinned CG-Spec.MinimalEvidence requirements for the cited characteristics. Failed requirements reject or abstain under that gate's rule; missing required input remains unknown/abstain and cannot pass. Registering a local grouping without this selection/gate use does not activate that gate. |
| `CC-G5.9`       | **Delegated (ID-continuity).** Set-return semantics are pinned through `G.Core`. **Delegation target:** `CC‑GCORE‑SET‑1`. Candidate ordering **MUST** be admissible over typed traits and admissibility constraints. If only a partial order is available, selection **MUST** return one declared selector outcome, for example one `SetResultOutcome` with `Shortlist` or `RankedShortlist`, one `HandoffOutcome` with `SpecialistHandoff`, or another pinned outcome result, with no forced totalisation via inadmissible scalarisation. |
| `CC-G5.10`      | **SCR completeness.** SCR **MUST** enumerate Gamma-fold contributors when used, referenced constraint-bearing spec editions, the source and evidence citations used in gating and rationale (`PathId` or `PathSliceId` when graph citations are used or independently required), and `MinimalEvidence` gating verdicts by lane and carrier when such gating is relied upon. |
| `CC‑G5.11`      | **Delegated (ID‑continuity).** Apply `G.Core` to the eligibility guard and `G.4` to any CAL acceptance verdict. Recover how the rule handles `unknown` before admitting the use. **Delegation target:** `CC‑GCORE‑GUARD‑1`. *(Includes the rule that `degrade(...)` is expressed through a pinned FailureBehavior or SoS‑LOG branch id, not as a fourth status.)* |
| `CC-G5.12`      | **Applicability of a selected method set.** A selected method-set result **MUST** state the exact task, exact row refs or other exact members, the basis for inclusion and any grouping or selection it uses, truthful outcome kind, ordering, selection or inclusion conditions, and the named next use. Add `ClaimScope`, selected A.2.6 slices, a validity or evaluation window, source or scheme editions, intended-use restrictions, counterexamples, evidence pins, and transfer or change conditions only when they change eligibility, selection, applicability, or a receiver's justified reliance. Retain conditions that change the finding or its grounds even if the next action stays the same. Omitting a required condition reopens the affected result. Leave out details serving none of these uses. Coverage, descriptors, and distance may guide a named search for omissions but **MUST NOT** establish broader applicability. Apply `E.24.UK` or `A.8` only to a separate claim about a durable kind or kernel placement; neither claim widens the selected set's applicability. |
| `CC‑G5.13` | **Conditional.** A selector relying on a prior admissibility decision MUST cite the applicable ledger row and the grounds used by that branch. A new admission applies the governing C.23 rule and G.4 clauses to the present case. G.4 defines the thresholds; the selector uses the verdict for this task and use. |
| `CC‑G5.14`      | **Φ(CL) and Φ_plane discipline.** If crossing or plane penalties are applied, the active penalty policy ids (e.g., `Φ(CL)`, `Φ_plane`) **MUST** be explicit in audit pins, and the pinned policies **MUST** satisfy the monotone and bounded requirements asserted by their cited constraint-bearing spec refs and be published through those same cited spec refs (e.g., `CG‑Spec`). SCR **MUST** record the policy id in use; penalty assignment semantics remain pinned through `G.Core`. |
| `CC-G5.15`      | Unit and scale admissibility **MUST** be established via CSLC (A.18) before any aggregation or Gamma-fold; unit and scale mismatches are a fail-fast defect. |
| `CC‑G5.16`      | Hidden thresholds are forbidden. Thresholds live in explicitly pinned acceptance or eligibility policy records, not in selector prose, LOG shells, or code.  |
| `CC‑G5.17`      | ReferencePlane **MUST** be declared (pinned) for any claim that is used in dispatch, and the selector’s audit records must cite it (including plane‑crossing pins when applicable). |
| `CC-G5.18`      | Numeric comparisons and aggregations used by dispatch **MUST** cite an admissible, edition-pinned comparator or spec publication (as provided by the constraint-bearing spec refs); inadmissible mixes of scale types are forbidden. |
| `CC-G5.19`      | **Conditional (QD).** If `G.5:Ext.NQD` is present, the required QD telemetry triple (quality, diversity, and QD summary) **MUST** be computable and ready for emission under the pinned descriptor and distance definitions and archive policy, without redefining their semantics in G.5. If actual publication is current, use E.17 for a source-backed face and return to source and E.24.PUB for the publication occurrence and audience availability. |
| `CC‑G5.20`      | **Conditional (QD).** QD and illumination summaries are treated as telemetry unless explicitly promoted by a pinned acceptance or policy record; the selector must record the promoting policy id in audit pins. |
| `CC-G5.21` | **Conditional (Archive and QD).** An archive use cites its retention/insertion policy and the editions needed to reproduce the retained set. Descriptor, distance and related method definitions are required when that policy uses them, including a selected QD or distance-based branch. |
| `CC‑G5.22`      | **Conditional (QD).** Twin‑naming discipline for descriptor vs plain space (if used) must be respected (distinct objects; no aliasing).  |
| `CC-G5.23`      | **Default rule for** `DefaultId.PortfolioMode`. The selector **MUST** expose `PortfolioMode` with values `Pareto` or `Archive`, with **default = `Archive`**, and echo it in DRR and SCR records and declared selector results after any override by pinned policy or TaskSignature. A set declaration without selection needs no new mode. The default is a retention and evidence-preservation policy, not a public selected-set label, not a dominance default, and not a substitute for `SetResultFamily`. Epsilon-fronts are allowed as *local* decision aids under `CG-Spec` when explicitly pinned. |
| `CC-G5.23a`     | **Parity-run publication.** If parity harness is in use, a selector or generator **MUST** publish the run via `ParityReport` to **UTS** (see `G.9`). This obligation remains mandatory irrespective of dominance policy or `PortfolioMode` policy. |
| `CC‑G5.24`      | **Conditional (Open‑Ended).** In `G.5:Ext.OpenEndedFamilyWiring`, a selection returning alternatives **MUST** identify the supported `{environment, method}` pairs under explicit pins, including the family-row references. |
| `CC‑G5.25`      | **Conditional (Open‑Ended).** In Open‑Ended mode, `TransferRulesRef.edition` is mandatory and **MUST** be visible to telemetry and RSCR triggers.  |
| `CC-G5.26`      | **Conditional (Archive and QD).** Within any archive niche or cell, ordering and tie-breaks **MUST** remain admissible over compatible scales; inadmissible mixed-scale weighted sums are forbidden. |
| `CC‑G5.27`      | If the selector cites any `GateCrossing`, the corresponding `CrossingBundle` publication **MUST** be present and conformant; missing or non‑conformant `CrossingBundle` blocks downstream consumption. The bundle packages already governed crossing evidence for that named use; it **MUST NOT** create the F.17 endpoints, F.9 Bridge, bounded-use proposition, A.10/B.3 reliance, gate decision, authorization, or actual selector use. |
| `CC‑G5.28`      | **Default rule for** `DefaultId.DominanceRegime`. `DominanceRegime` **SHALL** default to `ParetoOnly`. Any inclusion of additional telemetry dimensions into dominance (e.g., illumination) requires an explicitly pinned acceptance or policy record and must be recorded in audit pins. **Parity‑run publication (CC-G5.23a) remains mandatory** irrespective of dominance policy. |
| `CC-G5.29`      | **Conditional (QD and Open-Ended).** Any telemetry event that materially changes an archive state or retained-set state **MUST** identify the exact changed state and affected-use scope, log `PathSliceId` when graph-scoped or independently required by the receiving contract, and retain the active policy id and active editions of the relevant definition pins (`DescriptorMapRef.edition`, `DistanceDefRef.edition`, and `TransferRulesRef.edition` when applicable) and expose them to RSCR triggers. |
| `CC‑G5.30`      | **No Strategy minting.** Within `G.5`, “strategy” is a policy‑bound composition template; the pattern **SHALL NOT** mint a durable U-kind named `Strategy` (E.10 and E.24.UK discipline). If a stable reference is needed, publish composition and policy ids (e.g., UTS entries) rather than minting a universal kind. |
| `CC‑G5.31` | **Blocked or empty selection.** Retain the failed or unknown conditions and their basis. Abstention has no actual Select application or SelectionSlot binding; an actual Select may return an empty set only under its declared criteria. An `ActionHint` names a justified continuation when one is available and needed. When no further action is warranted, return the stop with its scope and grounds. Carry the editions and policy pins that the selected continuation uses. |
| `CC‑G5.32`      | **Parity‑run publication and admissible roll-ups.** If parity harness is in use, parity publication is required per `CC-G5.23a` (ID‑continuity). Any scalar roll-up or summary view **MUST** be admissible under **CG‑Spec** (no mixed‑scale sums), and published views must preserve set‑return semantics (no single‑score leaderboards as authoritative outputs without an explicit, admissible comparator publication). |
| `CC‑G5.33`      | **Conditional (bounded specialization).** When the selection question is acquisition of usable specialization on a declared `TaskFamilyRef` or `TaskSignature`, selector outputs **SHALL** emit `TaskFamilySpecializationProfile@Context` or cite equivalent evidence under `C.22.1`. In either form, identify the setup or participant whose performance was checked, the assistance available during the check and in the intended work, the threshold and prior exposure. Give the observed time and budget to threshold or the bounds the checks support. Include the grounds for any claimed post-threshold efficiency, transfer, retention, downside or specialization entry. |
| `CC‑G5.34`      | **Selected-set result kind.** When `SelectorOutcomeKind = SetResultOutcome`, the public result kind **MUST** be explicit. Use `Shortlist` for unordered alternatives retained for later choice, `RankedShortlist` only when the result orders those alternatives, and `JointUseSet` only when every named member is included for one named use. `ChoiceSet` **MUST NOT** silently replace the public result kind. |
| `CC‑G5.34a`     | **Selector outcome typing.** Declared selector results **MUST** state `SelectorOutcomeKind`. `SetResultFamily` is required only when `SelectorOutcomeKind = SetResultOutcome`; `HandoffKind` is required only when `SelectorOutcomeKind = HandoffOutcome`. Non-set outcomes **MUST NOT** masquerade as one public selected-set label. |
| `CC‑G5.35`      | **Result-content closure.** Any declared selector result **MUST** state the `SelectorOutcomeKind`, ordering, `nextUse` and basis pins, plus any applicable public result kind and the content required for that outcome (§4.4c) directly in the emitted result rather than relying on upstream `C.11`, `C.19`, or `C.24` notes. |
| `CC‑G5.36`      | **Neighboring-pattern boundary.** If the current question is still local choice among already-available options, pool policy over still-live candidate lines, or planning tool or service calls for a fixed action, a `G.5` use **MUST** consume the result produced by applying `C.11`, `C.19`, or `C.24` rather than restating those patterns as if declaring selector-facing content decided the upstream matter. |
| `CC‑G5.37`      | **Derived tradition-view result discipline.** If the selector emits one result through a derived tradition view such as `TraditionFront` or `TraditionArchive`, it **MUST** keep the declared base `SourceSetFamily` explicit, keep `SoTAPaletteDescription` recoverable through `BasePaletteRef`, and **MUST NOT** let the derived view become the default meaning of `Tradition`, `TraditionPalette`, or the base palette. |
| `CC‑G5.38`      | **Causal method dispatch declarations.** If method selection involves causal methods, each compared method **MUST** declare `causalMethodUseClassification` as observational predictor, intervention optimizer, counterfactual strategy, causal fairness estimator, causal-RL policy, or simulation-only method, and **MUST** carry `causalUseSupportResultRef` and the cited result's verdict when it consumes `C.28` causal-use support rather than treating method dispatch as causal certification. |
| `CC-G5.39`      | **Registry grounding, edition, and grouping boundary.** Every consumed method-family row **MUST** be addressed by one exact `MethodFamilyRowRef` whose immutable edition resolves its non-empty `MethodRef[]` to exact A.3.1 Methods; every consumed generator-family row **MUST** use one exact `GeneratorFamilyRowRef` and resolve non-empty exact generator refs under their subject patterns. Each row edition cites the independently established classification, membership relation, or explicit project-local grouping criterion used by this selector. A row, id, label, description, family card, eligibility judgement or admission evidence, policy, evidence pin, shortlist, or publication **MUST NOT** create a member or membership fact. Missing grounding or an unresolved row edition blocks that row's family use. |
| `CC-G5.40`      | **Composition and selected-structure boundary.** A composition shape **MUST** remain a template unless one already identified A.3.1 Method separately passes B.1.5's complete composite-method qualification. An organization that does not constitute one Method **MUST** be consumed as an A.22 `U.Structure` only after all four A.22 identity discriminators are present. A template, A.3.2 description, registry row, selector outcome, diagram, label, or notation **MUST NOT** create either governed object or its underlying relations. |
| `CC-G5.41`      | **Declaration, actuality, performer, result and publication boundary.** A registry, selector, policy, template, shortlist, DRR, SCR, telemetry or publication-content declaration **MUST NOT** be treated as an A.13 performer core, dated Work, F.6 attribution, actual A.6.1 `Select` application or binding, domain-result truth, C.2.1 result episteme, A.10 evidence-provenance path, B.3 assurance claim, authorization, or E.24.PUB publication occurrence. Every claimed precise performer **MUST** first have the A.13 core; when dated Work is asserted or required, A.15.1 **MUST** admit it independently; F.6 enters only for a current exact assignment-bound attribution through the same obtaining assignment. Every other claimed actual object or relation **MUST** be recovered under its subject pattern; missing actuality blocks only that stronger claim. |
| `CC-G5.42`      | **Crossing completeness.** A selector use that relates expressions with distinct source-local meanings **MUST NOT** proceed from Bridge, CL, loss, registry, policy, `CrossingAllowance`, `GateCrossing`, `CrossingBundle`, DRR, or SCR pins alone. It requires exact F.17 endpoint senses, an obtaining F.9 Bridge, a separate C.2.1 bounded-use proposition, and the matching A.10 reliance disposition or B.3 assurance branch; authorization and the actual selector application remain separate. |
| `CC-G5.43`      | **Ordinary-use proportionality.** A bounded selector run over already grounded rows **MUST** be usable from the S3 inputs including the exact task, immutable row-edition refs, members of the input candidate rows resolved under the applicable method- or generator-family rules, grouping bases, declared eligibility or comparison basis, truthful outcome, result members, ordering status, basis refs and next use. It **MUST NOT** demand a fresh registry build, crossing branch, A.10 reliance claim, B.3 assurance claim, stable public identity, or E.24.PUB occurrence unless that stronger object or claim is current. An actual selector use and its upstream mathematical comparisons retain their actual application bindings; dated selection or comparison Work is independently admitted when that Work is asserted or consumed. Missing conditional apparatus blocks only the stronger claim. |
| `CC-G5.44`      | **Joint-use membership integrity.** A declared selector-result record with `SetResultFamily = JointUseSet` **MUST** name one bounded use, set `ordering = unordered`, and use keyed `memberEntries` with each exact `memberRef` present at most once. Entry order has no semantic effect; the result **MUST NOT** add an undefined per-member contribution or basis field; and any top-level `members` **MUST** be only the unique set projection of the entry keys, never an independently maintained list. Exact supporting content or claims remain in their own records and may be cited only among sufficient top-level `basisPins`. |
| `CC-G5.45`      | **Joint-use ontic and actuality boundary.** A declared selector-result record with `SetResultFamily = JointUseSet` is well formed only if every exact framework-edition or other non-Method `memberRef` resolves under its existing identity and the record adds no `MethodRef` value or registry row merely for membership. Candidate-pool and excluded-candidate records, direct member relations, local choice, actual selection Work, publication availability, and access remain separate. |
| `CC-G5.46`      | **Operation-path integrity.** A `JointUseSet` over non-Method members **MUST** be emitted through `G.5-6 DeclareSetResult` from exact already identified `memberRef` values and a current inclusion basis; it **MUST NOT** use `RegisterFamily` or `G.5-3 Select`. `DeclareSetResult` **MUST NOT** be treated as the upstream choice, an actual `Select` application, dated Work, persisted result episteme, or E.24.PUB availability occurrence. |
| `CC-G5.47`      | **G.4 TaskMap receiving boundary.** `TaskMapRef` is required only when this selector uses G.4 CAL gates. Its immutable map edition **MUST** cite the same C.22 `TaskSignatureRef` supplied to selection, resolve one exact `CALCharterRef` and every cited clause, operator, flow, and evidence profile at its exact edition, and travel in result-basis and refresh pins. A mismatch or unresolved ref blocks that gated use. The map **MUST NOT** construct the TaskSignature, copy thresholds, duplicate acceptance semantics, or become mandatory for an ordinary selector with no G.4 gate. |

### G.5:8 - Common Anti-Patterns and How to Avoid Them

* **Anti‑pattern: “Selector as a shadow spec.”**
  *Symptom:* local acceptance or admissibility rules appear in selector prose or code, diverging from CN, CG, and CAL.
  *Repair.* Cite `CNSpecRef` and `CGSpecRef` for the constraints. Where CAL gates apply, cite the exact CAL records through the matching `TaskMapRef` and its edition (§4.2 S2). Leave these definitions out of the G.5 core.

* **Anti‑pattern: “Implicit crossings.”**
  *Symptom:* reuse across distinct source-local meanings is claimed from a shared label, Bridge or CL pin, registry row, policy, DRR or SCR line, `GateCrossing`, or `CrossingBundle` without the required relation, use, and reliance facts.
  *Repair.* Resolve the exact F.17 endpoint senses. Establish the F.9 Bridge. State the separate C.2.1 `<u,d,r,t,polarity>` claim and require the matching A.10 disposition or B.3 assurance branch. Check authorisation and actual selector use separately. Materialize or cite a bundle only when its named downstream use requires that durable package.


* **Anti‑pattern: “Hidden scalarisation.”**
  *Symptom:* partial orders are flattened into single winners “for convenience”.
  *Repair.* Return declared sets and make dominance regimes explicit. Report telemetry separately unless an explicit policy promotes it.

* **Anti‑pattern: “Method specifics in the selector head.”**
  *Symptom:* QD, OEE, or preference models become mandatory for basic dispatch.
  *Repair.* Refer to method-specific rules through `G.5:Ext.*` blocks with explicit pins and `Uses`.

* **Anti‑pattern: “Churn by meaning.”**
  *Symptom:* a continuing family id silently resolves different members, grouping basis, or selection pins after a row changes.
  *Repair.* Keep the lineage id only for the continuing declared grouping, publish a new immutable row edition, and carry its exact row ref through selection, result basis, refresh, and deprecation notices.

* **Anti‑pattern: “Result declaration hidden in upstream reasoning.”**
  *Symptom:* the recipient needs an explicit selector result but the retained alternatives or joint membership appear only as an implication inside `C.11`, `C.19`, or `C.24`, while `G.5` never names the declared result kind.
  *Repair.* Declare the selected-set result directly, with its result kind, applicable members or keyed entries, ordering, named use where required, and basis pins instead of leaving it implicit upstream.

* **Anti-pattern: “Shortlist used for complementary members.”**
  *Symptom:* every named member is needed for one use, but the result calls them alternatives in a `Shortlist`.
  *Repair.* Use `JointUseSet`, name the joint use and key one entry per exact member. Establish direct relations among members or an actual selection separately when claiming them.

* **Anti‑pattern: “Declared result missing required content.”**
  *Symptom:* a result is named but omits its ordering status, basis or information required for its kind, such as the members of a shortlist, the keyed entries and use of a joint-use set, the content of a handoff, or the reason for abstention.
  *Repair.* State the result kind, ordering status, basis pins and next use (or `none`), with the members, named joint use, handoff content or blocking condition required for that outcome.

### G.5:9 - Consequences

* **Auditable plurality.** Multiple Traditions can co-exist without forced semantic flattening; dispatch remains explainable and evidence-pinned.
* **Core stability.** Universal invariants are pinned through `G.Core`; method innovation and generator innovation do not churn the selector head.
* **Evolvability.** Registries allow growth, retirement, and refresh with typed RSCR causes and explicit payload pins.
* **Composability.** A strategy template can be reused across implementations. Check that each fallback is still available under the receiving conditions (S4).
* **Recoverable result content.** A downstream reader can distinguish a shortlist or joint-use set from a handoff, abstention or escalation, and recover the grounds for the declared outcome.

### G.5:10 - Rationale

* **Why registries?** Stable row editions preserve the grouping and eligibility basis for later dispatch. Assurance records enter when required by the declared use or public-registration contract.
* **Why separation via Extensions?** QD, OEE and preference-learning have different method semantics. Extensions let a selector use those semantics only for the task that needs them.
* **Why name the result?** A comparator can establish that two candidates are incomparable under the stated criteria. Returning both as a shortlist needs the candidate domain and the selector’s rule. A handoff, abstention or escalation has its own grounds.
* **Why explicit defaults with one declared source?** Indexing each default by its governing definition lets consumers use and revise the same rule.
* **Why selected-set result declaration here?** Once the current question is to state retained alternatives or an all-member result for downstream use, the selector should declare that result directly instead of leaving it implicit in local choice, pool-policy, or enactment notes written for other purposes.
* **Why `JointUseSet`?** A shortlist preserves alternatives for later choice; an all-member result says that removing one member changes the result for the named use. `JointUseSet` is a local `SetResultFamily` value using the existing member identities. `G.5-3 Select` may emit it only over exact Method candidates admitted through that kernel. `G.5-6 DeclareSetResult` covers already identified members with a current inclusion basis, including framework editions, without retyping them as Methods or asserting a relation among them.

### G.5:11 - SoTA-Echoing — return what the receiving use can actually select

**Practice question.** What should a dispatcher hand over when several candidates remain useful but the declared comparison does not justify one winner? G.5 reports the alternatives retained under the rule, with their ordering status and basis. A single-winner procedure chooses one best candidate under a declared objective and returns it ready for use. That procedure is efficient when the objective settles the choice; it loses a needed alternative when an undeclared scalar objective is substituted for an unresolved trade-off.

The [scikit-learn GridSearchCV documentation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html), `refit` and `best_estimator_`, supplies the concrete default. To refit one estimator after evaluating several metrics, specify the scorer or a selection function over the results. With `refit=False` the search can report the scores without refitting a winner. **Adopt** the practice of stating the selection rule when choosing one winner. **Adapt** it for an ordered G.5 result by stating the comparator and reporting only the order it justifies. **Reject** reading that best-estimator interface as a warrant to invent the missing comparator. The library supports custom choices and exposes other candidate results. G.5 can retain them.

[PS-AAS, Kostovska et al. (2023)](https://proceedings.mlr.press/v224/kostovska23a.html) supplies a substantive alternative-selection line: form a complementary portfolio for later algorithm selection, balancing coverage with the cost of a larger choice problem. Its experiments concern specified CMA-ES variants and BBOB tasks, not arbitrary Methods. **Adapt** the distinction between forming an eligible pool and selecting a member to `Shortlist` and `RankedShortlist` in §4.4b, S3 and the pump case in §0.5. This use of PS-AAS concerns result declaration. Its experiments do not establish a best portfolio algorithm for every task.

A different receiving use combines members. [Split-Ensemble, Chen et al. (2024)](https://proceedings.mlr.press/v235/chen24aw.html) supplies a concrete counterexample to treating every retained set as alternatives: its submodels serve complementary subtasks in one ensemble. **Adapt** that use distinction to `JointUseSet` and `G.5-6 DeclareSetResult`. G.5 states all-member inclusion; the paper's trained ensemble does not establish compatibility or effective combined use for an arbitrary set of framework editions. The cohort decision in §5 therefore keeps those claims with their own patterns.

In §0.5 both grounded pump Methods meet the task constraints, but no admitted comparator orders them. With the same candidate evidence, returning the pair as an unordered `Shortlist` preserves the receiving choice at the cost of one further decision. Naming the spectral Method “best” would require an additional criterion and its supporting comparison. If that criterion is supplied and actually orders the candidates, a ranked result is available. If the receiving use includes every exact member, declare that different membership meaning; a ranking does not establish it. These distinctions govern the outcome declarations and the positive, ranked, no-survivor and joint-use cases in §5.

Reopen when new evidence changes eligibility, a comparator supplies or defeats an ordering, the downstream use changes from alternatives to joint inclusion, or keeping the retained set costs more than the receiving decision can bear. A bounded handoff or abstain outcome remains available. None of these sources establishes actual selection Work, a Method's identity, public availability or assurance merely from the emitted result.

### G.5:12 - Relations

**Builds on (normative):** `G.Core` (core invariants + linkage discipline).

**Uses (conceptual dependencies; cited via pins and ids):**

* Specification refs for G.5-3 Select or CG-Frame registry authoring: `A.19.CN (CN‑Spec)`, `G.0 (CG‑Spec)`. Use `A.2.6` only when a `U.ClaimScope` or selected `U.ContextSlice` changes selection, applicability, or a receiver's justified reliance; validity and evaluation windows and intended-use restrictions follow the same conditional boundary.
* Method identity and family grouping: `A.3.1` for every exact selectable `U.Method`; `A.3.2` only for the same C.2.1 episteme that substantively describes one already admitted Method; and C.2.1 or the defining declaration or pattern for the family relation cited by a registry row. G.5 creates none of those source facts.
* Method composition and selected organization: `B.1.5` for the complete composite-Method qualification, `A.22` for an independently selected organization that does not constitute one Method, and `C.29` when the current use needs an unresolved mathematical representation or transfer contribution under §4.2 and the mathematical-lens route below. G.5 consumes exact resulting references and does not construct them.


* Upstream object sets: `G.1 (CG‑Frame Card)`, `G.2 (SoTA Pack)`, `G.3 (CHR Pack)`, and `G.4 (CAL Pack)`. C.22 alone constitutes the TaskSignature. When G.4 CAL gates are current, G.5 additionally consumes the exact `TaskMapRef` that relates that same `TaskSignatureRef` to one exact charter and the cited CAL declarations; otherwise the map is absent.
* Evidence and crossings: `G.6` for EvidenceGraph citations; `F.17` for exact local senses; `F.9` for the direct Bridge; C.2.1 for the separate bounded-use proposition; and `A.10` or `B.3` for reliance or assurance. Add a `CrossingBundle` under `E.18` or a GateCheck under `A.21` only when that named downstream use requires one. A G.7 calibration artifact remains a cited policy or evidence input; it does not define the Bridge, bounded use, reliance, or selector actuality.

* Planning and enactment boundary: `A.15.2` identifies the `U.WorkPlan` used as `plannedBaselineRef`; A.15.3 defines any planned-filling rows kept inside that WorkPlan. G.5 does not redefine them.
* Actual selector use and result availability: `A.19.SelectorMechanism` and A.6.1 for the actual `Select` application and bindings; when dated selection Work is asserted or required, A.15.1 for admission of that Work and A.13 for the performer at the scale of each performance claim. For a contribution attributed under a particular assignment, use A.2.1 for its species and occurrence and F.6 for its obtaining relation to that contribution. When asserted by the account or consumed by its receiving use, A.2.4 governs evidence use, A.10 governs reliance and provenance, B.3.4 governs currentness, G.11 governs refresh, C.2.1 governs a persisted result episteme, B.3 governs assurance, the direct authority pattern governs authorization, and E.24.PUB governs publication. Upstream CPM applications retain their local bindings without requiring separately admitted comparison Work unless that Work is asserted. A root-family assignment reference, temporal overlap, or omission from short wording supplies no attribution and removes no world-side fact. G.5 declarations and records create none of those neighboring facts.
* Joint-use members outside Method dispatch: the direct identity pattern identifies every `memberRef`; `C.11` supplies a local choice result when one is current; another accepted decision or governed inclusion basis may establish all-member inclusion; E.4.PFR states framework-edition dependency or pairwise compatibility separately; `B.3.4` supplies the currentness judgement and `G.11` governs refresh; and E.17/E.24.PUB plus the applicable access-carrier pattern supply exposure and source return. `G.5-6 DeclareSetResult` consumes the exact members and sufficient basis pins and emits only the selector-facing membership result.

* Causal-use method dispatch: `C.28` when method selection involves causal effect, counterfactual comparison, causal fairness, causal policy, causal RL, or simulation-only causal-use claims.
* Optional Method or generator extensions through `G.5:Ext.*`: `C.18`, `C.19`, `C.23`, plus extension-bearing patterns whose exact Part G admission relation is established when they add extra selector pins.
* Mathematical-lens use: apply `C.29` when a selector input depends on a mathematical object or mapping whose use is not yet recoverable—for example, a comparator, distance, descriptor geometry, embedding, normalization, surrogate model, learned representation, QD archive descriptor, model-family label, or model-selection basis. To justify a claim, identify what the mathematical object represents in the work and how the mapping was made. Show which comparisons or choices the representation supports, which differences it conceals and when to stop relying on it. For a classification that allows a transport review but omits battery condition see §5. A `LensCandidateNote` may instead retain the recognition and next-action account while `CandidateMathObject?` remains unresolved. The recorded result is a C.29 lens-use result; non-exhaustive examples include no lens use, a lens-candidate note, a one-line note, a mini-card, a full card, or a note naming the applicable pattern for the stated selector use. That result does not declare a selector result or its supporting records, such as the selected set, selector policy, registry row, shortlist, ranked shortlist, or selector evidence pins; use `G.5` for those objects and cite the exact references used.

**Provides to:** downstream uses such as `G.6` audit citations, RSCR emission records with typed triggers and payload pins, and packs shipped through `G.10`. When a named use needs stable public identity, publish the required family ids, selector policy records, or selected-set identities—such as `ShortlistId`—to `UTS` under the applicable identity rule.

**Coordinates with:** `C.11` for local choice results; E.4.PFR for direct framework-edition dependency and pairwise compatibility claims; G.11 for edition currentness; E.17 for a source-backed publication face and return to source; E.24.PUB for a publication occurrence and audience availability; `C.19` for pool-policy records; `C.32.P2S` when a selected-set result declaration feeds architecture problem-to-structure carry-through; `C.35` when a generated or discovered structure-bearing output is not yet a selector-facing result; `C.24` for call plans and checkpoint returns after the action is fixed; and `C.18` when a `Front` or `Q-front` is the source set for a G.5 use.

A `Q-front` stays a C.18 source set; it is not the emitted G.5 outcome or a `SetResultFamily`. The G.5 result states one admitted `SelectorOutcomeKind`; a set result also states `Shortlist`, `RankedShortlist`, or `JointUseSet`, and any public selected-set label resolves to that family.

Architecture discovery boundary: when a generated or discovered structure-bearing output is only a representation or carrier—for example, a description, query result, graph, cluster, or search trace—use `C.35` before G.5. For the declaration itself, use G.5 when a recipient needs the exact members and the grounds for retaining them or including them together. Registry and dispatch have separate entry conditions (§§4.2, 4.4). Stable public identity and actual publication remain conditional.

### G.5:End
