## A.19.SelectorMechanism - Selection Kernel

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative (unless marked informative)
> This pattern declares Select and SelectEligibility under A.6.1. Applications and any separately asserted Work use the conditions in §4.1.

### A.19.SelectorMechanism:0 - At a glance — didactic, informative

**Use this when** the team needs to select candidates from comparisons already made. Identify the candidates and the rule for retaining them. Establish which comparisons the rule needs and whether each is available for this use. For a question about which candidates meet the criteria, an applicable prior selection or an argument covering the candidate set can suffice. Establish a new selection operation when the commission calls for that performance. Report a comparison directly when it answers the question. Authority to act requires its own grounds.

**First output.** On `abstain` from `SelectEligibility` there is no selected set. On `degrade` recover the permitted restrictions. When `Select` returns, read the candidate set in `SelectionSlot`. A singleton requires criteria that determine one candidate. Even a total order needs a choice rule.

**For each inclusion and exclusion**, recover the candidates, criteria and effective policy. Which pairs had to be compared? Identify their binary CPM applications, eligibility and returned relations. Do the relations settle the choice (§4.2)? Check evidence, scope and context slices, predicate, plane and evaluation window under §4.1. If the supplier already chose which candidates to offer, whose choice can you still explain (§5.1)?

* **Planned use:** on a P2W path, an A.15.2 baseline selects editions and policies. A.15.3 and SlotFillingsPlanItem apply only to independently declared receiving positions under A.19.CHR:4.7.2. The Select application carries its effective arguments and SelectionSlot binding under §4.1. Dated selection Work and an A.10 provenance account retain their independent grounds.
* **Transformation-flow use:** when selection is represented by an E.18 node, that node cites this declaration. Planned refs use A.15.3 typed filling only for independently declared receiving positions; Select bindings remain governed by §4.1.

---

### A.19.SelectorMechanism:1 - Problem frame

The Characterization (CHR) suite places `select` after admissible comparison. Only A.19.CHR §4.5 governs ordering and optionality. The order of the members listed in A.19.CHR §4.2 has no significance. Specializations and wiring modules use the lexicon in A.19.CHR §4.2.1.

Under CN-Spec and CG-Spec, the declared `Select` operation:

* consumes **admissible** comparison outcomes without collapsing them into a hidden scalar,
* applies **explicit** criteria and policy references, and
* returns a **selected-set** result under policy-bound defaults, with the `Select` application and its argument and result bindings recoverable; dated Work and evidence-provenance grounds enter when the account asserts them or the receiving use consumes them.

---

### A.19.SelectorMechanism:2 - Problem

A team wants a single winner, another wants every nondominated candidate and a third needs several that work together. The same comparison results may support only some of these requests. Did the supplier silently choose weights or discard a candidate? Did a missing comparison become a tie? Can the old shortlist still be used after the customer changes the criteria?

---

### A.19.SelectorMechanism:3 - Forces

1. **One decision or several candidates?** Many admissible comparisons are partial orders. The kernel must preserve set‑valued semantics while still allowing single‑winner outcomes when requested by criteria.
2. **Defaults and method choice.** Use declared sources for `PortfolioMode`, dominance regime and archive policy. Expose weights and tie-breakers. Keep method families free to evolve under the same declaration.
3. **Evidence and urgency.** Missing or unknown evidence cannot earn a pass. A timely reduced use requires explicit conditions and sufficient evidence for that use.
4. **Replay and reselection.** Selection may narrow candidates or apply explicit policy, but it may not change the finite upstream comparison-application basis, its required pair coverage, any member's predicate basis, claim scope, selected context slices, reference plane, or evaluation window. A justified change is a new selection application and may require new binary comparisons.

---

### A.19.SelectorMechanism:4 - Solution

Identify the candidates, criteria and effective policy. Recover the required CPM comparisons. Which decisions do the results support? Use §4.2 to work this out and §4.1 for eligibility and selection. If selection is meant to enable further development, trace the alternatives from those available to the supplier to those the developer can obtain and change in time. Check which permitted changes remain possible after selection (C.18 §4.4.3, §5.1 below).

Method semantics and SoTA algorithm families do not live inside the kernel: they connect via `G.2` SoTA packs and wiring modules, and via declared specializations subject to the local restrictions in CC‑A19SelectorMechanism‑10. A claimed refinement, conservative extension or equivalence uses its own comparison test in `A.6.1 §4.8`; the labels `⊑` and `⊑⁺` do not supply that test.

#### A.19.SelectorMechanism:4.1 - Operation declaration — normative core

* **Declaration boundary:** this A.6.1 intension declares `Select` and `SelectEligibility`; it does not bind project-specific pins or create selection scope, dated work, an operation application, gate decision, selected-set episteme, evidence use, provenance path, currentness relation, or publication relation. Each neighboring object or relation uses its governor.
* **Declaration identity:** SelectorMechanism.IntensionRef cites this A.6.1 U.Mechanism episteme. The CHR select stage resolves to its local Select operation. A changed argument, selection law or guard requires explicit selection of the changed declaration; another realizer of the same declaration changes no suite member.

* **IntensionHeader:** `id = SelectorMechanism`, `version = 1.0.0`, `status = stable`.

* **IntensionRef:** `SelectorMechanism.IntensionRef` designates this `U.Mechanism` episteme as the suite member named in `A.19.CHR:4.2`; it is not the `EntityOfConcernRef` of the declared operation family.

* **Purpose:** universal set‑returning selection kernel over candidates and criteria; defaults remain policy‑bound; **no hidden thresholds**.

* **Imports:** `A.6.1:4.8 (declaration comparisons)`, `A.6.1 (operation-local declarations and bindings)`, `A.19.CN (CN-Spec comparison basis and use conditions)`, `C.22 (TaskSignature as a policy-reference artifact when used)`, `G.5 (selector conformance and default selection policy)`, `G.0 (CG‑Spec admissibility and evidence gates)`, `A.19.CHR:4.2.1 (CHR SlotKind Lexicon)`.

* **EntityOfConcernRef:** the selection operation family declared by `Select` and `SelectEligibility` in this section.

