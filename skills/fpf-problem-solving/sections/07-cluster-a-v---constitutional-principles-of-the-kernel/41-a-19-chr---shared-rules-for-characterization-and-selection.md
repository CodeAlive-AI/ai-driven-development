## A.19.CHR - Shared Rules for Characterization and Selection

> **Type:** Architectural (A)
> **Status:** Stable

**Use this when.** A characterization or selection task combines normalization, indicator choice, scoring and comparison, and the stages must agree on admissibility, uncertainty and the meaning of their results. A locally reasonable calculation can still be unusable downstream if it changes a scale, hides a default or discards a distinction needed for comparison.

**Start here.** Work back from the requested result. Identify what could change it under the chosen rule. Trace each distinction the rule needs to the inputs of the operation that supplies it, then check that the preceding operations preserve it (§§4.3, 4.5.1). For a set of unbeaten offers, this means finding the comparisons that can rule an offer out and the readings needed on both sides (§4.8.1). Select the declaration edition for each of the six CHR roles in §4.2. For the intended protocol, resolve each stage to its operation and governing specifications before choosing input values. The first useful result is a chain whose arguments, results and stop conditions agree. Use §4.5.1 to find a distinction lost on the way. §4.8.1 works through the protocol from a baseline to a selected set.

**Ordinary boundary.** For one operation, use its A.19 member pattern. For a different set of jointly used contracts, use A.6.7. For an edition/reference plan without shared CHR conditions, use A.15.2. A CHR suite describes the shared contract; applications, gate decisions and publication retain their own rules.

`CHRMechanismSuiteDescription` is the canonical `MechSuiteDescription` instance for the six CHR roles. Its selected edition can be cited through `MechSuiteDescriptionRef`. On a P2W path, an ordinary A.15.2 WorkPlan records the chosen baseline; `CHRMechanismSuiteSlotFillingsPlanItem` is used only when A.15.3 typed filling is needed for an independently declared position.

### A.19.CHR:1 - Problem frame

A team compares options whose measurements use different units or scales. Normalization must preserve the distinctions its comparator needs; indicator choice must retain basis positions; scoring must respect the declared scale rules; selection must consume the comparisons made. Missing evidence can interrupt any stage.

When each stage silently chooses its own editions, defaults or handling of uncertainty, the final selected set no longer follows from one recoverable basis. A shared suite makes those conditions explicit while leaving each operation's law in its own declaration. On a P2W path, the plan records the intended editions and references; applications supply their own bindings later.

### A.19.CHR:2 - Problem

This pattern applies when a workflow (especially in Part G) needs lawful characterization over measurable slots/coordinates (e.g., in Q‑bundles), including normalization, indicatorization, scoring, aggregation, comparison, and selection.

### A.19.CHR:3 - Forces

* **No implicit crossings.** Identify the relations claimed or consumed: F.9 semantic correspondence, C.3.3 kind correspondence, or a separately governed plane relation. Use E.18/A.21 visibility and gate anchors when their crossing or gate is present. Context, entity, plane and edition changes alone create none of those relations.
* **CN‑Spec and CG‑Spec must remain the governing spec refs.** Mechanisms cite them; mechanisms do not duplicate them.
* **Content allocation.** Keep suite-wide conditions separate from discipline/method specializations, generators and packaging.
* **SlotKind invariance.** Specialisation chains must preserve SlotKind meaning and only refine ValueKind / strengthen guards/laws.
* **No silent scalarization / totalization.** CPM comparison results preserve the declared partial-order distinctions, and selection remains set-returning; any numeric summary is report‑only unless declared as a lawful comparator/policy.
* **P2W split.** Planned slot filling belongs to WorkPlanning; launch values belong to WorkEnactment.

### A.19.CHR:4 - Solution

Select the six declarations, cite one CN-Spec and CG-Spec baseline, and state the protocol under §§4.2–4.5. Check the arguments and result of each used operation against that baseline. Record planned editions in A.15.2 when a P2W path is involved; add A.15.3 typed filling only for an independently declared position. For a launch claim, establish the Work occurrence and its launch facts under E.18:5.6; any `FinalizeLaunchValues` witness is a separate episteme about those facts.

The suite contains membership, shared conditions, references and permitted protocols. It supplies no operation result or gate decision.

#### A.19.CHR:4.0 - Resolve the contract before use

A usable step names the selected member declaration, its operation and the governing argument, result, law and admission content. Use §4.2.2 to locate the declaration and the selected baseline to resolve its edition. A missing contract or unresolved edition stops that dependent step; a stage name or source list cannot fill the gap.

#### A.19.CHR:4.1 - Objects published by this pattern

##### A.19.CHR:4.1.1 - `CHRMechanismSuiteDescription`

A `MechSuiteDescription` instance whose role is to:

* enumerate the canonical CHR mechanisms (as `MechanismDeclarationRef`s),
* declare conditions that hold across the suite,
* declare suite‑level spec pins (refs only),
* declare admissible suite protocols (Uses pipelines),
* require an edition/reference baseline in WorkPlanning on P2W paths; add typed planned fillings only when their independently declared positions are current.

A.6.7 supplies the general suite form. This pattern selects the six CHR roles and their shared conditions, with the P2W baseline specified below.

##### A.19.CHR:4.1.2 - Planned baseline and conditional typed filling

Use ordinary A.15.2 WorkPlan content for the selected suite, declaration and CN-Spec/CG-Spec editions, method and comparator references, time rule, expected guards and any required crossing references. Address that content through the WorkPlan and its local locator.

Use `CHRMechanismSuiteSlotFillingsPlanItem` under A.15.3 only when a selected operation argument or relation position already has its own meaning, designation, ValueKind, cardinality and binding predicate. Cite that governing declaration and position. A suite field or a name in the CHR lexicon does not create such a position. A missing fact may remain unknown in the plan; a missing declaration must be recovered before typed filling. Bindings and launch witnesses remain with enactment.

#### A.19.CHR:4.2 - Canonical mechanism membership

Select one A.6.1 declaration contract for each of the following six CHR roles. The resulting `mechanisms` set contains six distinct declaration epistemes, not implementations or unqualified operation-family names:

1. `UNM` — Normalization Mechanism
2. `UINDM` — Indicatorization Mechanism
3. `USCM` — Scoring Mechanism
4. `ULSAM` — Lawful Scale Aggregation Mechanism
5. `CPM` — Comparison Mechanism
6. `SelectorMechanism` — universal set‑returning selection kernel



```
CHRMechanismSuiteDescription.mechanisms :=
  [ UNM.IntensionRef,
    UINDM.IntensionRef,
    USCM.IntensionRef,
    ULSAM.IntensionRef,
    CPM.IntensionRef,
    SelectorMechanism.IntensionRef ]
```

**Membership semantics note (normative).**
`mechanisms` denotes a duplicates-free **set** of declaration epistemes; order carries no semantics. The displayed `…IntensionRef` labels are retained citation names for those declarations. In a suite baseline, each resolves to one selected edition under A.6.7 §4.1. They are not references to a newly defined operation-family kind. Any intended ordering is expressed only in `suite_protocols`.

