## C.16.RM - Repair a Measurement Model or Arrangement

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.16.RM:1 - Problem frame

Use this pattern when a measurement disagrees with an expected result or cannot distinguish the cases needed for the work. A detector combines a beam with background light. A voltmeter changes the voltage it measures. A program turns correctly recorded counts and times into an incorrect rate. Each situation offers a different place to repair.

**First useful move.** Put the wanted quantity beside the indication and recover the relation used to connect them. Mark the contribution that prevents the wanted answer. If a detector responds to beam plus background, repeating that reading leaves their separate contributions unknown; a reading with the beam removed can make the difference between beam-on and beam-off readings usable.

The Method selects and carries through a change to a measurement model, its computation or the actual arrangement. The useful result is a corrected interpretation, an adequate changed measurement, a conditional design result or a remaining limitation with its effect on the work. C.16 supplies the measurement, model, performed work and obtained-result meanings.

The examples assume elementary algebra, bounds and units. The subject law, calibration and operating conditions come from the relevant physical or other domain practice. Apply an established correction or repair procedure directly when the fault and applicable remedy are known. Use the present Method when the choice of what to change remains consequential.

### C.16.RM:2 - Problem

A disagreement can arise from the measured subject, its description, the instrument, the instrument model or the calculation. Improving the wrong contribution consumes effort while leaving the wanted answer unavailable. Repeated observations can reduce some random effects and preserve a loading error, background contribution or computational mistake.

A change can also alter the quantity being measured. Cooling a specimen to stabilize an instrument may change the specimen property whose value was wanted at the original temperature. Better agreement in the changed situation therefore needs a relation back to the intended use.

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

Follow the disagreement from the wanted result through the indication-producing relations. Compare changes at the contribution that matters, choose a sufficient available repair, and use the revised relation to obtain the result needed by the work.

**Align the question and observations → locate the consequential contribution → compare a model, computation or arrangement change → carry through the selected repair → determine what the revised result supports.**

The starting point can be a known fault, an unexplained discrepancy or a proved inability to distinguish the needed cases.

#### C.16.RM:4.1 - Align the comparison and target

State the quantity or distinction sought, its subject and operating conditions. Put the expected result and obtained indication on a comparable basis: same quantity, time interval, units and relevant preparation. If the expectation concerns an unconnected source but the reading concerns a loaded source, retain that difference in the relation.

Recover how the indication was produced and interpreted. Separate an observed disagreement from an assumed explanation. A temperature-dependent response may come from the subject, sensor or their interaction; the correlation alone leaves those contributions to be distinguished.

Use C.16.MR when the measurement relation itself is missing. Use C.16.IR to find which alternatives fit an available relation and which distinction remains unresolved. A sufficient bound may already answer the question and end the repair attempt.

#### C.16.RM:4.2 - Locate the contribution that could change the answer

Follow the target-to-indication relation far enough to identify the consequential influence or incompatible operation. Ask what each candidate explanation would require changing and what present information bears on it.

| Possible repair location | What to inspect | A useful change |
| --- | --- | --- |
| Subject model | Which interaction, boundary or varying condition is omitted from the predicted quantity? | Include a background contribution or the dependence on the actual preparation. |
| Instrument model | How does the instrument respond in the range and conditions used? | Include loading, offset, saturation or a calibrated nonlinear response. |
| Computation | Does the implemented operation evaluate the intended relation with its units, domains and required accuracy? | Correct a unit conversion, retained branch, numerical approximation or aggregation interval. |
| Subject arrangement | Can a relevant condition be controlled while retaining the target or a usable relation to it? | Shield an unwanted input or hold a consequential condition stable. |
| Measuring arrangement | Can a different interaction or indication distinguish the needed alternatives? | Change the input resistance, operating range, observation timing or reference measurement. |

The table locates choices; the domain Method supplies the physical law or diagnosis that makes one choice appropriate. A common influence can cross several rows. For example, a change in illumination can alter both the subject response and the detector response.

Suspect a computational fault? Derive what the calculation should return. Compare units, intermediate results and branch conditions on the affected input. Use a separate known-answer case if you need to isolate or exercise an operation. Test the adequacy of the underlying relation separately.

#### C.16.RM:4.3 - Compare changes by their predicted contribution

Compare feasible changes on the **same target**. Revise the relation for each change. What would it let us determine and what evidence could it erase? A new parameter can represent a missing effect yet remain unknown. A physical change can remove that effect or reduce it enough to bound it.

