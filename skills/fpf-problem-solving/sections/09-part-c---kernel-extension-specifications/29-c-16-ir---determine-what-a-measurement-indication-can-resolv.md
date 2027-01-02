## C.16.IR - Determine What a Measurement Indication Can Resolve

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.IR:1 - Problem frame

Use this pattern when an available measurement relation leaves open what you can infer from an indication, a report or the absence of a report. A loaded voltmeter reading can fit several source voltages. A saturated sensor can establish that a quantity exceeds one threshold while leaving a higher threshold unresolved. A stored counter remainder can correspond to several event counts.

**First useful move.** Start with the evidence available when you need the answer. If you have only a summary or no report, which observations, omissions and delivery outcomes could explain that (§4.2)? Work back through the procedure to a value of the property that fits the evidence. Try changing the value enough to affect the requested answer. Could an unknown offset, the response of the instrument or a change during the measurement still leave you the same evidence? Test both cases against the measurement model and what you know about the subject and procedure. If you are checking a limit, keep possible violations in the comparison. On what independent grounds could you exclude either case (§§4.1, 5.4)?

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

*Whose property, when? What had to happen for us to get this reading? What else could have happened? Which unknowns had to stay the same? What can I already settle, what can I act on and what will I lose if I wait?*

Construct the cases compatible with the indication and relevant conditions. Obtain the sought values represented by those cases, retaining the distinction between feasible cases and bounds that contain all solutions. Use that result to answer the question.

#### C.16.IR:4.1 - Fix the sought distinction and available relation

State the quantity or property being sought, its subject and conditions, and the question that depends on it. Distinguish the state before measurement, the state during interaction and the reported indication when they differ. When the observation can alter the subject, what connects the observed state to the one in question (§5.1)?

Recover the relation used to interpret the indication, including the domain of each unknown, relevant calibration, influences and error assumptions. Keep a known input as known and an unknown influence as a variable. Derive a missing contribution with C.16.MR before treating it as part of the available relation.

Apply a domain restriction only where you can justify it for the subject under the stated conditions. If a mathematical solution falls outside the range, name the condition it violates. If a branch merely looks implausible, inspect the model and the evidence for that restriction (§5.4).

**Which limits may we use to rule out values?** Suppose we have to find out whether the quantity exceeds an agreed maximum. Take the maximum out of the assumptions about the object. Could a higher value have produced the same indication? If so, the reading alone gives no guarantee of conformity. A restriction established independently, such as a limit on what the source can supply, can rule that value out. Trace the grounds for the restriction back to how this source was operating at the time.

The instrument’s measuring interval tells us where we can rely on its stated performance under the specified operating conditions. Could the input have been outside that interval? A mathematical solution there can call the use of the relation into question without being physically impossible. Look for independent evidence of the range or a relation covering the other possibilities, including any saturated response. Until then give the conclusion for the range you can justify and say what remains open.

State whether the receiving question needs a point value, an interval, a threshold verdict, a comparison or a command that will work. Include any evidence or explanation the recipient needs. This selects which remaining differences matter.

#### C.16.IR:4.2 - Construct the jointly compatible cases