**Rationale.** The shared CN-Spec and CG-Spec define the comparison and admission basis; the suite adds the common conditions for using its member operations together. Check the conditions for transport or crossing wherever the suite relies on either relation.

##### A.19.CHR:4.2.1 - CHR SlotKind Lexicon (suite‑wide minimum)

To prevent SlotKind drift across the CHR mechanism chain and across SoTA wiring modules, CHR mechanism declarations SHOULD use the SlotKind tokens from this lexicon whenever they refer to the corresponding semantic roles. New SlotKinds MAY be introduced, but only by first extending this lexicon (suite‑governed), then citing the new SlotKind from the affected mechanism card.

**Lexicon (minimum).** Tokens below are **SlotKind** names for shared roles. A local operation may name an argument or result without introducing a suite SlotKind. Similar spelling does not establish a shared meaning. Meanings, `ValueKind` / reference designation and binding rules come from the governing A.6.1 operation-local declarations; A.19 and G.0 constrain their domain use. A.6.5 relation SlotSpecs are not the source of these operation positions.

- **Core suite SlotKinds**
  - `CharacteristicSpaceSlot`
  - `CNSpecSlot`
  - `CGSpecSlot`
  - `ContextSlot`

- **Indicatorization**
  - `IndicatorChoicePolicySlot`
  - `IndicatorSetSlot` — A.19.UINDM's selected declaration-local basis positions, retained with the CharacteristicSpace basis; each position keeps its Characteristic and Scale
  - `JustificationSlot`

- **Scoring**
  - `InputProfileSlot`
  - `ScoringMethodDescriptionSlot`
  - `ScoreProfileSlot`

- **Aggregation**
  - `MeasureSetSlot`
  - `GammaFoldSlot`
  - `GammaTimeRuleSlot` *(optional)*
  - `AggregatedMeasureSlot`
  - `ContributorSetSlot` *(optional)*

- **Comparison**
  - `LeftProfileSlot`
  - `RightProfileSlot`
  - `ComparatorSpecSlot`
  - `ComparisonResultSlot`

- **Selection**
  - `CandidateSetSlot`
  - `CriteriaSlot`
  - `TaskSignatureSlot` *(optional)*
  - `SelectionSlot`

- **Evidence / admissibility (optional, policy‑bound)**
  - `MinimalEvidenceSlot` *(optional)*

**Note.** This lexicon is small and role‑based: it constrains naming, not method semantics. Method/discipline specifics belong in SoTA packs (G.2) and wiring‑only `GPatternExtension` modules, not in the suite core.

##### A.19.CHR:4.2.2 - Canonical Intension targets (no dangling refs)

Each `…IntensionRef` resolves through its governing pattern below to one A.6.1 declaration edition. These targets locate the declaration; the selected suite/WorkPlan baseline supplies edition resolution for use. A draft stub can locate unfinished work but cannot resolve an operation contract it does not declare.

**Canonical targets (normative anchors).**

- `UNM.IntensionRef` → `A.19.UNM`
- `UINDM.IntensionRef` → `A.19.UINDM`
- `USCM.IntensionRef` → `A.19.USCM`
- `ULSAM.IntensionRef` → `A.19.ULSAM`
- `CPM.IntensionRef` → `A.19.CPM`
- `SelectorMechanism.IntensionRef` → `A.19.SelectorMechanism`

#### A.19.CHR:4.3 - Conditions for using the suite

Use A.6.7:4.2 to state which conditions apply when the mechanisms work together. Which candidates does the selector still have to distinguish, and by which comparisons? Check that the available results cover those comparisons and that their scales and conclusions support the decision. A record of a comparison may still leave the order open. Trace which result each operation consumes and check that the producer and consumer agree on its meaning. Where the meanings differ, identify the correspondence and decide whether it preserves the comparison. The `CHRMechanismSuiteDescription.suite_conditions` set includes the following clauses once each, in any order:

`{ semantic_correspondence_conditions,
   independent_correspondence_conditions,
   transport_declarative_only,
   penalties_route_to_r_eff_only,
   guard_decision_tristate(pass|degrade|abstain),
   unknown_never_coerces_to_pass,
   gate_decision_separation,
   guard_lexeme_reservations,
   cg_spec_cite_required_for_numeric_ops,
   no_silent_scalarisation_of_partial_orders,
   no_silent_totalisation,
   no_thresholds_in_suite_core,
   crossing_visibility_required,
   planned_filling_in_workplan,
   actual_launch_facts_and_witness,
   implementation_export_discipline_when_cited }`.

##### A.19.CHR:4.3.1 - Crossings, visibility, and penalties

* **`semantic_correspondence_conditions`:** for a semantic correspondence between different local interpretation bases, recover the F.17 endpoint cells, the obtaining F.9 Bridge, and the bounded-use/reliance basis required for this use.
* **`independent_correspondence_conditions`:** a C.3.3 kind correspondence retains its own endpoints, obtaining and receiving-use conditions. If an F.9 correspondence is also used, establish it independently. EntityOfConcern change alone supplies neither relation. Plane-only claims stay under their governor.
* **`transport_declarative_only`:** the suite does not embed CL/Φ/Ψ/Φ_plane conversion or penalty tables. It states the refs, pins and anchors consumed by its clause; applicable rules and E.18 crossings or gate decisions remain with their owners. Distinct governed relation kinds may participate in the selected structure. For a relation shown on a diagram, establish where it holds and which rule, if any, specifies a conversion, penalty or gate decision.
* **`penalties_route_to_r_eff_only`:** apply the model-bound condition in A.6.7:4.2(2). Its applicability and result meaning come from the selected assurance model; the same clause governs loss assessment and separation from legality, invariant and claim-scope judgments.
* **`crossing_visibility_required`:** an E.18 crossing in an independently selected TransformationFlowStructure retains any CrossingBundle required for a named downstream use of durable crossing evidence under E.18:5.1; an A.21 work-entry gate retains its applicable gate anchors. A changed edition pin triggers the recheck required by its receiving use, but does not itself create a crossing, Bridge or gate.

##### A.19.CHR:4.3.2 - Guards and gate separation

* **Guard decision tristate:** mechanism‑level guards return
  `GuardDecision := {pass | degrade | abstain}`.
* **Unknown never coerces to pass:** unknown/insufficient evidence MUST map to `degrade` or `abstain`, not to `pass`. If a required operation cannot proceed, distinguish the result of that protocol from the question it was meant to answer. Other applicable readings or bounds may establish all comparisons needed for the question. They cannot establish that the prescribed operation was performed (§4.8.1).
* **Gate decision separation:** mechanisms and suite objects MUST NOT publish `GateDecision` nor `DecisionLog`. `block` is gate‑only (OperationalGate(profile)).
* **Guard lexeme reservations:** `USM.CompareGuard` / `USM.LaunchGuard` are gate‑level pins; mechanism predicates use suffixes `…Admissibility` / `…Eligibility`.

##### A.19.CHR:4.3.3 - Numeric admissibility and order lawfulness

