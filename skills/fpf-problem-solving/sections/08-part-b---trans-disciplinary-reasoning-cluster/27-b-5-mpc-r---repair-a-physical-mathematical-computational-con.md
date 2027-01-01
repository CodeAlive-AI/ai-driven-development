## B.5.MPC.R - Repair a Physical-Mathematical-Computational Connection

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.MPC.R:1 - Problem frame

Use this pattern when a physical question has an attempted answer, but the physical account, mathematical reasoning, computation or observed execution no longer fit together. A requested result may have changed, a command may produce an unexpected motion, or an observation may fail to distinguish the physical possibilities that the answer assumes.

**Where did the answers part company?** Start with what the recipient needed and what they actually got. Trace each back to the quantity or action it concerns. At the first difference, put both on the same basis if you can. Does the disagreement persist?

The result is a repaired connection and its consequence for the physical question, or a located incompatibility that directs the next contribution. The method specializes B.5's reasoning revision for the joint work described by B.5.MPC. B.5.RR supplies the general treatment of affected reasoning, shared prerequisites and sufficient alternatives.

The practitioner needs the subject knowledge required to interpret the contributions, or access to that help. Use a known adequate correction when its conditions fit. Use B.5.MPC when the joint account has yet to be constructed. A fault located within one discipline can proceed through that discipline's diagnostic or repair method.

### B.5.MPC.R:2 - Problem

Local success can survive a failed joint answer. The computation can be correct for its input even when the apparatus cannot prepare that input, the representation loses a distinction the physical question requires or the observation changes the very condition we mean to recover.

Improving the successful contribution alone may leave the failure intact. Numerical accuracy cannot extend the range of an actuator. Repeating a measurement cannot separate physical states that still yield the same record under the allowed repetitions.

The difficulty is to locate which connection fails and change the contribution that can repair it. Several accounts may explain the same discrepancy, so an observed disagreement must not be assigned to a component before the available reasoning distinguishes those possibilities.

### B.5.MPC.R:3 - Forces

| Force | Tension |
| --- | --- |
| Local correctness and joint usefulness | A valid result can answer a question different from the receiving physical question. |
| Stable relations and changed unknowns | The physical relation can serve several questions, but each may require a different computation. |
| Observation and intervention | Obtaining an indication can change the state or conditions whose behavior is being inferred. |
| Economical repair and unresolved alternatives | A short correction can suffice; an ambiguous discrepancy may need a discriminating observation or a conditional result. |
| Abstraction and realizable operation | Mathematical possibilities can exceed the preparation, timing or range of the available apparatus. |

### B.5.MPC.R:4 - Solution

Keep the receiving physical question in view while tracing the failed connection:

**What changed or failed to agree? Do the answers concern the same physical question? Trace each back through what was done, computed and assumed. Where does the connection fail? What would distinguish the remaining explanations? If we need a repair, what change would work under all of them? Follow it through every affected step. What does the result now let us say or do?**

A known physical change, a failed calculation or an observation can each be the starting point.

#### B.5.MPC.R:4.1 - Compare results for the same physical question

Name the physical difference that the answer must resolve and the conditions under which it is wanted. Put the attempted result beside the changed request or observation. Recover the participants, units, times and operating regime needed to compare them.

If the conditions differ, use the physical account to express both results under conditions they can share. Compare again. If the disagreement disappears, identify which change of conditions mattered and where the original result can still be used. If no such comparison is warranted, establish the missing relation before attributing the discrepancy to either result.

If the question changed, distinguish the new givens from the quantities to determine. [Solve the interpreted relation for the new unknowns](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression). Can the apparatus realise any of the solutions? Section 5.1 changes the unknown and then checks the interval of operation.

For a claim about performance, recover the observation and its measurement relation. Which event does the observation establish? If that event can occur without the required effect, seek evidence of the effect itself or establish what connects the events. Use the [two models](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc42---propose-the-physical-account-and-the-observations-it-needs) to decide whether you have established a discrepancy. If so, [separate the possible failures](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc46---which-contributions-do-we-need-together-and-which-can-replace-one-another) of each model and each apparatus (§5.3).

