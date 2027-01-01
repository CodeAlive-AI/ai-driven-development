## C.16.RM - Repair a Measurement Model or Arrangement

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.RM:1 - Problem frame

Use this pattern when a measurement disagrees with an expected result or cannot distinguish the cases needed for the work. A detector combines a beam with background light. A voltmeter changes the voltage it measures. A program turns correctly recorded counts and times into an incorrect rate. Each situation offers a different place to repair.

**First useful move.** Put the wanted quantity beside what reached you. How did the instrument respond, and what became of that indication? To investigate ambiguity, try a value of the quantity that would change the answer. Could the instrument have shown a difference that the report lost? Look for the original readings while they are still available. If the indication itself could stay the same, what else could have varied (§4.2)? If no explanation fits, check where the calculation or the model first conflicts with the evidence. If several contributions can compensate for one another, consider a second measurement with one of them changed. Derive what else would change and compare what the two readings could establish together (§§4.3, 5.1).

The Method selects and carries through a change to a measurement model, its computation or the actual arrangement. The useful result is a corrected interpretation, an adequate changed measurement, a conditional design result or a remaining limitation with its effect on the work. C.16 supplies the measurement, model, performed work and obtained-result meanings.

The examples assume elementary algebra, bounds and units. The subject law, calibration and operating conditions come from the relevant physical or other domain practice. Apply an established correction or repair procedure directly when the fault and applicable remedy are known. Use the present Method when the choice of what to change remains consequential.

### C.16.RM:2 - Problem

A disagreement can arise from the measured subject, its description, the instrument, the instrument model, the calculation or the choice of readings to report. Improving the wrong contribution consumes effort while leaving the wanted answer unavailable. Repeated observations can reduce some random effects and preserve a loading error, background contribution or computational mistake.

A change can also alter the quantity being measured. Check whether changing a condition to stabilize the instrument would also change the value sought or how it reaches the instrument (§5.1). Better agreement in the changed situation therefore needs a relation back to the intended use.

The problem is to locate a useful repair, carry it through the affected relations and establish what the revised result supports. Explaining the historical cause of a fault and obtaining an adequate measurement can require different amounts of work.

### C.16.RM:3 - Forces

| Force | Tension |
| --- | --- |
| Better model and simpler conditions | Describing an influence can be costly; controlling it can change the subject or require new equipment. |
| Fault diagnosis and sufficient repair | Several causes may remain possible while an available change already restores the needed result. |
| Repeated data and structural ambiguity | More readings help only through the distinctions or error reduction their relation supports. |
| Changed arrangement and original target | A more convenient experiment may answer a different question. |
| Numerical correctness and measurement adequacy | Correct calculation can implement an inadequate model; a suitable model can be computed incorrectly. |
| Full restoration and useful completion | A conditional result or adequate bound may settle the work before every uncertainty is removed. |

### C.16.RM:4 - Solution

Trace the result from the subject through the instrument to the evidence available for the decision. Compare changes at the contribution that matters, choose a sufficient available repair, and use the revised relation to obtain the result needed by the work.

**What must we determine, and for which occasion? → How did we get this reading or report? → What else could have produced it? → What could we learn by changing the model, computation or arrangement? → What would that change erase? → Which repair would suffice, and can we carry it out in time? → Make the change and check the result. → What can we now establish?**

The starting point can be a known fault, an unexplained discrepancy or a proved inability to distinguish the needed cases.

#### C.16.RM:4.1 - Align the comparison and target

State the quantity or distinction sought, its subject, occasion and operating conditions. Convert units where appropriate. If the preparation, scope or interval differs, what relation would justify the comparison? For a discrepancy, put the expectation and the indication on a comparable basis. For an unresolved question, see which values would give different answers (§5.2).

Recover how the indication was produced and interpreted. If it was reported, how did the observer decide what to pass on? Separate an observed disagreement from an assumed explanation. A correlation with an operating condition can arise through the subject, the instrument or their interaction. Follow all three paths before deciding which to change (§5.1).

Use C.16.MR when the measurement relation itself is missing. Use C.16.IR to find which alternatives fit an available relation and which distinction remains unresolved. A sufficient bound may already answer the question and end the repair attempt.

#### C.16.RM:4.2 - Locate the contribution that could change the answer

Work back from what reached the recipient. Trace the prediction forward if there is one. To investigate ambiguity, start instead from a value compatible with that evidence (C.16.IR §4.2) and try a value that would change the requested answer. At each step in the table below, ask what the procedure assumed and what might actually have happened. Compare the explanations you can obtain that way. Keep the evidence and established conditions fixed. If the indication itself is known, what else would have to change to leave it unchanged when you alter the sought value? Derive that change from the measurement relation and check whether it is possible. An admissible compensation locates something to hold fixed, observe separately or cancel. Ruling one out narrows the search. If no account fits, trace each incompatible value or relation to the observation, calibration or physical assumption that supplied it. Check which preparation and time each concerns and how they are related before choosing what to change.

**Could we repair the report instead?** Compare what the instrument supplied with what reached the recipient. Where did an earlier distinction disappear? Look just before that step. Which sample, time, setting or reference would separate two accounts that give different answers? Check whether anyone still has it and can make the distinction available in time. To design a new report, start with everything the recorder can use when choosing what to send. If all those inputs agree across two accounts, any rule using them alone must allow the same report in both. If the recipient’s other evidence also agrees and the required answers differ, look for another source or change what the recorder observes. If the recorder can tell them apart, [find a report that works for the whole question](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp16451---which-tests-and-what-report-will-let-someone-else-decide).

