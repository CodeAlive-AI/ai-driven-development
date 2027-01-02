## A.19.CPM - Compare Admitted Profiles under a Declared Comparator

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative (unless marked informative)
> This pattern declares the CPM comparison operations under A.6.1. Their applications, evidence use and any dated Work retain the separate conditions in §4.1.

### A.19.CPM:0 - At a glance (didactic, informative)

**Use this when** you have two admitted profiles and need to know how the options compare. Did they tie? Does each have an advantage the other lacks? If evidence is missing, which comparison can you still make?

* What did we measure and under what conditions? Use C.16 for measurement, UNM for normalization and USCM for scores when required.
* For a proposed comparison, check the applicable plan, standing policy or request for a rule. If the choice is open, work back from what the comparison must establish. Can a gain on one criterion compensate for a loss on another? Check which trade-offs the use permits and who may decide among them. To test a proposed trade-off, look for two feasible profiles where a gain offsets a loss under the proposed rule. Does the intended use warrant the resulting tie or preference (§5.1)? Choose an admitted rule that answers the question or say which choice remains open. To explain an earlier result, recover the rule actually used (§4.1). To establish who chose it, trace the settings or actions to whoever selected them. Check any instruction fixing or delegating that choice separately. Check the rule’s ComparatorSpecRef in CG-Spec.ComparatorSet. Match each numerical step to the Scale and SCP rules, then check the evidence against the effective MinimalEvidence policy.
* Check the pair with `CompareEligibility`. On `pass`, apply the comparator. On `degrade`, make only the supported narrower comparison permitted by policy. On `abstain`, withhold the comparison result. Missing evidence earns no pass.

**First output.** Read the relation or poset tokens returned in `ComparisonResultSlot`. Preserve ties and incomparability. Read comparator, comparison scope, predicate when used, plane, window, eligibility value, and evidence use from the operation application and their neighboring relations; they are not fields hidden inside the output.

Stop if this answers the question. To choose which options to retain, use A.19.SelectorMechanism. Authority to act needs separate grounds. For replay, recover the actual pair, bindings and evidence under §4.1. Use G.9 for parity and benchmark runs that require a stable run package and report.

### A.19.CPM:1 - Problem frame

In the Characterization suite (CHR), one team may supply measured or scored profiles, another compare them and a third decide what to retain. CN-Spec governs admission and comparability of the profiles. CG-Spec governs which comparators and operations the team can use. In the canonical CHR protocol (A.19.CHR §4.5), comparison follows scoring and any optional fold and precedes selection. For a direct comparison the admitted profiles may already suffice. Membership alone fixes no order.

### A.19.CPM:2 - Problem

Engineering teams frequently need to compare two options across multiple measures and under incomplete evidence. Several shortcuts can change the result.

* **Hidden scalarization:** forcing a single number (or a single winner) from multi‑criteria reality, erasing incomparability and ties.
* **Silent totalization:** inventing an implied total order by convenience tie‑breakers or implicit thresholds, even when only a partial order is warranted.
* **Inadmissible arithmetic:** comparing across measures using operations that are not scale-admissible (CSLC‑violating) or not admitted by the declared admissibility frame.
* **Comparator drift:** the comparison rule or selected edition is unresolved, so teams can use different rules for the same profiles. Explicit prose or code can supply the rule when its meaning and edition are recoverable.
* **Unknown coercion:** missing or unknown evidence is coerced into an outcome (e.g., `missing = equal`), producing comparisons that look decisive but are epistemically unsafe.
* **Comparison-boundary drift:** the same result label is reused after the profile pair, comparator, A.19 predicate, claim scope, selected context slices, reference plane, or evaluation window changed.
* **Cross-scheme or cross-plane leakage:** a comparison relies on a semantic relation between two F.17 `SchemeSenseCell` values without an obtaining F.9 `Bridge` and its separate bounded-use claim, or crosses ReferencePlanes without the plane relation and policy. The relation or policy needed by the comparison is then unrecoverable.

CPM exists to make comparison explicit, admissibility-gated, set-valued, and replayable, so downstream selection can remain a separate policy-bound step.

### A.19.CPM:3 - Forces

1. **Usability vs correctness:** engineers want a "simple compare" function; correctness demands that admissibility, comparator choice, and handling of incomparability and unknown evidence be explicit.
2. **Total order convenience vs partial order truth:** total orders simplify downstream selection; partial orders are often the faithful representation (especially in multi‑criteria settings).
3. **Evolvability vs stability:** comparator methods evolve (§11); kernel semantics and slot field sets must remain stable and wiring‑friendly.
4. **Replayability vs speed of discussion:** teams want fast decisions; replay requires the `Compare` or `CompareEligibility` application, its edition, policy and argument bindings, and its returned value or explicit absence. Recover dated comparison `U.Work` and the A.10 evidence-provenance path when the account asserts them or the receiving use consumes them, under §4.1.
5. **Cross-scheme reasoning vs Bridge and ReferencePlane discipline:** a comparison that relies on a semantic relation between two F.17 `SchemeSenseCell` values requires an obtaining F.9 `Bridge` and a separate C.2.1 bounded-use claim; a plane-only crossing requires the ReferencePlane relation and policy. Neither branch supplies scope, predicate, plane, or time from an umbrella context label.
6. **Semantic consistency vs duplicate definitions:** suite references, `A.6.1` archetypes and Part G wiring need one governing CPM definition.