What reached you? If a report combines or selects readings, first recover which [samples and reporting decisions](28-c-16-mr---construct-a-measurement-relation.md#c16mr42---follow-the-production-of-the-indication) could have produced it. Keep their links to the source and occasion. With no message by the deadline, which possibilities would have led to a report you would have received and recognised by then? Rule those out. Keep any remaining possibility, including a missed observation or failed delivery. Substitute each compatible set of indications into the measurement relation. Include the domains, calibration and error conditions. For multiple readings identify what is shared, what can change and what constrains the change.

**Was that the original state?** [Work back](28-c-16-mr---construct-a-measurement-relation.md#c16mr42---follow-the-production-of-the-indication) through the observation and the change to the subject. Which states could have yielded this indication? Which earlier states could have led to those? Carry shared unknowns through both steps. If a calibration already relates this reading to the original state, use it directly.

**What has the procedure removed?** Where an additive quantity can only have decreased, the remainder gives a lower bound on the original. Recover the loss or bound it and add it back under the same balance. If two starts can leave the same remainder and all other traces available to you agree, observing just that remainder more precisely cannot distinguish the starts. A replacement sample needs its own relation to the original (§5.4).

With bounded error, include the unknown error in its stated range. If a relation gives an ideal indication f(x,z), x is the sought value, z contains influential unknowns and r is the reported reading, a common model is:

`r = f(x,z) + e, with e in the supplied error range.`

Use that equation only when additive error describes the indication convention. An error before clipping, an error after clipping and a missed event can require different relations.

A mathematical expression for the compatible sought values is:

`S(r) = {x : there exist admitted z and e for which r = f(x,z) + e}.`

An implicit relation can be used in the same way without converting it to a single-valued function. Retain dependencies among unknowns: independently combining their separate ranges can introduce cases excluded by their joint relation.

A probability model supplies a different additional contribution. Values inside a bounded-error range have no assigned likelihood merely from membership in that range. A confidence interval or posterior distribution requires its corresponding statistical method and assumptions.

#### C.16.IR:4.3 - Obtain values or bounds without losing alternatives

For a threshold, try bounding the quantity first. For a value, eliminate shared unknowns where possible. With a finite range of distinct alternatives, estimate the work of considering all of them. A single repeating count can admit many totals ([C.16.MR §4.4](28-c-16-mr---construct-a-measurement-relation.md#c16mr44---compose-the-relation-and-obtain-a-first-result)). For several such counters with known starts observing the same events, generate candidates from the longest period and check the other readings. If none fit in the complete range, the assumptions and readings conflict. Once one count fits, use the periods to recover the rest. Every other solution differs by a multiple of each period, and adding any common multiple preserves every reading. Thus the least common multiple gives the spacing before imposing the range (§5.3). For a harder numerical formulation see C.29.2.

During elimination, preserve the conditions of each operation. Dividing by an unknown expression can discard its zero case. Squaring an equation can admit additional roots. Test the retained cases in the original relation and domains. Finding one root establishes a possible case; uniqueness requires an argument covering the admitted domain or a sufficient justified restriction.

**Which errors still matter?** After substituting the readings, collect all terms from the same unknown influence before bounding the result. For an affine expression `y = y₀ + Σ cᵢ eᵢ` with `|eᵢ| ≤ Bᵢ`, the deviation from `y₀` is at most `Σ |cᵢ| Bᵢ`. A zero coefficient removes that influence. If all combinations are possible, choosing each error at its limit with the sign of its coefficient reaches the upper endpoint. Reversing all signs reaches the lower. Otherwise these may be outer bounds. A common calibration certificate alone leaves open which errors had the same value.

**Can we measure just the correction we need?** Express the error in the requested result as a combination of unknowns. Look for an input on which the true result is known and the same combination still enters additively. For a difference, try giving both instruments a common input. Subtract the known result from the indicated one to recover the error, then subtract that error from the original result. Check its stability across the two occasions.

**How accurately must we recover a difference?** Let the indicated difference be `d` and the combined additive error be `e`. For a true difference below `T`, we need `d − e < T`, or equivalently `e > d − T`. An observation that settles this comparison suffices even if it cannot determine either offset. Check the strictness at the boundary (§5.4).

Return to the quantity needed. Other influences may stay unknown when every compatible case gives the same answer (§5.1).

**If a full solution costs too much**, distinguish a feasible case satisfying all conditions from an outer bound containing every solution. Two feasible cases can prove ambiguity. Once feasibility is established, a bound entirely on one side of a threshold can settle it. A bound straddling it may just leave the calculation unfinished. Try to obtain a feasible value on each side or to exclude one side using the original relation (§5.4).

Use a validated enclosure method when the conclusion depends on retaining every solution through numerical calculation. Ordinary sampling can discover a counterexample but can miss another branch. When computation has not established existence, completeness or a needed bound, retain that limitation in the answer instead of interpreting solver termination as the missing result.

#### C.16.IR:4.4 - Test what is resolved for the receiving question

For a point value, is it defined and the same in every compatible case? For a threshold, test the condition throughout that set or a sufficient outer bound. First establish that a case exists. To show ambiguity exhibit two feasible cases with the same readings and different answers. A bound crossing the threshold alone leaves that open. A particular reading can settle the question even if another possible reading would leave it open. Before changing the procedure, [check what you could promise for every reading](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution). If one more original result could reverse the verdict, could changing just that item make the two histories look alike afterwards? Which difference could we still observe now?

**What measured values would justify acceptance?** Suppose the property must be at most `T`, the corrected measured value is `m` and we have a justified absolute error bound `e` for this use. Start with a compatible case. Even the upper bound `m + e` is within tolerance when `m ≤ T − e`. This gives a sufficient test for guaranteeing conformity. Is it the most permissive one? If every attainable `m` above that cut can come from a value above `T`, adding any such `m` would admit a violation. Otherwise use the tighter information where it applies.

If `m − e > T`, even the lower bound exceeds the maximum. Between these decisions, does the corrected value leave both outcomes possible? If every value from `m − e` through `m + e` is compatible, then for `T − e < m ≤ T + e` the lower endpoint qualifies and the upper one fails. If other evidence restricts the range, return to §4.3. A refusal under a conservative rule can leave conformity open. A standard uncertainty alone gives neither of these guarantees. For a decision under an agreed rule allowing some risk, apply that rule to the measurement result. To report what the property actually was, return to the evidence for its value.

An empty set signals a conflict among readings, model and domain. A failed search can leave consistency open. Check recording, uncertainty and a possible change of subject. After a change of readings, uncertainty, calibration or domain, recover the feasible set. If it is a nonempty subset of the earlier set, the old bounds on the same quantity still hold. Justify them separately for any additional cases. Recalculate when the verdict or requested range needs it. Sensitivity within one branch and ambiguity between branches can require different remedies.

**Can we separate a change of rate from a change of mix?** Ask what the new rates would have produced at the old mix, or price the new mix at the old rates. The choice depends on [whose costs, contributions or savings you are trying to explain](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference119---did-the-work-change-or-did-different-work-come-to-count). In either order the quantity to recover is an **intermediate total** `H`. More generally, take totals `A` and `B` and apply just the first change of interest to A on a comparable basis. Then

`B − A = (H − A) + (B − H)`.

With both totals fixed, shifting H adds exactly as much to one part as it takes from the other. So the split is identifiable exactly when H is. In a longer chain recover each intermediate total from the start and the preceding differences. If a stage has no defensible meaning, combine stages or leave that split open. A causal interpretation requires separate evidence.

**Which records would suffice?** For a weighted sum H try moving an amount `d` within a reported group from weight `a` to weight `b`. H changes by `d(b − a)`. Equal weights let you use just the group total. If this transfer can occur by itself, unequal weights require a distinction for exact recovery. With restrictions compare feasible reallocations.

##### C.16.IR:4.4.1 - Which counts can we pool and still compare rates?

What would the success rate be at a different mix? Each observation succeeds or fails once, the kinds partition them and their sizes `nᵢ > 0` are known. Check the reported total against those sizes. With target shares `wᵢ ≥ 0` summing to one and counts of successes `sᵢ`, the rate is `Σ wᵢ sᵢ/nᵢ`. Thus each success has weight `wᵢ/nᵢ` in §4.4.

**With just a total**, fill the lowest weights first for a lower bound, highest first for an upper bound. While a success at a higher weight can move to a vacant lower weight, moving it lowers the sum. Once none can move, the lowest places are filled up to ties. Reverse the argument for the upper bound. With unrestricted outcomes both extremes are attainable, so opposite verdicts leave a threshold open. One lower bound above the other's upper bound establishes a higher rate. This is necessary too if those extremes can coexist. Restrictions may exclude an extreme (§4.2).

**Which counters should we keep?** If the questions are known in time and you can compute and retain the answers before discarding the outcomes, consider doing so (§5.5). For a plan that can keep only counts, choose the grouping before observing the outcomes. Suppose all binary assignments are possible, each observation goes into exactly one counter, and only the counts will be available. A counter gives the number of successes in its group. Imagine a borderline pass. Could exchanging one success and one failure tip the verdict? That is how [voting theory distinguishes the influence of two voters](https://arxiv.org/pdf/1411.0944#page=3). Apply the exchange to the comparisons you promise. Pool two observations exactly when no assignment of the remaining outcomes lets a swap change any required answer.

* If swaps AB and BC are harmless, so is AB, BC, AB, which swaps A and C. Swaps within each resulting group connect all allocations with its count. To recover the answers, place its successes anywhere inside it. A harmful swap within a counter would be invisible. So these are the coarsest groups.
* For exact rates compare the [weights](../../dpfs/foundational-thinking-dpf-suite/math/24-math-11---construct-an-invariant-from-transformation-rules.md#math1143---derive-and-solve-the-preservation-equations) at every required mix. If all mixes matter, count each kind separately.
* For a threshold verdict of at least `T`, separate weights `a < b` exactly when the other successes can contribute `T − b ≤ s < T − a`. Adding `b` reaches the threshold where `a` falls short.

**When will we know the threshold?** Use every threshold the recipient may still select after the individual outcomes are gone. If any threshold is allowed, two different rates must be distinguished. The larger rate is itself a threshold giving opposite verdicts. Keeping the exact rate suffices. For a limited menu, apply the exchange test just to those comparisons (§5.5). When the later user also gets [a new count after a change](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie45---whose-note-would-settle-it), check what it tells them together with the record.

**Which pairs need testing?** For one threshold, sort contributions. Only test neighbours. With all other outcomes fixed, put one success among three ordered contributions. If exchanging the extremes never matters, the middle placement gives the same verdict. So too for one failure among the three. Thus interchangeable observations form consecutive groups. For several thresholds or mixes sort separately for each comparison. Keep observations together only if they are interchangeable in all of them.

**Can we afford the calculation?** Constant verdicts require no count. For positive integer threshold `T` and nonnegative integer contributions in exact common units, keep a row of `T` bits, initially marking only zero. For each observation outside the pair, shift a copy by its contribution and merge the marks, discarding sums at least `T`. A mark means that some subset so far gives that sum. Is any mark in the interval above? The work per pair is at most the number of observations times `T` bit positions. Scaling fractions exactly can make `T` enormous. If so, use the grouping for exact rates. It can keep extra counters.

**Two populations, both rates at both mixes.** Let `pᵢ` and `qᵢ` be the observed fractions of each kind in the respective populations, all positive. Then a success in the first population of size `N` has weight `(qᵢ/pᵢ)/N` at the second mix. The reverse uses reciprocal ratios. Thus pool equal ratios and keep one count per pool per population. The same counts serve every mixture of these mixes.

With [overlapping counters](61-c-29-1---mathematical-result-transfer.md#c291441---which-groups-should-we-count-to-test-a-later-threshold), unchanged totals can require several exchanges together. For a missing kind with positive target share seek other evidence or bound the missing contribution. To predict a rate at a new load or for a different population, justify the transfer separately.

#### C.16.IR:4.5 - Choose the useful return

Return the value, range or comparison with the conditions that support it. Stop when it is sufficient for the intended use. A lower bound can suffice. If the question is whether the readings determine the answer, two compatible histories giving different answers can complete the inquiry. If a decision is still due, check what you can do under either explanation and every other one that fits.

[What could disappear while we calculate](30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution)? What would distinguish two histories that still fit? When could we still arrange to record it? When could we observe it? To combine readings, establish what stays fixed. Include possible changes in the joint relation. Can we eliminate the unknown change when solving for the quantity of interest? If it still affects the answer, what bounds would suffice (§5.1)? Before repeating a measurement, ask what each possible reading could rule out and whether some reading would still leave the question open (§5.2). For a finite choice of tests and outcomes with a limit on the number of tests, [work back from the last opportunity](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past). Can you choose the next test so that **every** result you might get leaves a way to finish? Try the continuations together. Where the next chooser cannot tell the histories apart in time, the same instruction must serve them all. Group the histories again if an earlier result is no longer available. When one participant observes and another decides, [what report would let the second act](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp16451---which-tests-and-what-report-will-let-someone-else-decide)? For a confidence interval, [justify coverage under the stopping rule you use](../../dpfs/foundational-thinking-dpf-suite/cmp/17-cmp-9---construct-a-randomized-estimator-or-sampling-procedu.md#cmp944---choose-sample-effort-and-a-compatible-stopping-rule). For an optional repeat, [compare the gain at each possible first result](24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua422---what-should-i-find-out-before-i-give-advice) with the work, delay and opportunities lost.

**Would the distinction change the action?** Group histories by everything the operator can distinguish by the decision time. Different indications may leave the operator with the same report or with no report. In each group, which commands secure the effect throughout that group? A command common to all can make the remaining uncertainty immaterial. If there is none, would better information reveal a usable choice, or is the effect unattainable even in a known situation? Check also whether the operator must [remain free to choose the form of command](../08-part-b---trans-disciplinary-reasoning-cluster/28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic42---decide-when-the-form-of-command-may-change).

For an absolute setting, determine which previous changes it replaces and which reference the device will use. For an increment, recover the state to which the device will add it. For **either** command, what might still change after it finishes and before we need the result? Keep earlier and later contributions together as they can occur in one history. Work back from [the tolerance on the total effect](../08-part-b---trans-disciplinary-reasoning-cluster/28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement) before choosing what to observe or hold fixed (§5.4). Check any separate obligation to measure or explain what happened.

### C.16.IR:5 - Archetypal Grounding

#### C.16.IR:5.1 - One source, two loads and an unidentified influence

The voltmeter reads the voltage with the meter connected. Was the open-circuit voltage E at most 8 V? For E ≥ 0, finite internal resistance Rs ≥ 0 and meter resistance Rm > 0 the [ideal model](28-c-16-mr---construct-a-measurement-relation.md#c16mr51---recover-an-open-circuit-voltage-from-a-loaded-indication) gives V = E·Rm/(Rs + Rm). A reading of 5 V at 1 MΩ gives E = 5 V·(1 + Rs/(1 MΩ)). Thus E ≥ 5 V. Both 5 V at Rs = 0 and 10 V at Rs = 1 MΩ fit.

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

The reading still settles `y ≥ 8`. It leaves `y ≥ 10` open since both 9.8 and 10 fit. Keep *y* fixed and allow all combinations of errors within the same bounds. If the second reading is 10 again, both values still fit. If it is 9.7, the ideal clipped value must be between 9.5 and 9.9. Together the readings give `9.8 ≤ y ≤ 9.9`, so `y ≥ 10` is false (§4.5). No probabilities were needed. We could not have guaranteed this verdict before repeating the measurement. Now allow *y* to fall by as much as 0.1. An initial 10 followed by 9.9 also explains the readings 10 and 9.7. For the original value the threshold question is open again.

#### C.16.IR:5.3 - Combining counter remainders

A counter starting at zero advances once per event, without misses or resets. It records N modulo 16. A reading of 5 with 0 ≤ N < 100 gives N = 5 + 16k for integers k from 0 to 5. Thus N < 90, but 21 and 37 give different answers to N < 30.

A second counter starting at zero over **the same events** reports 4 modulo 17. Since 16 is one less than 17, we need 5 − k to leave remainder 4. Hence k = 1 + 17j and N = 21 + 272j for integral j. Only 21 fits. With N < 300, 293 fits too. A counter installed later needs a relation between its own interval and the earlier one.

#### C.16.IR:5.4 - Which uncertainty can we leave unresolved?

**A bound and a possible value.** Suppose a length in metres is `x` and satisfies `x² = 9`. A calculation that returns `0 ≤ x ≤ 4` leaves 2 inside the interval. Can the length be less than 2? Of the two roots only 3 is nonnegative. The question is settled. For a signed position the negative root could matter. A rotation limit or a restriction to passive resistance likewise needs grounds in the subject (§4.1).

**What remains after measurement?** Weighing a dry residue gives a lower bound on wet mass if the sample lost only water. Two samples with the same dry mass could have held different amounts of water. Weighing all the water removed from this sample would let us add its mass back. Drying another sample would require grounds for relating the two (§4.2).

**Which error affects the decision?** Return to the [pump in C.2.P §5.3](03-c-2-p---clarify-episteme-publication-and-source-wording.md#c2p53---which-fact-would-settle-the-inspection-decision). The planner calls for inspection when the pressure rise is below 3 bar. This time the outlet and inlet gauges read 4 and 2 bar at the same operating point and against the same pressure reference, with stable additive offsets of up to 1 bar either way. In bar the true rise is `2 − (e_out − e_in)`. A common offset cancels. If all combinations are possible, the rise can be anywhere from 0 to 4. Apply equal pressure to both gauges. Their difference gives `e_out − e_in` even at unknown pressure. By §4.3 we need only know whether it exceeds −1 bar. At exactly −1 bar the rise is 3 bar and this rule does not call for inspection.

**Can the operator act?** Suppose a counter can reset during motion. For a target position, how closely must we know the original start from the new zero? For an increment, how far might the device have moved before it starts the increment? [The same current reading](../08-part-b---trans-disciplinary-reasoning-cluster/27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr54---a-motion-command-changes-its-unit-and-starting-point) can leave both questions open. If a previous command can still move the device afterwards, include that movement for both choices. Return to §4.5 to decide which distinction to recover.

#### C.16.IR:5.5 - Which pass counts will settle a later question?

A first trial takes one item of each of three kinds. Each item either passes or fails. The buyer wants the rate these outcomes would give at a mix of one part of the first kind, two of the second and four of the third. Keep this mix fixed. Every combination of outcomes is possible. This calculation uses the trial results. Predicting performance on a new order would require further grounds (§4.4.1).

Two passes could give 3/7, 5/7 or 6/7. To find out whether the rate reached 5/7, one counter can cover the first two items. A pass on either together with a pass on the third suffices. Without the third, even both together fall short. Count the third separately. Any counter pooling the third with one of the others would hide a consequential swap. Let the item outside that pair pass. A pass on the third takes us to the threshold or above it. Moving that pass to the other member of the pair leaves just 3/7.

What if the buyer may ask for 6/7 instead, after the individual outcomes are gone? With the third passing, exchanging a pass between the first two now changes the verdict. For the two thresholds we need all three counters under §4.4.1. If we knew in advance that only 6/7 mattered, the second and third could share a counter. We would just ask whether both passed. A rule free to calculate before discarding the outcomes could store the agreed verdict directly.

### C.16.IR:6 - Bias-Annotation

The cases use supplied, simple relations. Real inverse problems may be high-dimensional, unstable or sensitive to uncertain model structure. Establishing complete bounds can then require considerably more work than exhibiting one ambiguity.

The set-based branch treats uncertainty as admitted possibilities. Statistical inference and decisions under risk can distinguish those possibilities by likelihood, loss or preference when their own assumptions are supplied. Use the result form appropriate to the question; a demand for uniqueness can make an already useful measurement appear inadequate.

### C.16.IR:7 - Conformance Checklist

- **CC-C16.IR-1 - Receiving distinction.** The target property, subject conditions and required conclusion are stated.
- **CC-C16.IR-2 - Joint premises.** Connect the available evidence to the indications that could have produced it. Preserve the domains, influences, errors and shared values, including what a selection or an omission can tell us.
- **CC-C16.IR-3 - Inverse operations.** Elimination or numerical calculation retains the needed branches and tests candidates in the original relations.
- **CC-C16.IR-4 - Result strength.** Feasible cases, outer bounds, proved emptiness and incomplete computation have distinct interpretations.
- **CC-C16.IR-5 - Supported answer.** For a unique value or threshold verdict, at least one case fits and every compatible case gives that answer. To show ambiguity, give two feasible cases that fit the same observations but give different answers. Distinguish inconsistent premises from an unfinished calculation (§4.4).
- **CC-C16.IR-6 - Uncertainty meaning.** A range, confidence statement or probability distribution keeps the assumptions that justify that form.
- **CC-C16.IR-7 - Useful return.** Give the supported result. If the reading leaves the requested answer open, identify the unresolved distinction, what could separate the alternatives if known and any limit on obtaining it.

### C.16.IR:8 - Common Anti-Patterns and How to Avoid Them

| Failure in the worked situation | Consequence | Repair |
| --- | --- | --- |
| Use the displayed number as the sought value | Loading or clipping changes the answer. | Interpret the reading through the available relation and target conditions. |
| Select one root and discard the rest | A sign or other consequential branch disappears. | Test the admitted domain and retain every branch relevant to the conclusion. |
| Demand every parameter's unique value | Work continues after the requested quantity is determined. | Find a case that fits. Check whether the requested value or verdict holds across all compatible cases (§4.4). Other parameters may remain unknown (§5.1). |
| Treat a wide computational enclosure as realized ambiguity | Approximation slack is mistaken for attainable alternatives. | Construct feasible witnesses or report the unresolved computation. |
| Combine readings without their shared-subject condition | An apparent extra equation relates different unknowns. | Identify what stayed fixed and how the other quantities could have changed. Solve the relations together, keeping each shared unknown the same throughout (§§4.2–4.3). |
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

Prefer an adequate calibration or estimate with uncertainty. Otherwise use compatible cases or bounds. A bound on the change between observations can suffice to answer a question about the earlier state (§5.1). A threshold can be settled while the exact value remains open (§5.2).

**Measurement-model contribution.** [JCGM GUM-6:2020, §11.4 and §§13.5–13.6](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf) distinguishes calibration and analysis functions, permits directly estimating an analysis function, and retains implicit measurement models under a stated local-uniqueness assumption. **Adapt** that direction distinction in :4.1–4.3. When uniqueness is unavailable, :4.4 returns the alternatives needed by the question. The document supplies quantitative measurement-model practice.

**Which limit belongs where?** Use the [VIM, §4.7](https://jcgm.bipm.org/vim/en/4.7.html) for the measuring interval. [JCGM 106:2012, §§3.3.4–9 and 7](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25) distinguishes tolerance on the property from acceptance based on measurement and treats conformance probability. Sections 4.1 and 4.4 use that distinction. The guarantee in §4.4 follows from a bound on every possible error, a stronger premise than a probability statement about an interval.

**Computational contribution.** [Affine arithmetic](https://www.ic.unicamp.br/~stolfi/EXPORT/projects/affine-arith/Welcome.html) keeps one variable per source of uncertainty through linear operations. **Adopt** that representation in §4.3 for bounded errors. [JCGM 100:2008 §5.2.4](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?version=1.7#page=34) identifies common influences in uncertainty propagation. The endpoint argument here needs bounds on possible values. Standard uncertainties alone supply no such bounds.

**Adopt** the solution-preserving filters described in [IBEX 2.9, Contractors, Introduction and Forward-Backward](https://ibex-team.github.io/ibex-lib/contractor.html), for the bounded numerical branch. Surviving domains may include infeasible points. The examples need only elimination or finite enumeration.

**When is a count enough?** We adapt [Freixas and Kurz, Definition 2](https://arxiv.org/pdf/1411.0944#page=3) on substituting one voter for another. Unequal contributions may be interchangeable for a particular threshold. Sections 4.4.1 and 5.5 find the distinctions a counter must preserve when the question itself can change. The exchange proof uses unrestricted assignments and disjoint counters. For overlapping observations return to the full range of compatible cases.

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