| Possible repair location | What to inspect | A useful change |
| --- | --- | --- |
| Subject model | Which interaction, boundary or varying condition is omitted from the predicted quantity? | Include a background contribution or the dependence on the actual preparation. |
| Instrument model | How does the instrument respond in the range and conditions used? | Include loading, offset, saturation or a calibrated nonlinear response. |
| Computation | Does the implemented operation evaluate the intended relation with its units, domains and required accuracy? | Correct a unit conversion, retained branch, numerical approximation or aggregation interval. |
| Subject arrangement | Can a relevant condition be controlled while retaining the target or a usable relation to it? | Shield an unwanted input or hold a consequential condition stable. |
| Measuring arrangement | Can a different interaction or indication distinguish the needed alternatives? | Change the input resistance, operating range, observation timing or reference measurement. |
| Recording and delivery | What did the instrument distinguish that the recipient cannot? | Preserve the reference used to select a reading, change the selection rule or send the part needed in time. |

Use the subject method to establish the law or diagnosis that warrants a proposed change. An influence can enter in several places. Trace its effects together. Could changing it to test one explanation disturb another contribution (§5.1)?

Suspect a computational fault? Derive what the calculation should return. Compare units, intermediate results and branch conditions on the affected input. Use a separate known-answer case if you need to isolate or exercise an operation. Test the adequacy of the underlying relation separately (§5.3).

#### C.16.RM:4.3 - Compare changes by their predicted contribution

Compare feasible changes on the **same target**. Revise the relation for each change. What would it let us determine and what evidence could it erase? A new parameter can represent a missing effect yet remain unknown. A physical change can remove that effect or reduce it enough to bound it.

**Can one change remove several unknowns?** Write the indication with and without the contribution sought. If the other terms are unchanged and additive, subtraction cancels them together. If you suppress an unwanted term instead, write what remains. Can you now recover the target with the other contributions known or eliminated? If not, which combinations still fit both readings? If a repair also multiplies the target by a factor, use the revised sensitivity. For exact recovery by division the factor must be known and nonzero. A range bounded away from zero may suffice for a bound (§5.1). Check the consequences of drift with [C.16.IR §4.3](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives).

**Would repeating the measurement help?** Update the possible answers using all the readings together. A new reading may exclude an answer even at the same tolerance ([C.16.IR §5.2](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir52---a-saturated-reading-can-settle-one-threshold)). For a guarantee, can two alternatives that matter still produce the same sequence? If so, no rule using just those readings can always tell them apart. A stable unwanted contribution survives averaging. If every error could have the same extreme value, the average can retain that full error. A tighter error bound can rule out extreme cases. A probability claim about the benefit of averaging needs a justified model of how the errors vary together. Try varying the setting, the timing or what is present when the reading is taken.

**How much improvement is enough?** For an earlier quantity with an inclusive upper limit, bound its later value, then add an upper bound on the amount by which it could have fallen. Hence the gap from the later upper bound to the limit tells you how much fall this argument can allow (§5.2). If the result is inconclusive, check the joint restrictions before requiring a more accurate instrument. To find which ceilings on the fall suffice, temporarily set that restriction aside. Keep all other conditions. In which compatible histories did the earlier value exceed the limit? If none did, this restriction is unnecessary. For each violation subtract the later value from the earlier one. A rise gives a negative difference. If these differences have no finite lower bound, no finite ceiling on the fall excludes every violation. Otherwise find [the greatest lower bound of the differences](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference1426---measurement-inverse-inference-and-repair). Every smaller ceiling rules out all violations. Every larger one permits some violation, since it cannot be another lower bound. Equality permits a violation exactly when some violating history attains the bound. With the proposed restriction restored, check that some history remains possible.

**Will a new reading settle the question whatever it shows?** Hold fixed what we know now. Take one candidate setting. For each answer still possible, which reports could the recipient get by the deadline? Consider each report together with whatever else the recipient will know then. Allow for what the procedure does to the subject and any evidence it preserves or destroys. Where two answers fit the same body of evidence, this setting cannot guarantee an exact answer. Otherwise the evidence identifies the answer in every case. Check that the recipient can make that inference in time.

**Could sending more readings hide a change?** Suppose the recorder compares one new reading with a stored reference. It sends the reading alone when the absolute difference exceeds a setting `d ≥ 0`. Otherwise it sends nothing. The recipient knows the rule and setting and knows the comparison took place. By the deadline the recipient gets either the exact number sent or silence that means nothing was sent. The report adds no other clues. We need one setting for all the histories under consideration. Choose it before the comparison. The reference may be known only to the recorder. Changing the setting affects only this report.

To preserve an exact answer, take two possible histories that require different answers and agree on the recipient’s other evidence. Find the two absolute differences at the recorder.

* Keep `d` strictly below the larger difference. Otherwise both histories give silence.
* If the new readings are equal, also keep `d` at least as large as the smaller difference. A lower setting would send the same number in both histories.

These conditions suffice for the pair. Either the recipient gets different numbers or only one history gives silence. For a guarantee, meet the conditions for every such pair with one available setting. With finitely many pairs, take the largest lower bound, including zero. Keep the available settings at or above that bound and strictly below every upper bound. If the other evidence already settles the answer, any setting will do. If the bounds admit no setting, what else could the recorder send? Work back from the report or silence to [an answer the recipient can recover in time](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1643---find-what-a-design-can-distinguish). If messages can be lost, a comparison can be skipped or earlier settings affect the reference, derive the possible records for the whole procedure again.

**Would a lower threshold help?** It can erase a distinction when the same new reading differs from the stored references by different amounts. Previously one arrived and one did not. Now both arrive without their references. If the recipient already knows the stored reference, they can instead reconstruct what the higher setting would have reported. Silence stays silence. For each number received, apply the higher threshold to its difference from that reference. Which reference is available to whom? Could the recorder send the change itself?

**How much do we have to transmit?** Under the same conditions, raising the threshold can only remove transmissions. Among a finite set of settings that preserve the answer, the largest sends no more than the others on any history. With a continuous adjustment a strict upper limit can leave no greatest setting. If there are only finitely many possible changes, sort their distinct absolute sizes. Start at zero and begin a new range at each positive size. Include that size in the new range. Within a range, the same histories trigger transmission because reaching the threshold already gives silence. Use any available setting in the highest range that preserves the answer.

