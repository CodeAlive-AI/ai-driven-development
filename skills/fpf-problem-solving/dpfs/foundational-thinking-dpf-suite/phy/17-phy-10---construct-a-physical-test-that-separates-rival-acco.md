## PHY.10 - Construct a Physical Test That Separates Rival Accounts

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### PHY.10:1 - Problem frame

Use this pattern when competing physical accounts remain compatible with what has been observed, and the work needs a distinction between them. The missing contribution is a physical test: a preparation, intervention or understood comparison whose recorded consequences can separate the relevant alternatives.

A resistor and a capacitor can produce identical current traces under one imposed voltage history. Changing that history can expose the difference between dissipation and storage. A decaying collective signal can also hide different individual dynamics; a suitable intervention can make those dynamics distinguishable.

The first result is a proposed physical comparison, with the response each account permits, the conditions needed to produce and read it, and what the possible outcomes would change. It can reveal that the available apparatus cannot make the wanted distinction. A performed test adds observations and an interpretation under those conditions.

You need the physical meaning and applicable laws of the accounts being compared. Mathematical, computational and experimental collaborators can supply particular derivations and implementations. B.5.TC helps align the accounts when their questions or predicted quantities still differ. PHY.9 constructs a missing measuring interaction.

For a choice between the accounts, use an existing discriminating observation or sufficient comparison directly. Leave the difference unresolved when it does not change the intended use, or when acting with the remaining uncertainty is preferable to another test. If the test itself was commissioned, establish who must do what, on which preparation and when. A sufficient calculation or earlier observation can settle the physical question while that work remains due (§4.6).

### PHY.10:2 - Problem

Agreement with an observed response can have several physical explanations. A parameter can compensate for a missing interaction. A particular drive can make two response laws coincide. Different hidden dynamics can produce the same aggregate decay.

Collecting more data under the same uninformative conditions can leave the disagreement intact. Conversely, changing conditions to enlarge a predicted difference can introduce a new interaction, defeat the detector or leave the range in which either account was proposed.

A discrepancy also tests the combined account of the subject, preparation and observation. It need not identify the disputed physical premise by itself. The practitioner needs a comparison that exposes that premise while retaining the alternatives introduced by the apparatus and operating conditions.

### PHY.10:3 - Forces

| Force | Tension |
| --- | --- |
| Discrimination and estimation | Better knowledge of one account's parameters can leave its difference from another account unresolved. |
| Larger contrast and changed regime | A stronger intervention can expose the wanted effect while adding another physical mechanism. |
| Control and feasibility | A mathematically useful input need not be physically preparable with the available actuator, subject and resources. |
| Shared conditions and informative change | A comparison needs enough continuity to interpret a difference, while the test deliberately changes something. |
| Specific prediction and uncertain premises | Different nominal predictions can overlap after consequential parameter and apparatus uncertainty is included. |
| Useful criticism and effort | A simple consequence can settle the working question while a more elaborate experiment promises broader knowledge at greater cost. |

### PHY.10:4 - Solution

**Locate the consequential physical difference → find a condition that exposes it → construct the preparation and readout → compare the permitted responses → use the result and locate any defeated premise → develop the next useful test or stop.**

#### PHY.10:4.1 - State which physical disagreement matters

Ask the accounts the same physical question under corresponding conditions. Recover what each treats as the subject, its state, its interactions and the measured quantity. Use B.5.TC if the apparent conflict instead concerns different questions, representations or approximations.

State the consequence the work needs to distinguish. It may concern a law, an omitted interaction, stored state, a response time or another physical dependence. A distinction matters through what it changes in explanation, prediction, construction or subsequent inquiry.

Retain the parameter freedom that each account allows. An account with an adjustable coefficient is a family of possible responses, not just the curve at one fitted value. Include the available information that restricts that freedom. Do not choose a new parameter value independently at every observation unless the account itself permits that dependence.