* **CG‑Spec citation required:** any numeric scoring/aggregation/comparison MUST cite CG-Spec (SCP, ComparatorSet, MinimalEvidence and any Γ_fold or Φ/CL pins used), and MUST NOT embed a “shadow CG‑Spec” inside mechanisms/suite.
* **No silent scalarisation of partial orders:** CPM results retain the declared comparison distinctions and the selector returns a set; any scalar summary is report‑only unless declared as a lawful comparator/policy.
* **No silent totalisation:** absence of totality MUST NOT be hidden by “tie‑breakers” or implicit weights.

##### A.19.CHR:4.3.4 - P2W discipline

* **Edition/reference baselines use A.15.2 WorkPlan content. Typed planned filling uses A.15.3 only for independently declared positions.**
* **Launch facts.** Under E.18:5.6, establish an independently admitted A.15.1 Work occurrence and the obtaining relations or A.6.1 application bindings that establish its launch values.
* A separate `FinalizeLaunchValues` episteme may designate that Work occurrence and those facts. Preserve the planned baseline; check what was actually used at launch against that baseline.

##### A.19.CHR:4.3.5 - Thresholds and defaults

* **`no_thresholds_in_suite_core`:** keep acceptance thresholds outside the CHR suite core. Use the governing AcceptanceClauses or GateProfile. A TaskSignature may cite G.4 clauses (§5.1 of C.22).
* **Default discipline (no competing defaults):** the suite MUST NOT introduce competing defaults. If a default is used (e.g., `PortfolioMode`), it MUST be cited from its single declared source (typically a TaskSignature or a policy-id), and all other mentions are citations.

##### A.19.CHR:4.3.6 - Implementation export discipline (when cited)

* Suite MAY cite implementations (CAL/LOG/CHR) as refs, but:

  * LOG/CHR do not export Γ,
  * CAL exports exactly one Γ,
  * imports are acyclic.

##### A.19.CHR:4.3.7 - Claim reference index

The existing claim identifiers resolve to the rules below. The rules are stated once at their governing locations.

| Claim identifiers | Governing content |
| --- | --- |
| L-A67CHR-01 | §4.2 membership set semantics |
| L-A67CHR-02, L-A67CHR-03, A-A67CHR-02 | §§4.1.2 and 4.6 planned baseline and its separation from enactment |
| A-A67CHR-01 | §4.5 operation/edition resolution |
| D-A67CHR-01, D-A67CHR-02 | CC-A67CHR-1 description kind |
| D-A67CHR-03 | §4.2 and CC-A67CHR-2 canonical membership |
| D-A67CHR-04 | §4.4 and CC-A67CHR-3 specification references |
| D-A67CHR-05 | §§4.3.1 and 4.4; CC-A67CHR-13 transport/crossing content |
| D-A67CHR-06 | §4.6 and CC-A67CHR-10 planned baseline |
| D-A67CHR-07, D-A67CHR-08 | CC-A67CHR-10a and CC-A67CHR-11 typed filling and plan/enactment separation |
| D-A67CHR-09 | CC-A67CHR-16 anchors required by the claim |
| E-A67CHR-01, E-A67CHR-02 | §4.6 and CC-A67CHR-14 baseline citation and enactment evidence |

#### A.19.CHR:4.4 - Suite spec pins

`CHRMechanismSuiteDescription.suite_spec_pins` MUST be refs‑only and MUST include:

1. **Required spec refs:** `{CNSpecRef, CGSpecRef}` (as required pins, not copied content).
2. **Planned baseline on a P2W path:** cite the A.15.2 WorkPlan and content locator carrying the selected suite, declaration and spec editions. Other uses still resolve their selected editions but need no invented WorkPlan. A typed A.15.3 item is additional only when §4.1.2 applies.
3. **Required edition pins / policy pins (when applicable):**

   * `editions{CG‑Spec, ComparatorSet, UNM.TransportRegistryΦ, …}` when the chosen protocol path is edition‑sensitive,
   * policy‑id pins for Φ/Ψ/Φ_plane when crossings are expected.

Spec pins are **anchors**; they do not embed tables (CL ladders, Φ registries) and do not introduce transport edges.

#### A.19.CHR:4.5 - Suite protocols

`CHRMechanismSuiteDescription.suite_protocols` follows A.6.7: each step resolves to one selected member declaration edition and one operation designator in that declaration. Its guards, laws, arguments and results come from that edition. Stage names below are labels, not substitute operation designators.

If `suite_protocols` is present, it SHALL include at least one protocol that is equivalent to the canonical **suite-closed** pipeline below (with `fold_Γ` optional).

The declaration-local bindings for the canonical stages are:

| Stage label | Governing declaration | Operation designator |
|---|---|---|
| normalize | selected `UNM.IntensionRef` edition, A.19.UNM §4.1; consume its directed value and preservation/loss basis, adding class use only under its conditions | `apply` |
| indicatorize | selected `UINDM.IntensionRef` edition, A.19.UINDM §4.1 | `Indicatorize` |
| score | selected `USCM.IntensionRef` edition, A.19.USCM | `Score` |
| fold_Γ, optional | selected `ULSAM.IntensionRef` edition, A.19.ULSAM | `Fold_Γ` |
| compare | selected `CPM.IntensionRef` edition, A.19.CPM §4.1 | `Compare` |
| select | selected `SelectorMechanism.IntensionRef` edition, A.19.SelectorMechanism | `Select` |

Resolve each cited edition before applying these bindings; a changed designator or contract requires a revised binding. A list of source pins alone selects no operation. If two editions remain eligible, the suite baseline must state the condition that selects one, or stop that dependent step with the unresolved choice.

**Canonical suite-closed protocol.**

```
normalize (UNM) →
indicatorize (UINDM) →
score (USCM) →
fold_Γ? (ULSAM) →
compare (CPM) →
select (SelectorMechanism)
```



* Use `fold_Γ` only when needed. For each required comparison, check whether the comparator accepts the score profiles as they stand. If it compares price and quality separately, pass both readings for each offer. If it requires a total, locate the rule for obtaining that total and check its applicability. `score/compare/select` performs no implicit fold.
* `suite_protocols` encodes a pipeline/Uses contour between mechanisms; it does **not** define a specialisation relation (`⊑/⊑⁺`). A claimed refinement, conservative extension or equivalence uses its own `A.6.1 §4.8` content-preservation test, predicate and endpoint facts, including the applicable A.6.RCD missing-governor/substrate branch. Project extensions retain their independently declared restrictions; a pipeline order or ⊑/⊑⁺ label establishes no such comparison.
* Any publish/telemetry step is **outside** `suite_protocols` (to preserve WF-MS-2 closure) and follows the rules for that separate use. `G.10` governs shipping Part-G outputs as a `SoTA-Pack`; `E.24.PUB` governs episteme availability, form and carrier claims. These steps are not hidden continuations of CHR mechanisms.

##### A.19.CHR:4.5.1 - At which step did we lose the answer?

Take the next developer’s task and try to do it with what they will receive. If a decision is still open, find the rule or need that would guide it. Work backwards through the calculation, holding fixed the information that will reach the developer in time. Vary an omitted input or solve for combinations giving the reported value. Keep only combinations possible in the work. Check the configuration history and the developer’s access if you need to establish who chose the rule or who could still recover an input.