### A.19.CPM:4 - Solution

Choose the pair and identify the proposed use. Resolve the profile positions, scales and any needed mappings. Check whether the declared comparison is admissible. Preserve the distinctions the rule establishes even if the next task calls for only one candidate (§4.2).

Use the CHR SlotKind lexicon for `Compare` and `CompareEligibility`. Bind actual arguments and results on their respective applications (§4.1). For planned use, an A.15.2 baseline selects comparator editions and policy ids. Apply A.15.3 and SlotFillingsPlanItem only to independently declared receiving positions (A.19.CHR §4.7.2).

#### A.19.CPM:4.1 - Operation declaration (normative)

`CPM.IntensionRef` cites the A.6.1 declaration episteme presented here. CHR resolves compare to its local Compare operation. A changed argument, comparator law or guard requires explicit selection of the changed declaration; another realizer of the same declaration changes no suite member.

* **Declaration boundary:** this A.6.1 mechanism intension declares `Compare` and `CompareEligibility`. Applications and their bindings are established separately under the rules below.
  * **Planned use:** A.15.2 selects the editions and policies for a proposed comparison. If a receiving position is independently declared, A.15.3 can specify its planned filling. Neither plan asserts an actual Compare argument or result binding.

* **IntensionHeader:** `id = CPM`, `version = 1.0.0`, `status = stable`.

* **IntensionRef:** `CPM.IntensionRef` designates this `U.Mechanism` episteme as the suite member named in `A.19.CHR:4.2`; it is not the `EntityOfConcernRef` of the declared operation family.

* **SignatureManifest (optional; importability):** if a CPM publication is intended for reuse beyond the CHR suite, author SHOULD publish a `SignatureManifest` that records (i) the declared `Compare` stage‑op signature, (ii) the SlotKind field set (by lexicon tokens), and (iii) the set‑valued output commitment (no silent scalarization or totalization).

* **Purpose:** admissible comparison producing **set‑valued** parity or poset outcomes (not a single scalar).

* **Imports:** `G.0 (CG‑Spec.ComparatorSet, CG‑Spec.SCP, CG‑Spec.MinimalEvidence)`, `A.18 (CSLC)`, `A.19.CN (comparability and admission declarations)`, `A.19.CHR:4.2.1 (CHR SlotKind Lexicon)`.

* **EntityOfConcernRef:** the comparison operation family declared by `Compare` and `CompareEligibility` in this section.

* **Effective reference scheme:** the CHR suite reference scheme in which the A.19.CHR SlotKind lexicon, CN-Spec, CG-Spec, and ComparatorSpec tokens are interpreted.

* **Direct signature components:**

  * **SubjectKind:** `ReadingContent`, supplied by the reading contents in the left and right profiles.
  * **RangedValueKind:** CHR-typed profile values in a CG-Frame (see `CG-Spec.ComparatorSet`).
  * Results are declared per operation: a set of relation/poset tokens and a separate eligibility judgment.
  * Input qualification: bind the left and right profiles to be compared. The `U.ClaimScope` states when claims about comparing them apply. Check that the selected `U.ContextSlice` values belong to that scope under A.2.6. The extent of the calculation is determined separately.

  These are direct A.6.0 declaration components.

**Reading range.** `ReadingContent` and profile interpretation come from C.16:5.5.1. Resolve each component's subject, Characteristic, Scale, attribution and conditions before using its values. A content member can be conditional or insufficiently supported; this operation's eligibility and evidence rules still decide whether it may be used. Profiles retain the positions or contributor identities, ordering and multiplicity required by their declared basis. An independently materialized result episteme is distinct from the calculated Coordinate and the bound reading content.

**Operation-local argument and result declarations**

Each argument meaning is declared separately for Compare and CompareEligibility. ByRef means one reference to the stated value and edition; ByValue carries the value itself. Cardinality is per application. A guard can assess an incomplete proposal with 0..1 of each required argument; a missing argument has no binding and prevents pass.

