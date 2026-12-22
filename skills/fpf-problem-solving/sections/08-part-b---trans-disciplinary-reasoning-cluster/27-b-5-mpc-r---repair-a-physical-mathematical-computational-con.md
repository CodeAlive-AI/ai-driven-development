## B.5.MPC.R - Repair a Physical-Mathematical-Computational Connection

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.MPC.R:1 - Problem frame

Use this pattern when a physical question has an attempted answer, but the physical account, mathematical reasoning, computation or observed execution no longer fit together. A requested result may have changed, a command may produce an unexpected motion, or an observation may fail to distinguish the physical possibilities that the answer assumes.

**First useful move:** state the difference that matters and compare the two contributions at the point where their meanings or results disagree. For a delayed robot stop, compare the duration used in the distance calculation with the duration for which the motor remained active.

The result is a repaired connection and its consequence for the physical question, or a located incompatibility that directs the next contribution. The method specializes B.5's reasoning revision for the joint work described by B.5.MPC. B.5.RR supplies the general treatment of affected reasoning, shared prerequisites and sufficient alternatives.

The practitioner needs the subject knowledge required to interpret the contributions, or access to that help. Use a known adequate correction when its conditions fit. Use B.5.MPC when the joint account has yet to be constructed. A fault located within one discipline can proceed through that discipline's diagnostic or repair method.

### B.5.MPC.R:2 - Problem

Local success can survive a failed joint answer. Algebra can produce a command beyond the device's range. A frequency calculation can correctly analyze samples while those samples are compatible with several physical frequencies. A voltage measurement can be accurate for the connected circuit while the question concerns the circuit before the meter was connected.

Trying harder within the successful contribution can leave the failure unchanged. More arithmetic precision does not make an unavailable command executable. More samples taken under the ambiguous sampling relation may preserve the ambiguity.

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

**State the result or disagreement → recover the contributing relations → locate the incompatible use or limit of inference → answer the physical question on those grounds.** If the commission calls for a repair, construct it and carry its consequences back through the affected contributions.

A known physical change, a failed calculation or an observation can each be the starting point.

#### B.5.MPC.R:4.1 - Compare results for the same physical question

Name the physical difference that the answer must resolve and the conditions under which it is wanted. Put the attempted result beside the changed request or observation. Recover the participants, units, times and operating regime needed to compare them.

For instance, a predicted displacement during eight seconds of motor operation and a measured displacement during eleven seconds concern different durations. Aligning the comparison may explain the discrepancy.

If the question changed, say which quantities are supplied and which must be determined. Keep the physical relation available while choosing its new use. A velocity-to-duration calculation can become a duration-to-command calculation.

If the comparison concerns a performance claim, recover the observation and its measurement relation. An acknowledgement can supply information about command reception while leaving physical completion unobserved.

#### B.5.MPC.R:4.2 - Recover what each contribution supplies to the next

Start at the mismatch and follow the needed relations in both directions. Ask what the receiving operation takes as input, what the supplied result represents and which condition permits that use.

The following questions distinguish common repair locations. Use the ones that can explain the disagreement.

| Connection to inspect | Question that can locate a repair |
| --- | --- |
| Physical account to mathematical formulation | Which interaction, boundary or operating assumption licenses this equation or constraint? |
| Mathematical formulation to computation | Does the procedure obtain the quantity or property requested, with the required constraints and approximation? |
| Representation to another representation | Which distinction or operation must survive, and does the correspondence preserve it? |
| Computation to executing arrangement | Can the arrangement prepare the input, perform the operation and finish with the state or result being used? |
| Observation to physical inference | Which physical possibilities can produce this indication under this measurement procedure? |

Explain an unresolved connection in the notation. Use B.5.RA to recover a needed argument and B.5.RC to recover a construction. C.29.1 compares mathematical transfers; C.29.2 constructs a computation; C.29.3 compares a computation with its realization. Their results answer the corresponding rows, while the physical question determines which row matters.

Keep shared premises visible. An analysis and a simulation both assuming no slip leave the same question open. A different algorithm helps only if its premises and output interpretation fit the receiving use. Try the reverse check too. If the calculation used one value twice, what kept it the same in the device? Restore the two occurrences in the expression (B.5.MPC §4.3). Derive the observation, correction or change of procedure that would recover the required consequence (§5.4).

#### B.5.MPC.R:4.3 - Locate the incompatibility without guessing its cause

Derive a consequence that distinguishes the accounts. A value outside the admitted range rules out that command. A value within range can still have the wrong unit or origin (§5.4). Two physical inputs that produce identical data but need different answers expose a limit of inference.

**Can I use the reason for the ambiguity to design a measurement?** For each answer that matters, work out which readings it could produce. Keep the instrument settings at which conflicting answers cannot give the same reading (§5.2). Allow for error and check what the recipient would actually receive. An instrument may separate the readings and its report merge them again.