Identify the auxiliary premises on which the comparison turns. For a driven specimen, these can include its preparation, the applied input, its coupling to surroundings and the relation between its response and the recorded indication. A test of the specimen's law can fail because one of these premises fails.

#### PHY.10:4.2 - Find a physical change that makes the accounts diverge

Trace the disputed difference to an observable consequence. Leave the controllable part of the preparation open. Equate the complete records, allowing for the instrument and the parameters still free in each account. For guaranteed separation, seek one feasible setting at which no common record is possible (MMP.16:4.5). Where the records overlap, look for outcomes only one account permits. For statistical discrimination, compare the probabilities the accounts assign to the same events in the complete record, even if both allow all the same outcomes (§4.4).

When a free coefficient can absorb the difference on one drive, keep that coefficient fixed across the next drive if the physical state permits. What relation between the inputs was needed for the compensation? Preserve one contribution and suppress the other or change their ratio. The compensating value demanded by one part of the record must now serve both. Use §4.4 to check what survives the uncertainty in the whole record.

Choose what to vary from the dependence at issue.

- Change an amplitude, scale or operating regime when the accounts predict different dependence on it.
- Change the time course of a drive when the earlier input made different response laws coincide.
- Interrupt, reverse or refocus an interaction when the accounts retain different state or memory. For a response that accumulates over time, try reversing the contribution in a later interval. Choose the two durations so that a persistent unknown contribution would cancel. Work out what the same reversal does to contributions that change between intervals. Check how much of the population the intervention can reach (§5.3).
- Use a symmetry or balance when one account requires a response to vanish or remain within a bound.

Choose the change from the physical dependence at issue. PHY.4 supplies law constraints, PHY.5 examines a regime change and PHY.6-.8 derive the corresponding evolution or collective response.

Recompute the predictions of both accounts for the proposed change. Comparing one account under the old preparation with the other under the new one confounds the effect of preparation with the difference between the accounts unless the relation between the preparations is established. Retain any changed interaction that can imitate or obscure the intended difference.

If intervention on the subject is unavailable, look for an accessible physical contrast: for example, a naturally varying condition with an understood relation to the accounts. Identify other differences between the observed situations. Account for their effects when interpreting the contrast.

#### PHY.10:4.3 - Construct the experiment that can realize the contrast

For a controlled change, trace the required input back through the apparatus to the settings and supply it would need. Under each account work out what the apparatus must deliver throughout the test. Look for settings you can choose before knowing which account applies. For a naturally occurring contrast, establish how to recognize the relevant conditions and obtain a comparable observation. In either case identify the required preparation or background and the observable response. Include timing when a transient, memory or change of state is decisive.

Determine which shared conditions must survive. Maintaining geometry, material state or a reference can be more consequential than increasing the number of readings. When the intervention itself changes one of these conditions, either include that change in both predictions or construct another contrast.

Derive the subject-apparatus response far enough to establish that the difference reaches the recorded indication. PHY.9 constructs a missing coupling, reference or readout; C.16.MR represents the resulting measurement relation. A detector that clips both predictions to the same indication cannot implement their proposed separation.

Account for feasibility through the parts that can change this design. Available force, pulse duration, preparation time or observation range can rule out a proposed contrast or leave it conditional. Applicable evidence about an existing apparatus or available capability can settle those questions. If the required operation remains unavailable, return that specific limit or choose another contrast.

Use a reference or control for a named alternative explanation. A no-drive comparison can reveal an offset; a reference pulse can bound a control error. Add it when the result can change the interpretation.

#### PHY.10:4.4 - Compare the responses that can actually be distinguished

For each candidate design, obtain the readouts allowed by each physical account, including consequential parameter freedom and uncertainty in preparation, conversion and recording. MMP.7 supplies a probability law when records are random; C.16.IR helps determine what an indication can resolve.

