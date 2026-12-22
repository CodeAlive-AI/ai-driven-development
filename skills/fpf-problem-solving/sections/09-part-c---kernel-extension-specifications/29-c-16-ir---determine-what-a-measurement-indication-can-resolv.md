## C.16.IR - Determine What a Measurement Indication Can Resolve

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.IR:1 - Problem frame

Use this pattern when an available measurement relation leaves open what can be inferred from an indication. A loaded voltmeter reading can fit several source voltages. A saturated sensor can establish that a quantity exceeds one threshold while leaving a higher threshold unresolved. A stored counter remainder can correspond to several event counts.

**First useful move.** Try to construct two cases that fit the same indication and stated conditions but give different answers to the receiving question. If an ideal instrument reports the square of a signed displacement, a reading of 9 square metres fits both +3 and -3 metres. It determines the magnitude but leaves the direction unresolved. Restricting displacement to nonnegative values would resolve that difference only when the subject conditions support the restriction.

The Method determines what the indication resolves under the available relation, domain and uncertainty assumptions. Its result can be a value, a compatible range, a settled comparison, two remaining alternatives or an incompatibility among the premises. C.16 supplies the subject, Characteristic, Scale, performed measurement and result meanings. C.16.MR constructs a missing measurement relation.

The examples require elementary equations, inequalities and integer remainders. More difficult relations can require subject-specific inverse methods, probability models or validated numerical computation.

Apply an already suitable conversion or analysis function directly when it supplies the answer with adequate uncertainty. Use this construction when ambiguity, omitted influences or the meaning of a computed range can change that answer.

### C.16.IR:2 - Problem

A measurement relation can predict the indication without allowing the sought value to be uniquely recovered. Several quantities may jointly affect the same reading; a conversion can erase distinctions through clipping, averaging, squaring or wrapping. An algorithm can return one solution while other compatible solutions remain.

The receiving question also matters. An interval may settle an operating threshold even when a point value is unavailable. Conversely, precise arithmetic on one arbitrarily selected solution can hide a decision-changing ambiguity.

The problem is to recover the alternatives allowed by the indication and its conditions, then determine which differences matter to the intended use. This requires keeping the observation, model assumptions, computed approximations and supported conclusion distinguishable throughout the calculation.

### C.16.IR:3 - Forces

| Force | Tension |
| --- | --- |
| Convenient answer and remaining alternatives | One number is easy to use; several values may fit the same reading. |
| Target and influential quantities | Full parameter recovery can be costly; the sought quantity may already be determined. |
| Exact data and uncertain data | An ideal relation may have one solution while the error range permits many. |
| Complete computation and sufficient conclusion | Describing the entire compatible set can be expensive; a bound can answer the working question. |
| Additional observation and changed subject | A second reading can distinguish alternatives only under the relations that connect the two measurement situations. |
| Calculation and model revision | Inconsistent premises require diagnosis; forcing a numerical answer can conceal the conflict. |

### C.16.IR:4 - Solution

Construct the cases compatible with the indication and relevant conditions. Obtain the sought values represented by those cases, retaining the distinction between feasible cases and bounds that contain all solutions. Use that result to answer the question.

#### C.16.IR:4.1 - Fix the sought distinction and available relation

State the quantity or property being sought, its subject and conditions, and the question that depends on it. Distinguish the state before measurement, the state during interaction and the reported indication when they differ. For the voltmeter case in :5.1, the target is open-circuit source voltage, while the reading is the voltage with the instrument connected.

Recover the relation used to interpret the indication, including the domain of each unknown, relevant calibration, influences and error assumptions. Keep a known input as known and an unknown influence as a variable. Derive a missing contribution with C.16.MR before treating it as part of the available relation.

A domain restriction needs its subject meaning. Positive length, a known rotation range and a passive resistance bound can exclude mathematical solutions when those conditions hold. An inconvenient branch is a reason to inspect the model, not a reason to drop that branch.

State whether the receiving question needs a point value, an interval, a threshold decision or a comparison. This selects which remaining differences matter.