#### B.5.MPC.R:4.2 - Recover what each contribution supplies to the next

Start at the mismatch and follow the needed relations in both directions. Ask what the receiving operation takes as input, what the supplied result represents and which condition permits that use.

The following questions distinguish common repair locations. Use the ones that can explain the disagreement.

| Connection to inspect | Question that can locate a repair |
| --- | --- |
| Physical account to mathematical formulation | Which interaction, boundary or operating assumption licenses this equation or constraint? |
| Mathematical formulation to computation | Does the procedure obtain the quantity or property requested, with the required constraints and approximation? |
| Representation to another representation | Trace the quantity or operation the user needs through the conversion. Check what can still be distinguished and done. For apparent movement, put the readings on a common reference or carry the possible change of origin into the displacement (§5.4). |
| Computation to executing arrangement | Can the arrangement prepare the input, perform the operation and finish with the state or result being used? |
| Observation to physical inference | Which physical possibilities can produce this indication under this measurement procedure? |

Explain an unresolved connection in the notation. Use B.5.RA to recover a needed argument and B.5.RC to recover a construction. C.29.1 compares mathematical transfers; C.29.2 constructs a computation; C.29.3 compares a computation with its realization. Their results answer the corresponding rows, while the physical question determines which row matters.

**Can we carry out the disputed expression?** Write the operation as a procedure. Give it only the arguments and state available at the call. Is each argument a quantity, a function or the value of a function at a specified event? Which arguments can vary independently? For a partial derivative, vary just the specified argument. To find the rate of change along an actual path, supply all the changing arguments before taking that derivative along the path. Interchanging substitution and differentiation can change the question. At each implicit step ask what would supply the value, at what time and with what reference. A missing argument can send us back to the observation or execution rather than the algebra (§5.1).

Keep shared premises visible. Agreement between an analysis and a simulation that assume the same physical condition cannot establish that condition. Where the calculation used one value twice, what kept it the same in the device? Give the occurrences separate names ([B.5.MPC §4.3](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression)) and derive how the answer depends on both. What would keep the change between them from mattering? Try holding the reference fixed, measuring its change while the subject stays fixed, or using a relation in which the reference cancels. If both can change together, return to the joint possibilities (§4.3).

#### B.5.MPC.R:4.3 - Locate the incompatibility without guessing its cause

Derive a consequence that distinguishes the accounts. A value outside the admitted range rules out that command. A value within range can still have the wrong unit or origin (§5.4). Two physical inputs that produce identical data but need different answers expose a limit of inference.

**Use the reason for ambiguity to design a measurement.** Suppose we need the exact answer about the earlier state. Take settings we can apply in every remaining case. Count silence at the decision deadline as a possible report when it can occur. Write down how two conditions requiring different answers could give the same report. Leave the setting free. For which settings could the reports still coincide, allowing for timing, error and what the recipient will actually receive? Exclude those settings for that pair. For an exact determination in one observation, use a setting left after all conflicting pairs. Any excluded setting admits a misleading coincidence. At any remaining setting, a possible report determines one answer. If every setting fails, [look for an earlier response to the difference](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable) or ask what several observations could establish together. See §5.2 for the choice of a further observation.

**For uniform sampling**, check what reaches the converter after input conditioning. Taking a sample as the time origin on a grid of `f_s` samples per second, changing a sinusoid’s frequency by an integer multiple of `f_s` adds whole cycles at each step. Reflection about half the sampling rate can also reproduce the samples with a suitable phase. For an entire band from zero to `B`, take `f_s > 2B` to exclude these aliases within the band. At equality a sine at the upper edge can vanish at every sample. Check what the analogue input admits from outside the band. Suppress interference before sampling or change the rate while preserving what we need to measure. A finite record with noise can still leave the decision open. If only a few alternatives remain, derive which additional sample would separate the **required answers** (§5.2).

**Must we settle what happened before we can act?** Several actions may be acceptable. For each possible report look for one that works across all remaining conditions ([B.5.MPC §4.3](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression)). Work back from each acceptable effect to the settings the device would accept in that condition. The same setting can produce different effects. If we have to send one command before we can tell the conditions apart, which settings work throughout? Try another way of specifying the action. What change of reference would alter the effect of an absolute target? What earlier action would alter the total after an increment? For either form what might still move after the command? [Derive how much uncertainty can remain](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement). A sufficient bound can settle the command. Preserve any evidence needed for a separate finding, and make any required observations. Compare the full cost of a further optional observation with what it could change (C.11.DUA).