A difference measurement is useful when the target changes between two observations in a known way while the influences being cancelled remain sufficiently stable. A larger input resistance is useful when the loading relation shows how much it reduces the consequential error. Repeating an unchanged observation needs its own error or dynamics account to support a narrower conclusion.

Prefer an available comparison or a small reversible change when it can settle the repair choice. If two explanations predict the same indication under every condition of the proposed test, a deterministic reading cannot distinguish them. For probabilistic predictions compare likelihoods for the recorded value, or the probabilities assigned to its reported interval or category, as appropriate. A result possible under both explanations can still favor one. Use C.11.DUA to compare the gain from an attainable observation with its effort and delay.

The needed conclusion sets the reach of diagnosis. Replacing a defective assembly and obtaining the required response may restore the measurement without identifying which internal component failed. Retain the unresolved cause if later reliability, maintenance or causal explanation depends on it. Use C.28 when the required result is a causal attribution.

**What will be lost when we put things right?** Work back from the intended use. Could two different original states leave identical evidence after the change? Include surviving traces elsewhere. [What would even a perfect later observation fail to distinguish](56-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm461---what-can-the-response-still-tell-us-about-the-past)? Look for an unchanged reference, an earlier reading or a comparison still possible with both arrangements. Check [which changes still permit an answer](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases). To explain why an indication changed, include effects on both subject and instrument.

**What must we keep now?** Can the earlier and later observations together give the required answer? Suppose they determine one exact answer, all combinations are possible and the message is the only early evidence retained. Assume the message cannot affect the later observation. Group early readings requiring the same answer for every later reading. One message per group suffices. Different groups need distinct messages because some later reading requires different answers. For an estimate within tolerance, look instead for one acceptable estimate across the possibilities the recipient cannot distinguish (C.29.1 §4.4). Can the first observer tell which message to send? Can the recipient obtain and use it in time?

For example, did at least seven of ten parts arrive clean? Eight are about to be washed. The other two are sealed in another container until later. Suppose we can inspect the first eight now. Only our message about them will survive. The last two will stay as received. Every combination is possible. Send just [how many clean parts we still need](59-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer).

| Clean among the first eight | What to tell the next inspector |
|---|---|
| 0–4 | Already impossible |
| 5 | Need both |
| 6 | Need at least one |
| 7–8 | Already enough |

Four messages suffice. For two different rows the smaller achievable number of clean parts still needed gives opposite answers. Stop at seven clean or four dirty. After six clean and one dirty we still need the eighth inspection. A shorter record can take just as much work to obtain.

If the first inspection was missed, a wash that erases every trace of dirt leaves the same parts clean however many arrived dirty. A replacement part needs a separate basis for any claim about this shipment. If the recipient may need to locate the dirt or change the threshold, reconsider what to keep before washing.

#### C.16.RM:4.4 - Carry the selected repair through the measurement

Keep the target and receiving question fixed while revising the selected contribution. If an alternative target or operating condition is acceptable, make that change part of the receiving decision and derive the relation for the new use.

For a model repair, include the consequential influence and obtain its value, range or relation from available information. An added correction term needs that basis. Carry any remaining uncertainty into the sought result.

For a computation repair, correct the operation and recalculate the affected results from retained inputs. Reuse observations whose meaning and conditions still fit. Identify outputs that depended on the incorrect operation so that subsequent comparisons use the repaired result.

For an arrangement change, derive how preparation, interaction, indication and calibration are affected. An attenuator can move a detector out of saturation while introducing an attenuation factor and its uncertainty. A shield can remove ambient light while changing alignment. Retain the conditions that make the new relation appropriate.

A planned change supports a conditional result. Once performed, use the resulting observations and conditions to interpret that measurement. Older observations can still answer their original question or be reinterpreted through a supported revised relation.

#### C.16.RM:4.5 - Test the repaired contribution at the needed scope

Choose a comparison capable of exposing the defect. For computation check the same mathematical input independently. For an omitted influence use a reference condition, intervention or existing contrast. Hold other influences fixed or account for them. For an arrangement change establish what actually happened to the subject and the instrument.

Recalculate under the revised relation with its consequential uncertainty (C.16.IR). A closer match can still leave rival answers. For a range claim cover the intervals as well as any critical boundaries. A monotonicity argument may let endpoints settle an interval. Where the result remains open, revisit the influence, narrow the claim, change the use by agreement or stop.

#### C.16.RM:4.6 - Return the usable result