First check that the preparation can be made under each account or include an observable failure to prepare. Separate the accounts if their sets of possible records are disjoint. Disjoint outer bounds suffice. Overlapping bounds can still enclose disjoint sets of attainable records. For several readings, retain the relations that a single preparation and the same physical parameters impose across the readings. Two accounts can allow the same range at each instant but predict different changes between instants. Check which complete records can actually arise under each account. A record possible under only one distinguishes them. A record possible under both leaves them compatible. Equal expected values need not mean equal distributions or equal time dependence.

When discrimination depends on statistical evidence, use the appropriate model-comparison method with its dependence, sampling and error assumptions. Repeated readings do not automatically supply independent trials. A mathematical design criterion is useful only after the physical design and the interpretation of its records are supplied.

Compare designs on the distinction needed by the work and their full resource demand. A more informative record about one parameter need not be more informative about the rival mechanisms. Use a cheap sufficient contrast before constructing a costly optimization. C.11 compares available options; C.11.DUA addresses the value of another observation or computation.

Before performing the comparison, make its outcome interpretation clear enough to resist changing the question after seeing the result. State what would remain compatible with each account and which apparatus or preparation failure could mimic the disputed effect. The existing explanation or protocol can carry this reasoning.

#### PHY.10:4.5 - Obtain the result and locate the failed premise

Work the proposed preparation through to the predicted indication before committing the apparatus. This can expose an uninformative design or missing physical contribution without a new experiment.

Interpret the observations under their stated recording and physical conditions. To credit the design of the comparison, the conduct of a test or the interpretation of its outcome, use evidence of the corresponding work. These contributions can come from different performers. A response compatible with one supplied account and incompatible with another narrows this comparison. It does not exclude physical accounts that were never represented in the alternative set.

If the result disagrees with both, inspect the consequential premise rather than forcing a winner. Separate a computational error, an incorrect readout relation, an unachieved preparation and a defeated physical account. Follow the dependence of the failed prediction to identify a useful return. A supplied bound on an apparatus effect can sometimes exclude that explanation; when it cannot, retain the competing interpretations.

An agreement can also reveal a design limit. Determine whether the test retained the distinction it was meant to expose. If both accounts predict the observed outcome within the relevant uncertainty, report that limited result and preserve any unaffected consequence.

Reuse a result for the preparation, response range and question it supports. A successful test of a small-signal account does not determine its response after a regime-changing drive.

#### PHY.10:4.6 - Revise the account or develop the next contrast

Return the interpreted result and the physical reason for the next move. This may be use of a sufficient account, a narrower parameter range, an added interaction, a different preparation or readout, or an unresolved difference that the work can tolerate.

Develop a subsequent test from what remains unresolved. One outcome can identify which regime, hidden state or control error matters next. If guaranteed separation takes several tests, can the same specimen and apparatus still supply the next contrast? For one experimenter retaining all the evidence, earlier choices and starting information, group outcomes by what they can tell in time. First assume the plans chosen for distinguishable branches can be combined freely. If the apparatus must follow one of a restricted set of programs, compare those programs across all the branches they can reach. Carry the surviving accounts, common parameters, changed physical states and remaining means of testing into each group. With no further test, separation requires that the accounts still possible there agree on the distinction requested. With up to one more test than you have already considered, keep a feasible test if every resulting group can be resolved with the shorter allowance. Any successful plan either stops on adequate grounds or starts with such a test. For a finite search and for a report to a different experimenter see the Foundational Thinking Suite Reference §7.5. A single comparison can suffice for the immediate question.

When a revision changes the physical account, propagate it to the mathematical formulation, computation and interpretation that depend on it. Use B.5.RR and B.5.MPC.R for the corresponding reasoning and cross-contribution revision.

For a decision about the physical accounts, stop investigating when the obtained distinction suffices or another test has no worthwhile bearing on the decision. For a separately commissioned test, check which preparation, observations and report are due. Carry out the agreed work or report what prevents it even if the calculation already answers the physical question. Preserve a promising unresolved physical question when it opens a useful later construction or investigation.

### PHY.10:5 - Archetypal Grounding

#### PHY.10:5.1 - Change speed to separate two drag accounts