If several actions are acceptable, look for one that works throughout each group left open by a report (B.5.MPC:4.3). A sufficient bound can end the inquiry. Otherwise compare the cost of obtaining another observation with what it could change (C.11.DUA).

Account for what the observation does. Identify which processes continue during measurement or debugging, which input remains applied and which state is changed by the probe. Use A.3.3 for the state and C.16 for the measurement relation when that construction is unresolved.

For instance, a motion discrepancy could arise from calibration, a retained command or the interpretation of position. Which observations or interventions would tell these causes apart? What could you still infer if the causes remain unresolved?

#### B.5.MPC.R:4.4 - Construct the repair that the receiving use needs

Choose the contribution by the result the recipient needs. To explain a particular failure, seek what distinguishes its possible causes on that occasion. To restore a required behavior, a change shown to work across the remaining causes can suffice while their identity stays open. When a repair is to serve future operations, derive its required range from their permitted inputs, timings and uses. A successful rerun of the original case covers that range only with grounds for the other permitted conditions.

- If the requested unknown changed, retain the interpreted relations, release the former fixed value where appropriate and derive the new computational direction.
- If a representation merged cases that the question must distinguish, retain the missing information, obtain a different observation or use a result that the merged representation supports.
- If the procedure uses the wrong operation, constraint or approximation, replace that part and establish the property the receiving use needs.
- If the physical or measurement account omits a consequential interaction, model that interaction or change the arrangement so that the retained account applies.
- If execution differs in preparation, range, state or completion, revise that part of the realization or choose an available realization that supplies the required behavior.

An expression of an equation states a relation; an assignment or solver performs a chosen operation. Keep the equation's meanings when generating or editing that operation. A modelling environment can help transform the equation system, but the physical interpretation and the requested result guide the choice.

Compare the repair with a sufficient alternative. Changing a deadline may be cheaper than replacing an actuator. An ambiguity result may suffice before changing measurement equipment. Present a changed requirement as a choice for the receiving work.

#### B.5.MPC.R:4.5 - Carry the repair through its dependents

Use B.5.RR to derive the affected consequences. Reuse contributions whose conditions and meanings fit; revise each needed use of a changed shared premise.

For a mathematical change, derive the needed property. For numerical work, carry the error relevant to the physical question. For an execution claim, compare the prepared state, operation and interpreted observation with the intended result. A prediction under stated assumptions can settle a design choice. Actual performance requires evidence from the run.

If the comparison fails, follow the remaining disagreement. Return the supported result and the gap to whoever can choose whether to obtain more information or revise the question.

#### B.5.MPC.R:4.6 - Return the physical consequence and the next useful action

State what can be understood, constructed or changed. Return a usable command, corrected interpretation, realizability bound or a remaining ambiguity with its effect on the receiving decision.

When dividing work, identify the quantity, conditions and contribution needed at the failed connection (A.15.9). Who chose the observation, who could change the apparatus and what did the recipient use? If the answer came from a supplier, recover the operation needed to design the **next** observation. Can the developer perform it, arrange the measurement and obtain the result in time? A missing operation can become the subject of the next inquiry (B.5).

### B.5.MPC.R:5 - Archetypal Grounding

These are constructed cases under stated models. They demonstrate different repair locations and the contributions that follow from them.

#### B.5.MPC.R:5.1 - A robot receives a new deadline, then keeps moving during a pause

Return to B.5.MPC:4.3. A robot must travel 1 m along a straight guide. Speed is `v = 0.2u` m/s with `0 < u ≤ 0.8`. Start and stop are immediate. At `u = 0.5` the trip takes 10 s. For a deadline T solve for the command instead. At 5 s, `u = 1/(0.2 × 5) = 1` lies outside the range. The shortest duration is `1/(0.2 × 0.8) = 6.25` s. The requester can change the deadline or seek a different drive.

Suppose the requester chooses 8 s. The controller applies `u = 0.625`, giving 0.125 m/s, counts eight seconds of active program execution and issues stop. During diagnosis a debugger freezes the program and its timer for three seconds. The output stays active. Motion lasts eleven seconds and covers `0.125 × 11 = 1.375` m.

The discrepancy leaves the calculation for eight seconds of motion intact. If pauses can occur in service, what can still stop the motor? For example, start an independent timer with the command. If it keeps running through the pause and cuts off the command after eight seconds of physical time, the robot travels `0.125 × 8 = 1` m even with that pause. Without such a means, obtain a different control arrangement or revisit the requirement.

For actual operation check the applicable timing and displacement, including uninterrupted operation when claimed. A stopping delay or speed transient would change the prediction. Acknowledging stop does not measure displacement.

#### B.5.MPC.R:5.2 - A correct spectrum calculation answers an ambiguous physical question