**What if we need to act?** If an action can be right in several situations, do we need the exact answer? For each setting, group histories by what the recipient could tell in time, including evidence from other sources. In each group could they carry out one action that works throughout? Different actions can work for different pairs while no action works for the group. If the recipient can recognise each group and choose freely for it, assigning one such action per group gives a working rule. If one commitment restricts the responses on several reports, [try it across all of them](21-c-11---decision-theory.md#c11422---probe-worthiness-rule). With an agreed risk of error, [compare the losses under the best available rule](21-c-11---decision-theory.md#c11422---probe-worthiness-rule) and the cost of reporting. If more readings are due, work out whether today's transmission changes tomorrow's reference before reusing this calculation.

**Could a sequence succeed where one reading fails?** For each candidate observation keep the earlier quantity alongside the state the measurement would leave. What could still be learned or done from that state? For a finite decision tree with a single observer who remembers the earlier choices and observations, [work back from the last chance to act](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or47---what-if-the-next-observation-depends-on-what-we-do). At that point the evidence must support the required conclusion or action with the means left. One step earlier, we can finish if we already have enough, or choose an observation we can afford that leaves a way to finish for every possible reply, including silence. Repeat this reasoning while choices can be made separately after distinct replies. With several participants or a loss of memory, [check what each can distinguish and do](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or45---who-needs-to-learn-the-difference). Try their rules together. Histories that look alike at a choice must allow the same instruction even when earlier observations differed.

To rule out **every** such inquiry, try two different earlier answers compatible with the same evidence now. Could both histories leave the same accessible evidence and the same state of everything we can still examine? Check that this state determines which tests we can make and, for each test, which combinations of reading and next state are possible ([C.28.CM §4.6.1](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past)). A rule based on the available evidence must then make the same first choice in both histories. For any test it chooses, we can follow one such combination in both histories. Continue to any proposed stopping point. A guaranteed distinction is impossible by those means. Look for an independent record or arrange to preserve the distinction before the state changes.

If the earlier evidence will remain available unchanged, try one extra numerical reading. Compare the ideal indications for every pair of compatible cases with different answers. Suppose each indication can incur any additive error from `−e` to `+e`, and this reading supplies all the new evidence. An absolute difference **greater than** `2e` separates the pair. Otherwise the midpoint of the two indications could be reported in either case. Look for one feasible setting that separates every required pair (§5.2).

If the ideal indication varies continuously across a sharp limit and cases on opposite sides can approach the same point, the difference can be smaller than any positive `2e`. Even very small errors can then prevent a guaranteed verdict. Check for a known gap between the possible cases, a different observation or a way to act when the verdict remains open. If the subject can change before we measure it, [work out what a later count can tell us](28-c-16-mr---construct-a-measurement-relation.md#c16mr44---compose-the-relation-and-obtain-a-first-result).

**Could we keep improving the instrument until we can decide?** Suppose equality counts as meeting the limit and violations are possible arbitrarily close to it. Consider a source at the limit for which zero error throughout is possible. Follow the settings the plan chooses on those exact readings. Suppose the plan must stop after finitely many readings. For those settings, could a violating source still have given every one of those readings?

Suppose the same settings remain possible nearby, the same family of possible violations can approach this source, and each ideal reading varies continuously along it. At each chosen setting allow any additive error within a positive tolerance of zero. This tolerance can differ by setting. Assume all such combinations of errors are possible on the nearby sources at those settings. A source close enough to the limit can match the first reading. There are only finitely many readings to match, so take a violation close enough for **all** of them. If the plan has only these readings to go on, it makes the same choices and stops with the same verdict. It cannot be right in both cases. Check for [shared errors that can cancel](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives) before applying this argument.

If the true value cannot equal the limit, [certified intervals](62-c-29-2---computational-formulation.md#c29245---resolve-accuracy-and-computational-limits-that-affect-the-use) containing the same fixed value eventually settle which side it is on when their widths tend to zero. Eventually the width is smaller than the distance to the limit. Does one number of readings suffice for everyone? Suppose values on both sides can approach the limit and each reply can be an interval of the requested positive width centred on that limit whenever the value fits. If any sequence of these replies is permitted whenever the value lies in all those intervals, any finite run still fits values on both sides. Whatever finite budget you set, follow those replies up to that budget. The narrowest interval still reaches a positive distance to each side. For a fixed budget, look for a known gap or a direct comparison.

Prefer a reference observation, an existing contrast or a small reversible change when it can settle the repair choice. If two explanations predict the same indication under every condition of the proposed test, a deterministic reading cannot distinguish them. For probabilistic predictions compare likelihoods for the recorded value, or the probabilities assigned to its reported interval or category, as appropriate. A result possible under both explanations can still favor one. For each possible report, including no report in time, what could we still do or investigate? What could we do now? Include any evidence the measurement itself might destroy ([C.28.CM §4.6.1](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past)). For optional tests, [compare the gain](24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value) with effort, delay and work displaced.

The needed conclusion sets the reach of diagnosis. Replacing a defective assembly and obtaining the required response may restore the measurement without identifying which internal component failed. Retain the unresolved cause if later reliability, maintenance or causal explanation depends on it. Use C.28 when the required result is a causal attribution.

**What will be lost when we put things right?** Work back from the intended use. Could two different original states leave identical evidence after the change? Include surviving traces elsewhere. [What would even a perfect later observation fail to distinguish](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past)? Look for an unchanged reference, an earlier reading or a comparison still possible with both arrangements. Check [which changes still permit an answer](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases). Will anyone need to establish the original reading after the repair? If so, who? Even if they made the repair themselves, [what will still be available to them](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie43---which-interventions-can-we-allow)? To explain why an indication changed, include effects on both subject and instrument.

**What should we measure while we still can?** Start with the readings that will remain available. Express each in terms of the original quantities and any intervening changes. Reuse the same unknown wherever its value persists. What could still vary without changing any of these readings? If the surviving evidence suffices even allowing for error, no extra reading is needed for that inference. Carry out any required observations.

**Find the missing part of the answer.** Suppose the ideal readings and the quantity sought are linear combinations of finitely many unknowns, with known coefficients and offsets. Solve one reading equation for an unknown with a nonzero coefficient. Substitute throughout, including in the quantity sought. Repeat until no other unknown can be eliminated. Keep any consistency conditions on the readings. The quantity sought now consists of a known offset, a weighted sum of readings and possibly a remainder in the free unknowns. Check [which joint changes are possible](../../dpfs/foundational-thinking-dpf-suite/mmp/13-mmp-11---construct-a-mathematical-model-family-from-known-re.md#mmp1142---construct-the-permitted-variation). [Two different values of the remainder at identical readings](../../dpfs/foundational-thinking-dpf-suite/mmp/17-mmp-12---formulate-an-inverse-problem-and-choose-whether-and.md#mmp1242---locate-the-part-that-needs-regularization) rule out exact recovery. A bound can still settle a threshold.

**Design one extra reading.** Express its coefficients in terms of the settings you can choose, such as time, input or reference. If taking it changes the later observations, [derive their equations again for that sequence](../../dpfs/foundational-thinking-dpf-suite/mmp/22-mmp-16---design-observations-to-separate-mathematical-model.md#mmp1642---construct-the-law-of-the-obtainable-records). If a remainder persists, apply the substitutions for that sequence to the extra reading. To recover the remainder by a weighted sum, pick one of its nonzero coefficients. The corresponding coefficient in the extra reading must be nonzero for this match. Divide the first by the second. Multiply all remaining coefficients of the extra reading by that ratio and equate them to the corresponding coefficients of the remainder. Include zeros for unwanted influences. Solve these conditions for settings feasible with the information available before the change. Subtract the extra reading’s known terms, multiply the difference by that ratio and add it to the part of the answer already determined.

**When is the match necessary for exact recovery?** Hold the ideal later readings fixed. Suppose the remaining unknowns can vary independently in an open neighbourhood in real space. Without a match the extra equation either removes no unknown or leaves some unknown with a nonzero coefficient in the answer after substitution. Vary it slightly within that neighbourhood and adjust the eliminated ones by substitution. All readings stay fixed while the answer changes. For discrete or otherwise restricted values, check the admissible cases directly.

**Will the setting give the required accuracy?** Collect the final weights `wᵢ` on all the readings, including the extra one. With exact coefficients and offsets, additive errors of magnitude at most `eᵢ` contribute at most `Σ |wᵢ| eᵢ` by the triangle inequality. [Combine contributions from a shared error first](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives). Uncertain coefficients need their own joint bounds. To obtain other weights, equate the weighted sum of the readings’ coefficients for each unknown to its coefficient in the target. Subtract the reading offsets before combining and restore the target offset.

**Can we allow drift without measuring its rate?** If an unwanted contribution is constant plus a fixed but unknown rate times elapsed time, it contributes two terms. To cancel both, the weights on the affected readings must sum to zero and their products with the respective times must sum to zero, assuming the drift enters each with unit coefficient. Keep the target coefficient as well. Choose observation times or settings that let us meet these conditions. Compare the error bounds of the resulting estimates. A setting can distinguish the target exactly in the ideal model and still leave too much uncertainty (§5.1).

**Can any estimate meet the tolerance?** Even when the ideal readings determine the answer, check the [values compatible with each possible report](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases), including errors and joint restrictions. An actual report with no compatible case calls the report or assumptions into question. If the quantity is a scalar and any real estimate is allowed, take the midpoint of finite lower and upper bounds. If the span is at most twice the allowed absolute error, every compatible value lies within tolerance of that midpoint. If only the outer bounds are too far apart, try tightening them. If the actual span is larger or unbounded, two compatible values differ by more than twice the tolerance. No one estimate can serve both. For a guarantee, choose a feasible setting with a usable estimate for every report it can yield.

**What must we keep now?** Can the earlier and later observations together give the required answer? Suppose they determine one exact answer, all combinations are possible and the message is the only early evidence retained. Assume the message cannot affect the later observation. Hold a possible later reading fixed and compare the answers for different early readings. Group early readings together exactly when their answers agree for each possible later reading considered in this way. The answer may change with the later reading. One message per group suffices. Different groups need distinct messages because some later reading requires different answers. If only certain combinations are possible, separate two earlier readings whenever some later reading can accompany either and would change the answer. For an estimate within tolerance, look instead for one acceptable estimate across the possibilities the recipient cannot distinguish (C.29.1 §4.4). Can the first observer tell which message to send? Can the recipient obtain and use it in time?

**When may inspection stop?** We must decide whether at least an agreed number of items passed originally. Some original results will be available to the recipient only later. The others can be inspected now and only our message about them will survive. Suppose all combinations are possible. Each inspection reveals one original result without affecting the work. The recipient will learn just the message and the later results. Neither the time we stop nor any other trace conveys information.

Subtract the early passes from the requirement. Group nonpositive needs as “enough” and those greater than the number available later as “impossible”. Keep each other need separately ([C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer)). To prove this is necessary, represent “enough” by zero and “impossible” by one more than the later supply. For two distinct possible needs the smaller is always attainable later. Exactly that many later passes give opposite verdicts. Conversely, comparing the message with the later count gives the right verdict. Count only messages that can occur (§5.4).

Compare the messages if all remaining early items pass and if none pass. The need can only decrease as passes accumulate. Agreement at the two extremes lets us stop. If they differ, no message chosen now could serve both. The same test works when earlier results guided which items to inspect.

**Who sets the threshold, and when?** If the recipient can choose any whole number from zero to the total after inspection, any difference in early counts matters. Fix the same later results and take the larger original total as the threshold. The evidence must distinguish the two counts. Conversely, the early count suffices alongside the later results. If the later measurement instead covers the same items after a change, [what could its outcome let us omit now](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie45---whose-note-would-settle-it)?

When we know which readings to retain but the reader cannot use them jointly in time, reconsider the message. Could we send the result of a calculation instead? Account for the time to do it and which questions it would leave open.

**What if the change can affect just one item?** Did at least `k` of `N` items originally pass, with `1 ≤ k ≤ N`? We know which results will stay unchanged and which are at risk. Can we trust the later results enough to skip some early inspections?

Suppose any initial arrangement is possible. Each early inspection tells us one original result without affecting what can happen. We can read the final state of every item but will have no other evidence of the change. Every starting arrangement can also stay unchanged. For each item at risk, suppose that with exactly `k − 1` passes among all the **other** items, that item alone could change a failure to a pass, or a pass to a failure, however those other passes are distributed. One direction suffices.

* Stop when we know of `k` original passes or `N − k + 1` original failures. We can also stop once every item at risk has been checked. The unchanged results can wait.
* Otherwise take any unchecked item at risk. Among the others we can still place exactly `k − 1` original passes while respecting all our inspections. Give the chosen item opposite original results in two histories. Change it in one and leave it alone in the other. Even the identities of the final passes agree, yet the original verdicts differ.

So if we are short of both stopping counts and any item at risk remains unchecked, we cannot stop now and promise a verdict. We might reach a stopping count on the very next inspection. This holds even when the earlier results guided whom to check next. A later reading may still settle the question **for a particular outcome** ([C.16.MR §5.2](28-c-16-mr---construct-a-measurement-relation.md#c16mr52---build-the-relation-for-an-assessment-of-independent-performance)). If the change leaves a trace, if some items can change only together or if inspection itself affects the work, [compare the histories under the proposed procedure](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie42---when-would-we-lose-a-way-to-act-or-to-find-out) again.

#### C.16.RM:4.4 - Carry the selected repair through the measurement

Keep the target and receiving question fixed while revising the selected contribution. If an alternative target or operating condition is acceptable, make that change part of the receiving decision and derive the relation for the new use.

For a model repair, include the consequential influence and obtain its value, range or relation from available information. An added correction term needs that basis. Carry any remaining uncertainty into the sought result.

For a computation repair, correct the operation and recalculate the affected results from retained inputs. Reuse observations whose meaning and conditions still fit. Identify outputs that depended on the incorrect operation so that subsequent comparisons use the repaired result.

For an arrangement change, derive how preparation, interaction, indication and calibration are affected. If the change suppresses an influence and also alters sensitivity to the target, include both effects and their uncertainty. Establish that the revised arrangement preserves the target or supplies a justified way back to it (§§5.1–2).

A planned change supports a conditional result. Once performed, use the resulting observations and conditions to interpret that measurement. Older observations can still answer their original question or be reinterpreted through a supported revised relation.

#### C.16.RM:4.5 - Test the repaired contribution at the needed scope

Start with the effect the repair should have. Compare the suspect and revised procedures on the affected input. If you need a revealing case, trace what changed in the relation and look for inputs in the range of use where that change affects an answer or its uncertainty. Compare the predictions, including the error bounds. Two procedures can give the same displayed value and differ in how closely it determines the quantity you need. Can the available reference or observation resolve that difference? For a computation, derive the expected result independently from the intended relation on the affected input. For an omitted influence, hold the others fixed or account for them. For an arrangement change, establish what actually happened to the subject and instrument. If the disputed quantity itself has changed, recover what links the two occasions before judging the repair. If an independent reference is available, compare its result with the one the repaired procedure gives under the same conditions. What difference would count against the proposed repair once the uncertainties of both results and their dependence are allowed for?

Recalculate under the revised relation with its consequential uncertainty (C.16.IR). A closer match can still leave rival answers. For a range claim cover the intervals as well as any critical boundaries. A monotonicity argument may let endpoints settle an interval. Where the result remains open, revisit the influence, narrow the claim, change the use by agreement or stop.

#### C.16.RM:4.6 - Return the usable result

Give the supported value or comparison, applicable conditions and consequences. Reach those who may still rely on the old interpretation with the correction and the grounds they may receive. This can settle the present use. Check whether a wider investigation or explanation is due. For an optional one, compare what it could establish with the cost.

### C.16.RM:5 - Archetypal Grounding

#### C.16.RM:5.1 - Separate a beam from background and detector offset

A detector reading rises as the room gets warmer. Is the beam brighter, is more background reaching the detector or has its response changed? A lamp used to warm the room could also illuminate the detector. Check the beam and temperature response separately or keep both effects in the model (§§4.1–2).

The wanted quantity is the optical power I from a beam at a detector. A supplied linear response model is:

`r = g*(I + A) + b.`

Here A is the ambient optical power reaching the exposed detector, g = 2 mV/mW is a known response coefficient and b is an electronic offset. The detector is unsaturated, and g and b remain unchanged across all three observations. A remains unchanged between the two exposed readings; the opaque cap blocks both optical contributions:

| Condition | Reading |
| --- | --- |
| Beam on, receiver exposed | 12 mV |
| Beam off, receiver exposed to the same ambient light | 6 mV |
| Opaque cap over the receiver, excluding beam and ambient light | 2 mV |

The capped reading gives b = 2 mV. Subtracting only this offset from the beam-on reading and dividing by g gives 5 mW. That is I + A; it leaves the wanted beam contribution mixed with ambient light.

Use the exposed beam-off reading to cancel both unchanged contributions:

`I = (r_on - r_off)/g = (12 - 6) mV / (2 mV/mW) = 3 mW.`

The same observations give A = (6 - 2)/2 = 2 mW. Substitution reconstructs all three readings. The repaired interpretation supplies I using observations already available.

A possible arrangement repair is to shield the receiver from ambient light while preserving the beam at the detector. Under A = 0 and the same g and b, a new beam-on reading of 8 mV would also give I = 3 mW. That value is conditional until the new measurement is performed. If the shield also alters the alignment, check where the beam lands. If a strong beam saturates the detector, an attenuator could bring the response back into its linear range. Establish the transmission fraction and its uncertainty to work back to the original power (§4.4).

Suppose instead that the shield removes ambient light but transmits a known fraction alpha = 0.9 of the original beam. With the same g and b, a new reading of 7.4 mV gives (7.4 - 2)/2 = 2.7 mW for the transmitted beam. Recover the original beam through the changed relation:

`I = (r - b)/(g*alpha) = (7.4 - 2)/(2*0.9) = 3 mW.`

If the transmission fraction is unknown, this new reading alone leaves the original beam unresolved. The earlier on/off observations still support their result of 3 mW. The shield's changed interaction must be included in any conclusion drawn from the new measurement.

**What if we are about to fit the shield?** Suppose we have kept only the original 12 mV reading. We also need to explain how much of it came from ambient light and how much from the electronic offset. The shield blocks ambient light and transmits the beam unchanged. If the beam, gain and offset stay fixed, a shielded reading of 8 mV would attribute the missing 4 mV to ambient light. A capped reading afterwards could still give the original offset.

Now suppose fitting the shield also resets the offset to zero. With the same gain and the beam still at 3 mW, the new reading is 6 mV. The old 12 mV fits both 2 mW of ambient light with a 2 mV offset and 1 mW with a 4 mV offset. Capping the receiver afterwards gives zero in either case. A capped reading **before** the reset would have separated the two. With the shielded beam reading and the original total it would also have let us calculate the original ambient contribution. Whether we need to take that extra reading depends on which question we want to answer.

**Return to the original pair of readings with the receiver exposed.** We had 12 mV with the beam on and 6 mV with it off. Is I at most 3.2 mW? Suppose each reading has an arbitrary additive error between −0.1 and 0.1 mV. The gain g, ambient power A and offset b remain fixed between the two readings. The difference before measurement error is between 5.8 and 6.2 mV, giving 2.9 ≤ I ≤ 3.1 mW. This settles the question. Drift in A between on and off would add a further term. Alternating readings reduces that uncertainty only with a supplied account of the drift.

**Which third reading should we take (§4.3)?** Suppose instead that the combined background and offset in mV may drift linearly. The first reading is still 12 with the beam on, the second 6 with it off. We can take just one more reading at the same spacing. At times 0, 1 and 2 the unwanted term is `c + dt`. When on, the beam adds the same `2I` in mV with I in mW. We can switch without affecting the drift. Each reading error can take any value within ±0.1 mV in any combination. Can we guarantee an estimate of I within 0.15 mW?

The first two ideal readings alone give `2I + c` and `c + d`. We can alter I, adjust c to match the first reading and adjust d to match the second. Take the third with the beam on. The mean of the first and third unwanted contributions equals the second. Subtract the second reading from the mean of the other two and divide by 2. The weights are ¼, −½ and ¼. They cancel the constant and the drift. The worst error is at most 0.1 mW. With a third reading of 12 this gives 3 mW.

Could we leave the beam off instead? Extrapolate the unwanted term back to time zero by doubling the second reading and subtracting the third. The estimate from the three readings has weights ½, −1 and ½. The bound is 0.2 mW. A large bound alone would leave the question open. But a report of 12, 6, 6 fits both ideal triples 11.9, 6.1, 5.9 and 12.1, 5.9, 6.1. The first gives 2.8 mW, the second 3.2 mW. No one estimate could meet the tolerance in both. For this question we should turn the beam back on. Reconsider the choice if the drift can bend between readings or switching changes the background (§4.5).

#### C.16.RM:5.2 - Reduce loading enough to settle the question

**Is the open-circuit voltage E at most 10.5 V?** With internal resistance 0.8 to 1.2 MΩ, the [ideal reading](28-c-16-mr---construct-a-measurement-relation.md#c16mr51---recover-an-open-circuit-voltage-from-a-loaded-indication) of 5 V at 1 MΩ gives 9 to 11 V. We could tighten the resistance bound or reduce the loading. The meter reads the voltage while it draws current. The requested voltage is the one without that load (§4.1).

Suppose a 100 MΩ meter in range reads 9.9 V. With the same model and resistance limits,

    9.9(1 + 0.8/100) ≤ E ≤ 9.9(1 + 1.2/100).

Thus 9.9792 ≤ E ≤ 10.0188 V. With a reading error bounded by ±0.1 V, the bounds become 9.8 × 1.008 = 9.8784 V and 10.0 × 1.012 = 10.12 V. The second reading settles the question **at its own time**. For a limit of 10.1 V the error matters.

**Back to the first moment.** Even if the source changed, proof that the voltage fell by at most 0.38 V since then gives the required upper bound of 10.5 V. Without any link, the first reading still allows 11 V. If voltage and resistance both stayed fixed, use [both readings together](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir51---one-source-two-loads-and-an-unidentified-influence). Must we restrict the fall that tightly? With independent choices of resistance at the two times the bound is sharp if every combination is possible. If the resistance stayed fixed, the first reading constrains it at the same time as it constrains the voltage. [Using both constraints together](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference1426---measurement-inverse-inference-and-repair) allows a fall of 0.39 V (§4.3). Write the shared resistance as r in MΩ and the voltages in volts. The first voltage was 5(1 + r) and the later one is at most 10(1 + r/100). A violation at the first reading requires r > 1.1. The fall would then be at least 4.9r − 5, strictly more than 0.39.

**Could we promise a verdict before switching meters?** Even with E and the resistance fixed throughout each trial, consider two sources that would both give the first reading. With 10.5 V and 1.10 MΩ the new meter would ideally read about 10.386 V. With 10.6 V and 1.12 MΩ it would read about 10.483 V. If every error within ±0.1 V is possible, either can show 10.4 V. Only the first source meets the limit.

Could we guarantee a verdict by increasing the meter resistance further? For each E near 10.5 V the first reading allows the internal resistance `(E / (5 V) − 1) × 1 MΩ`. Substituting it in the [voltage relation](28-c-16-mr---construct-a-measurement-relation.md#c16mr51---recover-an-open-circuit-voltage-from-a-loaded-indication) gives an indication continuous in E for every fixed positive meter resistance. If every error within a positive allowance is possible, a source just above the limit can still give the same reading as one at the limit. Replacing the meter alone can settle some cases, as 9.9 V did. For a promise covering all these sources, we need another way to handle the cases close to the limit.

#### C.16.RM:5.3 - Recompute a rate from retained observations

A flow logger counts one pulse per litre. At two pulse events it shows 120 pulses at 10,000 ms and 180 at 40,000 ms. With no misses or resets, 60 litres passed in 30 seconds. The program reports an average of 0.002 L/s. Inspect the calculation. Here it divides 60 by 30,000 and labels the quotient L/s.

With N pulses in t milliseconds (t > 0), N/t gives L/ms. In L/s the rate is N/(t/1000) = 1000N/t. Either conversion gives 2 L/s here. Keep fractional seconds. For 1000 < t < 2000 ms, truncating to one second overstates any positive rate.

Recompute affected intervals from the retained counts and times. There is no need to repeat the flow to fix this conversion. Whether the meter counted each litre and the clock kept time still depends on their calibration and performance.

#### C.16.RM:5.4 - Inspect before washing

Did at least seven of ten parts arrive clean? Eight are about to be washed. The other two are sealed in another container until later. Suppose we can inspect the first eight now. Only our message about them will survive. The last two will stay as received. Every combination is possible. Send just how many clean parts we still need.

| Clean among the first eight | What to tell the next inspector |
|---|---|
| 0–4 | Already impossible |
| 5 | Need both |
| 6 | Need at least one |
| 7–8 | Already enough |

Four messages suffice and are necessary (§4.3). Number the rows from the bottom by 0, 1, 2 and 3. A need of 3 stands for “impossible” with only two later parts. To distinguish any two rows, let the later container hold exactly the smaller number of clean parts. Even for the top two rows, two clean parts are possible and settle the question in opposite ways. Stop at seven clean or four dirty. After six clean and one dirty the eighth inspection distinguishes “already enough” from “need at least one”.

If the first inspection was missed, a wash that erases every trace of dirt leaves the same parts clean however many arrived dirty. A replacement part needs a separate basis for any claim about this shipment. If the recipient may need to locate the dirt or change the threshold, reconsider what to keep before washing.

Suppose the recipient can choose any threshold later. With both sealed parts dirty, even seven and eight early passes give opposite verdicts at eight. By the same argument every one of the nine counts from zero through eight needs a different message. We must inspect all eight. What if the inspector will instead see the original group again after some results may have changed? Compare the later counts possible for the original totals still in doubt. If those ranges are disjoint, the recipient can distinguish the totals even with the same message. Check whether one message will work if we stop inspecting now ([C.28.IE §4.5](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie45---whose-note-would-settle-it), [the class of four](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie53---how-much-of-the-first-assessment-should-survive-the-lesson)).

### C.16.RM:6 - Bias-Annotation

The examples separate influences with simple relations and supplied conditions. Coupled effects, nonlinear response, drift, hysteresis or uncertain model structure can require richer diagnosis and uncertainty Methods. The pattern identifies where those contributions become necessary. Use the relevant domain Methods for their detailed treatment.

The method favors a repair sufficient for the receiving use. A fault investigation concerned with reliability, causal explanation or a wider operating range can require work beyond restoring one useful reading. Keep that broader question explicit when it governs the effort.

### C.16.RM:7 - Conformance Checklist

- **CC-C16.RM-1 - Comparable question.** Identify the quantity or distinction sought and the conditions it concerns. For a discrepancy, compare the prediction with the observed evidence on the same basis. Distinguish what the instrument indicated from what the recipient knows about it.
- **CC-C16.RM-2 - Repair location.** The proposed change acts on a contribution capable of altering the unresolved answer.
- **CC-C16.RM-3 - Choice basis.** Available comparisons, domain relations or proportionate further inquiry support the selected repair.
- **CC-C16.RM-4 - Target continuity.** Does the change preserve the intended target or support the agreed new use? For a claim about an earlier state, what still relates the evidence to that state?
- **CC-C16.RM-5 - Dependent results.** Apply the revised relation through to the result the recipient uses, including the effect of any change in what is recorded or sent.
- **CC-C16.RM-6 - Adequate test.** The comparison can expose the addressed defect and supports the range or result claimed.
- **CC-C16.RM-7 - Useful completion.** The returned result and remaining uncertainty answer the receiving question or state the consequential limitation.

### C.16.RM:8 - Common Anti-Patterns and How to Avoid Them

| Failure in these situations | Consequence | Repair |
| --- | --- | --- |
| Repeat a mixed signal and average it | The stable background remains in the result. | Cancel, estimate or control the consequential contribution through a justified relation. |
| Add an unknown correction without a way to bound or determine it | The formula changes while the target stays unresolved. | Obtain the missing relation or change the arrangement to limit the influence. Would changing the equipment, setting, time or input reduce the remaining uncertainty enough for this use (§4.3)? |
| Improve agreement by changing the wanted subject condition | The new reading answers a different question. | Preserve the target or derive the relation connecting the changed condition to it. |
| Treat an implementation test as confirmation of the physical model | Correct arithmetic is used to support an untested subject premise. | Find conditions where the suspect premise affects the prediction. Compare it with an independent reference or observation there, allowing for uncertainty in both (§4.5). |
| Continue fault diagnosis after a sufficient repair | The present result is delayed for an unrelated explanation. | Return the adequate result and pursue the remaining cause only for a question that needs it. |
| Apply a new correction to an old result without checking its conditions | The revised value can misrepresent the earlier measurement. | Reuse the retained observations through a relation supported for that situation. |

### C.16.RM:9 - Consequences

The practitioner can change the contribution responsible for an inadequate measurement and recover a usable result. Available observations may suffice; an equipment change can simplify the inference; a computational repair can restore results without a new physical experiment.

A targeted repair also limits what is established. A successful local result may leave the fault's cause, a wider operating regime or the uncertainty of a different quantity open. Those limits direct further work when its receiving question becomes current.

### C.16.RM:10 - Architectural Rationale

Measurement joins a subject, an interaction, a mathematical relation and a calculation used to interpret an indication. The same unwanted effect can be addressed by representing it, reducing it in the arrangement or changing how the indication distinguishes the target. Keeping these alternatives together helps choose a repair by its effect on the wanted result.

C.16.MR constructs a relation and C.16.IR determines what it resolves. This Method begins when that existing use is inadequate and chooses what to change. B.5.MPC.R supplies the wider repair across physical, mathematical and computational contributions. Here the distinction between subject and instrument, cancellation conditions, loading reduction and reinterpretation of retained observations makes that repair actionable for measurement.

The result can be epistemic, such as a corrected interpretation, or include an actual physical alteration. Its status follows the work performed and the premises available. That distinction permits a useful design calculation before equipment is changed and a useful recomputation after an implementation fault is found.

### C.16.RM:11 - SoTA-Echoing

**Practice question and selected answer.** How should one change a measurement whose current model, calculation or arrangement fails the receiving question? Select a contribution-specific repair, compare what it would resolve, and stop at an adequate result. The alternatives are a known applicable correction, a more detailed model, or more observations under the unchanged procedure. An adequate known correction may save work. The selected comparison is useful when repetition preserves the defect or extra model detail adds an undetermined influence. In :5.1 the already available on/off contrast resolves the beam contribution; in :5.2 changing loading yields a sufficient bound without identifying every parameter. Changing equipment can cost more than calculation, so its value depends on availability and the wanted conclusion.

**Model and apparatus alternatives.** [Dounas-Frazer and Lewandowski (2018), §2 and §§4.1–4.3](https://arxiv.org/pdf/1805.10334) explain iterative comparison and revision of physical-system and measurement-system models and apparatus. Their optics cases distinguish controlling unwanted light, avoiding saturation and revising response models. In §§4.2–4.4 we adapt these alternatives to choose what to repair and under what conditions. The paper's educational investigations support these modeling moves in experimental physics. They leave open the effectiveness of the present cross-case Method.

**Adequacy and computational comparison.** [JCGM GUM-6:2020, §12](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf) distinguishes comparisons with reference situations, computational tests using generated data, fit over the intended range and the adequacy of a simpler model. **Adapt** those distinctions in :4.2 and :4.5: select a comparison for the contribution and claim being repaired. Section :4.3 applies C.11.DUA to its attainable value and cost. The numerical cases are constructed demonstrations using the instrument laws and conditions stated in each case. This source supplies the comparison distinctions, not those instrument laws or performed observations.

**Choosing a measurement.** [Lenth (2015)](https://journal.r-project.org/articles/RJ-2015-016/), [“Theory of estimability”](https://journal.r-project.org/articles/RJ-2015-016/RJ-2015-016.pdf#page=4), gives the row-space criterion in a linear model. We adapt it in §4.3 to choose the coefficients of an extra reading while the observation is still possible. [NIST/SEMATECH §2.3.3.1.2](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3312.htm) uses equally spaced observations and weights that cancel linear drift. We adapt that idea in §4.3. In §5.1 two possible settings both eliminate drift. Testing what the resulting errors can conceal selects one of them. Reopen that choice if the drift law, admissible errors or ability to switch changes.

**Can the reporting rule preserve the answer?** Section 4.3 adapts the absolute change filter in [OPC UA Part 4 §7.22.2](https://reference.opcfoundation.org/Core/Part4/v105/docs/7.22.2) for a single numerical sample with unchanged status, a trigger that includes changes of value and the filter set to `AbsoluteDeadband`. The reference is the last value put in the queue. Check [when the source updated](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.13.1.2) and [what the queue retained](https://reference.opcfoundation.org/Core/Part4/v105/docs/5.13.1.5) before assuming the recipient has that value. The standard specifies the filter. We derive the settings that preserve a required distinction under the delivery assumptions in §4.3. Sending both the reference and the new reading lets the recipient make the comparison directly where time and access permit. Where only the current reading can be sent, even sending it every time can conceal what the recorder knew. Reconsider the comparison when the reference, timing or delivery conditions change.

Trace the influence through both the arrangement and the calculation. A change of model can recover a contribution already present in the readings. A change to the instrument may reveal it or destroy the last comparison that could separate it (§4.3). Reconsider the repair if a cheaper one suffices, the conditions change or a missing influence matters.

### C.16.RM:12 - Relations

- **C.16** supplies measurement, model, work, result and uncertainty meanings.
- **C.16.MR** constructs or revises the measurement relation needed to interpret an indication.
- **C.16.IR** obtains compatible values and determines what the relation and readings resolve.
- **B.5.MPC.R** coordinates repair across the wider physical, mathematical and computational connection.
- **B.5.RR** carries a changed premise through affected reasoning.
- **C.29.2** constructs or repairs a needed computational formulation and its accuracy conditions.
- **C.28** tests the grounds for a causal attribution. Use **C.28.CM** to construct or challenge the causal model when needed.
- **C.11.DUA** compares further inquiry and its attainable contribution to the receiving use.

### C.16.RM:End