| Direction | Local designator | Meaning and ValueKind | Designation; cardinality |
| --- | --- | --- | --- |
| Argument | LeftProfileSlot | Left operand: profile of ReadingContent components with their basis positions, Characteristic and Scale | ByValue; 1 profile |
| Argument | RightProfileSlot | Right operand of the same kind, matched by the comparator or a separately justified basis mapping | ByValue; 1 profile |
| Argument | CNSpecSlot | CN-Spec governing admission and comparability of the operand pair | CNSpecRef; 1 |
| Argument | CGSpecSlot | CG-Spec governing comparator admission, SCP and default evidence conditions | CGSpecRef; 1 |
| Argument | ComparatorSpecSlot | ComparatorSpec supplying the comparison rule and any thresholds or tie-breakers | ComparatorSpecRef; 1 |
| Argument | MinimalEvidenceSlot | MinimalEvidence override used instead of CGSpecSlot.MinimalEvidence | MinimalEvidenceRef; 0..1 |
| Argument | claimScope | `U.ClaimScope` specifying the cases in which the comparison claim applies. The two profile slots identify what is compared. | ByRef; 1 |
| Argument | selectedSlices | Set of selected U.ContextSlice members of claimScope under A.2.6 | ByValue set of slice references; 1 set |
| Argument | characteristicPredicate | A.19 CharacteristicSpacePredicate used to restrict this comparison, if any | ByValue; 0..1, explicitly absent when unused |
| Argument | referenceScheme | `EpistemeInterpretationScheme` (C.2.1:4.1.2), governing this comparison | ByRef through C.2.1 SchemeDesignation; 1 |
| Argument | referencePlane | CHR:ReferencePlane value qualifying the comparison | ByValue; 1 |
| Argument | evaluationTime | Evaluation point or interval in the declared time basis, qualifying what is compared | ByValue; 1 |
| Compare result | ComparisonResultSlot | Set of relation or poset tokens returned by the declared comparator | ByValue; 1 set on completed admitted comparison, 0 without a result |
| CompareEligibility result | GuardDecision | Judgment determined by the eligibility predicates: pass, degrade or abstain | ByValue; 1 on completed evaluation |

Resolve the scheme designation under C.2.1:4.2.6 to one rule collection, then check its C.2.1:4.1.2 range and the rules needed by these comparison inputs. The reference token is not the bound scheme. An unresolved required interpretation cannot support a completed admitted comparison; apply the guard and abstention rules below.

Membership alone supplies neither successful comparison nor a cross-scheme correspondence. The application and result bindings below remain independently required.

The **argument bindingPredicate** for each row holds when that application uses the resolved value for the row's meaning: operand, comparison/admission rule, evidence condition or explicit comparison-use restriction. A scope, predicate or time appearing in nearby metadata is not bound unless it qualifies this comparison/evaluation. Each indicator-derived profile retains its selected UINDM positions and A.19 basis; equal indices or Characteristic names alone do not establish the comparator's required position/Scale match.

The **ComparisonResultSlot bindingPredicate** holds when that Compare application returns the comparator's lawful set-valued outcome for its bound operands and use restrictions. The guard's result predicate holds when that CompareEligibility application returns its evaluated judgment. Type compatibility, equal tokens or a copied audit record establish neither return.

A.6.1 governs binding identity and continuous extent within the application; result binding begins at return. Evidence use and a result episteme remain separate relations or objects.

**SlotIndex (derived projection).** Project the above designators, ValueKinds, designation and cardinalities; the historical Slot suffix supports CHR lookup. The comparison-use arguments are declaration-local names, not new CHR SlotKinds. A.6.5 relation SlotSpecs are not the source of these operation meanings.

**OperationAlgebra.** The compare stage resolves to Compare with the six profile/specification arguments and the comparison-use arguments above, returning ComparisonResultSlot. CompareEligibility uses those argument meanings to return GuardDecision.

**ApplicationPredicate.** Compare obtains when a comparison act applies the bound comparator to the bound left/right profiles under the bound scope, slices, optional predicate, scheme, plane and evaluation time, with its admission conditions satisfied by pass or an explicitly permitted degrade branch. A completed act returns the comparator's token set. CompareEligibility obtains when an evaluation assesses that proposal under the guard predicates and returns its judgment. An unexecuted proposal, passing guard or compatible saved token set does not establish a Compare act.

**ApplicationIdentityRule.** One application is one comparator invocation or guard-evaluation invocation at its calculation locus, from taking up its operands/rules through return or termination. Reidentification requires that same episode. Two independently begun invocations are distinct even if all their bindings and results agree. Law 7 also distinguishes a newly evaluated comparison after any listed binding changes; it cannot mutate a completed earlier application.

**ApplicationExtentRule.** Compare extends from use of the chosen operand pair under the comparator to token-set return or termination; CompareEligibility extends from proposal assessment to judgment or termination. An unfinished act has an open extent and no unreturned result binding.

These calculation intervals can occur after, and can be repeated for, the same evaluationTime. A trace identifier only designates an established episode. Ordinary comparison mathematics creates no dated U.Work claim.

To attribute a stored result to a particular invocation, establish what that invocation returned. Two accounts of the same invocation still describe one application. Separate invocations can return the same tokens ([§5.1](46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm51---tell)). Given an established return, [which comparator could have produced this result](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan)?

* **LawSet** (minimum; set-valued comparison, no hidden scalarization):

  1. **ComparatorSet gate:** `ComparatorSpecSlot` MUST be an element of `CGSpecSlot.ComparatorSet` (admissibility gate; cite `G.0`).
  2. **Set‑valued semantics:** `ComparisonResultSlot` is set‑valued (parity or poset tokens); partial orders remain partial — no silent totalization or scalarization.
  3. **CSLC+SCP admissibility:** any numeric ops implied by the comparator MUST be admissible under `CGSpecSlot.SCP` and CSLC-admissible (cite `G.0` + `A.18`).
  4. **Unknown is not coerced:** missing or unknown evidence MUST NOT be mapped to a comparison outcome; use tri‑state guards.
  5. **No hidden thresholds or tie-breakers:** any thresholds, epsilons, priority orders, or tie-break logic MUST live in the declared `ComparatorSpecSlot`, or in `CNSpecSlot.acceptance` as explicit acceptance clauses, and be edition-pinned for replay; CPM MUST NOT smuggle constants.
  6. **No implicit UNM:** CPM does not normalize or align internally. Normalization-based comparability requires already-normalized inputs, upstream refs and preservation of the distinctions used by this comparator. If it consumes classes, its query must be constant on them; an inherited operation needs its compatibility/availability argument. Missing support yields `degrade` or `abstain` under the declared rule.
  7. **Binding changes require a new application:** a `Compare` application does not change its profile pair, `U.ClaimScope`, selected context slices, optional A.19 predicate, comparator, reference scheme or plane, or evaluation window. A changed binding is a different application and requires a newly evaluated outcome.