Give the supported value or comparison, applicable conditions and consequences. Tell anyone who could still rely on the old interpretation why it changed. Stop once this use is covered. Justify further investigation of a wider range or the origin of a fault by what that work could change.

### C.16.RM:5 - Archetypal Grounding

#### C.16.RM:5.1 - Separate a beam from background and detector offset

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

A possible arrangement repair is to shield the receiver from ambient light while preserving the beam at the detector. Under A = 0 and the same g and b, a new beam-on reading of 8 mV would also give I = 3 mW. That value is conditional until the new measurement is performed.

Suppose instead that the shield removes ambient light but transmits a known fraction alpha = 0.9 of the original beam. With the same g and b, a new reading of 7.4 mV gives (7.4 - 2)/2 = 2.7 mW for the transmitted beam. Recover the original beam through the changed relation:

`I = (r - b)/(g*alpha) = (7.4 - 2)/(2*0.9) = 3 mW.`

If the transmission fraction is unknown, this new reading alone leaves the original beam unresolved. The earlier on/off observations still support their result of 3 mW. The shield's changed interaction must be included in any conclusion drawn from the new measurement.

**What if we are about to fit the shield?** Suppose we have kept only the original 12 mV reading. We also need to explain how much of it came from ambient light and how much from the electronic offset. The shield blocks ambient light and transmits the beam unchanged. If the beam, gain and offset stay fixed, a shielded reading of 8 mV would attribute the missing 4 mV to ambient light. A capped reading afterwards could still give the original offset.

Now suppose fitting the shield also resets the offset to zero. With the same gain and the beam still at 3 mW, the new reading is 6 mV. The old 12 mV fits both 2 mW of ambient light with a 2 mV offset and 1 mW with a 4 mV offset. Capping the receiver afterwards gives zero in either case. A capped reading **before** the reset would have separated the two. With the shielded beam reading and the original total it would also have let us calculate the original ambient contribution. Whether we need to take that extra reading depends on which question we want to answer.

**Return to the original pair of readings with the receiver exposed.** We had 12 mV with the beam on and 6 mV with it off. Is I at most 3.2 mW? Suppose each reading has an arbitrary additive error between −0.1 and 0.1 mV. The gain g, ambient power A and offset b remain fixed between the two readings. The difference before measurement error is between 5.8 and 6.2 mV, giving 2.9 ≤ I ≤ 3.1 mW. This settles the question. Drift in A between on and off would add a further term. Alternating readings reduces that uncertainty only with a supplied account of the drift.

#### C.16.RM:5.2 - Reduce loading enough to settle the question

