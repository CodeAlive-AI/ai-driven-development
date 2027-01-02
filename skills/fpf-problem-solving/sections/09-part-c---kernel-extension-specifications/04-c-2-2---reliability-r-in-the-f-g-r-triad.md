## C.2.2 - Reliability R in the F–G–R triad

> Use this pattern to decide how strongly the evidence supports one claim in its stated scope (G). Identify what must hold together, what supplies an alternative argument and which sources depend on the same observation or assumption. Find what still follows across the possibilities the evidence leaves open (§4.3). For two tests on one lot, this gives bounds on how many units passed both and can tell you which comparison to request while the records can still be matched. A numerical R needs a model for the receiving use. Apply any justified loss on reuse to R. Changes in expression (F) and scope have their own rules.

> **Type:** Architectural (A)
> **Status:** Stable

### C.2.2:1 - Problem frame

For one claim and use, distinguish three assessments and the relations on which they rely.

* **F** (Formality) describes *how the claim is expressed* and how strongly it supports verification workflows (C.2.3).
* **G** (Claim scope) describes *where the claim is asserted to apply* as a set-like object (A.2.6).
* **R** (Reliability) describes *how strongly the claim is warranted* by linked evidence under that scope.
* **CL / CL^k / CL^plane** (Congruence Levels) describe fit or loss for the relation families that define them—for example, a semantic relation, kind relation, or reference-plane relation (B.3, C.3, F.9).
  A CL value belongs to the declared relation or traversal used by the path, not to the claim as a fourth coordinate. Shared wording about a "context" creates no relation and no loss value.

A proof can settle a formal claim while the application to a plant remains open. Widening the claim in prose can hide a gap in coverage. Averaging judgements from different practices can hide an indispensable weak premise. Use the same distinctions in KD‑CAL, Kind‑CAL (C.3) and assurance (B.3).

### C.2.2:2 - Problem

A recipient needs to recover the argument, combine the contributions it warrants and revise the conclusion when a premise changes. Which change affects expression, which changes applicability and which changes support? Which relation justifies carrying a result into this use?

### C.2.2:3 - Forces

| Force                                         | Tension                                                                                                            |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Single number vs multi-tradition evidence** | People want one scalar ↔ evidence comes from heterogeneous practices (proofs, tests, telemetry, expert review).    |
| **Rigor vs humility**                         | Claims need to be usable in decisions ↔ overconfident scores are dangerous and hard to unwind.                     |
| **Formal vs empirical warrant** | Proof can be decisive for its formal consequence ↔ reliance on a real-world claim needs its empirical applicability and any use-dependent currentness conditions. |
| **Scope realism vs marketing scope** | Restricting a claim can remove an unsupported scope extension ↔ a smaller scope alone creates no new evidence or automatic R increase. |
| **Reuse vs relation-specific loss**           | Reuse is valuable ↔ a changed scope, kind, plane, notation, local meaning, model-use basis, or evidence basis can introduce a different and separately governed loss. |
| **Toolability vs expressive freedom**         | A validator needs crisp rules ↔ authors want flexible narratives and domain nuance.                                |

### C.2.2:4 - Solution

#### C.2.2:4.1 - Canonical triad relation

**Definition DEF‑C2.2‑1 (Epistemic location).**
An epistemic location for a claim `c` is the tuple:

`Loc(c) = ⟨F(c), G(c), R_eff(c)⟩`

where:

* `F(c)` is the assessment of the expression properties needed for this use under C.2.3. It may use a declared profile or a justified local ordered summary; it is not a universal ordinal value.
* `G(c)` is Claim scope (A.2.6), treated as a **set-like scope object**.
* `R_eff(c)` is effective warrant for this claim and use. Its scale and meaning, including any probability or ratio in [0,1], come from the B.3 receiving model. An ordinal proxy retains its ordinal meaning. With no common quantitative model give unquantified R, the separate grounds and a bounded conclusion. Zero would be a quantitative judgement. For each path a guard uses, identify the PathId and model (§4.8.A, G.6).

For this exact claim state each condition affecting interpretation or use separately. No generic `K` or Context value enters the tuple. Distinguish assurance at design and run time (`S ∈ {design, run}`). Give the applicable `ReferencePlane`, effective scheme, model use, working situation, evidence basis and validity window. Plane crossings apply `CL^plane` to **R only**.

**Mode and assurance contribution.** When an authorised party chooses B.3.5 for a Working-Model claim or an applicable rule or agreement prescribes that profile for the claim, declare the profile's `validationMode` and grounding (E.14). B.3.5 governs its modes. Judge the actual contributions needed under B.3.3 (§4.6).

**Formal-input rule.** Keep the proof and its conclusion under the stated axioms. Empirical R may be N/A. Never substitute `R_proxy := F` in a warrant calculation. Converting F to another quantity requires a justified meaning, scale, conversion and assumptions for this use. Neither `line=formal`, a postulative mode nor rescaling F to [0,1] turns checkability into a probability about a real system.

Compare successive **assurance tuples** by expression properties, `U.ClaimScope` and warrant grounds. They imply no metric or dynamics. A `U.CharacteristicSpace` chart needs its own Characteristics and Scales (A.19).

#### C.2.2:4.2 - What Reliability R means in KD‑CAL