#### C.16.IR:4.2 - Construct the jointly compatible cases

Substitute the indication into the relation. Include the domains, calibration and error conditions. For multiple readings identify what is shared, what can change and what constrains the change.

**Was that the original state?** [Work back](28-c-16-mr---construct-a-measurement-relation.md#c16mr42---follow-the-production-of-the-indication) through the observation and the change to the subject. Which states could have yielded this indication? Which earlier states could have led to those? Carry shared unknowns through both steps. If a calibration already relates this reading to the original state, use it directly.

For example, weighing a dry residue can settle a question about the wet sample. Suppose the only change was loss of water. Then the original mass was at least the dry mass. If the recovered water accounts for the entire loss, add its mass back. If only the residue survives, two initial water contents could leave it in the same state. Even a perfect new weighing of that residue cannot distinguish them. A replacement sample needs its own relation to the original.

With bounded error, include the unknown error in its stated range. If a relation gives an ideal indication f(x,z), x is the sought value, z contains influential unknowns and r is the reported reading, a common model is:

`r = f(x,z) + e, with e in the supplied error range.`

Use that equation only when additive error describes the indication convention. An error before clipping, an error after clipping and a missed event can require different relations.

A mathematical expression for the compatible sought values is:

`S(r) = {x : there exist admitted z and e for which r = f(x,z) + e}.`

An implicit relation can be used in the same way without converting it to a single-valued function. Retain dependencies among unknowns: independently combining their separate ranges can introduce cases excluded by their joint relation.

A probability model supplies a different additional contribution. Values inside a bounded-error range have no assigned likelihood merely from membership in that range. A confidence interval or posterior distribution requires its corresponding statistical method and assumptions.

#### C.16.IR:4.3 - Obtain values or bounds without losing alternatives

Try elimination, a direct bound or a small finite calculation. Estimate the work before enumerating cases (§5.3). For a harder numerical formulation see C.29.2.

During elimination, preserve the conditions of each operation. Dividing by an unknown expression can discard its zero case. Squaring an equation can admit additional roots. Test the retained cases in the original relation and domains. Finding one root establishes a possible case; uniqueness requires an argument covering the admitted domain or a sufficient justified restriction.

**Which errors still matter?** After substituting the readings, collect all terms from the same unknown influence before bounding the result. For an affine expression `y = y₀ + Σ cᵢ eᵢ` with `|eᵢ| ≤ Bᵢ`, the deviation from `y₀` is at most `Σ |cᵢ| Bᵢ`. A zero coefficient removes that influence. If all combinations are possible, choosing each error at its limit with the sign of its coefficient reaches the upper endpoint. Reversing all signs reaches the lower. Otherwise these may be outer bounds. A common calibration certificate alone leaves open which errors had the same value.

For example, take the pump in C.2.P §4.1.3. The outlet and inlet gauges read 4 and 2 bar at one operating point. Suppose each shows true pressure plus a stable offset within ±1 bar. In bar, the true rise is `2 − (e_out − e_in)`. A common offset cancels and leaves a rise of 2. With separate offsets and all combinations possible, the rise can be 0 to 4. For a rise below 3 the planner schedules inspection. So the planner needs only to know whether `e_out − e_in > −1`. Apply the same pressure to both gauges while the offsets hold. Subtract the inlet gauge reading from the outlet gauge reading. This gives the offset difference even if you do not know the applied pressure. Later drift could defeat this recovery.

Return to the quantity needed. Other influences may stay unknown when every compatible case gives the same answer. In §5.1 two zero readings settle the voltage while leaving internal resistance open.

**If a full solution costs too much**, distinguish a feasible case satisfying all conditions from an outer bound containing every solution. Two feasible cases can prove ambiguity. A bound entirely on one side of a threshold can settle it. A bound straddling it may just leave the calculation unfinished. For example, if x ≥ 0 and x² = 9, the bound 0 ≤ x ≤ 4 straddles 2 but only x = 3 fits.

Use a validated enclosure method when the conclusion depends on retaining every solution through numerical calculation. Ordinary sampling can discover a counterexample but can miss another branch. When computation has not established existence, completeness or a needed bound, retain that limitation in the answer instead of interpreting solver termination as the missing result.

#### C.16.IR:4.4 - Test what is resolved for the receiving question

For a point value, do all compatible cases agree? For a threshold, test the condition throughout that set or a sufficient outer bound. First establish that a case exists. To show ambiguity exhibit two feasible cases with the same readings and different answers. A bound crossing the threshold alone leaves that open.

An empty set signals a conflict among readings, model and domain. A failed search can leave consistency open. Check recording, uncertainty and a possible change of subject. After a change of readings, uncertainty, calibration or domain, recover the feasible set. If it is a nonempty subset of the earlier set, the old bounds on the same quantity still hold. Justify them separately for any additional cases. Recalculate when the verdict or requested range needs it. Sensitivity within one branch and ambiguity between branches can require different remedies.

**Can we separate a change of rate from a change of mix?** Ask what the new rates would have produced at the old mix, or price the new mix at the old rates. The choice depends on [whose costs, contributions or savings you are trying to explain](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference119---did-the-work-change-or-did-different-work-come-to-count). In either order the quantity to recover is an **intermediate total** `H`. More generally, take totals `A` and `B` and apply just the first change of interest to A on a comparable basis. Then

`B − A = (H − A) + (B − H)`.

With both totals fixed, shifting H adds exactly as much to one part as it takes from the other. So the split is identifiable exactly when H is. In a longer chain recover each intermediate total from the start and the preceding differences. If a stage has no defensible meaning, combine stages or leave that split open. A causal interpretation requires separate evidence.

**Which records would suffice?** For a weighted sum H try moving an amount `d` within a reported group from weight `a` to weight `b`. H changes by `d(b − a)`. Equal weights let you use just the group total. If this transfer can occur by itself, unequal weights require a distinction for exact recovery. With restrictions compare feasible reallocations.

##### C.16.IR:4.4.1 - Which counts can we pool and still compare rates?

What would the success rate be at a different mix? Each observation succeeds or fails once, the kinds partition them and their sizes `nᵢ > 0` are known. Check the reported total against those sizes. With target shares `wᵢ ≥ 0` summing to one and counts of successes `sᵢ`, the rate is `Σ wᵢ sᵢ/nᵢ`. Thus each success has weight `wᵢ/nᵢ` in §4.4.

**With just a total**, fill the lowest weights first for a lower bound, highest first for an upper bound. Any move to a cheaper open place lowers the sum. With unrestricted outcomes both extremes are attainable, so opposite verdicts leave a threshold open. One lower bound above the other's upper bound establishes a higher rate. This is necessary too if those extremes can coexist. Restrictions may exclude an extreme (§4.2).

**Which counters should we keep?** Before observing outcomes, allow all binary assignments and count each observation once in one group. Imagine a borderline pass. Could exchanging one success and one failure tip the verdict? That is how [voting theory distinguishes the influence of two voters](https://arxiv.org/pdf/1411.0944#page=3). Apply the exchange to the comparisons you promise. Pool two observations exactly when no assignment of the remaining outcomes lets a swap change any required answer.

* If swaps AB and BC are harmless, so is AB, BC, AB, which swaps A and C. Swaps within each resulting group connect all allocations with its count. To recover the answers, place its successes anywhere inside it. A harmful swap within a counter would be invisible. So these are the coarsest groups.
* For exact rates compare the [weights](../../dpfs/foundational-thinking-dpf-suite/math/24-math-11---construct-an-invariant-from-transformation-rules.md#math1143---derive-and-solve-the-preservation-equations) at every required mix. If all mixes matter, count each kind separately.
* For a threshold verdict of at least `T`, separate weights `a < b` exactly when the other successes can contribute `T − b ≤ s < T − a`. Adding `b` reaches the threshold where `a` falls short.

**Which pairs need testing?** For one threshold, sort contributions. Only test neighbours. With all other outcomes fixed, put one success among three ordered contributions. If exchanging the extremes never matters, the middle placement gives the same verdict. So too for one failure among the three. Thus interchangeable observations form consecutive groups. For several thresholds or mixes sort separately for each comparison. Keep observations together only if they are interchangeable in all of them.

**Can we afford the calculation?** Constant verdicts require no count. For positive integer threshold `T` and nonnegative integer contributions in exact common units, keep a row of `T` bits, initially marking only zero. For each observation outside the pair, shift a copy by its contribution and merge the marks, discarding sums at least `T`. A mark means that some subset so far gives that sum. Is any mark in the interval above? The work per pair is at most the number of observations times `T` bit positions. Scaling fractions exactly can make `T` enormous. If so, use the grouping for exact rates. It can keep extra counters.

**Two populations, both rates at both mixes.** Let `pᵢ` and `qᵢ` be the observed fractions of each kind in the respective populations, all positive. Then a success in the first population of size `N` has weight `(qᵢ/pᵢ)/N` at the second mix. The reverse uses reciprocal ratios. Thus pool equal ratios and keep one count per pool per population. The same counts serve every mixture of these mixes.

With [overlapping counters](59-c-29-1---mathematical-result-transfer.md#c291441---which-groups-should-we-count-to-test-a-later-threshold), unchanged totals can require several exchanges together. For a missing kind with positive target share seek other evidence or bound the missing contribution. To predict a rate at a new load or with other people, justify the transfer separately.

#### C.16.IR:4.5 - Choose the useful return

Return the value, range or comparison with the conditions that support it. Stop when it is sufficient for the intended use. A lower bound can be more useful than an unnecessarily precise estimate.

[What could disappear while we calculate](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution)? In §4.2 we might need to retain the water now. If a bound is inconclusive, try tightening it. If two answers fit, that may settle the question of identifiability. For a more definite answer, look for an observation that would separate them. In §5.3 both counters had to cover the same events. Use C.11.DUA to weigh the gain against the work. Consider acting under uncertainty or leaving the question open. B.5.MPC.R connects physical, mathematical and computational revisions.

### C.16.IR:5 - Archetypal Grounding

#### C.16.IR:5.1 - One source, two loads and an unidentified influence

Was the open-circuit voltage E at most 8 V? For E ≥ 0, finite internal resistance Rs ≥ 0 and meter resistance Rm > 0 the [ideal model](28-c-16-mr---construct-a-measurement-relation.md#c16mr51---recover-an-open-circuit-voltage-from-a-loaded-indication) gives V = E·Rm/(Rs + Rm). A reading of 5 V at 1 MΩ gives E = 5 V·(1 + Rs/(1 MΩ)). Thus E ≥ 5 V. Both 5 V at Rs = 0 and 10 V at Rs = 1 MΩ fit.

**Change the load.** Repeating an ideal reading adds nothing if conditions stay fixed. Increasing meter resistance raises a positive reading when Rs > 0 and leaves it unchanged when Rs = 0. At 3 MΩ suppose we read 7.5 V. If E and Rs stayed fixed,

    V1*(1 + Rs/R1) = V2*(1 + Rs/R2)
    Rs = (V2 - V1)/(V1/R1 - V2/R2)   for a nonzero denominator.

This gives Rs = 1 MΩ and E = 10 V, ruling out E ≤ 8 V. Substitution returns both readings. If the denominator vanishes, return to the original equations. For two zero readings E = 0 and any allowed Rs fits.

**Can we still answer about the first moment if E changed?** Keep only Rs fixed. Write r for Rs in MΩ. In volts the two equations give E₁ = 5 + 5r and E₂ = 7.5 + 2.5r. Subtract. The drop d = E₁ − E₂, in volts, is −2.5 + 2.5r. Eliminating r gives

    E₁ = 10 V + 2d.

If the voltage could only fall or stay level, E₁ ≥ 10 V still settles the question. If it could rise by 1 V, r = 0.6 gives 8 and 9 V. With no change, r = 1 gives 10 V twice. Both fit the indications but give opposite answers. With changing Rs the elimination itself needs revision.

#### C.16.IR:5.2 - A saturated reading can settle one threshold

An ideal instrument reports r = min(y,10), where y ≥ 0 is a quantity expressed on the instrument's stated scale. For r = 10, every y ≥ 10 is compatible.

If the working question is y ≥ 8, the reading settles it. If the question is y ≥ 12, y = 10 and y = 13 are compatible cases with different answers. Reporting y = 10 as the determined quantity would lose that distinction.

Now suppose the reported reading follows `r = min(y,10) + e`, with -0.2 ≤ e ≤ 0.2. This error is applied after the clipping operation. For the same r = 10, the ideal clipped value can lie from 9.8 to 10. The compatible set becomes y ≥ 9.8: y = 9.8 with e = 0.2 is a feasible endpoint, and every y ≥ 10 fits with e = 0.

The reading still settles y ≥ 8. It no longer settles y ≥ 10, since y = 9.8 and y = 10 are both compatible. This is a bound-based result; no probability was assigned to the error. Repeated readings do not narrow that bound merely by being repeated. A narrower result needs a relation that supports the reduction, such as a justified stochastic error model or a smaller error bound.

#### C.16.IR:5.3 - Combining counter remainders

A counter starting at zero advances once per event, without misses or resets. It records N modulo 16. A reading of 5 with 0 ≤ N < 100 gives N = 5 + 16k for integers k from 0 to 5. Thus N < 90, but 21 and 37 give different answers to N < 30.

A second counter starting at zero over **the same events** reports 4 modulo 17. Since 16 is one less than 17, we need 5 − k to leave remainder 4. Hence k = 1 + 17j and N = 21 + 272j for integral j. Only 21 fits. With N < 300, 293 fits too. A counter installed later needs a relation between its own interval and the earlier one.

### C.16.IR:6 - Bias-Annotation

The cases use supplied, simple relations. Real inverse problems may be high-dimensional, unstable or sensitive to uncertain model structure. Establishing complete bounds can then require considerably more work than exhibiting one ambiguity.

The set-based branch treats uncertainty as admitted possibilities. Statistical inference and decisions under risk can distinguish those possibilities by likelihood, loss or preference when their own assumptions are supplied. Use the result form appropriate to the question; a demand for uniqueness can make an already useful measurement appear inadequate.

### C.16.IR:7 - Conformance Checklist

- **CC-C16.IR-1 - Receiving distinction.** The target property, subject conditions and required conclusion are stated.
- **CC-C16.IR-2 - Joint premises.** Readings, domains, influences, errors and shared-value assumptions enter the available relation with their meanings preserved.
- **CC-C16.IR-3 - Inverse operations.** Elimination or numerical calculation retains the needed branches and tests candidates in the original relations.
- **CC-C16.IR-4 - Result strength.** Feasible cases, outer bounds, proved emptiness and incomplete computation have distinct interpretations.
- **CC-C16.IR-5 - Supported answer.** Uniqueness or a threshold answer follows across the compatible cases; claimed ambiguity has feasible witnesses with different answers.
- **CC-C16.IR-6 - Uncertainty meaning.** A range, confidence statement or probability distribution keeps the assumptions that justify that form.
- **CC-C16.IR-7 - Useful return.** Give the supported result. If the reading leaves the requested answer open, identify the unresolved distinction, what could separate the alternatives if known and any limit on obtaining it.

### C.16.IR:8 - Common Anti-Patterns and How to Avoid Them

| Failure in the worked situation | Consequence | Repair |
| --- | --- | --- |
| Use the displayed number as the sought value | Loading or clipping changes the answer. | Interpret the reading through the available relation and target conditions. |
| Select one root and discard the rest | A sign or other consequential branch disappears. | Test the admitted domain and retain every branch relevant to the conclusion. |
| Demand every parameter's unique value | Work continues after the requested quantity is determined. | Test agreement on the sought value, as in the zero-voltage case. |
| Treat a wide computational enclosure as realized ambiguity | Approximation slack is mistaken for attainable alternatives. | Construct feasible witnesses or report the unresolved computation. |
| Combine readings without their shared-subject condition | An apparent extra equation relates different unknowns. | Recover the time, initialization and subject correspondence before intersection. |
| Convert repeated readings into a narrower bound by counting them | A common bias or unrestricted bounded error survives repetition. | Supply the error relation that justifies the proposed reduction. |

### C.16.IR:9 - Consequences

The practitioner can identify what information the measurement supplies for a question. A useful bound can end inquiry; an explicit pair of alternatives can direct a better observation or a model repair.

The cost grows with the relation and the conclusion claimed. A single ambiguity witness can be cheap, while excluding every alternative may require a global argument or specialized computation. The Method retains that difference so the amount of work follows the receiving use.

### C.16.IR:10 - Architectural Rationale

Indication production and interpretation have different directions. A procedure can map many subject conditions to the same output. Interpreting that output therefore asks which of those conditions remain possible and which distinctions the receiving question needs.

This explains the separate contribution from C.16.MR. A measurement relation can already be available while its inverse use is unresolved. Constructing compatible cases makes that relation usable without requiring a new model or an estimate for every parameter.

The same reasoning connects physical measurement, mathematical inverse relations and computational information loss. Their subject premises differ. A source's loading law, an instrument's clipping order and a counter's event semantics supply the cases to which the common reasoning applies.

### C.16.IR:11 - SoTA-Echoing

**Practice question.** What does an indication determine when an available relation has influential unknowns, lost distinctions or consequential input uncertainty?

Prefer an adequate calibration or estimate with uncertainty. Otherwise use compatible cases or bounds. In §5.1 a 5 V reading gives the open-circuit voltage for one source and hides 10 V for the other. Even for changing voltage a bound on the change can suffice. In §5.2 a measurement settles a threshold question while the exact value remains open.

**Measurement-model contribution.** [JCGM GUM-6:2020, §11.4 and §§13.5–13.6](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf) distinguishes calibration and analysis functions, permits directly estimating an analysis function, and retains implicit measurement models under a stated local-uniqueness assumption. **Adapt** that direction distinction in :4.1–4.3. When uniqueness is unavailable, :4.4 returns the alternatives needed by the question. The document supplies quantitative measurement-model practice.

**Computational contribution.** [Affine arithmetic](https://www.ic.unicamp.br/~stolfi/EXPORT/projects/affine-arith/Welcome.html) keeps one variable per source of uncertainty through linear operations. **Adopt** that representation in §4.3 for bounded errors. [JCGM 100:2008 §5.2.4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?version=1.7#page=34) identifies common influences in uncertainty propagation. The endpoint argument here needs bounds on possible values. Standard uncertainties alone supply no such bounds.

**Adopt** the solution-preserving filters described in [IBEX 2.9, Contractors, Introduction and Forward-Backward](https://ibex-team.github.io/ibex-lib/contractor.html), for the bounded numerical branch. Surviving domains may include infeasible points. The examples need only elimination or finite enumeration.

Recover states that jointly fit the indications and ask which give different answers. Keep shared influences together in the calculation. A bound may settle a threshold even where the calibration cannot be inverted uniquely. Use a simpler analysis where adequate. Reopen for missed branches or changed relations. The cases use stipulated conditions. Specialist methods supply any further statistical or decision guarantees.

### C.16.IR:12 - Relations

- **C.16** supplies measurement subject, Characteristic, Scale, model, actual work, uncertainty and obtained-result meanings.
- **C.16.MR** constructs a missing or unsuitable measurement relation.
- **C.29.1** examines the correspondence and preserved distinctions when mathematical representation itself is in question.
- **C.29.2** constructs a needed computational formulation and its accuracy conditions.
- **A.3.3.PI** retains information for a future question under a dynamics account; the present Method interprets an available indication.
- **B.5.MPC.R** coordinates a needed revision across physical, mathematical and computational contributions.
- **C.11.DUA** compares the useful effect and effort of obtaining additional information.

### C.16.IR:End