* **Effective reference scheme:** the CHR suite reference scheme in which the A.19.CHR SlotKind lexicon, CN-Spec, CG-Spec, and any current TaskSignature tokens are interpreted.

* **Signature components:**

  * **SubjectKind:** candidate set, supplied through `CandidateSetSlot` in both `Select` and `SelectEligibility`. An incomplete eligibility proposal can leave this argument unbound under the rule below.
  * **RangedValueKind:** pair of values `<admitted candidate set, relation or poset token set over the same candidate universe>`, carried respectively by `CandidateSetSlot` and `ComparisonResultSlot` in both operations.
  * Results are operation-local: the selected candidate set and the separate guard judgment.
  * Input qualification: selection ranges over one admitted candidate set and the union of justified relation or poset tokens from a finite basis of binary CPM applications whose pair endpoints lie in that candidate set and whose coverage satisfies the explicit selection conditions, all in one `U.ClaimScope`; selected `U.ContextSlice` values are members of that scope under A.2.6 and do not create duplicate membership.

  These are A.6.0 declaration components. They do not form another selector-content container, and they do not absorb candidate admission, comparison work, dated selection work, result, evidence-provenance, or replay relations.

**Operation-local argument and result declarations**

Each argument below is declared separately for Select and SelectEligibility, except the realized eligibility argument of Select itself. ByValue carries the stated value; a named Ref or ByRef resolves one value and edition. Cardinality is per application. The guard can assess an incomplete proposal with 0..1 of each required argument; missing inputs have no binding and prevent pass.

| Direction | Local designator | Meaning and ValueKind | Designation; cardinality |
| --- | --- | --- | --- |
| Argument | CandidateSetSlot | Set of admitted candidate values, each retaining its governing kind and identity | ByValue; 1 set |
| Argument | ComparisonResultSlot | Set of relation/poset tokens, the union of the comparisonBasis members' own returned values | ByValue; 1 set |
| Argument | CriteriaSlot | Set of selection clauses and explicit tie-breakers used to determine the selected set; acceptance thresholds remain in their own declarations | ByValue; 1 set |
| Argument | TaskSignatureSlot | TaskSignature supplying selector policy defaults when used; it does not replace CN-Spec or CG-Spec | TaskSignatureRef; 0..1 |
| Argument | CNSpecSlot | CN-Spec supplying admission/acceptance and candidate-use conditions | CNSpecRef; 1 |
| Argument | CGSpecSlot | CG-Spec supplying selector admissibility and default evidence conditions | CGSpecRef; 1 |
| Argument | MinimalEvidenceSlot | MinimalEvidence override used instead of CGSpecSlot.MinimalEvidence | MinimalEvidenceRef; 0..1 |
| Argument | comparisonBasis | Finite set of binary CPM Compare application references, each with its left/right pair, comparator, realized eligibility and own output binding or explicit absence | ByValue set; 1 |
| Argument | requiredComparisons | Finite set of required binary comparisons derived from the candidates, criteria and effective policy, including direction/comparator distinctions that affect selection | ByValue set; 1 |
| Argument | tokenProvenance | For each use of a token, a producing CPM output binding for that pair, direction and comparator in comparisonBasis | ByValue, 1 mapping |
| Argument | claimScope | `U.ClaimScope` for claims about comparability and selection under the specified conditions. `CandidateSetSlot` binds the candidates considered in this application. | ByRef; 1 |
| Argument | selectedSlices | Set of selected U.ContextSlice members of claimScope under A.2.6 | ByValue set of references; 1 set |
| Argument | characteristicPredicate | A.19 CharacteristicSpacePredicate basis shared as required with the relevant CPM members | ByValue; 0..1, explicitly absent when none governs the use |
| Argument | referenceScheme | `EpistemeInterpretationScheme` (C.2.1:4.1.2), governing this selection | ByRef through C.2.1 SchemeDesignation; 1 |
| Argument | referencePlane | CHR:ReferencePlane value qualifying selection | ByValue; 1 |
| Argument | evaluationTime | Selection-evaluation point or interval in the declared time basis | ByValue; 1 |
| Argument | selectorPolicy | Effective selection policy and resolved defaults, including candidate-level failure behavior when degrade is used | ByRef to the declared policy; 1, resolved through TaskSignature when it supplies that policy |
| Select argument | eligibility | GuardDecision determined by SelectEligibility for these same proposal arguments, used to admit this selection | ByValue; 1, with its producing guard-result binding recoverable |
| Select result | SelectionSlot | Set of candidate values selected under those criteria and policy | ByValue; 1 set on completed admitted selection, 0 on abstain |
| SelectEligibility result | GuardDecision | Judgment determined by the eligibility predicates: pass, degrade or abstain | ByValue; 1 on completed evaluation |

Resolve the scheme designation under C.2.1:4.2.6 to one rule collection, then check its C.2.1:4.1.2 range and the rules needed by these selection inputs. The reference token is not the bound scheme. An unresolved required interpretation cannot support a completed admitted selection; apply the guard and abstention rules below.

Membership alone supplies neither successful selection nor a cross-scheme correspondence. The application and result bindings below remain independently required.

For each argument row, its **bindingPredicate** holds when that application uses the resolved value for its stated purpose: candidates supply the selection universe, criteria/policy supply the choice rule, specifications/evidence requirements govern admission, and the basis, coverage and provenance supply the comparisons on which the choice relies. Scope, slices, predicate, scheme, plane and time bind only when they qualify that application. A nearby policy or copied comparison record does not supply those bindings.

The **SelectionSlot bindingPredicate** holds when that Select application returns the candidate subset determined by its bound criteria/policy from the justified comparison basis, under its declared pass/degrade conditions. The **GuardDecision bindingPredicate** holds when that SelectEligibility application returns its assessed judgment. An equal selected set or guard value stored elsewhere is insufficient.

A.6.1 governs each binding's identity and continuous extent within the application; result binding begins at its return.