**Definition DEF‑C2.2‑2 (Reliability as warrant).**
`R` is a conservative, evidence-bound indicator of how strongly the claim "holds as stated" under its declared `U.ClaimScope` and the separately named evidence and use conditions. It is interpreted as *warrant strength*, not as truth.

**Interpreting the assessments.**

* A higher `R` means stronger warrant only within the same declared quantity, scale, claim, and receiving model. A number from another model is not automatically comparable.
* A change in F identifies changed expression properties or a justified change on a declared local scale. It can enable a particular check or reuse without establishing the claim's warrant or widening its scope.
* A larger `G` means “the claim applies to more cases,” but does not itself imply the claim is warranted in those cases.

#### C.2.2:4.3 - Dependence-sensitive support composition

**Definition DEF‑C2.2‑3 (Support composition).**
For claim `c`, distinguish required premises, sufficient alternatives, complementary evidence, support for different scopes and counterevidence (B.1.3). For each argument `P`, `SpineClaims(P)` are its necessary premises and lemmas. `SpineRelations(P)` are the scope, kind, plane, notation, source-local, model-use and evidence-reuse relations traversed. An incidental citation belongs to neither. Keep sources, assumptions and limits visible.

**What difference could dependence make?** If the conclusion needs a quantity, express it in terms of the contributions. Use compatible scales and a justified model (B.3). Trace repeated observations, data and common causes of error back to their sources. Keep each shared unknown the same wherever it enters the calculation. Can it cancel? If it remains, find how far it can change the result and which comparison could settle the question.