For an exact answer, look for two admissible cases that require different answers. Follow both through the actual operations. Find the first place where everything still available to the recipient agrees, including what they can recover elsewhere. Later calculation on that information alone cannot separate the cases. That locates the loss for this pair. To identify the first loss for the question, show that every earlier stage determines the answer across the admitted range (C.29.1:4.4). Checking just the preceding stage suffices if it follows from each earlier one. An independent source could have restored a lost distinction. Change what passes the affected step or secure another source in time. If any acceptable action will do, collect all cases still possible at the time of choice. For each case work out which actions would serve. Keep only actions that serve in every case. Even if each pair has an action in common, the whole group may have none. To locate a loss through merging cases, take one case defeating each action and trace those cases together through the operations. At what step could they all look alike to the chooser? A restriction on the response rule can also defeat a guarantee even if each group still has a suitable action. For a first loss across the task, check that at every earlier step the chooser could implement one rule in time that gives a suitable action in each group then possible (A.15.7 §4.2, A.2.2 §2.1).

**Example of selecting a method.** On two workloads a method takes `a` and `b` minutes. Tomorrow only the second workload will matter. Can this method beat a rival taking three minutes on it? Suppose the developer receives only the indicated result. Consider three alternative losses.

| First loss | What the developer receives | Two possible time pairs with opposite answers |
|---|---|---|
| Projection after indicator choice | Only the first time | (2, 2) and (2, 4) |
| Scoring both times as billable minutes, capped at two per workload | Two charges of two minutes | (2, 2) and (2, 4) |
| Folding both exact times with equal weights | A mean of three minutes | (2, 4) and (4, 2) |

Projection can serve a report on the first workload, capping can serve billing and the mean can describe an equal mix. For tomorrow's comparison keep `b`. If the mix will be chosen later, two exact weighted means at distinct known weights recover every linear blend (C.18:4.4.4). This works on the original times. Changing weights on capped charges cannot restore them.

**Back in your own comparison**, could the service have chosen for the developer? Apply its default and the new criterion to the same admissible alternatives. Try varying the entries they use differently to see whether the choices can diverge. What alternatives and inputs reached the developer in time? Which choice did the next trial actually use (A.3.1.MR:4.2.1)? If selection also steers generation, recover the alternatives at the first choice that would change (C.40:4.8.3).

#### A.19.CHR:4.6 - P2W hook: planned edition and reference baseline

For each P2W path that uses the suite, record the chosen suite and member declaration editions, CN-Spec and CG-Spec, method/comparator references, time selection, and applicable guard or crossing references in A.15.2 WorkPlan content. That baseline selects the contracts expected by the protocol and remains separate from actual values and gate decisions.

When a downstream claim needs a typed planned filling, apply §4.1.2 and A.15.3 to the independently declared argument or relation position. At enactment, identify the application and its bindings under the selected declaration. The planned baseline alone establishes neither binding nor performed Work.

#### A.19.CHR:4.7 - Canonical concept card fragments

##### A.19.CHR:4.7.1 - `CHRMechanismSuiteDescription` as a `MechSuiteDescription`

**Canonical skeleton (references only).**

```
CHRMechanismSuiteDescription := ⟨
  mech_suite_id        : MechSuiteId,
  mechanisms           : [UNM.IntensionRef, UINDM.IntensionRef, USCM.IntensionRef,
                          ULSAM.IntensionRef, CPM.IntensionRef, SelectorMechanism.IntensionRef],

  suite_conditions    : SuiteConditions { <all clauses of §4.3, once each> },

  suite_spec_pins  : SuiteSpecPins {
                          required_spec_refs := {CNSpecRef, CGSpecRef},
                          required_planned_baseline_ref? := WorkPlan ref + local baseline locator, // on a P2W path
                          required_edition_pins? := …,
                          required_policy_id_pins? := …
                        },

  suite_protocols?     : SuiteProtocol[*],            // includes the canonical pipeline
  suite_notes?         : …,                            // didactic boundaries + anti-patterns
  suite_audit_conditions? : …                         // UTS+Path pins, crossings visibility, guard governing-pattern assignment
⟩
```

##### A.19.CHR:4.7.2 - Baseline content and conditional `CHRMechanismSuiteSlotFillingsPlanItem`

The baseline names the selected declaration edition for every protocol step, the CN-Spec and CG-Spec editions, and any selected method or comparator references. Retain the described entity, bounded context, CG-frame, path slice, publication scope and time selector when they qualify the planned use; a reference plane may be derivable from its cited governing context. There is no implicit latest.

Expected `USM.CompareGuard` or `USM.LaunchGuard` pins identify their gate owner where needed to aggregate later `GuardFail` events. An expected crossing carries only the applicable obtaining Bridge/plane relation and policy references, plus a crossing-bundle anchor when its rule requires it. The baseline copies no governing table.

For an A.15.3 typed filling, cite the declaration edition and its independently declared argument or relation position. `target_slot_bearing_description_ref` cannot point to the suite merely because the suite lists a CN-Spec field. Reuse the position's meaning, designation and binding rules. In the UNM `apply` case, planning CN-Spec use first requires the selected operation's CN-Spec argument declaration; the suite's own citation is not that argument.

Preserve the cited baseline and its intended values. Operation applications and bindings follow A.6.1; a claimed Work occurrence additionally requires A.15.1 admission. E.18:5.6 governs launch facts and any separate `FinalizeLaunchValues` witness; `GateDecision` and `DecisionLog` retain their gate governor.

#### A.19.CHR:4.8 - Examples

##### A.19.CHR:4.8.1 - Worked case — two offers from baseline to selected set

**Situation and planned baseline.** A buyer asks whether one offer is better on price or defect-free proportion and at least as good on the other measure. The buyer will discard an offer only when the other wins by that rule. A separate commission specifies how to perform and report the comparison under the suite. For the latter, stipulate an A.15.2 WorkPlan `OfferReviewPlan@1`, local content locator `characterization`, selecting suite `OfferCHRSuite@1`.

This case's suite has the six distinct member declarations in §4.2.2, each at its §4.1 content in the same publication edition as this example. Its stable `mech_suite_id` is `OfferCHRSuite`; its clauses are the §4.3 clause set. The full canonical protocol is available, with Fold_Γ optional. The selected path uses `apply → Indicatorize → Score → Compare → Select`, under the operations' own eligibility evaluations.

The plan pins `OfferCHR-CN@1`, `OfferCHR-CG@1`, the methods and policies below, and the point `2030-01-01T00:00Z` in UTC. The suite requires those same references and the `OfferReviewPlan@1#characterization` baseline. No typed filling is needed for this ordinary reference selection. These are planned references; no application or result is claimed by the plan.

**Case specifications, outside the suite.** Take the two offers, lower-price/higher-quality Pareto rule and all-nondominated selection rule defined as `OfferPareto@1` and `OfferSelection@1` in A.6.7 §4.6. The raw case values here are A=(1000 eurocents, 0.8), B=(1200 eurocents, 0.9), stipulated exact rather than measured in a claimed real-world episode.