* **AdmissibilityConditions** (tri‑state guard; fail‑closed on missing admissibility and evidence):

  * `CompareEligibility(LeftProfileSlot, RightProfileSlot, CNSpecSlot, CGSpecSlot, ComparatorSpecSlot, MinimalEvidenceSlot?; comparison-use bindings) → GuardDecision ∈ {pass|degrade|abstain}`.
  * `pass` requires: (i) comparator admission and a profile pair in its declared domain; (ii) scale-admissible operations; (iii) profiles admitted to this comparison under the claim scope and selected A.2.6 context slices, whether its result is an order relation, tie or incomparability; (iv) an explicit evaluation point or interval and reference plane; (v) the bound by-value A.19 predicate is applicable and its restriction is respected when used; and (vi) satisfaction of the effective MinimalEvidence policy.
  * If `CNSpecSlot.comparability` is normalization‑based (compare‑on‑invariants), `pass` additionally requires that the inputs are already in the required invariant and normalization regime and that the declared comparator can recover its answer from those results; CPM MUST NOT “make them comparable” by silent normalization.
  * If `MinimalEvidenceSlot` is absent, the guard MUST evaluate evidence against `CGSpecSlot.MinimalEvidence`, and MUST NOT return `pass` when evidence is missing or unknown **or** fails the effective MinimalEvidence gate.
  * A `degrade` result requires an explicit failure policy and a defined, admitted narrower comparison whose required input meanings, operations and relations are established. Return only the tokens justified for that bounded use. An undefined comparator result or a missing relation required by every permitted outcome yields `abstain`; the policy cannot fabricate a relation.

* **Applicability:**

  * Intended for the CHR stage `compare`: it may follow indicatorization or scoring and optional folding when those stages are present, and it precedes selection wherever selection occurs. It remains distinct from selection.
  * Applicable only when `CGSpecSlot` supplies the current admissibility and evidence-policy declarations. Missing declarations fail closed.
  * Inside the CHR suite, `A.19.CHR:4.5` alone determines stage ordering and optionality; CPM does not infer order from `mechanisms[]`.
  * Every comparison application binds one `U.ClaimScope`, selected A.2.6 `U.ContextSlice` members, optional A.19 predicate, effective reference plane, and explicit evaluation point or interval. There is no implicit latest value and no default window inherited from the predicate.
  * When a comparison relies on a semantic relation between two F.17 `SchemeSenseCell` values, test the F.9 `BridgePredicateProfile`, cite the Bridge only when its predicate obtains, and state a separate C.2.1 bounded-use claim. If the predicate is false or unresolved and that semantic relation is required, `CompareEligibility` cannot be `pass`; follow the declared `degrade` policy when applicable, otherwise `abstain`.

  A plane-only crossing instead cites the ReferencePlane relation and policy. If both facts are current, state both under their own predicates. Neither branch supplies claim scope, selected slices, predicate, comparator, or evaluation time.

* **Neighboring F.9 Bridge, C.2.1 bounded-use claim, and ReferencePlane relation and policy:**

  When profiles require interpretation across different semantic contexts, resolve the two F.17 `SchemeSenseCell` endpoints and test one F.9 `BridgePredicateProfile`. For an obtaining Bridge, state its endpoints and profile separately, then state suitability for the named comparison use in a C.2.1 assertion whose EntityOfConcern is that Bridge and whose ClaimGraph carries `<u,d,r,t>` and polarity. Include `CL` or an observed-loss note only when the receiving use consumes it; permitted loss remains `t` in the bounded-use claim.

  For a ReferencePlane crossing, cite the plane relation and policy separately. Use A.10 when the bounded source-to-use account must remain replayable, and B.3 when a named assurance claim is current. If that assurance argument consumes a locally declared `R_eff` calculation, cite its domain model and calculation; neither the Bridge nor `CL` creates a penalty.

  Adding or changing any of these neighboring facts does not by itself change the CPM declaration.