**SlotIndex (derived projection).** Project the designators, ValueKinds, designation and cardinalities above. Historical Slot names support CHR lookup. The other local names declare operation arguments, not new U-kinds or CHR SlotKinds; A.6.5 relation SlotSpecs supply none of their semantics.

**OperationAlgebra.** The select stage resolves to Select with the declared candidate/token, criteria/specification and selection-use arguments, returning SelectionSlot. SelectEligibility evaluates that proposal under the guard below. ComparisonResultSlot contains only the token union; application references, coverage, scope and provenance remain separate arguments. A completed Compare can return an empty set under a declared rule (§5.2). If CompareEligibility abstains, there is no Compare application for that attempt. In the eligibility proposal identify the missing comparison and, where available, the guard return that explains its absence. Neither supplies a basis member. Every required comparison needs a producing member. A reduced use retains complete coverage under its declared failure policy.

**ApplicationPredicate.** Select obtains when a selection act applies the bound criteria and effective policy to the candidate universe using the bound justified CPM outputs and use restrictions, with pass or an explicitly permitted degrade outcome under SelectEligibility. It returns the resulting set; on abstain no Select act proceeds. SelectEligibility obtains when an evaluation checks that proposal's coverage, provenance, admission and evidence conditions and returns the corresponding judgment. A valid proposal or an equal saved selected set does not establish that selection act.

**ApplicationIdentityRule.** One application is one selection invocation or guard-evaluation invocation at its calculation locus, from taking up its declared arguments until return or termination. References to that same episode reidentify it. Two independently begun invocations remain distinct even when the complete CPM basis, criteria, policies, qualification window and results are equal. Law 6 additionally makes a changed binding a new selection application; a completed prior application cannot acquire the replacement basis or result.

**ApplicationExtentRule.** Select extends from use of its candidates, CPM basis and choice rules through selected-set return or termination; SelectEligibility extends from proposal assessment through judgment or termination. An unfinished invocation has an open extent and no unreturned result binding.

The selection-evaluation window qualifies the use and does not determine these calculation intervals. A trace designates an established episode; ordinary set-selection mathematics asserts no dated U.Work.

Two selections may use the same comparison return (A.19.CPM §5.1). For each selection establish its own return and trace each comparison token used to its producer. Copying a selection result establishes no second selection. A token whose producing CPM return is unestablished fails `tokenProvenance` and requires `abstain`.

* **LawSet** (minimum): the selection kernel is set-returning and policy-bound

  1. **Set‑returning by default:** a conformant `Select` MUST return a declared selected set by default. It MUST NOT silently collapse partial orders or incomparabilities to a single winner; a singleton outcome MUST follow from the explicit criteria applied to the admitted comparison outcomes.
  2. **No hidden thresholds or constants:** a conformant publication MUST NOT smuggle thresholds, weights, dominance rules, or tie‑breakers. Selection‑level commitments MUST be explicit in `CriteriaSlot` and, where needed, in policy defaults exposed through `TaskSignatureSlot`. Admissibility and acceptance thresholds are applied only via `SelectEligibility` using `CNSpecSlot.acceptance` and the effective evidence policy (`MinimalEvidenceSlot?` or `CGSpecSlot.MinimalEvidence`).
  3. **Use the justified relations.** `ComparisonResultSlot` contains the union of the finite basis members’ justified outputs. For every use of a token identify a producing application for that pair, direction and comparator. A missing pair, empty output or guard judgement alone supplies no relation. Under `degrade` use only relations `Compare` establishes for the permitted use. Scalar summaries are report-only unless explicitly promoted by policy outside suite closure.
  4. **Evidence gating is explicit:** when selection depends on evidence, it MUST cite either `MinimalEvidenceSlot` or the effective `CGSpecSlot.MinimalEvidence` policy and evaluate selection with the tri-state predicate. Candidate-level ineligibility handling MUST be explicit in current criteria or upstream results and bound by the selection application; the kernel MUST NOT invent evidence thresholds.
  5. **No competing defaults:** effective `PortfolioMode`, dominance regime, and other defaults come from declared policy refs and are bound by the application.
  6. **Binding changes require a new selection:** `Select` does not change candidate universe, comparison-application basis membership, required comparison coverage, any member's pair, eligibility or output binding, selection conditions, A.19 predicate basis, claim scope, selected context slices, reference scheme or plane, or evaluation window. A changed binding is another selection application and may require new binary comparisons.
  7. **Guard-output separation:** `GuardDecision` is not a selected-set member. On `abstain`, no `SelectionSlot` value is fabricated. A `degrade` eligibility value restricts use as the bound policy and criteria prescribe. The set may stay the same.

* **AdmissibilityConditions** (tri-state guard; fail-closed on missing admissibility, comparison coverage, token provenance, or evidence)

  * `SelectEligibility(CandidateSetSlot, ComparisonResultSlot, CriteriaSlot, CNSpecSlot, CGSpecSlot, TaskSignatureSlot?, MinimalEvidenceSlot?; selection-use bindings) → GuardDecision ∈ {pass|degrade|abstain}`.
  * `pass` requires: (i) every basis member's pair lies inside `CandidateSetSlot`; (ii) the basis covers every binary comparison required by the candidate universe and explicit selection conditions; (iii) each token use traces to the corresponding member output and the justified relations suffice for the requested selection; (iv) explicit selection conditions and tie-breakers; (v) compatible claim scope, selected A.2.6 context slices, reference plane, and evaluation window across the basis and selection, together with any A.19 predicate governing the comparisons or selection criteria; (vi) coherent CN-Spec and CG-Spec editions; and (vii) satisfied admission, acceptance, and effective MinimalEvidence predicates under their owners.
  * If `MinimalEvidenceSlot` is absent, `SelectEligibility` MUST evaluate evidence against `CGSpecSlot.MinimalEvidence`, and missing or unknown evidence MUST NOT yield `pass`.
  * A member with `GuardDecision = degrade` permits only a use specified by current selector policy. The policy states which candidates remain eligible and for what purpose. The basis MUST still cover the required comparisons and establish the relations needed for that use. Bind the policy and the selector’s own eligibility result.
  * Return `abstain` for a missing required `Compare` application (including abstention by `CompareEligibility`) or untraceable token use. If the relations leave the selection open and no expressly permitted restriction settles it, also abstain. Return no selected set.