`OfferCHR-CN@1` cites the input space `OfferCHRSpace@1` and specifies its separate description `OfferInputBasis@1`. Its positions `cost` and `quality` give price in eurocents and defect-free proportion on a dimensionless ratio Scale. For comparison the CN-Spec also declares the target space described by `OfferBasis@1` (A.6.7 §4.6). Match `cost` to `cost` and `quality` to `quality` in that order. The target price is in EUR and the quality Scale is unchanged.

| Pinned case reference | Content used by the protocol |
| --- | --- |
| `OfferCHR-CN@1` | Admits A and B in the stated input space; binds the bearer identified by each coordinate/profile to `OfferScope@1`, selected slice set `{OfferSlice@1}`, the concept plane, the CHR reference scheme and the planned evaluation point. Its comparability mode is normalization-based into the EUR/quality chart. The admitted normalizers are `CentsToEUR@1` and `QualityIdentity@1`; indicator_policy is `BothPositions@1`. Both complete candidates satisfy acceptance, with no further threshold. |
| `CentsToEUR@1` | Configured ratio:scale method on cost values from 0 to 1,000,000 eurocents; n(x)=x/100 EUR. Bound coordinate set=`{cost}`. Preserves price, equality and order; loses no distinction on this domain. |
| `QualityIdentity@1` | Configured ratio:scale method on quality values in [0,1]; n(q)=q. Bound coordinate set=`{quality}`. Preserves all values and their order. |
| `BothPositions@1` | Select {cost,quality} from OfferCHRSpace@1, retaining position meanings and order for profile projection. The policy is evidence-gated and uses the CG default; missing either required value means abstain. |
| `IdentityScore@1` | Description of the stipulated admitted identity-scoring Method: apply the identity to each normalized measure. Domain/codomain are price in [0,10000] EUR and quality in [0,1]; result cardinality is two measures. Preserve scales and polarities (lower price, higher quality). No aggregation or scalarization occurs. |
| `OfferCHR-CG@1` | SCP permits the two declared ratio-scale normalizations, identity scoring and componentwise order comparisons. ComparatorSet contains OfferPareto@1. MinimalEvidence requires the two input values, basis, configured-method declarations and their algebraic preservation facts. The same evidence criteria apply to CN normalization. No evidence override or degrade branch is selected. |

Both normalizer instances and their method descriptions are declared by the case CN-Spec, with validity window `[2030-01-01T00:00Z, 2030-01-02T00:00Z)`. Dividing every price in eurocents by 100 expresses the same price in EUR. Since 100 is positive, two equal prices stay equal and the cheaper offer stays cheaper. Quality is unchanged. Match each normalized value to the same offer and the corresponding position on the EUR/quality chart. No quotient, class representative or additional CharacteristicSpacePredicate is used.

**Applied protocol, separate from the plan.** Stipulate the following mathematical invocation episodes, each extending from taking up its named inputs to returning its result. Each episode's inputs bind by use and its results bind at that return under the selected declaration. The evaluation point qualifies the offers; it is not the calculation interval. All episodes retain the case's scope, slice set, scheme, plane, point, applicable basis references, position correspondence and cited evidence. This account asserts no dated U.Work.

| Resolved stage | Bound inputs and eligibility | Returned value |
| --- | --- | --- |
| `A.19.UNM §4.1 / apply` | Four invocations, one per coordinate: the bound normalizer, raw CoordinateValueSlot, OfferCHRSpace@1 and OfferCHR-CN@1. Each UNM_Eligibility evaluation passes: coordinate, method, domain, invariants, validity and evidence agree. | The cost invocations return 10 EUR and 12 EUR; the quality invocations return 0.8 and 0.9. Each has its own NCVSlot binding. |
| `A.19.UINDM §4.1 / Indicatorize` | For each bearer, OfferCHRSpace@1, OfferCHR-CN@1, BothPositions@1 and OfferCHR-CG@1; no MinimalEvidence override. The policy and complete evidence yield pass. | Each invocation returns {cost,quality} in the input basis. For scoring, use the match above to take the normalized values at the corresponding target positions, retaining both basis references and the respective Scales. |
| `A.19.USCM §4.1 / Score` | Each normalized InputProfileSlot in the target positions, OfferCHR-CN@1, OfferCHR-CG@1 and IdentityScore@1; no override. ScoreEligibility passes the admitted method, normalized input and evidence. | Two separate ScoreProfileSlot bindings: A=(10 EUR,0.8), B=(12 EUR,0.9). |
| `A.19.ULSAM §4.1 / Fold_Γ` | The baseline selects its declaration as a suite member but skips this optional step. There is no multi-value fold in this use. | No fold application or output is asserted. |
| `A.19.CPM §4.1 / Compare` | The A/B score profiles, case CN/CG, OfferPareto@1 and the common use arguments. CompareEligibility passes; normalization refs and preservation facts are retained. | Invocation `cCHR` returns {A ∥ B}. |
| `A.19.SelectorMechanism §4.1 / Select` | CandidateSetSlot={A,B}; comparisonBasis=`{cCHR}`; requiredComparisons={(A,B,OfferPareto@1)}; tokenProvenance maps A ∥ B to cCHR's own returned binding. ComparisonResultSlot is its token union. CriteriaSlot retains all nondominated candidates, selectorPolicy=OfferSelection@1, and TaskSignatureSlot is absent. The same CN/CG and use arguments apply, with no predicate or evidence override. Select consumes its SelectEligibility pass result. | SelectionSlot={A,B}. Both offers survive because each is better on one criterion. |

To audit this comparison, recover these operation refs, effective arguments, guards and returned bindings, together with the baseline citation. The comparison preserves A’s price advantage and B’s quality advantage without combining them into one score. There is no semantic, kind or plane correspondence, E.18 flow crossing, A.21 gate, implementation export or publication claim in this case; their conditional anchors are therefore inactive.

**Changed condition.** Move the evaluation point to `2030-01-03T00:00Z` with the pinned normalization methods now outside their validity window. UNM_Eligibility returns abstain. A result from that specified protocol at the new point requires a valid method baseline and new applications. For the buyer’s dominance question, establish the relevant price and quality orderings at the new point. The original values can supply them if still applicable, as can current bounds that establish the same orderings. When A costs less and B has the higher defect-free proportion, neither dominates. If the available grounds permit different answers for the new point, the earlier comparison still answers for the earlier point. A new suite execution stays due when separately ordered.

The useful result is the justified retained set under one resolved contract chain. Acceptance or authorization to buy, an independently admitted dated Work account, and publication of the result are separate claims; none follows from {A,B} or from the plan. A PlainView may say “both offers remain; neither dominates at the stated evaluation point” and cite the baseline. It may not say “purchase approved” or erase the expiry stop.

##### A.19.CHR:4.8.2 - Variant — archive retention with report-only illumination