* **Neighboring dated work, operation application, result binding, and evidence relations:**

  The `Compare` or `CompareEligibility` application carries its bound argument values and the corresponding result binding, when returned. If the account also asserts dated comparison U.Work, first establish its complete A.13 core: the performing System, local agential-role kind and membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits that performance; F.6 applies afterward only for precise assignment-bound attribution. Work identity and extent are not automatically those of one operation application.

  A.2.4 governs any asserted or consumed evidence use with its own evidence claim scope and relevance window. Use A.10 for the evidence-provenance path and local `RelianceDisposition` when the bounded source-to-use account must remain replayable, and G.11 for any asserted or consumed source or assertion-edition currentness claim.

  A durable result episteme, when needed, is governed by C.2.1, and any current entity-identity inception claim by A.15.PROD. No universal work-result or comparison-result relation is presumed.

  To replay the comparison or eligibility evaluation, recover:

  * the profile values or upstream refs, `U.ClaimScope`, selected A.2.6 context slices, optional A.19 predicate, effective reference scheme and plane, and evaluation point or interval that were bound; identify any missing required argument;
  * the bound `CNSpecRef.edition`, `CGSpecRef.edition`, and effective `ComparatorSpecRef`, identifying any required reference that was missing;
  * the effective MinimalEvidence policy, either the explicit override or `CGSpecSlot.MinimalEvidence`, or the absence of a required policy;
  * the returned `GuardDecision` or its explicit absence and, for `degrade` or `abstain`, any current downstream-handling policy;
  * any upstream normalization dependency the comparison uses, or the absence of a required normalization result that caused degradation or abstention;
  * the `ComparisonResultSlot` value, or its explicit absence; any obtaining F.9 `Bridge` and separate C.2.1 bounded-use-claim refs consumed by this occurrence; any optional `CL` or observed-loss-note ref used; any ReferencePlane relation and policy refs; and, only when the comparison consumes a named assurance claim, that claim's B.3 `AssuranceResult` and declared domain-model and calculation refs.

  Use G.9 when a parity or benchmark use requires a stable run package and report record. These neighboring records support replay; none is CPM declaration content.

#### A.19.CPM:4.2 - Interpretation notes — informative

With a declared total order the comparison can return a single relation. Keep thresholds, priorities and tie rules in the effective ComparatorSpec or acceptance clauses (Law 5). When comparability relies on normalization, recover the upstream operation and its preserved distinctions, including any required Uses relation (Law 6).

**Did they tie?** For a preorder ask in both directions, “Is this one at least as good as the other?” If both hold, the options tie under that rule. If both are false, the options are incomparable. If exactly one holds, it establishes a strict preference. Missing evidence may leave the answer open. If neither strictly dominates, a preorder alone allows a tie or incomparability. Under a total preorder that same finding establishes a tie.

**Does the order hold throughout the range?** When any smaller value wins, test `A < B` across the nonempty set of jointly possible pairs. Where differences are admissible, a negative upper bound on `A − B` suffices. If separate bounds leave the order open, look for joint constraints. Trace both readings to shared conditions. Where a common unknown enters both, express both contributions in terms of it before bounding the difference. If the same unknown offset was added to both, it cancels in the difference. Verify that the instrument and timing support a common offset before using that cancellation. Overlapping marginal intervals alone establish neither strict order. For probabilistic bounds retain their target and coverage.