For two conditions, count occasions when neither holds. Subtracting both failure probabilities from one subtracts simultaneous failures twice, so add their probability `q` back. For marginal probabilities `p` and `r` the overlap is `p + r − 1 + q`. To reach `h`, `q` must be at least `h + 1 − p − r`. Independence would give overlap `pr`. To infer the same lower bound for success from the conjunction alone, establish that the two conditions together suffice ([B.1.3 §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/04-b-1-3---knowledge-aggregation-synthesis-and-target-scheme-co.md#b1343---invariant-standard-how-the-quintet-applies)).

**What can you still find out about a particular lot?** Now take two tests A and B, each intended for one application to each of the same *n* units. Check this against the lot roster and the rules for missing results and retests. For an incomplete list, check whether a missing result leaves an unknown outcome or means the test never took place. Apply the lot rule to untested units. For each test, bound the total on a fixed roster by counting unknown outcomes first as failures, then as passes. For the paired results, count confirmed passes on both as a lower bound for the overlap. For an upper bound count units that could still have passed both, including confirmed joint passes. With only bounds for the two totals, use their lower limits in the lower bound below and their upper limits in the upper one. Joint constraints may tighten these bounds. For the following calculation suppose both tests cover all *n* units once. Given *a* passes on A and *b* on B, what is the number *x* of units that passed both? At most the smaller count. Even if all *n − a* units failing A passed B, at least *b − (n − a)* B passes would still have to be among the A passes. Hence

`max(0, a + b − n) ≤ x ≤ min(a, b)`.

If any pairing is possible, every integer in this interval works. Put *x* of the B passes among the A passes and the rest among the A failures. For batches partitioning the lot, use each batch's counts. Add the lower bounds and the upper bounds separately. Other restrictions can exclude pairings. For shared measurement errors, see C.16.IR §4.3.

You can use the same return to failures on a fixed lot. Let *y* count units failing both tests. Then `x = a + b − n + y`. To decide whether `x ≥ h`, compare *y* with `h + n − a − b`. When the bounds leave this open, a list of failures on one test lets you look up the other result for just those units. With only the totals, opening paired results can take all but one unit ([C.29.1 §4.4.1](61-c-29-1---mathematical-result-transfer.md#c291441---which-groups-should-we-count-to-test-a-later-threshold)).

If all failures lie in a known subset, every unit outside it passed both tests. Apply the bounds to the subset and include the known passes. A probability for future production needs its own grounds.

**Before access ends**, find who can still make the comparison and what they can return. To apply that one threshold, a warranted verdict suffices. To answer for any threshold chosen later, retain *x* or a way to recover it. Two possible counts separated by a later threshold require different answers. For separate decisions by batch retain that information per batch. To identify a failed unit retain the relevant links. Credit the choice of comparison, the match and the use of the result separately (C.2.P §4.1.3).

**Must we recalculate everything after a revision?** Trace the verdict to the inputs it depends on. Carry each change through every use of that input (B.5.RR §4.3). Check that at least one revision fits the evidence. If none fits, examine the conflicting premises. If all the revisions still possible give the same verdict, that can settle the comparison. A request for the revised value still needs that value. For a ratio `N/D` with `D > 0`, reaching threshold `t` means `N − tD ≥ 0`. Treat a possible zero denominator separately. If the difference is additive, keep the unchanged subtotal `s`. For every remaining term bound its revised contribution `cᵢ` between `lᵢ` and `uᵢ`, accounting for its effects on numerator and denominator together. Include every use of a changed input and count each term once. Adding the inequalities gives `s + Σ lᵢ ≤ N − tD ≤ s + Σ uᵢ` even when the extremes cannot occur together. A nonnegative lower bound establishes a pass. A negative upper bound establishes failure. Otherwise the bounds leave the verdict open. To settle it, try joint constraints or obtain the additional information needed. You can settle the verdict while the revised score remains unknown (§5.2).

**Other support.** A maximum can select the strongest sufficient argument on a common scale. Corroboration requires checking what the sources add. Different methods may exclude different rivals or share a bias. Neither a universal minimum nor a ceiling at the strongest source follows. Keep the `G_path` slices distinct (A.2.6). Where `p` and `¬p` conflict, separate cases only on established grounds. Preserve contrary evidence. Narrow, qualify or withhold a conclusion where needed. A study that tells us little, insufficient support overall and evidence against the claim have different consequences.

Without a common numerical model, keep the separate support and limitations. A reasoned conclusion within those limits may suffice. For further inquiry, distinguish required work from optional checks and compare what can be obtained in time with what it costs (C.11.DUA §4.2). Use C.19.2 to judge how much setup and application work is worthwhile and C.11 to choose among options.

##### C.2.2:4.3.1 - Who passed enough tests?

You know the number of passes on each test. How many units qualified? Can you name one? For instance, a team might qualify by reproducing at least two of three findings. If there are three teams and each reproduces just one finding, a different one for each team, every finding has a replication and no team qualifies.

For the general calculation take the same `n ≥ 1` units on each of `m` tests, one pass or failure per unit per test. A unit qualifies exactly when it has at least `k` passes, with `1 ≤ k ≤ m`. Suppose the test totals are the only constraints. Write `sᵢ` for the passes on test `i`.

**Could at least `t` units qualify?** For `1 ≤ t ≤ n`, add the passes, counting at most `t` from each test. The answer is yes exactly when

`Σᵢ min(t, sᵢ) ≥ k × t`.

The proposed units need that many passes between them. To see why this suffices, line up the `t` units in a circle. Give out the counted passes one test at a time, one per unit in turn. Resume each time at the next unit. No test visits a unit twice. Every complete turn gives each unit one pass, and there are at least `k` turns. Place any excess for each test on distinct units outside the circle.

**Must at least `t` qualify?** Try to disprove it. Could `n − t + 1` units each have at least `m − k + 1` failures? Apply the same calculation to the failure totals `n − sᵢ`. If that many units could fail, the answer to **must** is no. Each question takes one pass over the totals. To find the least and greatest possible counts, find the largest `t` with a yes to **must** and the largest with a yes to **could**, respectively. Start with zero assured and `n + 1` impossible. Test the integer halfway between, rounding down. Move the yes or no limit to that value until the limits are adjacent. Further constraints can rule out the arrangements that attain these limits. The bounds still hold.

**Which one?** Return to totals alone. If the least count is zero, even complete records might reveal no qualifying unit. For a positive minimum `L`, suppose you know all the names and each lookup opens one named unit’s complete results. You may nominate a unit by deduction. Allow `d = n − L` lookups to name one qualifying unit. Stop at the first one. After `d` misses any remaining name works. Why might even a reader who chooses as they go need all `d`? Take an arrangement with just `L` qualifying units. Reveal a different failing record for each new name requested, up to the last failure. Every assignment of these records to the names preserves the totals. Until the last miss, any unexamined name you propose could still get a failing row.

**Before losing access**, agree on `d + 1` names. Someone who can see all the results can tell you which one to use by sending its position on this list. Agree on a reliable message. With no further lookups or clues, fewer than `d + 1` possible messages could direct you to at most `d` names. All of them could fail together. If you must also show the results, arrange to keep the evidence.

#### C.2.2:4.4 - Relation-specific congruence penalties route to R only

A reused claim may traverse more than one independently governed relation. Before calculating `R_eff`, state what changed and use the rule for that change. A.2.6 owns claim-scope operations; C.3/C.3.3 owns kind relations; F.9 owns a semantic Bridge between exact local-sense cells; notation, reference-plane, model-use, and evidence-reuse relations keep their own definitions. None is a universal crossing relation.

**Invariant INV-C2.2-1 (R-only penalty routing).** For each traversed relation `r` whose rule declares a congruence loss:

- `F_out = F_in` for the penalty alone. If reuse also changes the expression or the properties required of it, assess the resulting F separately (C.2.3).
- `G_out = translate(r, G_in)` only when `r` is an applicable A.2.6 scope translation; otherwise `G_out = G_in`.
- `R_out ≤ R_in` on the named ordered warrant scale for a loss-only transformation, with any numerical penalty justified by that relation's receiving model.

Translate scope explicitly (A.2.6). Any widening needs grounds of its own. A semantic Bridge alone changes neither kind nor scope. A kind or plane relation alone supplies no semantic correspondence. Assess a changed expression under C.2.3 and episteme identity under C.2.1. Correcting an assessment of F can leave both unchanged. For evidence reuse establish the evidence-use or reliance claim.

Record the relations on each path. Stop the affected reuse if a required relation or operation is missing, unresolved or inapplicable.

#### C.2.2:4.4.A - Scope revision and evidence reuse

Compare the conditions of the revised claim with those under which the evidence was obtained. For each part of the new scope, find what the evidence establishes directly and justify any extension. Qualify or withhold conclusions where the connection is missing (§4.5).

Does the scope cover a whole interval? A claim at the observation times may leave intermediate values open. Cover each instant, including the endpoints, by a reading within time `d`. If the reading error is at most `e` and the quantity can change by at most `v` times the elapsed time in either direction, its deviation from that reading is at most `e + vd` by addition of the two bounds. Allow that margin inside each applicable limit. For a one-sided limit, bound only the deviations towards it. If this test fails, check which deviations can occur together before inferring a possible breach (C.16.IR §4.3). Establish the evidence for the claim within that scope separately (§5.3).

#### C.2.2:4.5 - Effective reliability under reuse: a justified loss model

**Definition DEF‑C2.2‑4 (Effective reliability under reuse).**
A relied-on relation may introduce loss in the support for the receiving claim. Name that relation and its scope, semantic, notation, model-use, evidence-reuse, kind, or reference-plane rule. The corresponding `CL`, `CL^k`, or `CL^plane` is an ordinal summary belonging to that relation family; the ranks are not amounts to subtract from R.

A quantitative loss model names the receiving quantity and scale, input meanings, dependencies, loss interpretation, derivation or calibration, and applicability assumptions under B.3. If the model uses functions `Φ`, `Ψ`, `Φ_plane`, and a combining operation `Π`, cite the definitions and versions used by the model. A policy identifier, table, monotonicity, boundedness, or clipping to [0,1] does not by itself justify any of them.

For a loss-only interpretation on an ordered scale, worsening fit cannot by itself count as an improvement in warrant. The model must justify any pathwise CL minimum, repeated-loss treatment, or neutral term for an absent relation. Preserve separately justified ordinal chain-congruence operations in C.3.3; they do not provide a numerical R penalty.

**How much support can a failed condition cost?** If `P(A) ≥ p` and `P(¬B) ≤ q`, at most `q` can be lost by requiring B as well. The lost event `A ∩ ¬B` lies within `¬B`. Hence `P(A ∩ B) ≥ max(0, p − q)` without an independence assumption. With `p = 0.82` and `q = 0.15` the lower bound is 0.67. Both bounds must apply to the same use. A CL rank supplies neither.

**Reuse conditions.** Apply a relation's justified admissibility or protection condition to the named use before relying on it; neither this pattern nor a bare CL rung creates a universal waiver obligation. If the condition is unsupported, limit or stop that reliance while retaining any independently supported source conclusion.

#### C.2.2:4.5.A - Formality and scale discipline

* A local ordinal formality summary, CL, and ordinal R proxies permit only operations justified for their ordered meanings, not arithmetic pretending they are ratio-scale measurements. A formality profile is not one number to rescale.
* A numerical R requires a justified receiving model even at high formality. A complete formal proof remains useful with empirical R marked N/A; a missing empirical score does not demote the theorem.
* When support has no common numerical model, state its separate contributions, limitations, and the bounded conclusion. Use validity windows, empirical reproducibility information, and B.3.4 decay only where the claim actually consumes them.

#### C.2.2:4.6 - Assurance lanes

Use B.3.3 to select the assurance contributions needed by the claim and receiving use. In this KD-CAL account, these labels distinguish contributions when reporting them is useful:

* **TA** (Typing assurance): establish the types and semantic correspondences needed for this transport or composition. Use B.3.3’s Concept-Bridge Assurance when the conclusion depends on whether meanings, referents or conditions correspond across descriptions. When the argument also relies on a tool, establish separately whether that tool is qualified for the operation it performed.
* **VA** (Verification assurance): logical/algorithmic checking, proof, model checking, static guarantees. For model checking, which behavior can the model represent? If you checked only up to a given length, what would force a violation to appear by then (A.3.3.TR §§4.4–4.5)? If the method explores all allowed starts and sequences to that length and the question concerns those prefixes, keep that narrower result. A delay of that length leaves eventual delivery open.
* **LA** (Validation assurance): empirical adequacy under declared conditions, tests, benchmarks, telemetry.

Keep each contribution interpretable in the form the use needs, such as SCR, notes or lane tags. Combining them numerically requires the model in §4.3.

#### C.2.2:4.7 - Scope operations are kind-safe (and use the ClaimScope algebra)

Establish the kinds of the claim subjects before combining their scopes.

**Well-formedness constraint WFC‑C2.2‑1 (Type before scope).**
Let `G1` and `G2` be claim scopes for claims about entities of kinds `K1` and `K2`. For conditions that must hold on the same occasion, express each on a common description of that occasion before taking `G1 ∩ G2`. For successive stages, find which outputs of the first stage can actually reach the second and apply its conditions there ([C.2 §4.3](01-c-2---epistemic-holon-composition.md#c243---composition-γ_epist-and-propagation)). Use `SpanUnion({G_i})` for independently supported areas. In each case the operation is defined only if:

* `K1 = K2`; or
* an established inclusion (C.3.1), correspondence (C.3.3) or justified conversion makes this operation well typed for these participants and this direction. Show which premises it preserves. A cast alone supplies no such grounds.

A scope translation (A.2.6) cannot repair a type mismatch. Establish any required semantic correspondence separately under F.9, with its bounded use.

#### C.2.2:4.8 - Minimal authoring recipe

1. State the claim, EntityOfConcern, relevant kinds (C.3) and exact membership conditions for `G` (A.2.6).
2. Give the conditions affecting interpretation or use and any required `validationMode` (§4.1).
3. Show how the grounds support this claim (B.3.3). Include references, stubs or lane tags as required and any applicable validity windows or currentness rules (B.3.4).
4. Identify the roles and dependencies of the evidence. What still follows if a shared premise changes (§4.3)?
5. For each reuse, establish the relation and its fit or loss under §4.4. Stop that reuse if a required relation is missing.
6. Return F, G, the supported conclusion and its limits. Give numerical R only with the model, calculation and applicable loss definitions (§4.5). Otherwise give the separate support and reasoning. Keep the choice of inquiry or action separate.


#### C.2.2:4.8.A - Authoring template: claim-local support summary

For a guard or decision using path-specific R, identify the quantity, model, inputs and use. G.6 PathId references can suffice. The table is optional.

| PathId | Receiving claim and support | Quantity and model | R result | Fit and limitations | Lane tags | Validity |
| --- | --- | --- | --- | --- | --- | --- |
| P-1 | A ∩ B; the two bounds in §4.5 | Probability lower bound; union-bound argument for the stated events | ≥0.67, not a point estimate | No numerical penalty follows from a CL rank; both input bounds must apply to this same use | Applicable TA/VA/LA references | Intersection of the input-bound validity conditions |

Keep each path's PathId, scope, model and applicable CL summaries. A chain minimum needs the relation's ordinal meaning. Distinguish the theory version of a proof from the currency of observations. For unquantified R, prose can give the separate contributions and limits.

### C.2.2:5 - Archetypal Grounding

Informative; non-binding.

#### C.2.2:5.1 - System illustration

**System.** A brake controller `S` has a claim:

> `c1:` “For road friction μ ∈ [0.2, 0.9] and vehicle mass m ∈ [900, 2200] kg, wheel slip stays in [0.05, 0.25] under ABS control.”

* The formality assessment of `c1` identifies the declared model variables, constraint predicates and execution semantics of the test harness under C.2.3. These properties enable the specified checks and tests; their results and the model's fit to the physical plant require the separate evidence below.
* `G(c1)` has the stated μ/m bounds, but this illustration leaves the speed domain and admissible tire set unspecified. Under A.2.6, those domains and any coupled restrictions are needed to decide membership of a slice satisfying the stated bounds; that membership remains unresolved here. A product set in `(μ, m, speed, tire)` space is justified only if its scope predicate admits every combination of the selected domains.
* Evidence:

  * VA: model-checking of a simplified plant/controller model (strong, but only for the simplified plant).
  * LA: HIL simulation + track tests under sampled conditions, with the observation windows and any currentness qualification required by the receiving claim.
  * TA: check how the simulation uses μ, what the estimator predicts and which measurements feed it. Do these refer to the same tire, surface conditions and moment? Establish the typed correspondence. To rely on the estimates, check the errors and delays against independent measurements in the intended conditions.

If track telemetry is used as evidence for the road claim, establish the grounds for that reuse, including the road claim, telemetry edition, operating scope, intended use, and any validity window on which that use depends. Apply only the fit or loss declared for that evidence reuse; `G(c1)` changes only through a separate A.2.6 scope revision.

#### C.2.2:5.2 - Episteme illustration

**Episteme.** A paper asserts two claims about an algorithm `A`:

* `c2:` “A terminates for all inputs in domain D.” (axiomatic / proof-carrying)
* `c3:` “A achieves ≥ 0.92 F1 on dataset family F under deployment preprocessing P.” (empirical)

`c2` can have strong VA under its axioms with empirical LA inapplicable. To use the proof for an implementation, connect D and the proved algorithm to its actual inputs and execution model. Termination permits a run too long for the intended use.

**Can the recipient recheck `c3`?** Recover which datasets, preprocessing and scoring rule the claim requires and which the evaluator used. Suppose the rule is binary F1 pooled across a fixed set after P. Use §4.3 again. Of *n* items, *a* have a positive reference label, *b* a positive prediction and *x* both. For `a + b > 0`, `F1 = 2x/(a+b)`, so F1 is at least 0.92 exactly when `50x ≥ 23(a+b)`. Try the overlap bounds first. With *a = b = 90* the required count is at least 83. For `a = b = 0` use the prescribed zero-denominator convention or leave that verdict open. A pooled score can conceal a failure on one dataset. If each must meet the target, apply the comparison to each.

**What if preprocessing changes?** Keep the items and reference labels fixed, with *a > 0*. Find the predictions you can still justify. A change to a shared normalization can affect even unedited items. Of the predictions you can keep, let *b₀* be positive and *x₀* true positives. Let *u* and *v* count the items still in question with positive and negative reference labels respectively.

Apply §4.3 at threshold *t* in [0,1]. Start with `s = 2x₀ − t(a+b₀)`. Each further positive prediction adds *2 − t* on a positive item or subtracts *t* on a negative one. A negative prediction adds zero. Hence

`s − tv ≤ 2x − t(a+b) ≤ s + (2 − t)u`.

Pass if the lower bound reaches zero. Fail if the upper bound falls short. Otherwise the verdict remains open. To resolve it, check which changes the shared normalization allows or obtain new predictions (§4.3).

Who chose P and the scoring rule? Who implemented them, who ran the comparison and who used the score? Can the recipient change P and rerun the classifier, or only ask for the old score? To develop a better version, find where earlier work stopped, if known. Trace a misclassification or costly step back through the data and operations. Even after a successful run, try a new input or condition the intended use includes. Which step would it put to the test? Vary a choice you can still change and compare the results under the same scoring rule. If earlier proposals survive, can you also vary a rejected proposal and test the result (C.40 §4.2, C.39.MC §4.4.1)?

For production, check dataset and preprocessing applicability, assess loss on reuse for R and revise G separately if the claim changes. Apply B.3.4 to material shifts and required review or validity windows. An unchanged use with current support needs no new freshness rule.

#### C.2.2:5.3 - Check the exposure throughout the interval (§4.4.A)

A materials-lab claim says:

> `c_lab:` "Adhesive X on Al6061 retains at least 85% of its initial tensile strength throughout exposure at 120–150 °C for up to two hours."

The lab accepts tests from rig `Calib-v3` for one year after testing. How can an engineer use the claim at Plant B?

1. **Restrict the scope** `G_lab` under A.2.6. Assume `|T_actual − T_reported| ≤ 2 °C` throughout operation (C.16). With Al6061 and the same exposure limit, a reported temperature confined to [122,148] °C throughout exposure keeps actual temperatures in range. With readings only at intervals, account for possible excursions between them. For instance, suppose that over any `t` minutes the temperature can rise or fall by at most `vt` °C. If each moment is within `d` minutes of a reading, allow `2 + vd` °C either way from that reading. It then suffices for every reading used for coverage to lie in `[122 + vd, 148 − vd]` °C. Include both ends of the exposure when finding `d`. Without coverage between readings, limit the temperature inference to the times observed. The claim about strength throughout exposure would still lack that premise. A reading of 149 °C could mean 151 °C. Two copies of that reading leave the same possibility. To infer from a reading of 149 °C that the temperature did not exceed 150 °C at that instant, establish that the instrument read low by at most 1 °C (C.16.IR §4.3). For the upper limit at nearby times, upper bounds on the underreading and on the rise from the time of the reading suffice if they sum to at most 1 °C. If they sum to more, check which errors and changes can occur together before concluding that the temperature could exceed 150 °C. Restricting [122,148] °C to [125,145] °C for safety would be a separate ΔG− decision. For intermittent readings keep the coverage check as well.
2. **Judge support.** Which tests used that rig? Are they current and applicable to the material, load and measurement conditions at the plant? The temperature argument establishes coverage. Strength still needs evidence. A fit of `CL=2` describes the reuse relation. State its actual limitation. A numerical change to `R_eff` needs a model for that quantity and loss. Otherwise keep the separate grounds and qualified conclusion.

If reuse depends on a correspondence between local senses of a material term in different semantic contexts, establish the F.9 Bridge between the exact F.17 cells and check its suitability for the proposed use. Keep its semantic loss separate from calibration and from the judgement about the tests. In general, revise each assessment only on its own grounds.

### C.2.2:6 - Bias-Annotation

Informative; non-binding.


* **Ontological and epistemic bias:** High formality is often mistaken for high warrant (“proof therefore true in the world”). Report the applicable assurance lanes and route declared reuse loss into R. A formal proof keeps its conclusion under its axioms; empirical adequacy needs its own support.
* **Pragmatic bias:** Teams may Goodhart R by narrowing scope or selecting easy tests. Explicit scope and its revisions under A.2.6 expose the cases covered by the claim.
* **Governance bias:** Overconfident reuse after a changed scope, scheme, model use, evidence basis, kind, or plane is a recurring failure. This pattern requires the actual relation and its declared loss instead of one generic crossing label.
* **Didactic bias:** A single scalar can hide what kind of warrant exists. Separate lane reporting keeps the kinds of support visible.

### C.2.2:7 - Conformance Checklist

Normative.

| ID                                            | Requirement                                                                                                                                                                                                                 | Purpose                                                                       |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| **CC‑C.2.2‑1 (Triad publication).** | Authors of a KD-CAL location SHALL identify the expression-property assessment F, G, and warrant for one exact claim. A numerical R requires the receiving model; otherwise identify unquantified support and the bounded conclusion. | Keeps warrant attached to its claim without inventing a score. |
| **CC‑C.2.2‑2 (R-only penalty routing).**      | A conforming implementation of KD‑CAL reuse **SHALL** satisfy **INV‑C2.2‑1**.                                                                                                                                                | A loss alone cannot raise warrant. Assess any change of expression or scope separately. |
| **CC‑C.2.2‑3 (Support composition).** | A conforming composition SHALL satisfy DEF‑C2.2‑3: identify support roles and dependencies. Numerical aggregation requires compatible scales and the justified receiving model; otherwise retain a bounded synthesis with separate support and limitations. There is no default min or max. | Prevents both overstated assurance and loss of useful complementary support. |
| **CC‑C.2.2‑4 (Relation visibility for reuse).** | Authors **SHALL** name every scope-translation, kind, plane, notation, source-local, model-use, or evidence-reuse relation traversed by the path and cite the fit or loss rule that affects `R_eff`.                                      | Makes each actual reuse loss auditable without inventing one crossing kind.   |
| **CC‑C.2.2‑5 (Loss model visibility).** | Any numerical reuse loss SHALL identify its receiving quantity, scale, assumptions, derivation or calibration, and the functions and versions used for that loss, including Π where used. | Makes the calculation reproducible and its meaning inspectable. |
| **CC‑C.2.2‑6 (Type before scope).**           | Authors and validators **SHALL** enforce **WFC‑C2.2‑1** for scope composition operations.                                                                                                                                   | Prevents ill-typed scope algebra from creating incoherent reliability claims. |
| **CC‑C.2.2‑7 (Supporting grounds).** | Authors **SHALL** make the grounds for any asserted `R_eff` and their bearing on the claim and use recoverable for the applicable assurance questions in B.3.3. Preserve the currentness conditions required by the use under B.3.4. | Keeps R grounded and its consequential limitations visible. |
| **CC‑C.2.2‑8 (No ordinal arithmetic).** | Validators SHALL reject arithmetic that treats a local ordinal formality summary, CL, or an ordinal R proxy as ratio-scale values. A receiving conversion model must establish meaning, scale, conversion, and assumptions; a penalty table or rescaling alone is insufficient. Formal validity never supplies empirical reliability by itself. | Preserves scale legality and useful formal conclusions. |
| **CC‑C.2.2‑9 (Interpretation conditions declared).** | Authors **SHALL** distinguish design- and run-time assurance and declare `ReferencePlane`, effective scheme, model-use basis and working situation where each changes the claim or use; declare `validationMode` when the selected profile or an applicable rule or agreement calls for it.                               | Makes interpretation auditable without a generic Context identity field.     |
| **CC‑C.2.2‑10 (Dependence and scope).** | Authors SHALL expose actual shared premises, data, assumptions, and biases. Any assumed independence must be justified for the model and use; different path labels do not suffice. Keep distinct scope slices and counterevidence visible; do not fall back to minimum for entangled support. | Prevents double-counting without erasing complementary evidence. |

### C.2.2:8 - Common Anti-Patterns and How to Avoid Them

Informative; non-binding.

| Anti-pattern               | Symptom                                                                                       | Why it fails                                                     | How to avoid / repair                                                                                    |
| -------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| **Unsupported assurance fold** | A mean, minimum, maximum, or weighted sum is reported as confidence without its model | Boundedness and monotonicity do not warrant the input scale or dependency interpretation | Identify support roles and a justified receiving model; otherwise return separate support and a bounded synthesis. |
| **Truth-by-score**         | `R=0.9` is treated as “the claim is true.”                                                    | R is warrant strength, not ontological truth.                    | State the supporting grounds, scope and receiving use; interpret R under its declared warrant meaning.                             |
| **Scope laundering**       | The claim’s applicability grows by wording changes while `G` is unchanged.                    | It silently widens scope, making comparisons meaningless.        | State the changed applicability conditions and preserve the exact old/new scope distinction under A.2.6.                                       |
| **Relation laundering** | A claim or its evidence is reused after a change, and its old warrant is carried forward without establishing its applicability to the receiving use. | It hides the changed value and any relation-specific loss. | Name the actual relation or scope operation and apply its warranted loss, if any. Calculate `R_eff` only under a justified model; otherwise retain separate support and a qualified conclusion. Stop the reuse if a required relation is missing. |
| **DesignRunTag chimera** | Design-time proofs and run-time telemetry are mixed as if they were the same evidence object. | They support different claims under different applicability conditions. | Keep their claims, sources and qualifications distinct; establish any transfer needed by the receiving argument. |
| **Ordinal arithmetic** | Local formality or CL ranks become a probability or loss merely by tagging, tabulating, or rescaling them | Ordered categories are not calibrated ratio quantities | Retain the ordinal meaning; any receiving conversion needs its model, meaning, scale, and assumptions. |
| **Counting support labels** | More reports are treated as independent confirmation, or one weak additional study automatically defeats the whole | Duplicates, shared bias, complementary information, and counterevidence contribute differently | Recover their dependencies and effects on the claim; use neither study count nor a universal min/max fallback. |

### C.2.2:9 - Consequences

Informative; non-binding.

| Benefits                                                                                                     | Trade-offs and mitigations                                                                                                                         |
| ------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Conditional comparability.** Keep F and G explicit and R meanings compatible. Ranking claims also requires a model justifying that comparison. | **No forced score.** Some useful syntheses retain heterogeneous support rather than invent numerical comparability. |
| **Auditability.** Relation-specific reuse loss is visible and localised to R.                                | **Overhead.** Declaring the relations traversed and the evidence links is work; mitigate with templates and reuse of standard lane schemas. |
| **Revisable warrant.** New support or counterevidence can change the bounded conclusion under its model. | **Scalar temptation.** Keep distinct support contributions and their limitations visible behind any numerical result. |

### C.2.2:10 - Rationale

When two reports agree, the grounds can still matter more than the agreement. Two uses of one calibration can share an error. A difference can cancel it while an absolute limit still depends on it (C.16.IR §4.3). Recovering the common term lets the recipient decide which inference to reopen.

Likewise, a minimum can overstate the probability of a conjunction or obscure complementary evidence. Checkability (F) helps inspect the argument. Scope (G) lets a reader find the cases it must cover. Neither supplies the missing premise. Apply any warranted loss to R under the relation that introduced it.

### C.2.2:11 - SoTA-Echoing

Normative.

**SoTA pack use.** When the current warrant relies on a result from a G.2 SoTA Synthesis Pack, cite the relevant ClaimSheet IDs and CorpusLedger entries. Cite a `BridgeMatrix` row only when the current path uses an F.9 cross-local semantic Bridge represented by that row. Directly identified sources and support can suffice where no pack result is used.

| Practice claim                                                                                                      | Source anchor                                                                   | Alignment to this pattern                                                                                                                                                           | Adoption status                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Verification and validation should be distinguished and tied to evidence quality, not rhetoric. | ASME V&V 40-2018 (model credibility assessment; historical anchor). | Keep VA and LA separate and attach warrant to evidence, claim, and use. | **Adapt** this distinction; this source is not a justification for a universal KD-CAL minimum. |
| Trustworthiness depends on intended use, affected risks, operating conditions, and explicit limits.              | NIST AI Risk Management Framework 1.0 (2023).                                             | This pattern makes claim limits explicit through `G` and applies CL penalties only through the relation used by a reuse path.                                               | **Adapt**, because FPF treats declared relation loss as an epistemic penalty, not only as an organisational risk statement. |
| Safety arguments should make claims, evidence, and assumptions explicit and reviewable. | UL 4600 (2020) and related assurance-case practice in autonomous systems. | This pattern treats `R` as an auditable warrant signal whose inputs are explicit evidence items; any reuse names the exact relation traversed and its declared loss. | **Adopt** the claim–evidence–assumption discipline. |
| Empirical results should be accompanied by structured provenance and usage conditions to enable reuse and critique. | “Datasheets for Datasets” (Gebru et al., 2018) and “Model Cards” (Mitchell et al., 2019). | Scope discipline and lane reporting make empirical warrant reusable only when the exact evidence, claim, use, conditions, and any evidence-reuse or dataset relation are explicit; that relation's declared loss routes to `R_eff` only. | **Adopt**, with relation-specific congruence penalties as the reuse control mechanism. |
| Artifact availability, artifact functionality and independent reproduction of computational results are distinct findings. | [ACM SIGSIM PADS 2022 artifact evaluation](https://sigsim.acm.org/conf/pads/2022/blog/artifact-evaluation/); [The Turing Way, Definitions](https://book.the-turing-way.org/reproducible-research/overview/overview-definitions/). | Keep the artifacts, methods and conditions needed for the claimed inspection recoverable. Reconsider warrant when changed access, repeatability or currentness can alter the receiving use; numerical decay needs its applicable model. | **Adapt** independent checking and reuse conditions while keeping availability, repeatability and currentness distinct. |
| Strong inference needs evidence that discriminates against live rival explanations. | Mayo (2018) on severity in statistical inference (historical anchor). | Keep the limitation or rival explanation that a test addresses visible. | **Adapt** the methodological concern, not an asserted derivation of minimum or any universal R formula. |
| What survives loss of pairing? | [Dobra et al., Eq. 2.1](https://www.stat.cmu.edu/~arinaldo/papers/IMA_final.pdf#page=8), [Tabri (2026), §1](https://arxiv.org/pdf/2611.03075v2#page=1). | §4.3 gives the range for a lot. Check for restrictions in partial records before claiming sharpness. | **Adopt** the fixed-margin bounds. §5.2 applies them to [binary F1](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html). |
| How many units met a threshold across several tests? | [Rüger’s bound in Ramachandra (2021), Theorem 9](https://www.arjunramachandra.com/_files/ugd/fca0b4_83f077f73bcb4773a187b76459bc4cac.pdf#page=82). | The bound concerns event probabilities given their marginals. | **Adapt** to integer counts. §4.3.1 constructs the arrangements and separately derives the cost of naming a qualifying unit. |

The current methodological comparison is [Gutierrez, Glymour and Davey Smith, *Evidence triangulation in health research* (2025)](https://link.springer.com/article/10.1007/s10654-024-01194-6): compare target questions, design assumptions and possible shared biases; use qualitative synthesis where quantitative combination is unwarranted. **Adapt** those distinctions for heterogeneous support. The paper supplies neither a universal R scale nor a requirement to commission another study for every useful conclusion.

### C.2.2:12 - Relations

**Builds on:**

- C.2 (KD-CAL overview).
- A.2.6 (claim scope and scope revision).
- C.2.3 (Formality F).
- B.3 and B.3.3/B.3.4 (assurance, evidence lanes, and refresh).
- B.1.3 (Γ-fold patterns).
- C.3.3 (cross-kind use).
- G.6 (EvidenceGraph PathId discipline).
- A.6.3.RT.OE/A.6.3.RT (expression construction and scheme changes).
- C.29 (an unresolved question about choosing, transferring or relying on a mathematical representation).
- A.1.1 (selected model-use structure).
- A.10 for source-to-use and bounded-reliance accounts when they must remain replayable.
- B.3 when a named assurance claim is being judged.

F.9 is used only for an actual semantic correspondence between distinct local meanings. Reference-scheme or reference-plane changes keep their own rules.

**Coordinates with:** C.16 for measurement claims, E.14 for working-model assertions, F.17 for optional local-meaning addresses, and E.18/E.17/A.21 when the work involves their transfer, publication, or gate objects. G.2 supplies relevant source-pack entries; G.7 remains the conditional calibration path for its declared cross-Tradition/F.9 Bridge use, not a universal calibration owner.

**Used by:** C.3.3 for cross-kind reuse discipline, guard macros in C.3.A, C.21 §4.1 for the number of teams meeting a replication requirement (§4.3.1 here), and acceptance or gating logic that consumes `R_eff` while preserving `F` and `G`.

**Clarifies:** the KD-CAL meaning of reliability implicit in C.2:4.1 and the relation-specific reuse claims referenced across B.3 and C.3; it does not create a universal transport relation.

### C.2.2:End