For an Archive-mode use, retain the selected set under the selected selector policy. The two-offer case can retain {A,B}; archive maintenance requires its own admitted policy and declarations. Record the DescriptorMap and DistanceDef editions when computing illumination, together with the policy declaring that result report-only. A separate CAL policy is required before illumination influences dominance. An archive label, descriptor display or diversity summary cannot silently change the comparison or discard either offer.

**What if the buyer wants to develop another offer?** Retaining both offers leaves open which design the supplier will vary. Identify who could change each design and who actually chose a starting point. The buyer may have received only the two profiles. To combine parts, find out which versions the developer can obtain and which substitutions must go together (C.40:4.11.1).

#### A.19.CHR:4.9 - Evolution rules

* **Kernel-first stability.** This suite is minimal. Adding a core CHR mechanism changes the suite edition and membership. Use F.18 alias docking when a changed name or alias needs it; preserve the ability to cite earlier editions. For exploratory or domain‑specific extra stages, prefer a suite variant (e.g., `A.19.CHR+` / `A.19.CHR.Extended`) or project‑level specializations (patterns P.\*) instead of mutating the kernel.
* **Mechanism specializations are not wiring.** A claimed domain/project specialization needs its A.6.1 §4.8 comparison predicate, endpoint facts and content-preservation test under its governing pattern. A variant label or `⊑/⊑⁺` symbol alone establishes no refinement. The suite binds to declaration editions through `…IntensionRef`; the A.15.2 planned baseline records the selected contracts and any method or realizer references. A specialization that changes a used contract requires the corresponding suite member and protocol binding to change.
* **Protocols evolve within the suite boundary.** Adding/changing suite protocols (A.19.CHR:4.5) is allowed as long as each protocol remains suite‑closed and does not import publish/telemetry as a mandatory step. If a protocol introduces a new required stage not present in membership, treat it as a suite variant rather than a protocol edit.
* **SoTA harvesting updates methods, not the kernel.** Updates from SoTA harvesting/synthesis (G.2) are carried via edition‑pinned `MethodDescriptionRef` / `ComparatorSpecRef` selections and wiring modules (`G.x:Ext.*`), preserving the selected declaration set while its content stays unchanged. If a SoTA update requires changing a mechanism’s signature/laws, the change happens in the governing A.6.1 mechanism card and MUST emit RSCR triggers from `G.Core`.
* **New mechanism families (outside CHR).** Introduce new mechanism kinds as new family-specific patterns under the appropriate mechanism family. If they require suite-level composition and P2W binding, add a corresponding suite pattern `A.6.7.<FamilyKey>` with an A.15.2 edition/reference baseline and A.15.3 typed filling only when independently declared positions require it, mirroring the governing-pattern assignment routing of this pattern.

### A.19.CHR:5 - Archetypal Grounding

#### A.19.CHR:5.1 - `U.System` vignette

A decision about a system must select a declared set of options when measurable evidence comes from multiple slices (test rigs, simulations, field trials). Measurements are multi-scale and not always comparable without explicit normalization, and some evidence is missing or stale. The team needs lawful comparison and selection without forcing a single scalar “fitness”.

Build the comparison for the systems in question. Use §4.8.1 to see how the contracts, scales, methods, time rule and policies work together. Select the versions and evidence rules that apply to these systems (§§4.3–4.5). For each input identify the configuration and conditions it describes. For a simulated result establish which comparison of the systems the model supports under those conditions. Check the evidence for each input against the applicable CN-Spec and CG-Spec, including data from tests or field trials. Apply the declared failure rule where evidence is incomplete. A claimed dated Work and any launch witness require their independent enactment basis. Any semantic/kind/plane relation or flow/gate crossing retains its own required anchors.

If a required UNM operation is hidden inside scoring, or an undeclared weighted sum replaces the selected partial-order comparison, the protocol no longer identifies the operations and comparison rule used. Make each required operation explicit and select a lawful scoring or comparison rule. Keep `Fold_Γ` optional unless the chosen method uses it.

#### A.19.CHR:5.2 - `U.Episteme` vignette

A research group compares methodological claims across traditions where some evaluation scales are ordinal (rank-based) and others are interval or ratio. In its report the group explains which comparisons support selecting a method family for a task and what remains uncertain.

The comparison cites `CNSpecRef` (comparability mode and indicator policy) and `CGSpecRef` (SCP, ComparatorSet, MinimalEvidence and Γ_fold when used). On a P2W path these references belong to the planned baseline. The application uses the selected `UINDM` operation to choose indicators, `USCM` to compute scale-lawful scores, `ULSAM` only for a selected fold, and `CPM` to preserve the comparison distinctions. The selector returns a selected set rather than forcing a single winner.

If an evaluation calls for the mean rank, first check which arithmetic the Scale allows. A mean needs a justified quantitative model even for reporting. For ordinal data consider the rank distribution or a median where applicable. For Pareto dominance require at least as good a rank on every required test and a better one on at least one. Opposite advantages can rule out both directions. Leave unresolved comparisons open. Declare the comparator in CG-Spec.

### A.19.CHR:6 - Bias-Annotation

The following trade-offs matter when using the suite:

* **Gov.** Bias toward fail-closed admissibility and auditability (applicable relation/crossing references, pinned spec refs, guard–gate separation). Mitigation: the tri-state `GuardDecision` allows uncertainty to degrade or abstain without forcing gate-level blocking; exploration can still proceed via SoS‑LOG policy branches.
* **Arch.** Bias toward explicit operation composition, with E.18 node-level structure when a TransformationFlowStructure is selected, and planned baselines on P2W paths. Mitigation: the suite fixes only the universal core; discipline-specific generators and extensions remain separate mechanisms connected by `Uses`, keeping the suite compact.
* **Onto/Epist.** Bias toward a separation of CN‑Spec and CG‑Spec spec refs, mechanisms (A.6.1), and planning epistemes (A.15.2; A.15.3 for typed fillings). Mitigation: specialization is supported (`⊑/⊑⁺`) and does not require inventing new kernel constructs; method diversity is expressed via MethodDescription refs and ComparatorSpec refs.
* **Prag.** Bias toward conservative uncertainty handling (unknown does not coerce to pass) may reduce decisiveness. Mitigation: “probe-only” and “sandbox” behaviors are permitted as audited degrade modes (policy-id + branch-id), not as silent coercions.
* **Did.** Bias toward explicit terminology and pins increases authoring surface area. Mitigation: this pattern provides a canonical protocol and ordinary baseline content with reusable references so authors can reuse a stable template rather than re-inventing local prose conventions.

### A.19.CHR:7 - Conformance Checklist

A CHR mechanism-suite publication set is conformant to **A.19.CHR** iff all applicable items below hold. Existing claim references resolve through §4.3.7.

#### A.19.CHR:7.1 - Suite object checks

**CC‑A67CHR‑1 (Correct description kind).**
A conforming `CHRMechanismSuiteDescription` SHALL be a `MechSuiteDescription` instance and SHALL NOT be encoded as a `MechFamilyDescription`.

**CC‑A67CHR‑1a (Stable citation handle).**
A conforming `CHRMechanismSuiteDescription` SHALL include a stable `mech_suite_id` suitable for downstream planning and audit citation.