* **Applicability:**

  * Intended for the CHR `select` stage after the required finite set of admissible binary comparisons and produces a selected-set value. Selection remains distinct from comparison, acceptance, gate decision, publication, and telemetry.
  * Applicable only when `CNSpecSlot`, `CGSpecSlot`, explicit criteria, the effective evidence policy, and a finite comparison-application basis with complete required coverage and token provenance are current for the candidate universe. Missing declarations or coverage fail closed.
  * Inside the CHR suite, `A.19.CHR:4.5` alone determines stage ordering and optionality.
  * Every selection application binds one `U.ClaimScope`, selected A.2.6 `U.ContextSlice` members, the finite basis of binary CPM applications and their pair, eligibility, and output bindings, the derived token union, any A.19 predicate governing the comparisons or selection criteria, effective reference plane, selection conditions, and explicit evaluation point or interval. There is no implicit latest value and no default window inherited from the predicate or comparison label.
  * A selection across reference schemes or planes follows the relations the case needs. When it relates two F.17 `SchemeSenseCell` values from different semantic contexts, test the F.9 `BridgePredicateProfile` and cite the Bridge only when its predicate obtains; state suitability for the named selection use in a separate C.2.1 claim. If that predicate is false or unresolved and the semantic crossing is required by the selection conditions, `SelectEligibility` cannot be `pass`; follow the already declared `degrade` policy when applicable, otherwise `abstain`.

  When the selection crosses ReferencePlanes, cite the plane relation and policy. If both facts are current, state both under their own predicates. A cell or plane difference alone establishes neither relation, and one branch never fabricates the other. Neither relation supplies candidate universe, comparison-application basis or coverage, relation tokens, selection conditions, scope, predicate, or time.

* **Neighboring semantic-Bridge, bounded-use, and reference-plane relations:**

  When candidates or comparison tokens require interpretation across different semantic contexts, resolve the two F.17 `SchemeSenseCell` endpoints and test one F.9 `BridgePredicateProfile`. For an obtaining Bridge, state its endpoints and profile separately. State suitability for the named selection use in a C.2.1 assertion whose EntityOfConcern is that Bridge and whose ClaimGraph designates `<u,d,r,t>` and polarity. Include `CL` or an observed-loss note only when the receiving use consumes it; permitted loss remains `t` in the bounded-use claim.

  For a ReferencePlane crossing, cite the plane relation and policy separately.

  Open A.10 only when bounded reliance is current and B.3 only when a named assurance claim is current. If that assurance argument consumes a locally declared `R_eff` calculation, cite its domain model and calculation; neither the Bridge nor `CL` creates a penalty.

  Adding or changing any of these neighboring objects does not by itself change the selector declaration.

* **Neighboring dated work, operation application, result binding, and evidence relations:**

  The identified Select application binds the candidate set, finite comparison basis, required coverage, token union, selection-use arguments, policies and returned SelectionSlot. If the account also asserts dated selection U.Work, first establish its A.13 core: the performing System, local agential-role kind and membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits that performance; F.6 applies afterward only for assignment-bound attribution. The Work identity and extent are not automatically those of one Select application.

  When the account asserts them or the receiving use consumes them, A.2.4 governs evidence use with its own claim scope and relevance window, A.10 governs reliance and provenance, and G.11 governs source or assertion-edition currentness.

  A durable selected-set episteme, when needed, is governed by C.2.1, and any current entity-identity inception claim by A.15.PROD. No universal work-result, comparison-result, or selection-result relation is presumed.

  To replay the selection, recover:

  * the candidates, required pairs and any missing results, including known abstentions by CompareEligibility. For each basis member recover the CPM application, pair, comparator, realized GuardDecision and returned token set or explicit absence. Trace each token use to its corresponding output.
  * one `U.ClaimScope`, selected A.2.6 context slices, the optional A.19 predicate basis (explicitly absent when none governs), effective reference scheme and plane, and evaluation point or interval shared as required by the selection conditions;
  * `CNSpecRef.edition`, `CGSpecRef.edition`, and `TaskSignatureRef.edition` when TaskSignature is used;
  * the effective MinimalEvidence policy, either the explicit override or `CGSpecSlot.MinimalEvidence`;
  * the Selector's realized `GuardDecision` and, for `degrade` or `abstain`, the current failure-behavior policy;
  * the candidate-set value and derived union bound to the Selector's `ComparisonResultSlot` argument;
  * the effective criteria and selector-default refs; and
  * the selected-set result; any current obtaining F.9 Bridge and its separate C.2.1 bounded-use claim; any optional `CL` or observed-loss note consumed; and any ReferencePlane relation and policy. Recover A.10 reliance or B.3 assurance only when the selection use consumes it.

  These neighboring objects support replay. The finite basis is a binding of the selection application, and none of them is selector-declaration content or a generic result container.

#### A.19.SelectorMechanism:4.2 - Selection boundaries and dependencies

0. **Use explicit selection conditions.** Bind `CriteriaSlot`, effective policy refs, defaults and failure behavior. `SelectionSlot` contains only the selected candidates. Eligibility, scope, conditions, evidence and replay metadata stay outside that value.