A specimen moves through the same fluid at an imposed positive speed v relative to the fluid. The fluid is at rest in the drive frame. In the proposed operating range, account L takes the opposing force magnitude to be `F=b v`; account Q takes it to be `F=c v²`. The coefficients are positive and constant under their respective accounts.

At v=1 m/s, an earlier calibrated force comparison places the true drag between 0.95 and 1.05 N. Thus L permits b between 0.95 and 1.05 N·s/m, while Q permits c between 0.95 and 1.05 N·s²/m². Both explain that observation.

At 1 m/s the two laws allow the same range of forces. Repeating the measurement at that speed may narrow the coefficient estimates, but it cannot distinguish the two laws. Impose v=2 m/s while retaining specimen geometry and the fluid conditions on which the coefficients depend. L predicts a force between 1.9 and 2.1 N; Q predicts between 3.8 and 4.2 N. With an additional bounded force-readout error of ±0.1 N, the possible indications lie in [1.8,2.2] N and [3.7,4.3] N. They are disjoint.

The drive and readout must sustain that comparison. Under Q the required mechanical power can reach 8.4 W, since P=Fv. A 5 W drive cannot establish the proposed steady speed for every admitted Q response. A 10 W drive at that speed can meet this particular power demand, while its other operating limits remain relevant. With 5 W, try a smaller change. At 1.5 m/s the largest steady demand is `1.05 × 1.5³ ≈ 3.54 W` under Q and `1.05 × 1.5² ≈ 2.36 W` under L. Even allowing for readout error, L gives at most 1.675 N and Q at least 2.0375 N. For the following readings return to the proposed 2 m/s test with adequate drive power.

Suppose the comparison returns 2.05 N. It is compatible with L and incompatible with Q under the stated ranges and conditions. A return of 2.9 N instead disagrees with both. It prompts examination of the retained physical regime, parameter constraints and readout; it does not justify selecting whichever nominal curve is closer.

Heating or a geometry change can make a coefficient vary between runs. If that effect can span the separation, the test no longer has the same interpretation. Restore the shared condition, include the changed dependence or choose another contrast. Increasing speed without this return can defeat the very accounts being compared.

#### PHY.10:5.2 - Change a drive that makes storage and conduction coincide

A two-terminal element is driven with `V(t)=V_0 exp(t/tau)`. One proposed account is an ideal resistor, `I=G V`. Another is an ideal capacitor, `I=C dV/dt`, prepared with charge C V_0 at the start of the recorded ramp.

Since `dV/dt=V/tau`, choosing C=G tau makes the complete current traces identical during this ramp. More accurate recording of that same drive cannot distinguish the accounts.

Use V_0=1 V, tau=2 s, G=1 mS and C=2 mF. Stop increasing the voltage when it reaches 2 V and hold it there. After the drive and readout have settled, the resistor predicts 2 mA and the ideal capacitor predicts zero current. The change removed dV/dt while retaining V.

The waiting interval must be interpreted physically. A source with finite output resistance and a detector with finite response can create a transient after the change. Include it or choose a readout time after its consequential effect. The ideal predictions also exclude a significant leakage path.

Now suppose the held-voltage current is 0.6 mA, while the earlier ramp still has I/V=1 mS. The ideal pair is inadequate for these records. A parallel conductance and capacitance give

`I=G V+C dV/dt`.

The hold gives G=0.3 mS. Substitution into the ramp relation `G+C/tau=1 mS` gives C=1.4 mF. The test has opened a physically different account in which conduction and storage coexist. Under this idealization the two records determine the two parameters. Applying the fitted parallel model at other frequencies or voltages requires grounds for that range.

The resulting distinction changes use. A continuously held voltage dissipates power through the conductance, while the capacitance stores charge and supplies a transient response. Subsequent pulse or frequency use can therefore ask a question that the original exponential ramp could not resolve.

#### PHY.10:5.3 - Refocus a hidden physical difference