**CC‑A67CHR‑2 (Canonical membership).**
A conforming `CHRMechanismSuiteDescription` SHALL enumerate exactly the six CHR mechanisms (UNM, UINDM, USCM, ULSAM, CPM, SelectorMechanism) as `MechanismDeclarationRef`s.

**CC‑A67CHR‑2a (Membership set semantics).**
A conforming `CHRMechanismSuiteDescription.mechanisms` SHALL be duplicates-free and SHALL NOT treat order as semantic (WF‑MS‑1).

**CC‑A67CHR‑2b (No dangling IntensionRefs).**
Each member reference resolves to one declaration edition under §4.2.2, and each used operation resolves within that declaration. A stub without the contract is insufficient for use.

**CC‑A67CHR‑3 (Governing spec refs are pins, not copies).**
A conforming `CHRMechanismSuiteDescription` SHALL cite `CN‑Spec` and `CG‑Spec` as required spec refs and SHALL NOT duplicate them as “shadow specs”.

**CC‑A67CHR‑3a (Identify the planned baseline).**
For a P2W path, a conforming suite cites the WorkPlan and baseline locator carrying its selected editions and references. Other uses resolve the editions without inventing a WorkPlan. A.15.3 typed filling is conditional on independently declared positions.

**CC‑A67CHR‑4 (Crossing discipline is complete).**
A conforming `CHRMechanismSuiteDescription.suite_conditions` SHALL include the complete clause set in §4.3, with each clause applied under its stated conditions.

**CC‑A67CHR‑5 (Guard/gate separation).**
A conforming `CHRMechanismSuiteDescription.suite_conditions` SHALL:
1) enforce tri‑state guard decisions (`pass|degrade|abstain`),
2) enforce `unknown_never_coerces_to_pass`,
3) enforce guard–gate separation (no `GateDecision` / `DecisionLog` at mechanism/suite level; `block` remains gate‑only), and
4) enforce guard lexeme reservations (`USM.CompareGuard` / `USM.LaunchGuard` are gate-level pins; mechanism predicates use `…Admissibility/…Eligibility`).

**CC‑A67CHR‑6 (No hidden scalarization/totalization).**
A conforming `CHRMechanismSuiteDescription.suite_conditions` SHALL include bans on silent scalarization of partial orders and silent totalization.

**CC‑A67CHR‑7 (No thresholds in core + single-source defaults).**
A conforming `CHRMechanismSuiteDescription.suite_conditions` SHALL include `no_thresholds_in_suite_core`.
If any suite protocol relies on defaults (e.g., `PortfolioMode`), the suite description and plan items SHALL cite those defaults from their single declared source (typically a TaskSignature or policy-id), and SHALL NOT introduce competing defaults in the suite.

**CC‑A67CHR‑8 (Protocol explicitness + closure).**
If `suite_protocols` is present, a conforming `CHRMechanismSuiteDescription` SHALL:
1) express any dependence as an explicit protocol step (no hidden invocation of UNM/UINDM/ULSAM inside score/compare/select), checking that inputs suffice even when an optional fold is omitted, and
2) satisfy WF‑MS‑2: every step resolves to one member declaration edition and one operation in that declaration, with no unresolved edition choice.

**CC‑A67CHR‑8a (Canonical protocol is available when protocols are published).**
If `suite_protocols` is present, a conforming `CHRMechanismSuiteDescription` SHALL include at least one protocol equivalent to the canonical protocol in §4.5, where `fold_Γ` is optional.

**CC‑A67CHR‑9 (Packaging separation).**
A publish/telemetry continuation MUST NOT be encoded as a `ProtocolStep` inside `suite_protocols` (WF-MS-2). G.10 governs Part-G pack shipping; E.24.PUB governs episteme availability, form and carrier claims. The suite description itself is not the shipping publication.

#### A.19.CHR:7.2 - Planned baseline checks

**CC‑A67CHR‑10 (Planned baseline exists).** Every P2W path slice using the suite has an A.15.2 WorkPlan baseline with the selected suite and member declaration editions.

**CC‑A67CHR‑10a (Typed filling has its governor).** Use a `CHRMechanismSuiteSlotFillingsPlanItem` only when A.15.3 applies to an independently declared operation argument or relation position. Cite that declaration and position; a suite field is insufficient.

**CC‑A67CHR‑11 (Plan and enactment).** Planned references and values establish no actual binding, launch value, execution witness or gate decision.

**CC‑A67CHR‑11a (Use anchors).** Recover the described entity, bounded context, CG-frame, path slice, publication scope, reference plane when current, and time rule needed for the declared use.

**CC‑A67CHR‑11b (Expected guards).** Expected guard pins belong to `{USM.CompareGuard, USM.LaunchGuard}` and name the responsible gate when later event aggregation requires it.

**CC‑A67CHR‑11c (Spec baseline).** The baseline cites CN-Spec and CG-Spec and their selected editions. Cite the independently declared position separately when either reference is also used as a typed planned argument filling.

**CC‑A67CHR‑12 (Edition resolution).** Each used declaration and operation has one governing edition. Multiple applicable editions require a selection condition before use; a source list or implicit latest does not resolve them.

**CC‑A67CHR‑13 (Applicable crossing references).** Expected crossings cite only the relations, policies and bundle anchors their governing rules require; the baseline embeds no CL/Φ tables.

**CC‑A67CHR‑14 (Audit traceability).** Later Work audit can cite the WorkPlan and baseline locator and distinguish bindings or deviations from planned values.

#### A.19.CHR:7.3 - MVPK face checks (when projected)

**CC‑A67CHR‑15 (Views do not add meaning).**
Any `TechCard(…)` / `PlainView(…)` projection of the plan item does not introduce new assertions beyond the plan item.

**CC‑A67CHR‑16 (Fail-closed pins on claimful faces).**
If a face publishes an edition reference, retain that reference. For a comparability or launch claim, also publish every anchor required by the relations, receiving policy and gate used; a gate-owned USM pin retains its `GuardOwnerGateSlot`. Missing a required anchor makes that claim nonconformant. A note that only pins a new declaration edition needs no invented BridgeCard, UTS crossing row, CrossingBundle or gate event.