**Can we already rule out dominance?** With both alternatives eligible and the Pareto criteria fixed, one established strict advantage for each side rules out dominance in either direction, however the remaining values turn out. If the advantages could shift, apply the rule in each [jointly possible account](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1844---front-and-archive-are-different-returns). Check that at least one fits. To establish incomparability, rule out “at least as good throughout” in both directions in every account. The decisive criteria can differ between accounts. A tie also excludes strict dominance but gives a different comparison. This pairwise comparison alone leaves their standing against other alternatives open. If a criterion has been added, [recover which earlier exclusions still hold](../../dpfs/psda/25-psda-8---compare-consequences-of-decision-alternatives.md#psda845---apply-only-an-admitted-comparison-rule).

### A.19.CPM:5 - Archetypal Grounding — informative

#### A.19.CPM:5.1 - Tell

**What can the team conclude about two options?** Identify the characteristics that could decide the comparison, how they were measured and which rule relates the two profiles. Then check whether the evidence supports that comparison. Under Pareto dominance one option dominates another if it is at least as good on every characteristic under comparison and better on at least one. See A.19 §5.2.2.1.

Two methods take (2, 2) and (4, 1) minutes on two workloads. Shorter is better. Each wins once, so they are Pareto incomparable. If the second workload occurs twice as often, mean times are `(2 + 2×2)/3` and `(4 + 2×1)/3` minutes. They tie at two minutes under the mean-time comparator. The workload trade-off remains.

Return to the rule the recipient needs. If evidence is missing, ask whether the policy admits a narrower comparison (§5.2). A trade-off needs grounds of its own.

The `Compare` result is a set of relation tokens. It can express a tie, an ordering, incomparability or the partial result allowed by the rule under uncertainty. Preserve its connection to the application so another team can repeat the comparison. To decide which options to retain, use the selection rule. To act on that choice, establish the applicable authority.

**Which invocation returned the result ([§4.1](46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm41---operation-declaration-normative))?** Two invocations on the same workloads can return the same comparison. Trace the record to the invocation that supplied it. If two invocations agree, the tokens alone leave that origin open. A copy of one return does not establish a second invocation. To identify the rule, keep all comparators consistent with the return and other known facts, including possible departures from the plan. See [A.15.3 §5.4](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15354---edition-sensitive-selector-or-archive-planning).

#### A.19.CPM:5.2 - Show (U.System) — comparing two supplier options without faking a total order

**Example of distinguishing incomparability from missing grounds for comparison.** A program manager compares Supplier‑A vs Supplier‑B for a safety‑critical component. The team tracks a profile of measures (cost, lead time, defect rate, assurance, sustainability), but not all measures are comparable across regions (different reporting regimes, different units).

* The project has a declared `CN‑Spec` (admission and comparability declarations) and a declared `CG‑Spec` that lists admissible comparators in `ComparatorSet` and evidence rules in `MinimalEvidence`.
* The comparator is `ParetoDominanceComparatorSpecRef@edition`, declared in `CG-Spec.ComparatorSet`.
* The application binds the two supplier profiles; the claim scope `supplier options for the named component and procurement decision`; its selected regulatory and reporting `U.ContextSlice` members under A.2.6; `ComparisonPredicate = none` because Pareto dominance is supplied by the comparator; the stated procurement reference plane; and the explicit comparison interval.
* Check `CompareEligibility` before relying on `Compare`. A change to the component, scope member, comparator, plane or interval calls for a new comparison.

  * Suppose the comparable figures show that A costs less and B has a lower defect rate. Both advantages count under the Pareto comparator. The team lacks assurance evidence.
  * For a preliminary comparison, suppose the evidence policy admits the cost and defect figures for that limited use. `CompareEligibility` returns `degrade`. A cannot dominate B because B has the lower defect rate. B cannot dominate A because A costs less. `ComparisonResultSlot` can record incomparability on these grounds. For a comparison that needs the missing evidence and permits no narrower use, the answer from `CompareEligibility` is `abstain`.
* Consider a shortlist for further investigation. Suppose the selection policy accepts the restricted comparison for that purpose, excludes neither supplier and retains all nondominated candidates. With the pair covered and the other checks satisfied, `Select` retains both suppliers. If `CompareEligibility` returns `abstain` and no other admissible comparison covers this required pair, `SelectEligibility` also returns `abstain`. There is then no shortlist from this selection. The buyer still needs a purchasing decision under the rules for placing an order.

#### A.19.CPM:5.3 - Show (U.Episteme) — uncertainty‑aware comparison with set‑valued outcomes

**Which performance claim?** For mean latency on the same workload, bound the difference in means (§4.2). A prediction interval for a future run instead concerns that run. Preserve the population, conditions and stated coverage of that prediction. A pair of separate prediction intervals need not give that same joint coverage.

* The team uses `USCM` to obtain interval-valued or otherwise uncertainty-annotated score profiles.
* The chosen comparator is uncertainty‑aware and declared as a `ComparatorSpec` (edition‑pinned) in `CG‑Spec.ComparatorSet`.
* Check `CompareEligibility`. If it returns `abstain`, there is no `Compare` result. When comparison proceeds, `Compare` returns the supported relations, such as `not worse` or `incomparable`, in `ComparisonResultSlot`.
* The comparison or eligibility application, its effective comparator and evidence policy, and its returned value or explicit absence make the outcome recoverable. Use A.10 when the bounded source-to-use account must remain replayable. A dated Work account is additional only when asserted and independently grounded under §4.1.

### A.19.CPM:6 - Bias-Annotation — informative

Identify who set the weights, priorities, thresholds and tie conventions. Recover the effective edition from the prose or code that supplied them. To look for uneven loss of evidence, establish who qualifies under the rule. Look for an independent list, such as the assignments issued in each group. Check that it covers those entitled. Match those cases to the reports at each step, including cases absent from both profiles. For comparable work, divide the number missing in each group by its known nonzero eligible count and investigate any recurring difference. If eligibility or coverage is uncertain, say which rates remain open. Counting unknown as worse could penalize the group with more missing evidence. State the permitted failure response. Check which trade-offs a scalar would hide and which differences a cross-scheme interpretation might erase. Inspect the actual application and, where needed, the bounded-use claim (§4.1).

### A.19.CPM:7 - Conformance Checklist

Apply the declaration checks to a CPM publication and the application checks to a use, together with the applicable A.6.1 checks and, for CHR membership, `A.19.CHR:4.3`. Replay always requires the application and its local bindings. Neighboring Work, evidence-use, reliance, currentness and result-episteme checks apply only when the account asserts those objects or the receiving use consumes them:

| Check Id | Requirement (normative) | Notes (didactic and evidence) |
| :--- | :--- | :--- |
| **CC-A19CPM-0** | **Mechanism declaration completeness.** One `U.Mechanism` episteme, its comparison-operation-family `EntityOfConcernRef`, effective reference scheme, operation-local argument/result declarations, `OperationAlgebra`, `LawSet`, `AdmissibilityConditions`, Applicability, and optional `SignatureManifest` are recoverable. | Applications, bindings and neighboring claims are checked separately under §4.1. |
| **CC‑A19CPM‑1** | **Single governing pattern.** The CPM intension is governed here (`A.19.CPM:4.1`); other descriptions cite this section rather than restating the kernel law. | Prevents near-duplicate comparison semantics from drifting. |
| **CC‑A19CPM‑2** | **Suite stage alignment.** `Compare` is the canonical stage‑op for CHR stage `compare`; ordering and optionality are taken only from `A.19.CHR:4.5`. | Never infer order from `mechanisms[]`. |
| **CC‑A19CPM‑3** | **SlotKind discipline.** SlotKind tokens follow the suite lexicon (`A.19.CHR:4.2.1`). | No SlotKind drift across specializations and wiring. |
| **CC‑A19CPM‑4** | **Comparator admissibility gate.** `ComparatorSpecSlot ∈ CGSpecSlot.ComparatorSet` is enforced (fail-closed otherwise). | Admissibility is declared, not improvised. |
| **CC‑A19CPM‑5** | **Scale admissibility.** Any numeric operations implied by the comparator are admissible under `CGSpecSlot.SCP` and CSLC-admissible. | “Weighted sum” etc must be explicitly admissible. |
| **CC‑A19CPM‑6** | **Set‑valued semantics.** Outputs remain set‑valued; no silent scalarization or totalization is introduced. | Incomparability and ties are first‑class outcomes. |
| **CC‑A19CPM‑7** | **Tri‑state admissibility (fail‑closed).** `CompareEligibility(...) → {pass`\|`degrade`\|`abstain}` is defined. For `pass`, establish admissibility and satisfaction of the evidence policy. Missing or unknown evidence rules out `pass`. Which narrower comparison, if any, is supported and permitted? | On `degrade` recover the narrower use and its grounds. On `abstain` there is no comparison output. |
| **CC‑A19CPM‑8** | **MinimalEvidence defaulting is explicit.** If `MinimalEvidenceSlot?` is absent, the effective evidence policy is `CGSpecSlot.MinimalEvidence`. | Avoid “implicit evidence policy.” |
| **CC‑A19CPM‑9** | **Gate and guard separation + lexeme discipline.** CPM does not publish `GateDecision` nor `DecisionLog`; mechanism predicates use `…Eligibility` (not reserved gate `…Guard`). | Aligns with suite conditions (`gate_decision_separation`, `guard_lexeme_reservations`). |
| **CC-A19CPM-10** | **Bridge and reference-plane discipline.** A comparison that relies on a semantic relation between two F.17 `SchemeSenseCell` values cites an obtaining F.9 `Bridge` under a satisfied `BridgePredicateProfile` and a separate C.2.1 bounded-use claim; a plane-only crossing cites the ReferencePlane relation and policy; both are stated when both facts are current. | `CL` is optional. CPM supplies no default assurance penalty, fold, or `R_eff`; a local `R_eff` is admissible only for a named assurance claim under its declared domain model and calculation. These neighboring facts are not CPM declaration content. |
| **CC-A19CPM-11** | **Replay basis completeness.** The `Compare` or `CompareEligibility` application and its bound profile, comparator, `U.ClaimScope`, selected A.2.6 context-slice, optional A.19 predicate, reference-scheme and plane, evaluation-window and policy arguments are recoverable, together with the corresponding returned `ComparisonResultSlot` or `GuardDecision` value or its explicit absence. | If asserted or consumed, independently recover dated comparison Work through the A.13 core and A.15.1 admission in §4.1, evidence use under A.2.4, currentness under G.11 and a result episteme under C.2.1. Use A.10 when the bounded source-to-use account must remain replayable. These facts remain outside the output value. |
| **CC-A19CPM-12** | **Planned-filling separation.** On a P2W path, an A.15.2 baseline selects intended editions and policies; A.15.3 typed filling applies only to independently declared positions. Compare applications carry their effective argument and result bindings. | A dated comparison Work and any relied-on A.10 provenance remain separately established. |
| **CC-A19CPM-13** | **No implicit UNM.** When comparability depends on normalization, CPM uses the explicit upstream directed result and preservation/loss basis. A class-level comparison also passes its query/operation conditions under A.19.UNM; a reference or equal normalized numeral alone is insufficient. Unsupported comparisons follow `abstain` or the declared narrower `degrade` use. | Keeps compare-on-invariants explicit. |
| **CC-A19CPM-14** | **Comparison-scope completeness.** Every `Compare` application binds one profile pair, `U.ClaimScope`, selected A.2.6 context slices, optional A.19 predicate, effective reference scheme and plane, and explicit evaluation point or interval. | No generic context input, optional model-use structure, or label supplies these values. |
| **CC-A19CPM-15** | **Outcome separation.** `ComparisonResultSlot` contains only the by-value set of relation or poset tokens; `GuardDecision` remains the separate eligibility value, and abstention fabricates no output token. | Comparator, scope, plane, window, evidence, provenance, currentness, result episteme, and selection remain separate. |
| **CC-A19CPM-16** | **No generic result relation.** The A.6.1 operation application binds the output; C.2.1 governs a durable result episteme when needed; subject patterns govern any other result relation. | CPM mints no universal comparison-result or work-result link. |

### A.19.CPM:8 - Common Anti‑Patterns and How to Avoid Them

* **A score or winner comes back from comparison.** Compare the admitted profiles with CPM. Use USCM if scores are needed and SelectorMechanism if a selection is required. A numeric comparator still returns relation tokens.
* **“We usually compare safety first.”** Recover the actual ComparatorSpecRef from CG-Spec.ComparatorSet. Identify the editions carrying priorities, thresholds, epsilons and tie rules. If missing evidence became zero, equality or a loss by default, return to CompareEligibility.
* **The plan stands in for the invocation.** Resolve the planned baseline under A.15.2 and independent receiving positions under A.15.3. Recover actual bindings under §4.1. Keep scope, predicate, window, comparator and evidence outside ComparisonResultSlot.
* **A specialization repurposes profile, comparator or result slots.** Use the A.19.CHR §4.2.1 lexicon and derive SlotIndex. Keep GateDecision, GateLog and DecisionLog with their own patterns. Use the `…Eligibility` suffix for mechanism predicates. Avoid the reserved `…Guard` suffix.
* **Every difference of scheme or plane is called a Bridge.** Check the semantic endpoints, Bridge predicate and separate bounded use. Check the plane relation and policy independently. Cite both when both apply. See §4.1 for evidence use and reliance. Neither CL nor a penalty follows automatically.

### A.19.CPM:9 - Consequences

A change of comparator calls for a fresh comparison. Check what trade-offs the new rule permits and what justifies them (§0). Replacing Pareto comparison by a weighted sum also requires admissible arithmetic and declared weights. A complete set of pairwise results can still leave a requirement on the whole ranking untested (§11).

### A.19.CPM:10 - Rationale

Keeping the evidence judgment separate lets a team distinguish “we know neither dominates” from “we cannot tell.” Keeping selection separate lets another team use that same comparison for a different decision. A single comparison declaration supports both uses while comparator methods evolve through declared editions.

### A.19.CPM:11 - SoTA-Echoing

The following research lines inform comparator choices. Their methods require their own conditions; no source family alone establishes the CPM outcome or admission rule.

Concrete comparator-family SoTA packages are cited through their current Part G pack or claim sheet when one governs the use. CPM's kernel semantics remain unchanged.

| Research contribution | How it connects to CPM | Adoption status in FPF |
| --- | --- | --- |
| **Fair ranking and constrained ranking** (e.g., Zehlike et al., 2017, Biega et al., 2018) | A requirement for group representation among the first positions concerns the ranking. | Keep pairwise rules in `ComparatorSpec`. Check the required counts in the resulting positions under the ranking policy. |
| **Uncertainty-aware and set-valued inference** (e.g., Romano et al., 2019; Barber et al., 2021) | Prediction intervals or other uncertainty results retain their own semantics. A declared comparator determines which relation tokens follow; an interval is neither a CPM token set nor by itself a reason for abstention. | Model as comparator families (or supporting method families) packaged in `G.2`; wired into declared `ComparatorSpec`. |
| **Differentiable sorting and learned comparators** (e.g., Grover et al., 2019; Blondel et al., 2020) | Replay and drift assessment use the learned `ComparatorSpec` edition and the comparison's policy, argument and result bindings. Add an A.10 evidence-provenance account when the bounded source-to-use grounds must remain replayable. | Use a sorting or learned-comparison component only under a ComparatorSpec that establishes the returned relation semantics and required conditions; an algorithm label is insufficient. |

### A.19.CPM:12 - Relations

**Builds on and cites (non‑exhaustive):**

* `A.6.1` (operation declarations and application/binding rules)
* `A.6.1 §4.2` (operation-local argument/result meanings and binding rules; SlotIndex projects those declarations)
* `A.19.CHR` (suite membership + conditions + `suite_protocols`; CHR SlotKind lexicon)
* `A.15.2` for the edition/policy baseline on P2W paths; `A.15.3` plus `A.19.CHR:4.7.2` for typed filling of independently declared positions.
* `A.19` for `CharacteristicSpace` and the optional by-value `CharacteristicSpacePredicate` used by one comparison
* `A.2.6` for `U.ClaimScope` identity and `U.ContextSlice` membership
* `A.19.CN` for CN-Spec comparability plus acceptance and admission declarations
* `G.0` (CG‑Spec: `ComparatorSet`, `SCP`, `MinimalEvidence`, CL and ReferencePlane framing)
* `A.18` (CSLC scale admissibility)
* `C.27.TA` for an explicit comparison-evaluation point or interval
* `A.2.4`, `A.10`, and `G.11` for evidence-use scope, provenance, and currentness, separately from comparison scope and outcome
* `E.10` (lexical and ontological authoring rules; kind suffix discipline)
* `E.19` (checks; authoring discipline)
* `E.20` for mechanism introduction or revision and governing-definition assignment
* `F.18` (alias docking; ID continuity)
* `E.18` for a selected transformation-flow structure that includes a CPM comparison

**Relates to (typical named patterns in the CHR Uses contour):**

* `UNM.IntensionRef`, `UINDM.IntensionRef`, `USCM.IntensionRef`, `ULSAM.IntensionRef`, and `SelectorMechanism.IntensionRef` (downstream consumer of CPM results).
* `G.5` (selection conformance), `G.9` (parity and benchmark harness), `G.10` for Part-G pack shipping and `E.24.PUB` for episteme availability, form or carrier claims. Publication and telemetry remain outside suite closure.

### A.19.CPM:End