Prepare the ensemble with a common initial phase of zero. Read the normalized transverse signal as the ensemble mean of `exp(i φ)`, where φ is the accumulated phase. Consider two idealized accounts of its free decay. In account S, each member has a fixed frequency offset delta, drawn from the Lorentzian density

`p(delta)=Gamma/[pi (delta²+Gamma²)]`, with Gamma>0.

Each phase advances by delta t. Averaging `exp(i delta t)` with this density gives `M_S(t)=exp(-Gamma t)` for t≥0. The individual offsets remain fixed even though the mean signal decays.

In account D, the phase instead has independent zero-mean Gaussian increments with variance `2 Gamma dt` over an interval dt. This Markov dephasing gives the same free signal, `M_D(t)=exp(-Gamma t)`. The two accounts agree on this free-decay observation.

Apply a refocusing rotation at time tau and read the signal at 2 tau. In the ideal pulse comparison, the sign of phase accumulation is reversed for the second interval. Under S, each accumulated phase becomes `delta tau-delta tau=0`; the ensemble signal returns to 1. Under D, the two intervals have independent phase increments. Subtracting them leaves variance `4 Gamma tau`, so the signal remains `exp(-2 Gamma tau)`.

For Gamma=10 s⁻¹ and tau=0.1 s, the predicted refocused signals are 1 and approximately 0.135. The intervention exposes a difference hidden by the equal free decays.

A physical pulse has finite duration, range and accuracy. Use the pulse response and preparation to bound how much signal lies outside the effective frequency band. For the offset distribution in S, integrate the density over the two excluded tails. Their total probability times two bounds the error in the normalized mean if each affected contribution can change from one unit vector to another. Include errors inside the band, other relaxation and readout error as well. For illustration, suppose the total error in each complex normalized signal, including the tails, has magnitude at most 0.05. Its real part then differs from its prediction by at most 0.05, so the two intervals for the real part around 1 and about 0.135 are disjoint. This bound is a condition of that proposed implementation, not supplied by the ideal calculation.

If the pulse cannot refocus a consequential part of the ensemble, a small return can have that cause as well as irreversible dephasing. Change the pulse or reference comparison, retain its bounded effect, or leave the interpretation conditional. A partial echo can also motivate an account with both static variation and changing noise. If the comparison is performed, its result can guide the choice of hidden dynamics to retain.

### PHY.10:6 - Bias-Annotation

The cases use controlled laboratory comparisons and idealized response laws. Astronomical, geological and other field questions can require naturally available contrasts whose backgrounds cannot be independently fixed. The relevant physical premises must then support the observational comparison.

A finite candidate set can exclude a useful account before the test begins. A result inconsistent with every candidate, or a new physical dependence exposed by the experiment, can justify developing the set.

### PHY.10:7 - Conformance Checklist

- The accounts answer the same physical question under corresponding conditions.
- Their remaining parameter freedom and consequential auxiliary premises are retained.
- For a proposed distinguishing test, the chosen contrast gives different observable consequences under the accounts and conditions it is meant to separate.
- A planned test identifies how the variation can be produced or observed and how the readout can distinguish the responses to the extent claimed. A finding that distinction is impossible covers the permitted conditions and readouts in that finding. If available evidence leaves the test’s feasibility open, identify the unresolved physical condition.
- Discrimination is judged with the relevant physical and recording uncertainty.
- Possible results retain their different implications, including agreement with several accounts or disagreement with all supplied accounts.
- The first result and subsequent physical, mathematical or computational return are usable.

### PHY.10:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair |
| --- | --- | --- |
| Better data from an uninformative drive | On the exponential ramp in §5.2, the resistor and capacitor give the same current trace when `C = G tau`. | Seek an attainable input or an observable natural contrast for which the predicted records differ (§§4.2–4.4). |
| Nominal curves treated as complete accounts | Adjustable coefficients make the predicted response families overlap. | Compare the responses allowed by the admitted parameter information. |
| Increase the drive until the curves separate | A new physical regime defeats the retained laws or apparatus. | Derive the changed interactions and check attainable preparation. |
| Distinct states, identical indications | The detector erases the predicted difference. | Change the measuring interaction or readout. |
| Nearest curve must win | A response outside both admitted ranges is forced into the original pair. | Locate the failed premise and develop another account when needed. |
| A failed echo proves irreversible loss | Control error or an unaddressed frequency range can suppress the return. | Include or distinguish the consequential pulse and readout effects. |