1. **Selection consumes a traceable finite basis of upstream CHR products; it does not invent them.** Any indicator-derived scoring or comparison input retains its A.19 basis and the UINDM positions selected under that declaration. A changed basis requires rechecking affected upstream position resolutions and dependent results, preserving reuse where their grounds still hold; the selector cannot carry old naked indices into the new declaration.

   The selection application binds binary CPM applications separately and supplies `ComparisonResultSlot` only as the union of their justified outputs. If two comparisons both report “left wins”, read each result with its own pair. A union containing those words once cannot identify the two winners. The kernel MUST NOT perform normalization (UNM), indicatorization (UINDM), scoring (USCM), folding (ULSAM), comparison (CPM), batch-result fabrication, or missing-pair completion inside `Select`. If a scalar “overall score” is desired, it must be declared upstream as an admissible scoring or comparator choice, not invented inside selection.

   **Are we choosing one member or a combination?** When the result depends on several members, derive eligible combinations before selection. Trace each required use to the contributions it needs. Try a member or group that supplies one and add partners to cover what remains. Check shared resources, compatibility and the means to recognise the occasion and call on the members in time. If you must reserve a resource before you can tell which use will arise, look for one reservation that permits completion in every case still possible. At each later choice, bring together the cases the chooser still cannot distinguish in time. Can the participants follow rules on that evidence that work together in every case? Failure of one combination leaves the others open. A better member in isolation can duplicate a contribution already available. To discard members on grounds of substitution, try to rebuild each relevant combination from the members that will remain. Preserve eligibility, the required comparison and any later choices promised from the same preparation. When removing one member at a time, repeat the argument on the remaining set. Two members can each replace the other and neither may have a replacement if both go. Must we preserve the best value, a way to attain it or [every winning combination by identity](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18443---can-i-build-the-next-front-just-from-this-one)? [Compare the resulting alternatives](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18441---which-exclusions-survive-a-change-of-candidates) on that basis.

   **Do the results settle the selection?** If any one eligible nondominated candidate will do, look for one whose eligibility and freedom from dominance you can establish in every jointly possible outcome. The set of such outcomes must be nonempty. To return just one through `Select`, the declared criteria must also determine which one (§4.1, Law 1). For the full nondominated set among eligible candidates, first apply the independent eligibility rules. A survivor needs every possible dominator ruled out. Each candidate excluded for dominance must have a dominator. With uncertainty, establish the same front throughout the jointly possible outcomes supported by the comparisons. Require at least one such outcome. The dominator of an excluded candidate can vary (C.18 §4.4). Use the relations that the policy and comparison results warrant. If a remaining uncertainty could change the selection, restrict the use as §4.1 permits or abstain.

2. **Threshold discipline (acceptance is not selection).** Acceptance and admission thresholds are not selection criteria: they remain in their governing declarations and are applied only through `SelectEligibility`. Selection-level tie-breakers, `PortfolioMode`, and selected-set constraints may exist, but they MUST be explicit in current criteria or policy refs and bound by the selection application, never hidden as unnamed constants.

3. **Report‑only summaries inside suite closure.** Any scalar summaries, illumination metrics, or auxiliary “why not chosen” telemetry are report‑only unless explicitly promoted by policy, and MUST NOT be used as hidden dominance rules (`A.19.CHR:4.3.3`).
   Publication and telemetry are separately governed continuations outside suite closure. `G.10` governs shipping Part-G outputs as a `SoTA-Pack`; `E.24.PUB` governs a claim about episteme availability, form or carrier.

4. **Declare specializations under these restrictions.** A proposed specialization of `SelectorMechanism` must retain these local restrictions:

   * SlotKind invariance for inherited operations,
   * no new mandatory inputs to inherited `Select`,
   * added capabilities appear as declared new operations or additional results under the local `⊑⁺` notation.

   For the refinement, conservative-extension or equivalence claim, apply its own `A.6.1 §4.8` test, preserving the applicable operation, application and binding meanings. CC‑A19SelectorMechanism‑10 retains the predicate, endpoint facts and A.6.RCD gap branch.

5. **Planned use and actual binding.** On a P2W path, an A.15.2 baseline selects TaskSignature, CG-Spec and evidence-policy editions. A.15.3 supplies planned filling only for an independently declared receiving position. Select arguments and returns are established under this declaration; the planned values remain available for a separately governed comparison with what occurred.

---

### A.19.SelectorMechanism:5 - Archetypal Grounding — informative

#### A.19.SelectorMechanism:5.1 - Selection under partial comparisons

**Which candidates does the rule tell you to retain?** Start with the intended use. Retaining every nondominated candidate, choosing one and forming a portfolio can call for different comparisons of the same candidates. Use `CriteriaSlot` and the applicable policy to identify the pairs needed and what to do if evidence is missing.

For each required pair recover the eligibility result and the relations established. An abstention by `CompareEligibility` supplies no comparison. Check whether another admitted application already supplies the comparison for that pair. If a required comparison is missing, stop on this basis. Include any replacement in the basis for a new assessment. For `degrade` apply the permitted restriction, even where the candidate set stays the same. Resolve any choice between restrictions with the responsible party and bind it in the criteria or policy.

Trace each exclusion to the rule that warrants it (§4.2). A policy may exclude a candidate for missing evidence even when the comparisons establish no disadvantage (§5.2). For exclusion by dominance, show that a rival dominates in each relevant outcome. The rival can vary (§4.2). See §5.3 for established comparisons.

Use `SelectEligibility` to check admission, acceptance, evidence and coverage under those declarations (§4.1). If selection can proceed, apply the declared criteria to the justified results. Keep the full selected set. Return a single candidate only when the criteria determine one. To replay a selection, keep the criteria, policies and actual comparison results used for it. To put an option into service, establish who can authorize that work and what decision has been made.

**If an option disappears, which exclusions should you revisit?** For a rule retaining every nondominated candidate, use C.18 §4.4.1 to find out what still follows from earlier comparisons. To perform `Select` on the changed universe, establish the required comparison basis and eligibility for that universe (§4.1, Law 6). A proof about the revised front supplies no missing CPM return.

**Can I develop the next method from any winner?** Compare the supplier’s available options with what the developer could access before choosing. To explain what happened, trace the priorities to whoever set them and the selection to whoever ran it, using the instructions, execution records and actual inputs and return. Check what the developer took forward and which version, if any, the next trial used. Try a change of priority. Would the same alternatives even be offered (C.40 §4.8.3)? Check access to parts and permission to change them.

For example, the methods in A.19.CPM §5.1 tie on mean time. Suppose the only permitted edit adjusts a test limit and applies only to the second method. Among these two, either meets an order for one method with the shortest mean time at the old weights. If the supplier sends only the first, look for a copy the developer can retrieve or for available inputs and permitted operations from which to build the second method in time. Without it the developer cannot make that edit. For a general test before dropping tied inputs, see C.18 §4.4.3.