**Is the open-circuit voltage E at most 10.5 V?** With internal resistance 0.8 to 1.2 MΩ, the [ideal reading](28-c-16-mr---construct-a-measurement-relation.md#c16mr51---recover-an-open-circuit-voltage-from-a-loaded-indication) of 5 V at 1 MΩ gives 9 to 11 V. We could tighten the resistance bound or reduce the loading.

Suppose a 100 MΩ meter in range reads 9.9 V. With the same model and resistance limits,

    9.9(1 + 0.8/100) ≤ E ≤ 9.9(1 + 1.2/100).

Thus 9.9792 ≤ E ≤ 10.0188 V. With a reading error bounded by ±0.1 V, the bounds become 9.8 × 1.008 = 9.8784 V and 10.0 × 1.012 = 10.12 V. The second reading settles the question **at its own time**. For a limit of 10.1 V the error matters.

**Back to the first moment.** Even if the source changed, proof that the voltage fell by at most 0.38 V since then gives the required upper bound of 10.5 V. Without any link, the first reading still allows 11 V. If voltage and resistance both stayed fixed, use [both readings together](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir51---one-source-two-loads-and-an-unidentified-influence).

#### C.16.RM:5.3 - Recompute a rate from retained observations

A flow logger counts one pulse per litre. At two pulse events it shows 120 pulses at 10,000 ms and 180 at 40,000 ms. With no misses or resets, 60 litres passed in 30 seconds. The program reports an average of 0.002 L/s. Inspect the calculation. Here it divides 60 by 30,000 and labels the quotient L/s.

With N pulses in t milliseconds (t > 0), N/t gives L/ms. In L/s the rate is N/(t/1000) = 1000N/t. Either conversion gives 2 L/s here. Keep fractional seconds. For 1000 < t < 2000 ms, truncating to one second overstates any positive rate.

Recompute affected intervals from the retained counts and times. There is no need to repeat the flow to fix this conversion. Whether the meter counted each litre and the clock kept time still depends on their calibration and performance.

### C.16.RM:6 - Bias-Annotation

The examples separate influences with simple relations and supplied conditions. Coupled effects, nonlinear response, drift, hysteresis or uncertain model structure can require richer diagnosis and uncertainty Methods. The pattern identifies where those contributions become necessary. Use the relevant domain Methods for their detailed treatment.

The method favors a repair sufficient for the receiving use. A fault investigation concerned with reliability, causal explanation or a wider operating range can require work beyond restoring one useful reading. Keep that broader question explicit when it governs the effort.

### C.16.RM:7 - Conformance Checklist

- **CC-C16.RM-1 - Comparable question.** The wanted quantity, actual indication, expectation and relevant conditions support the comparison being made.
- **CC-C16.RM-2 - Repair location.** The proposed change acts on a contribution capable of altering the unresolved answer.
- **CC-C16.RM-3 - Choice basis.** Available comparisons, domain relations or proportionate further inquiry support the selected repair.
- **CC-C16.RM-4 - Target continuity.** Does the change preserve the intended target or support the agreed new use? For a claim about an earlier state, what still relates the evidence to that state?
- **CC-C16.RM-5 - Dependent results.** Changed models, computations, calibration and observations are carried through the affected interpretation.
- **CC-C16.RM-6 - Adequate test.** The comparison can expose the addressed defect and supports the range or result claimed.
- **CC-C16.RM-7 - Useful completion.** The returned result and remaining uncertainty answer the receiving question or state the consequential limitation.

### C.16.RM:8 - Common Anti-Patterns and How to Avoid Them

| Failure in these situations | Consequence | Repair |
| --- | --- | --- |
| Repeat a mixed signal and average it | The stable background remains in the result. | Cancel, estimate or control the consequential contribution through a justified relation. |
| Add an unknown correction without a way to bound or determine it | The formula changes while the target stays unresolved. | Obtain the missing relation or choose an arrangement that limits the influence. |
| Improve agreement by changing the wanted subject condition | The new reading answers a different question. | Preserve the target or derive the relation connecting the changed condition to it. |
| Treat an implementation test as confirmation of the physical model | Correct arithmetic is used to support an untested subject premise. | Match the comparison to the contribution whose adequacy is in question. |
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

**Model and apparatus alternatives.** [Dounas-Frazer and Lewandowski (2018), §2 and §§4.1–4.3](https://arxiv.org/pdf/1805.10334) explains iterative comparison and revision of physical-system and measurement-system models and apparatus. Its optics cases distinguish controlling unwanted light, avoiding saturation and revising response models. **Adapt** these alternatives into :4.2–4.4's choice of repair location and conditions. The paper's educational investigations support these modeling moves in experimental physics; they do not establish the effectiveness of the present cross-case Method.

**Adequacy and computational comparison.** [JCGM GUM-6:2020, §12](https://www.bipm.org/documents/20126/2071204/JCGM_GUM_6_2020.pdf) distinguishes comparisons with reference situations, computational tests using generated data, fit over the intended range and the adequacy of a simpler model. **Adapt** those distinctions in :4.2 and :4.5: select a comparison for the contribution and claim being repaired. Section :4.3 applies C.11.DUA to its attainable value and cost. The numerical cases are constructed demonstrations using the instrument laws and conditions stated in each case. This source supplies the comparison distinctions, not those instrument laws or performed observations.

Trace the influence through both the arrangement and the calculation. A change of model can recover a contribution already present in the readings. A change to the instrument may reveal it or destroy the last comparison that could separate it (§4.3). Reconsider the repair if a cheaper one suffices, the conditions change or a missing influence matters.

### C.16.RM:12 - Relations

- **C.16** supplies measurement, model, work, result and uncertainty meanings.
- **C.16.MR** constructs or revises the measurement relation needed to interpret an indication.
- **C.16.IR** obtains compatible values and determines what the relation and readings resolve.
- **B.5.MPC.R** coordinates repair across the wider physical, mathematical and computational connection.
- **B.5.RR** carries a changed premise through affected reasoning.
- **C.29.2** constructs or repairs a needed computational formulation and its accuracy conditions.
- **C.28** supplies a causal account when identifying the cause is the required result.
- **C.11.DUA** compares further inquiry and its attainable contribution to the receiving use.

### C.16.RM:End