### PHY.10:9 - Consequences

Physical comparison becomes a construction that can change what is observable. Its result can be a discriminating experiment, a useful limit on current apparatus, an improved account or a justified stop.

The calculation, apparatus and interpretation can be developed by different contributors while retaining the common physical disagreement. The cost is concentrated on the dependencies that determine the comparison. A result may remain local even when it resolves the present work.

### PHY.10:10 - Architectural Rationale

B.5.TC compares how theoretical accounts answer a working question. This method develops a physical consequence of that comparison: how a preparation or interaction can expose the disputed dependence. Use PHY.9 to design the readout. Establish what the apparatus can sense before relying on that relation in a statistical or mathematical design.

Equal unperturbed responses can conceal different retained state. Changing a drive or reversing an interaction therefore supplies more than another sample of the old observation. It asks the accounts how the physical system responds to a different operation. That response can also reveal how the system might be controlled or used.

The test retains the apparatus and preparation because they participate in the consequence being compared. This makes an unsuccessful comparison informative: a return can change the subject account, the experimental construction or their mathematical description, according to which premise failed.

### PHY.10:11 - SoTA-Echoing

[Huan, Jagalur and Marzouk, *Optimal experimental design: Formulations and computations*](https://arxiv.org/abs/2407.16212), Acta Numerica (2024), with corrections and clarifications in the 2026 author revision, distinguishes design for parameter information, prediction and model discrimination. Its sections 2.2 and 6.1 retain uncertain influences and the possibility of model misspecification. These distinctions enter :4.1 and :4.4-.5. A design based on a supplied model set does not establish that the set contains an adequate account.

For the drag comparison, the disjoint force ranges give a sufficient design without a numerical optimizer. When feasible inputs are numerous and predicted records are uncertain, an experimental-design method can compare their expected contribution. Its advantage depends on a useful objective and credible response models. The cost of constructing and evaluating that optimization matters alongside the cost of the experiment.

[Vezvaee et al., *Fourier transform noise spectroscopy*](https://www.nature.com/articles/s41534-024-00841-w), npj Quantum Information (2024), develops noise reconstruction from free-induction and spin-echo measurements. The adopted physical contribution is changing how a prepared probe couples to temporal structure. The paper's spectral reconstruction relies on its pure-dephasing and stationary Gaussian-noise setting; those assumptions are not imposed on the Lorentzian static-offset construction in :5.3.

For a noise question within that setting, the paper compares reconstruction from simple sequences with methods requiring many pulses. It identifies limitations including finite pulse timing, a restricted accessible frequency range and sensitivity of time derivatives to measurement error. The simpler sequence can be sufficient for the needed distinction, while a different noise or control question calls for another method.

The three numerical cases are constructed comparisons under stated physical laws. Each gives the response and interpretation for a specified change of preparation. New physical effects or apparatus limits change the corresponding case premises.

### PHY.10:12 - Relations

- **B.5.TC and B.5.TU:** align the theoretical comparison and construct a missing application of an account.
- **PHY.4-.8:** constrain a law and derive the physical response to a changed preparation or interaction.
- **PHY.9 and C.16.MR:** construct the measuring interaction and its relation to the recorded indication.
- **C.16.IR and MMP.7:** determine what the indication resolves and supply the applicable recording probability law.
- **PHY.1-.3:** receive a discriminating comparison when similarity, a physical analogue or a limiting transformation needs examination.
- **C.11 and C.11.DUA:** compare available designs and the value of further inquiry.
- **B.5.RR and B.5.MPC.R:** revise the affected reasoning and its physical, mathematical and computational contributions.

### PHY.10:End