#### A.19.SelectorMechanism:5.2 - Deployment options

**Example of excluding a candidate when evidence is missing.** A platform team is shortlisting deployment options for a subsystem. It compares latency, cost and regulatory risk. Under the declared rule, if one option lacks a risk attestation, exclude it from this shortlist when the evidence policy permits restricted use of the comparisons and all comparisons needed for the rest are covered. Retain every nondominated option among those remaining.

* `CandidateSetSlot = {OptionA, OptionB, OptionC}`.
* `CriteriaSlot` calls for Pareto selection over the three unordered pairs `{A,B}`, `{A,C}` and `{B,C}`. Keep all nondominated admissible candidates. Any instruction to return just one candidate would need an explicit criterion to determine which one.
* The finite upstream comparison-application basis covers all three required pairs:

  * For `{A,B}`, `CompareEligibility` returns `pass`. `Compare` returns two relations in `ComparisonResultSlot`. OptionB has lower latency and OptionA costs less. Each has a strict advantage under the comparator, so neither dominates the other.
  * For `{A,C}`, `CompareEligibility` returns `degrade` because OptionC lacks the risk attestation. In this example the comparator and evidence policy specify that `Compare` returns the empty set of tokens for this restricted use.
  * For `{B,C}`, the same evidence rule applies. `CompareEligibility` returns `degrade` and `Compare` again returns the empty set.

  The Selector's `ComparisonResultSlot` argument is the union of those justified member outputs, so its two tokens both trace to the `{A,B}` CPM application. No equality, worse-than, or `abstain` token is fabricated for OptionC.
* `MinimalEvidenceSlot?` is absent, so evidence is evaluated against `CGSpecSlot.MinimalEvidence`.
* The selection application binds the three CPM applications and their pair, eligibility, and output bindings; the required-pair coverage and token trace; the deployment-option claim scope and selected regulatory `U.ContextSlice` members; the same predicate basis or explicit `none`; the reference plane and evaluation interval; and the `degrade` policy that excludes an option lacking this attestation when the remaining comparisons are complete.

**Outcome.**

* `SelectEligibility` returns `degrade`. The attestation rule excludes OptionC from this shortlist. The comparison of A with B covers the remaining pair. Neither dominates the other, so `Select` returns `{OptionA, OptionB}` in `SelectionSlot`. The team can explain the exclusion without claiming that C has higher regulatory risk.
* Suppose `CompareEligibility` instead returns `abstain` for either required pair involving OptionC. With no other comparison available for that pair, the basis has a gap. `SelectEligibility` returns `abstain` and there is no selected set. The two eligibility judgments remain separate from the comparison and selection results.
* The selection or eligibility application, finite CPM application basis, policies and returned value or explicit absence preserve the branch taken. An A.10 provenance account is added for the bounded reliance at issue; any dated Work claim requires the independent grounds in §4.1. Before deploying a shortlisted option, identify who can authorize deployment and check the decision for that option.

#### A.19.SelectorMechanism:5.3 - Analysis-method families

**Example of distinguishing a diversity report from a portfolio choice.** A methods group has four eligible analysis-method families. It wants the complete nondominated set for the agreed comparison, with diversity reported for that set. An order for a portfolio that actually covers different approaches would require a condition on the selected set.

* `CandidateSetSlot` = `{Family1, Family2, Family3, Family4}`
* The upstream CPM applications cover all six distinct pairs with `pass`, under the stated task, comparator and common use conditions. Their bound outputs establish that Family1 dominates Family3 and Family2 dominates Family4. Each of the other four pairs is incomparable. The Selector takes the union of the justified tokens from those applications.
* `TaskSignatureSlot` is present and is the single policy-default slot or ref:

  * `PortfolioMode` and dominance regime,
  * budgeting and telemetry hooks (when used).
* `CriteriaSlot` retains all nondominated families. The policy uses diversity as report-only telemetry.

**Outcome.**

* `Select` returns `{Family1, Family2}` in `SelectionSlot`. Each omitted family has a dominator, and none of the complete comparison results gives a dominator for either retained family. This set settles the selection. To deliver the requested diversity report, establish the relevant characteristics of both families under the declared diversity measure and report the result. If both use the same approach, retain the set and report that finding. If their approaches are unknown, the report is still open. If instead the group orders two complementary approaches, establish which families can supply each and which combinations are admissible, then select under the portfolio rule. The pairwise dominance results alone do not establish that coverage.
* The `Select` application retains its `TaskSignatureRef.edition`, effective criteria and `SelectionSlot` bindings for later explanation. Add provenance and dated Work only under their independent grounds in §4.1.

---

### A.19.SelectorMechanism:6 - Bias-Annotation — informative

A team under pressure may demand one winner or treat a diversity report as a choice rule. Ask who chose the criteria and defaults. Recover them from existing prose or code and, when used, TaskSignatureSlot. Check which groups lack evidence. Clarify the permitted use or obtain better evidence. Keep eligibility, selection and publication distinct.

---

### A.19.SelectorMechanism:7 - Conformance Checklist