A spectrum calculation returns a 10 Hz component from uniform sampling at 100 samples/s. The earlier account admitted a single sinusoid below 50 Hz. After an apparatus change, frequencies from 0 to 120 Hz are possible. What does the same sampled sequence now establish?

Suppose the samples match a 10 Hz unit cosine and the signal has the form `cos(2πft)` with that same time origin and phase. At `t = 1/100` s the reading requires `cos(2πf/100) = cos(2π·10/100)`, hence `f = 100k ± 10` Hz for integer k. Only 10, 90 and 110 Hz remain. Each gives the same samples at **every** integer multiple of 1/100 s by periodicity and evenness. More samples on that grid or a more precise spectrum calculation cannot separate them. All exceed 5 Hz. Do they exceed 50 Hz?

**Suppose the developer can request one extra sample from the same signal.** For any two remaining frequencies f and g the readings coincide exactly when `(f − g)t` or `(f + g)t` is an integer. This is the same cosine identity that exposed the ambiguity. Now use it to choose the sampling time.

* At 1/200 s the sign answers the 50 Hz question. It is positive for 10 and negative for 90 and 110. The latter two readings coincide because the frequencies sum to 200 Hz.
* To identify the frequency, suppose the instrument offers delays of the form `1/m` s for positive integers m. Cross out every m that divides a pairwise difference (80, 100, 20) or sum (100, 120, 200). If 160 is available it survives, so request 1/160 s. The three readings differ. A service reporting just the sign still merges 90 and 110. Ask for the distinguishable readings while they are available.

These times are relative to the original phase. If the first opportunity has passed, adding any whole number of tenths of a second preserves the three predictions while the signal continues unchanged. If only the old record survives, the ambiguity remains.

For a new acquisition across the whole band, sampling at 300 samples/s places it below half the sample rate. Three seconds at 90 Hz contain 270 cycles, giving a 90 Hz component under the ideal conditions. To infer the earlier frequency, establish its persistence or obtain independent evidence about that interval. Check the input path, timing, phase assumptions and whether reading errors can erase the separation. Filtering out the signal of interest changes the question.

#### B.5.MPC.R:5.3 - The voltmeter changes the circuit being inferred

An ideal 10 V source drives two 1 MΩ resistors in series. The wanted quantity is the midpoint voltage before a meter is connected. The divider relation gives 5 V.

A voltmeter with 1 MΩ input resistance is connected between the midpoint and the lower terminal. In the connected circuit it lies in parallel with the lower resistor, whose combined resistance becomes 0.5 MΩ. The divider construction gives:

V_mid=10\*0.5/(1+0.5)=10/3 V.

The indicated value can agree with the connected-circuit model. Comparing it directly with the unloaded prediction had omitted the meter's interaction.

One repair is inferential: with these resistor, source and meter models, recover the unloaded value from the model, keeping its conditional status. Another is experimental: choose a measurement arrangement whose loading is small enough for the wanted use and account for its remaining effect. Repeating the same connection alone preserves the load.

The result tells the practitioner which voltage was observed and how the wanted voltage can be obtained. A different observed value may require revisiting the assumed source, resistor or instrument behavior through their subject methods.

#### B.5.MPC.R:5.4 - A motion command changes its unit and starting point

In C.29.3's robot case, the effective wheel radius is 0.05 m, ten motor revolutions turn the wheel once, and the interface counts 1,000 increments per motor revolution. A two-metre displacement requires a total of 63,662 motor increments after rounding. C.29.3 handles sending that total through the available command field.

Now change the radius to 0.06 m and the interface to an absolute wheel-position target. It counts 1,000 units per wheel revolution, reads 3,000 and admits targets from 0 to 65,535. The requested forward displacement remains 2 m. Assume rolling without slip and completion at the commanded count.

The target q and initial reading 3,000 count wheel position from one zero. With no reset or wrap, the displacement in metres is

`d = (q − 3,000) × 2π × 0.06 / 1,000`.

Invert for the increment. The required `2 × 1,000 / (2π × 0.06) ≈ 5,305.16477` counts round to 5,305. Add the initial reading. The target 8,305 fits and gives about 1.99993788 m. Compare this command’s shortfall of about 62.12 μm with the permitted error. The half-count bound of about 188.5 μm covers every rounding here and may be too loose to decide this command. Reusing 63,662 as the absolute target would pass the range check and give about 22.8690 m. Repair the radius, the relation of wheel motion to counts and the use of initial state together.

**Could the zero change before execution?** Suppose the zero moves `s` counts forward and then stays fixed. By B.5.MPC §4.3 the same rounded endpoint requires `q = 8,305 − s`. Check the range again. How could the device supply `s`? Hold the wheel still across the reset. Its physical position cancels, so subtract the reading just after the reset from the one just before it. With unknown motion during the reset that subtraction confounds the motion with the shift.