### A.19.CHR:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Avoid / repair |
|---|---|---|
| Using `MechFamilyDescription` as a suite container | Collapses “many implementations of one mechanism” into “many mechanisms”, breaking reuse constraints | Use `MechSuiteDescription` for multi-mechanism sets; use `MechFamilyDescription` only for multiple implementations of a single `U.Mechanism` |
| Embedding a second CG‑Spec or CL/Φ/Φ_plane tables inside the suite or plan item | Duplicates the governing spec refs and creates drift between planning, gates, and audit | Publish refs and pins only (`CGSpecRef`, `BridgeCardRef`, policy-id pins); keep tables in their canonical registries and cite them |
| Implicit UNM/UINDM/ULSAM “inside” score/compare/select | Breaks auditability and violates the suite rule for making dependencies explicit | Make dependencies explicit as protocol steps (`Uses`) and cite the chosen mechanism instances in the planned baseline and audit pins |
| Hidden thresholds or weights in CHR core | Moves acceptance criteria into the wrong layer, defeating the declared defaults source and traceability | Keep thresholds in the governing AcceptanceClauses or GateProfile. Cite any needed G.4 clauses from the TaskSignature. If a policy is needed, mint a policy-id and cite it |
| Scalarizing partial orders “for convenience” | Violates set-return semantics and hides incomparability | Keep comparisons set-valued via CPM and selectors set-returning; any scalar summary must be declared as report-only telemetry or as a lawful comparator |
| Treating planned baseline as a launch witness | Smuggles execution facts into planning and blurs P2W separation | Record the edition/reference baseline in A.15.2; add A.15.3 fillings only for declared positions and keep bindings and launch witnesses in enactment |
| Using `CompareGuard` / `LaunchGuard` as mechanism lexemes | Collides with reserved gate-level pins and blurs guard vs gate responsibilities | In mechanisms use `…Eligibility` / `…Admissibility`; reserve `USM.CompareGuard` and `USM.LaunchGuard` for gate-visible pins |

### A.19.CHR:9 - Consequences

| Consequence | Upside | Cost / risk | Mitigation |
|---|---|---|---|
| Shared CHR contracts across uses | A later comparison can recover the same member declarations and joint conditions | Resolving the declarations and their editions takes effort | Reuse the baseline while its contracts and intended use remain applicable; keep method-specific choices in their governing descriptions |
| P2W planned baseline | Makes planned editions, time selectors and applicable crossing references recoverable | Adds the baseline content needed by that path | Reuse adequate A.15.2 content; add a typed item only for an independently declared position |
| Tri-state guard semantics | Avoids false precision and prevents unknown from silently passing | More conservative behavior can yield larger selected sets or more abstentions | Use SoS‑LOG degrade branches for probe-only exploration while preserving traceability |
| Spec pins, not copied spec content | Reduces drift and keeps CN‑Spec/CG‑Spec as the governing specifications | Requires discipline in authoring and review | Enforce “refs-only” at suite/plan level and use conformance items CC‑A67CHR‑3 and CC‑A67CHR‑13 to prevent copied specifications |

### A.19.CHR:10 - Rationale

The suite description records membership and shared conditions, while each member declaration supplies its own operation contract. This arrangement has four consequences:

1. **Member contracts remain distinct.** The suite is a D-episteme that enumerates mechanisms and conditions for their joint use. Each A.6.1 member declaration retains its arguments, results, laws and admission conditions.

2. **Spec refs remain centralized.** CN-Spec and CG-Spec state the applicable comparison, normalization, indicator-choice and numeric-admission conditions. The suite cites those specifications without copying their content.

3. **P2W integration becomes explicit without turning planning into execution.** Ordinary A.15.2 content records the edition/reference baseline. Typed A.15.3 filling is needed only for an independently declared position; only enactment supplies bindings and launch witnesses.

4. **Uncertainty has a disposition.** Tri-state guard decisions distinguish passing, qualified degradation and abstention. Safety of a receiving use still depends on its evidence and policy; a decision token supplies no missing ground. Gate decisions and decision logs remain with OperationalGate(profile).

### A.19.CHR:11 - SoTA-Echoing

**Working question.** How should a team connect normalization, indicator choice, scoring, comparison and selection so that the final result still follows from the selected scales, evidence and method conditions when one of them changes?

For this question, **adapt** declaration-first workflow composition, the selected line compared in A.6.7 §11. [CWL v1.2.1's process references, requirements and abstract operations](https://www.commonwl.org/v1.2/Workflow.html#Operation) supply the external model for distinguishing a described operation from a concrete process. The CHR adaptation makes the shared CN/CG conditions and each operation's result bindings explicit. CWL supplies neither these FPF laws nor the justification of the offer comparison.

The alternative is one pinned executable estimator pipeline, exemplified by [scikit-learn 1.9.1 Pipeline](https://scikit-learn.org/1.9/modules/generated/sklearn.pipeline.Pipeline.html). It is attractive when fitting and sequential transformation already express the whole task. For the same five used CHR stages, compare it with the suite while holding the methods, data, policy and criteria for evidence fixed. Both can calculate the two offers correctly. A pipeline plus checks can also reject expired normalization.

That pipeline's executable composition alone, however, does not state the case's scale-preservation argument or resolve the separately governed selection policy; those facts still need an inspectable account.

**Adopt** method/specification resolution and **reject** a stage-name-only chain as sufficient justification. The suite accepts the extra reference cost to expose these conditions before choosing implementations. This is a trade-off in explanation and reuse, not a claimed runtime benefit or measured authoring saving. If a single existing pipeline already exposes every condition needed by the receiving use, reuse its account; creating another suite copy adds no gain.

**What carries through the chain?** Choose the contract for each stage before using it. Check that each transformation preserves what the comparison needs (§§4.0, 4.5, 4.5.1). If a required normalization expires, stop that path. Other evidence may still settle the comparison without discharging a separate commission to run the protocol (§4.3.2). In §4.8.1 the original comparison finds the offers incomparable. The rule to keep every unbeaten offer retains both. Packaging the stages behind one call supplies neither a preference between them nor permission to buy.

The two primary specifications are source models and a comparator; the choice for CHR is a local architectural inference. They establish no empirical superiority of this pattern. Reopen the comparison if the receiving task becomes one fully self-contained executable pipeline, if its account already makes the same conditions cheaper to recover, or if a changed member contract makes the common baseline insufficient.

### A.19.CHR:12 - Relations

#### A.19.CHR:12.1 - Builds on

* **A.6.7 `MechSuiteDescription`** (the base suite description kind and conditions for use)
* **A.15.2 WorkPlan** for edition/reference baselines; **A.15.3** for conditional typed planned filling
* **A.6.1 `U.Mechanism`** (operation-local argument/result declarations, their derived SlotIndex, and the comparison tests in §4.8)
* **A.19.CN CN-Spec** and **G.0 CG-Spec** (comparison and admission conditions)
* **E.18 / E.18.1** for a TransformationFlowStructure, its crossings and P2W carry-through
* **E.10** (lexical and ontological discipline) and **E.19** (conformance style)

#### A.19.CHR:12.2 - Coordinates with

* **G.5** (selector semantics, set-return defaults, archive semantics and report-only illumination discipline)
* **G.10** for Part-G pack shipping and **E.24.PUB** for episteme availability, form or carrier claims; publication and telemetry remain external steps, not suite internals
* **A.21 OperationalGate(profile)** and **USM.Guards** (gate-level decisions and reserved guard pins)
* **C.23 SoS‑LOG** (degrade branches such as probe-only and sandbox)

#### A.19.CHR:12.3 - Constrains and informs

* Constrains Part G universalization: G patterns should reference this suite for the universal CHR node set and express method and generator specifics only as (a) specializations (`⊑/⊑⁺`) or (b) separate provider mechanisms connected via `Uses`.
* Informs other kits and suites: resolve the selected edition/reference baseline; on P2W paths record it in A.15.2 WorkPlan content. Use A.15.3 only where independently declared positions require typed planned filling.

### A.19.CHR:End