| ID | Requirement |
| --- | --- |
| **CC-A19SelectorMechanism-0** | **Mechanism declaration completeness:** one `U.Mechanism` episteme, its selection-operation-family `EntityOfConcernRef`, its effective reference scheme, the operation-local argument/result declarations, `OperationAlgebra`, `LawSet`, `AdmissibilityConditions`, and Applicability are recoverable under A.6.1. |
| **CC‑A19SelectorMechanism‑1** | **Single governing pattern:** the SelectorMechanism `U.Mechanism` declaration is governed by `A.19.SelectorMechanism:4.1`; other descriptions cite this section rather than restating the kernel law. |
| **CC‑A19SelectorMechanism‑2** | **Set‑return default:** a conformant `Select` MUST be set‑returning by default; it MUST NOT silently collapse partial orders or incomparabilities to a single winner. |
| **CC‑A19SelectorMechanism‑3** | **No hidden thresholds or constants:** a conformant SelectorMechanism publication MUST NOT smuggle thresholds, weights, dominance rules, tie‑breakers, or default `PortfolioMode` fields. Selection‑level commitments MUST be explicit in `CriteriaSlot` and policy defaults when used (e.g., via `TaskSignatureSlot`). Apply acceptance thresholds in this selector only via `SelectEligibility` under the governing `AcceptanceClauses` or `GateProfile`. A `TaskSignature` cites any required G.4 clauses (C.22 §5.1). |
| **CC‑A19SelectorMechanism‑4** | **No hidden scalarization:** if `ComparisonResultSlot` is set‑valued or partial, a conformant publication MUST consume it as such; scalar summaries are report‑only unless explicitly promoted by policy outside suite closure. |
| **CC-A19SelectorMechanism-5** | **Evidence gating:** `SelectEligibility` returns `pass`, `degrade`, or `abstain`; missing or unknown evidence never yields `pass`. For a reduced use, identify the criteria or policy bound to this selection, any exclusion or restriction they prescribe, the remaining candidates and the comparisons covering them. |
| **CC‑A19SelectorMechanism‑6** | **SlotKind discipline:** SlotKind tokens used in the SelectorMechanism intension MUST come from the CHR SlotKind lexicon (`A.19.CHR:4.2.1`). New SlotKinds require lexicon extension first. |
| **CC-A19SelectorMechanism-7** | **Bridge and reference-plane discipline:** a semantic crossing cites an F.9 Bridge only between two F.17 `SchemeSenseCell` values when its profile applies and its predicate obtains; its C.2.1 bounded-use claim is separate and `CL` is optional. A ReferencePlane crossing cites its relation and policy separately. A scheme, cell, or plane difference alone establishes neither relation. A false or unresolved required Bridge predicate permits no `pass`; use only the `degrade` or `abstain` route already declared. A.10 enters only for current reliance, and B.3—including any locally defined `R_eff` calculation—only for a named assurance claim under its declared domain model and calculation. All remain outside selector-declaration content. |
| **CC-A19SelectorMechanism-8** | **Replay basis completeness:** recover the `Select` or `SelectEligibility` application. Identify bound or returned values and required inputs that were missing: the candidate set, required binary comparisons, every upstream CPM application with pair, eligibility and own output binding or absence, token-to-producer trace, criteria and policy, `U.ClaimScope`, selected A.2.6 context slices, any governing A.19 predicate (or its explicit absence), reference scheme and plane, evaluation window, derived token union, guard judgment, and any returned `SelectionSlot` binding. An `abstain` judgment has no selection result. Independently recover dated Work through the A.13 core and A.15.1 admission in §4.1, evidence use under A.2.4, reliance and provenance under A.10, currentness under G.11 and a result episteme under C.2.1 only when asserted by the account or consumed by the receiving use. A Select application does not itself require separately admitted upstream comparison Work. The output values carry none of this metadata. |
| **CC-A19SelectorMechanism-9** | **Planned-filling separation:** on a P2W path, A.15.2 carries intended editions/policies; A.15.3 typed filling applies only to independently declared positions. Select applications carry effective argument/result bindings; dated selection Work and any relied-on A.10 provenance remain separately established. |
| **CC‑A19SelectorMechanism‑10** | **Extension discipline:** a proposed SelectorMechanism specialization MUST preserve inherited SlotKind designators and their meanings and add no mandatory input to inherited Select. For a claimed refinement, conservative extension or equivalence, apply the corresponding A.6.1 §4.8 preservation test, including application/binding predicates, identity and extent. The comparison predicate and endpoint facts must be established; use A.6.RCD’s missing-governor/substrate result when they are absent. The symbols ⊑ and ⊑⁺ alone establish none of these comparisons. |
| **CC-A19SelectorMechanism-11** | **Guard and gate separation:** `SelectorMechanism` publishes neither `GateDecision` nor `DecisionLog`; `SelectEligibility` returns `pass`, `degrade`, or `abstain` separately from the selected set. |
| **CC-A19SelectorMechanism-12** | **Selection-condition completeness:** `CriteriaSlot`, effective selector policies and defaults, and any `degrade` failure behavior are explicit and bound by the application; acceptance and admission predicates remain separate. |
| **CC-A19SelectorMechanism-13** | **Selection-scope completeness:** every admitted `Select` application binds candidate universe, finite binary CPM application basis, required comparison coverage, token-to-producer trace, `U.ClaimScope`, selected A.2.6 context slices, any A.19 predicate governing the comparisons or selection criteria, effective reference scheme and plane, and explicit evaluation point or interval. No generic context input, optional structure, batch result, or label supplies them. |
| **CC-A19SelectorMechanism-14** | **Output separation:** `SelectionSlot` contains only the by-value selected candidate set. On `abstain` no output is fabricated; a restriction under `degrade` needs explicit current policy and may preserve the set. |
| **CC-A19SelectorMechanism-15** | **Comparison continuity:** selection cites the finite basis of binary CPM applications and may not change its membership, required coverage, member pairs, eligibility or output bindings, predicate basis, scope, selected slices, plane, or window. A justified change is a new application and may require recomparison. |
| **CC-A19SelectorMechanism-16** | **No generic result relation:** the A.6.1 operation application binds `SelectionSlot`; C.2.1 governs a durable selected-set episteme when needed; subject patterns govern other result relations. |
| **CC-A19SelectorMechanism-17** | **Coverage and sufficiency:** require a CPM application for each required comparison and an output matching each token use by pair, direction and comparator. Verify that the relations settle the selection under its permitted conditions. Otherwise apply the abstention rule (§4.1). |

---

### A.19.SelectorMechanism:8 - Common Anti-Patterns and How to Avoid Them — informative