Instead the device could hold the reference fixed from reading through execution or accept an increment from the required starting position. With a new starting count recompute the target. With a new radius or scale reopen the conversion. Check preparation and completion (C.29.3). Slip or incomplete motion still requires a physical or execution repair.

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
| Refine the computation of ambiguous data | The physical alternatives remain indistinguishable. | Change acquisition or return the supported ambiguity. |
| Treat debugger time as physical time | A retained actuator command can continue to act during the pause. | Recover the timer and actuator behavior. |
| Treat a probe as passive despite its coupling | The observed system differs from the modelled unobserved arrangement. | Include the probe interaction or change the measurement. |
| Switch algorithms while retaining the disputed physical premise | The alternative preserves the same failure. | Compare its complete application conditions. |

### B.5.MPC.R:9 - Consequences

The method makes a failed joint answer useful: the disagreement can reveal a range limit, a lost distinction, an omitted interaction or a missing construction. It also supports division of work by the contribution needed at the failed connection.

The cost is reconstruction across disciplinary boundaries. A sufficient conditional result or a known correction can keep that effort small. Where several causes remain compatible with the evidence, the result can remain a bounded diagnostic question.

### B.5.MPC.R:10 - Architectural Rationale

The common revision method B.5.RR follows affected reasoning. This specialization adds the recurring correspondences that a physical application consumes: a physical account expressed mathematically, an interpreted computation and a realized or measured operation. It lets the practitioner choose the repair that can change the physical answer.

Working from the disagreement can settle the question with a bound or identify the observation that must change.

The physical and mathematical accounts need each other without becoming the same account. A mathematical equality can expose why two frequencies have identical samples. The physical sampling arrangement determines whether those are the relevant possible inputs. Computational analysis then operates on the resulting data. The knowledge comes from keeping those relations together; applying it can change the measurement method.

### B.5.MPC.R:11 - SoTA-Echoing

**How can an expression help locate a failed connection?** Adapt Sussman and Wisdom's [*Structure and Interpretation of Classical Mechanics*, second-edition preface (2015)](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/9579/sicm_edition_2.zip/preface001.html): expressing mathematics as executable procedures exposes operations that informal notation can leave implicit. Sections 4.2 and 4.4 use that feedback where available.

Compared with polishing a symbolic answer alone, it can locate an unusable operation; its extra formalization is worthwhile only for the receiving question.

**What survives a changed computational direction?** Adapt the separation of equation models and generated computations in [ModelingToolkit's version-10 documentation](https://docs.sciml.ai/ModelingToolkit/v10.4/), alongside Ma et al.'s [2021 account](https://arxiv.org/abs/2103.05244). Section 4.4 retains relations while changing givens, unknowns or the obtaining procedure. This supports acausal modelling rather than making one assignment direction part of a physical law.

An adequate explicit formula remains cheaper for the robot's small calculation; no modelling platform is required.

**When must observation be treated as an operation?** Adapt Khrennikov's [Contextual Measurement Model (2024), §§2.1–2.2](https://doi.org/10.1098/rsos.231953): the measurement procedure can change the context used by subsequent inferences. Section 4.3 therefore recovers that operation when it matters. The passive-observation account remains useful where its approximation is adequate. The voltmeter case supplies an elementary circuit construction of an interacting probe; broader physical interpretations need their own assumptions and observable consequences.

**Which sampling repair changes the physical inference?** Use NI's [sampling and aliasing account, “Sample Rate” and “Aliasing”](https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/analog-fundamentals/acquiring-an-analog-signal--bandwidth--nyquist-sampling-theorem-.html) for the acquisition constraint and input conditioning. Section 5.2 derives its alias equality and states f_s and the admitted signal band. Compared with increasing numerical precision, changing acquisition can distinguish the physical cases. The instrument's bandwidth, filtering and timing remain part of that repair.

Reconsider the chosen repair when a physical theory, representation, computational method or executing technology supplies a better way to resolve the same disagreement. Compare the operation, consequence and conditions that let the receiving work use it.

### B.5.MPC.R:12 - Relations

- **B.5.MPC** constructs the joint physical, mathematical and computational answer; this method repairs an attempted connection.
- **B.5.RR** revises affected reasoning. **B.5.RA** and **B.5.RC** recover an argument or construction needed for that revision.
- **C.29.1, C.29.2 and C.29.3** supply mathematical transfer, computational formulation and realization.
- **A.3.3** constructs the relevant state and continuation account. **C.16** constructs and qualifies the measurement relation.
- **A.6.3.RT** helps express the changed relation or operation. **A.15.9** helps obtain another practice's contribution.
- **C.11.DUA** compares further effort with its effect on the receiving decision. **B.3 and B.3.3** supply claim-specific assurance when required.

### B.5.MPC.R:End