**Whose state did we measure, and when?** To infer a condition before a probe, take each possible earlier state through the actual interaction, including elapsed time and any command that stayed in force. Keep the histories that could have produced the report. Read the earlier quantity from the beginnings of those histories. To choose what to do now, use the states and options they leave. A probe can remove a difference before recording it, or leave evidence of a condition it has already changed ([C.26.1 §4.4](../09-part-c---kernel-extension-specifications/49-c-26-1---probe-coupled-boundary-interaction.md#c26144---boundary-interaction-under-concern-and-operational-sequence)). Section 5.3 works back through such an interaction.

For a further observation, work out what could still differ at the next opportunity. If two histories reach the same state, any operation depending only on that state under the same conditions gives the same possibilities for both. To tell their beginnings apart seek a trace outside that state. For the next run take the observation before the histories converge.

#### B.5.MPC.R:4.4 - Construct the repair that the receiving use needs

To explain a past failure, recover what distinguishes its possible causes on that occasion. To restore a required behaviour, take each remaining explanation in turn. Follow the proposed operation to the first point where it could fall short of the need. What would still have to reach its recipient? Try changing how that contribution is obtained, or supplying it by another means that can work despite the suspected failure ([B.5.MPC §4.4](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc44---obtain-a-sufficient-consequence-or-construct-its-computation)). Derive which changes would work for each remaining cause and look for one you can carry out in time that works under all of them. One change that works throughout can restore behaviour while the cause remains open. Check whether an explanation is also due. For future operations derive the required range from the permitted inputs, timings and uses. Establish the conditions the repair restores throughout that range and why they suffice (§4.5).

- If the requested unknown changed, retain the interpreted relations, release the former fixed value where appropriate and derive the new computational direction.
- If a representation merged cases that the question must distinguish, retain the missing information, obtain a different observation or use a result that the merged representation supports.
- If the procedure uses the wrong operation, constraint or approximation, replace that part and establish the property the receiving use needs.
- If the physical or measurement account omits a consequential interaction, model that interaction or change the arrangement so that the retained account applies.
- If execution differs in preparation, range, state or completion, revise that part of the realization or choose an available realization that supplies the required behavior.

An expression of an equation states a relation; an assignment or solver performs a chosen operation. Keep the equation's meanings when generating or editing that operation. Take the simultaneous relations before choosing a direction of computation. Recover the domain and any initial conditions. Where a transformation drops a branch, what excludes it physically? If it adds solutions, test them against the original relations. To choose between remaining solutions we may need further observations or an explicit choice. Apply the same checks to a procedure generated by a modelling environment (§5.1).

Compare the repair with other ways to deliver the same effect on the same terms. What can we achieve without changing the equipment? Which observation could change our choice? If a proposed repair works only after revising the target or terms of delivery, take that choice to whoever can authorise the change.

#### B.5.MPC.R:4.5 - Carry the repair through its dependents

Use B.5.RR to derive the affected consequences. Reuse contributions whose conditions and meanings fit; revise each needed use of a changed shared premise.

For a mathematical change derive the property the receiving operation needs. For numerical work [carry the error into the physical effect](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc44---obtain-a-sufficient-consequence-or-construct-its-computation). If the remedy intervenes before a predicted failure, preserve the old plan and the relation that exposed the conflict. What had to change to remove it? Assess the resulting behaviour under the revised plan ([C.43 §4.6](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4346---use-subsequent-evidence-to-revise-the-relevant-dependency)). For an execution claim compare the prepared state, operation and interpreted observation with the intended result.

If the comparison fails, follow the remaining disagreement. Return the supported result and the gap to whoever can choose whether to obtain more information or revise the question.

#### B.5.MPC.R:4.6 - Return the physical consequence and the next useful action

State what can be understood, constructed or changed. Return a usable command, corrected interpretation, realizability bound or a remaining ambiguity with what it leaves open about the effect, cause or choice.

When dividing work, identify the quantity, conditions and contribution needed at the failed connection (A.15.9). Who chose the observation, who could change the apparatus and what did the recipient use? If the answer came from a supplier, recover the operation needed to design the **next** observation. Can the developer perform it, arrange the measurement and obtain the result in time? A missing operation can become the subject of the next inquiry (B.5).

### B.5.MPC.R:5 - Archetypal Grounding

These are constructed cases under stated models. They demonstrate different repair locations and the contributions that follow from them.

#### B.5.MPC.R:5.1 - A robot receives a new deadline, then keeps moving during a pause

[Change the unknown](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression) without changing the motion model. A robot must travel `d = 1 m` along a straight guide. Its drive calls the dimensionless setting `u` “power”. It does not measure watts. Assume constant speed `v = ku`, with `k = 0.2 m/s` and `0 < u ≤ 0.8`. Start and stop are immediate. From `d = vT`, the duration at a given setting is `T = d/(ku)`, hence 10 s at `u = 0.5`. For a given duration solve instead for `u = d/(kT)`. At 5 s the required `u = 1` exceeds 0.8. At the highest available setting the trip takes `1/(0.2 × 0.8) = 6.25` s. No lower setting is faster. Can the requester accept this deadline? Compare the cost of waiting with that of obtaining a faster drive.

**What does a change of duration do to the distance?** Write `travel(u,T) = kuT` (§4.2). Keeping the setting fixed, the rate of change with duration is `ku`. If a planner selects `u(T) = d/(kT)` for each permitted duration, substitute that function first. Now `travel(u(T),T) = d` and the derivative is zero in the interior of the feasible range. This compares different plans. It does not say that the robot stands still during any one trip.

Suppose the requester chooses 8 s. The controller applies `u = 0.625`, giving 0.125 m/s, counts eight seconds of active program execution and issues stop. During diagnosis a debugger freezes the program and its timer for three seconds. The output stays active. Motion lasts eleven seconds and covers `0.125 × 11 = 1.375` m.

Write the stopping rule as “while running, issue stop when `elapsed()` reaches eight seconds”. Which clock supplies `elapsed()`? Even with a clock that keeps time, can the frozen program issue stop? The calculation predicted travel during eight seconds of motion. The measurement covers eleven. Comparing them as if the intervals agreed would send us back to the wrong calculation. If pauses can occur in service, what can still stop the motor? For example, start an independent timer with the command. If it keeps running through the pause and cuts off the command after eight seconds of physical time, the robot travels `0.125 × 8 = 1` m even with that pause. If control can fail during a pause, try another way to stop the drive in time. If the trip would have to change, find out from the requester what depends on the distance and arrival time and who can agree to a revision.

For actual operation check the applicable timing and displacement, including uninterrupted operation when claimed. A stopping delay or speed transient would change the prediction. Acknowledging stop does not measure displacement. Reconsider the relation in §4.1 if the time in motion differs from the time commanded.

#### B.5.MPC.R:5.2 - A correct spectrum calculation answers an ambiguous physical question

A spectrum calculation returns a 10 Hz component from uniform sampling at 100 samples/s. The earlier account admitted a single sinusoid below 50 Hz. After an apparatus change, frequencies from 0 to 120 Hz are possible. What does the same sampled sequence now establish?

Suppose the samples match a 10 Hz unit cosine and the signal has the form `cos(2πft)` with that same time origin and phase. At `t = 1/100` s the reading requires `cos(2πf/100) = cos(2π·10/100)`, hence `f = 100k ± 10` Hz for integer k. Only 10, 90 and 110 Hz remain. Each gives the same samples at **every** integer multiple of 1/100 s by periodicity and evenness. More samples on that grid or a more precise spectrum calculation cannot separate them. All exceed 5 Hz. Do they exceed 50 Hz?

**Suppose the developer can request one extra sample from the same signal.** For any two remaining frequencies f and g the readings coincide exactly when `(f − g)t` or `(f + g)t` is an integer. This is the same cosine identity that exposed the ambiguity. Now use it to choose the sampling time.

* At 1/200 s the sign answers the 50 Hz question. It is positive for 10 and negative for 90 and 110. The latter two readings coincide because the frequencies sum to 200 Hz.
* To identify the frequency, suppose the instrument offers delays of the form `1/m` s for positive integers m. Cross out every m that divides a pairwise difference (80, 100, 20) or sum (100, 120, 200). If 160 is available it survives, so request 1/160 s. The three readings differ. A service reporting just the sign still merges 90 and 110. Ask for the distinguishable readings while they are available.

These times are relative to the original phase. If the first opportunity has passed, adding any whole number of tenths of a second preserves the three predictions while the signal continues unchanged. If only the old record survives, the ambiguity remains.

For a new acquisition across the whole band, sampling at 300 samples/s places it below half the sample rate. Three seconds at 90 Hz contain 270 cycles, giving a 90 Hz component under the ideal conditions. To infer the earlier frequency, establish its persistence or obtain independent evidence about that interval. Check the input path, timing, phase assumptions and whether reading errors can erase the separation. Filtering out the signal of interest changes the question. Return to the acquisition and separation tests in §4.3 if the candidate observations or their errors change.

#### B.5.MPC.R:5.3 - The voltmeter changes the circuit being inferred

An ideal 10 V source drives two 1 MΩ resistors in series. The wanted quantity is the midpoint voltage before a meter is connected. The divider relation gives 5 V.

A voltmeter with 1 MΩ input resistance is connected between the midpoint and the lower terminal. In the connected circuit it lies in parallel with the lower resistor. Their combined resistance is 0.5 MΩ. The divider construction gives:

V_mid=10\*0.5/(1+0.5)=10/3 V.

The indicated value can agree with the connected-circuit model. Comparing it directly with the unloaded prediction had omitted the meter's interaction. Here the instrument obeys its own model. It is the assumed circuit during observation that must change (§4.1).

One repair is inferential: with these resistor, source and meter models, recover the unloaded value from the model, keeping its conditional status. Another is experimental: try increasing the meter’s input resistance. For a meter whose input resistance in MΩ is the number `R`, the lower branch now has resistance `R/(1 + R)` in MΩ. Substituting it in the divider gives `10R/(1 + 2R)` volts. The shortfall from 5 V is `5/(1 + 2R)` volts. Compare the predicted departure from 5 V with the error the use permits, allowing for the meter’s own uncertainty. For instance, if loading alone may cost at most 0.1 V, solve `5/(1 + 2R) ≤ 0.1`. This requires `R ≥ 24.5`, so the meter must present at least 24.5 MΩ. Merely repeating the reading leaves the same load connected.

The result tells the practitioner which voltage was observed and how the wanted voltage can be obtained. A different observed value may require revisiting the assumed source, resistor or instrument behavior through their subject methods. Use §4.3 to separate the earlier state from the one that produced the reading.

#### B.5.MPC.R:5.4 - A motion command changes its unit and starting point

In C.29.3's robot case, the effective wheel radius is 0.05 m, ten motor revolutions turn the wheel once, and the interface counts 1,000 increments per motor revolution. A two-metre displacement requires a total of 63,662 motor increments after rounding. C.29.3 handles sending that total through the available command field.

Now change the radius to 0.06 m and the interface to an absolute wheel-position target. It counts 1,000 units per wheel revolution, reads 3,000 and admits targets from 0 to 65,535. The requested forward displacement remains 2 m. Assume rolling without slip and completion at the commanded count.

The target q and initial reading 3,000 count wheel position from one zero. With no reset or wrap, the displacement in metres is

`d = (q − 3,000) × 2π × 0.06 / 1,000`.

Invert for the increment. The required `2 × 1,000 / (2π × 0.06) ≈ 5,305.16477` counts round to 5,305. Add the initial reading. The target 8,305 fits and gives about 1.99993788 m. Compare this command’s shortfall of about 62.12 μm with the permitted error. The half-count bound of about 188.5 μm covers every rounding here and may be too loose to decide this command. Reusing 63,662 as the absolute target would pass the range check and give about 22.8690 m. Repair the radius, the relation of wheel motion to counts and the use of initial state together.

**Could the zero change before execution?** Suppose the zero moves `s` counts forward and then stays fixed. The starting position now has count `3,000 − s`. Reaching the same rounded endpoint requires `q = 8,305 − s`. Check the range again.

**Can we move without finding out?** Suppose the shift is zero or one count and the allowed error is 320 μm either way. Send 8,305. From 3,000 the wheel advances 5,305 counts, about 62 μm short. From 2,999 it advances 5,306 counts, about 315 μm over. Both meet the requirement.

Tighten the tolerance to 300 μm. Only an advance of 5,305 counts works. One count less falls short by about 439 μm and one more overshoots by about 315 μm. Each further step increases the error on that side. The two possible starts require different absolute targets, 8,305 and 8,304. Greater precision in calculating the circumference cannot tell us which to send.

How could the device supply `s`? Hold the wheel still across the reset. Its physical position cancels, so subtract the reading just after the reset from the one just before it. With unknown motion during the reset that subtraction confounds the motion with the shift.

**Would one more position reading suffice?** Keep the original start and the 300 μm tolerance. Compare no change with a one-count advance during a one-count forward shift of the zero. The new reading is 3,000 in both cases. In the first we need target 8,305 or an increment of 5,305. In the second the original start now reads 2,999. We need target 8,304 or another 5,304 counts. Even an exact new position reading of 3,000 leaves both choices unresolved.

What could we hold fixed instead? Keep the zero fixed through execution and an absolute target of 8,305 still gives the required total even if the wheel has already advanced one count. Hold the wheel still until the command starts and a single increment of 5,305 works even if the zero shifted. These conclusions assume both routes are allowed and the device can complete the chosen command in time. With a changed starting count check whether the old target [still fits the tolerance](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement). With a new radius or scale reopen the conversion. Check preparation and completion (C.29.3). Slip or incomplete motion still requires a physical or execution repair.

### B.5.MPC.R:6 - Bias-Annotation

The cases use elementary models so the connection can be worked. Nonlinear dynamics, statistical observations or coupled physical computations can require more demanding subject contributions. Preserve their interaction and uncertainty conditions when applying the same repair method.

A visible software failure can attract attention even when the computation is correct and its physical interpretation is wrong. Compare the meaning of the input and output before choosing a programming repair.

### B.5.MPC.R:7 - Conformance Checklist

- The attempted and wanted results concern a stated physical question and comparable conditions.
- The contribution supplied at the disagreement has an interpretable meaning and receiving operation.
- The repair distinguishes a located incompatibility from an unresolved diagnosis.
- Shared premises remain visible across calculations, simulations and observations.
- A diagnosis establishes where the connection fails or what the available evidence can distinguish. A commissioned repair changes the responsible connection, procedure or realization, or obtains agreement to a revised result.
- The recipient can tell what follows for the original question. Where a repair changes dependent conclusions, they are reworked and returned at the supported scope.
- The receiver can perform the next action or identify the missing contribution. For a new measurement, the distinction needed must survive both acquisition and reporting.

### B.5.MPC.R:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Consequence | Repair |
| --- | --- | --- |
| Solve for the former unknown | A correct formula answers the old question. | Retain the relation and select the givens and unknowns again. |
| Refine the computation of ambiguous data | The physical alternatives remain indistinguishable. | First check whether one answer or action already suffices. If the distinction matters, work back from the conflicting answers to an observation and report that would separate them. State what the old data leave open (§4.3). |
| Equate time counted by a program with time under a physical command | An actuator can keep moving during a debugger pause. | Trace what keeps acting, which clock advances and what can stop the action in time. Recalculate the effect over the interval it actually lasts (§4.2, §5.1). |
| Treat a probe as passive despite its coupling | The observed system differs from the modelled unobserved arrangement. | Include the probe interaction or change the measurement. |
| Switch algorithms while retaining the disputed physical premise | The alternative preserves the same failure. | Trace the disputed premise through the new calculation. Establish it for the apparatus or use a method whose conclusion holds without it. |

### B.5.MPC.R:9 - Consequences

The method makes a failed joint answer useful: the disagreement can reveal a range limit, a lost distinction, an omitted interaction or a missing construction. It also supports division of work by the contribution needed at the failed connection.

The cost is reconstruction across disciplinary boundaries. A sufficient conditional result or a known correction can keep that effort small. Where several causes remain compatible with the evidence, the result can remain a bounded diagnostic question.

### B.5.MPC.R:10 - Architectural Rationale

The common revision method B.5.RR follows affected reasoning. This specialization adds the recurring correspondences that a physical application consumes: a physical account expressed mathematically, an interpreted computation and a realized or measured operation. It lets the practitioner choose the repair that can change the physical answer.

Working from the disagreement can settle the question with a bound or identify the observation that must change.

The physical and mathematical accounts need each other without becoming the same account. A mathematical equality can expose why two frequencies have identical samples. The physical sampling arrangement determines whether those are the relevant possible inputs. Computational analysis then operates on the resulting data. The knowledge comes from keeping those relations together; applying it can change the measurement method.

### B.5.MPC.R:11 - SoTA-Echoing

**How can an expression help locate a failed connection?** Adapt Sussman and Wisdom's [*Structure and Interpretation of Classical Mechanics*, second-edition preface (2015)](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/9579/sicm_edition_2.zip/preface001.html): expressing mathematics as executable procedures exposes operations that informal notation can leave implicit. Sections 4.2 and 4.4 use that test to recover dependencies before transforming a relation. The timing test in §5.1 extends the question to the physical supply of an input.

Compared with polishing a symbolic answer alone, it can locate an unusable operation; its extra formalization is worthwhile only for the receiving question.

**What survives a changed computational direction?** Adapt the separation of equation models and generated computations in [ModelingToolkit's version-10 documentation](https://docs.sciml.ai/ModelingToolkit/v10.4/), alongside Ma et al.'s [2021 account](https://arxiv.org/abs/2103.05244). Section 4.4 retains relations while changing givens, unknowns or the obtaining procedure. This supports acausal modelling rather than making one assignment direction part of a physical law.

An adequate explicit formula remains cheaper for a small calculation (§5.1). Reopen the choice when several constraints must be solved together. Generating a procedure does not establish which physical solutions the use permits.

**When must observation be treated as an operation?** Adapt Khrennikov's [Contextual Measurement Model (2024), §§2.1–2.2](https://doi.org/10.1098/rsos.231953): the measurement procedure can change the context used by subsequent inferences. Section 4.3 therefore recovers that operation when it matters. The passive-observation account remains useful where its approximation is adequate. Section 5.3 supplies an elementary circuit construction of an interacting probe; broader physical interpretations need their own assumptions and observable consequences.

**Which sampling repair changes the physical inference?** **Adopt** NI's [sampling and aliasing account, “Sample Rate” and “Aliasing”](https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/acquiring-an-analog-signal--bandwidth--nyquist-sampling-theorem-.html) for the acquisition constraint and input conditioning. Section 4.3 uses this for a whole band. For a restricted set of signals, §5.2 instead derives which extra sample suffices from the answers that must differ. That choice needs the signal model and the separation argument in §4.3. Compared with increasing numerical precision, changing acquisition can distinguish the physical cases. The instrument's bandwidth, filtering and timing remain part of that repair.

Reconsider the chosen repair when a physical theory, representation, computational method or executing technology supplies a better way to resolve the same disagreement. Compare the operation, consequence and conditions that let the receiving work use it.

### B.5.MPC.R:12 - Relations

- **B.5.MPC** constructs the joint physical, mathematical and computational answer; this method repairs an attempted connection.
- **B.5.RR** revises affected reasoning. **B.5.RA** and **B.5.RC** recover an argument or construction needed for that revision.
- **C.29.1, C.29.2 and C.29.3** supply mathematical transfer, computational formulation and realization.
- **A.3.3** constructs the relevant state and continuation account. **C.16** constructs and qualifies the measurement relation.
- **A.6.3.RT** helps express the changed relation or operation. **A.15.9** helps obtain another practice's contribution.
- **C.11.DUA** weighs further optional work against its contribution to the finding, decision or grounds for reliance. **B.3 and B.3.3** supply claim-specific assurance when required.

### B.5.MPC.R:End