| Misleading result | What to check |
| --- | --- |
| The selector authorizes deployment or writes a decision log. | Keep GateDecision and DecisionLog with their governing patterns. Recover SelectEligibility and the actual selection separately. |
| One winner every time, even for incomparable options | Locate the rule in CriteriaSlot. “Take the cheaper one” requires explicit criteria and an admissible comparison. |
| A summary score decides. | Obtain scores upstream. Compare under the declared rule. Use the returned relations for selection. Keep other summaries as reports. |
| A missing value passes. | Apply the declared restricted use or abstain. |
| Select computes comparisons, or one binary result stands for a batch. | Recover the upstream pair and producing application for every required result. Check coverage against the criteria. |
| A token union survives a change to the basis, pair, eligibility, predicate, scope, slices, plane, window or conditions. | For a new `Select` application, recheck the required pairs and their coverage. Reuse comparisons that still qualify. Obtain any missing required comparison or abstain (§4.1). |
| SelectionSlot includes replay data or telemetry. | Bind use conditions on the application. Preserve the selected set alone in the result. Govern publication and telemetry separately. |

---

### A.19.SelectorMechanism:9 - Consequences

Teams can retain incomparable candidates, inspect the effects of weights and thresholds and introduce new method families through declared specializations. For replay of the old choice, recover the original rule and its basis (§4.1). Existing descriptions may suffice.

A selected set can leave the decision maker with several options. Incomplete evidence or unclear policy may delay selection or restrict its use.

---

### A.19.SelectorMechanism:10 - Rationale

A set accommodates several incomparable candidates and a single determined winner. Which result is warranted depends on the criteria and on the comparisons actually available. Keeping the eligibility judgment separate lets the team tell a deliberate exclusion from a missing basis for selection and change the relevant policy or obtain the missing comparison.

---

### A.19.SelectorMechanism:11 - SoTA-Echoing

The research lines below supply application families and design comparisons. Their distinct output meanings and conditions remain with the cited methods; they do not establish the selector laws by themselves.

Selector-family SoTA packages are cited through their current Part G pack or claim sheet when one governs the use. They connect through `CriteriaSlot` and `TaskSignatureSlot` references while kernel semantics remain unchanged.

#### A.19.SelectorMechanism:11.1 - SoTA alignment map (normative)

| SoTA practice pointer, post‑2015+ | Primary source examples, post‑2015+ | Where it connects to SelectorMechanism | Adoption status |
| --- | --- | --- | --- |
| Retain several candidates under explicit criteria | Pugh, Soros and Stanley (2016), [Quality Diversity: A New Frontier for Evolutionary Computation](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2016.00040/full), §4.2 | QD supplies retained-set application families with different niche and retention rules. Declare the choice rule in each use; an archive rule is not the general Pareto-selection rule. | Adapt |
| Use declared archive-insertion criteria | Vassiliades, Chatzilygeroudis and Mouret, [Using Centroidal Voronoi Tessellations to Scale Up the Multi-dimensional Archive of Phenotypic Elites Algorithm](https://arxiv.org/abs/1610.05729v2), author manuscript revised 2017 | CVT-MAP-Elites assigns a candidate to its nearest region and replaces a less-fit occupant. An FPF adaptation states the region and quality criteria; auxiliary telemetry supplies no undeclared dominance rule. | Adapt |
| Organize candidates as environment–solution pairs | Wang et al. (2019), [Paired Open-Ended Trailblazer (POET)](https://arxiv.org/abs/1901.01753v3) | POET pairs generated environments with optimized agents and transfers solutions between environments. Candidate and criteria structuring is an FPF adaptation; the source does not establish this kernel's laws or FPF Method membership. | Adapt |
| Admit a declared rejection option | Geifman and El-Yaniv (2017), [Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500v2) | The possibility of rejection informs FPF eligibility design. A selective-prediction rejection rule is not identical to this three-valued guard; apply each rule under its own conditions. | Adapt |
| Make architecture commitments traceable | ISO/IEC/IEEE 42010:2022 architecture description discipline | FPF assigns this declaration to one governing pattern; that assignment is an FPF design choice. | Adapt |

### A.19.SelectorMechanism:12 - Relations

* **Builds on**

  * `A.6.1` and its conformance checklist for mechanism identity, declaration content, applicability, and specialisation-chain discipline.
  * `A.19.CHR` for suite membership, suite protocol closure, SlotKind lexicon, and threshold and default discipline.
  * `G.0` for `CG‑Spec` admissibility and evidence declarations.
  * `A.19` for the `CharacteristicSpacePredicate` basis when one governs selection.
  * `A.19.CPM` for every binary `Compare` application in the finite basis, its pair, realized eligibility value, and own set-valued output binding.
  * `A.2.6` for `U.ClaimScope` identity and `U.ContextSlice` membership.
  * `A.19.CN` for `CN-Spec`, whose declared comparison and candidate-use conditions supply an explicit input.
  * `C.22` for `TaskSignature` as a policy-reference artifact when used.
  * `A.6.1 §4.2` for operation-local argument/result meanings and their SlotIndex projection; the local extension rule preserves inherited meanings.
  * `A.15.2` for the edition/policy baseline on P2W paths; `A.15.3` plus `A.19.CHR:4.7.2` for typed filling of independently declared positions.
  * `C.27.TA` for the explicit selection-evaluation point or interval.
  * `A.2.4`, `A.10`, and `G.11` for evidence-use scope, provenance, and currentness, separately from selection scope and output.
* **Used by**

  * `A.19.CHR` as the `select` stage in CHR pipelines.
  * `G.5` as the primary conformance and specialization context for selector-based method dispatch and `PortfolioMode` policies.
  * `E.18` when this declaration is used by transformation-flow nodes. A.15.3 governs planned refs only for independently declared receiving positions; operation bindings and any dated selection Work retain their rules.
* **Coordinates with**

  * `CPM` supplies the binary comparison returns whose justified tokens fill the Selector’s `ComparisonResultSlot` argument. For any other comparison method, check how the required CPM applications use it (§4.1).
  * `ULSAM` and other admissible aggregation stages that must remain explicit rather than hidden inside selection.
  * `E.20` for governing-pattern discipline; `F.18` when a reusable name or alias needs to be chosen. An F.9 semantic Bridge requires its own predicate, not merely a source term.

### A.19.SelectorMechanism:End
