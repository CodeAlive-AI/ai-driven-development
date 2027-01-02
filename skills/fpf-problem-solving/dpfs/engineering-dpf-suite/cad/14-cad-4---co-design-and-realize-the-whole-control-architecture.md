## CAD.4 - Co-design and Realize the Whole Control Architecture

> **Type:** Method pattern
> **Status:** Stable

### CAD.4:1 - Problem frame

**Use this when** you need to establish whether a controller can meet the required duty with the available sensors, actuators and computing resources. You may be designing a new loop, comparing architectures or revisiting a design after a change of model, hardware, rate or operating demand.

To qualify a proposed arrangement, establish how its information, commands, dynamics and implementation fit together. To decide whether any design in a family can work, identify the choices allowed to vary and the conditions each design must cover. One qualified design settles existence. Ruling out the family requires grounds excluding every allowed choice. An unsuccessful search leaves unexamined possibilities open unless a common incompatibility covers them. To choose among alternatives, compare feasible whole arrangements under the same demand and resource limits.

For a local parameter adjustment within a qualified architecture, use the relevant controller-design method directly. Retain the whole design result where its grounds still cover the changed behavior, interfaces, resources and constraints. Reopen the conclusions that depend on a changed premise.

### CAD.4:2 - Problem

A detailed planning model may improve prediction but miss its deadline. A faster tracker can use more computation or amplify measurement noise. A longer planning interval can save resources while increasing command mismatch. A design assembled from individually preferred choices may have no feasible joint setting.

Which configurations let the control, model and resource assumptions hold together, and what would it take to realize one?

### CAD.4:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Fidelity, horizon and execution time | More planning information can arrive too late to be useful. |
| Strong correction and implementation limits | A gain that shrinks error can increase input, noise sensitivity or computation. |
| Feasibility and performance | Staying within limits does not establish progress, optimality or adequate tracking. |
| Design model and running system | A proven nominal schedule may differ from actual latency, sharing and failure behavior. |

### CAD.4:4 - Solution

#### CAD.4:4.1 - Form complete candidates

Start from the motion or other behavior due at the plant. Which limits apply at planning instants, at every feedback step or throughout the motion? Fix the initial conditions to cover, the allowed disturbances, the time available and the resources the designer can use. Keep an adequate single controller in the comparison. [CAD.1 §4.1](11-cad-1---derive-a-control-decomposition-from-the-whole-proble.md#cad141---formulate-the-unsplit-question) gives the common task even when the proposed designs divide it differently.

**What can the designer change?** Work back from a limit that matters. Follow the required action back through the actuator, computations and observations (§4.3). Vary a proposed restriction, recompute the margin and check for other restrictions that bind at the same time. Consider changes to that part of the loop and to the demand it places on the others. For a late correction, compare getting the measurement sooner, doing less work after it arrives and reserving an earlier slot on the processor. Use [CAD.5](10-cad-5---choose-observations-and-internal-state-for-control.md) when the choice changes what the controller can know.

For each arrangement, distinguish the architecture choices that define the calculation from the parameters free to vary within it. Model order, prediction horizon, update periods, command representation and processor allocation can determine which gains, model coefficients and solver tolerances are useful. Keep the choices coupled. A smaller model may fit the available time but leave more mismatch for feedback to absorb. Use C.39 to connect operations, [C.32.LCA](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md) for the control alternatives and SYSE.6 for their place in the system design.

Specify the model and operating domain, controller law, implementation resources, commands and their timing, and reset rules. If control decisions are divided, specify which ones each part makes and what the parts exchange. Derive the admissible commands and how the controller can continue from each required start. For a family, identify what must be chosen once and what can depend on observations during operation. If one design must cover a range of conditions, keep its fixed choices common to that range. Its decisions may differ only when the information available in time permits the distinction.

For an assessment, follow each required behavior to the decisions and physical effects on which it depends. Determine which conditions must hold together, including how loads or delays can coincide and what the controller knows before acting. Choose the detail of each model by whether the distinctions it removes could change that conclusion. A plant-wide bound can answer a question about one output. A component certificate can answer a question about the whole loop when the interface and the other parts preserve its premises and entail the required behavior.

**What changes in the loop and what changes in its model?** Giving a control layer its own observations, timing or authority can change the actions it can take. Adding a state to an analyst’s model can distinguish two responses to the same disturbance while leaving the controller untouched. Establish which changes the proposal makes and how each affects the required result or the evidence for it.

**What does an existing bound still cover?** For a single loop, start with the plant and its feedback law. For a split design, use CAD.1–CAD.3 to establish the decomposition, connected dynamics and admissible commands. After a change, check which laws, command histories, disturbances and initial states the error proof covers. Reuse it within that range and re-establish any premise outside it. Apply the new law to the corresponding states and errors. Can the actuator deliver the requested input throughout? An excess at a reachable state defeats the full-delivery assumption. An excess only in an outer bound calls for a closer reachability check.

If the actuator clips the requested input, derive the behavior under the applied input. If the task allows a narrower set of starts, substitute the feedback law into the input limits. Find the tracking errors for which the actuator can supply the requested input under the allowed commands and estimation errors. Check that the tracking error starts and stays in that range. [Section :5.1](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad451---compare-rates-at-the-same-requested-progression) shows how the same error proof can survive a change of gain while the input test fails.

#### CAD.4:4.2 - Evaluate feasibility before ranking attractive scores

For each candidate, establish the connected error behavior, physical constraints and continuation under its own admitted conditions. Include initialization, transitions, planned modes and fallback behavior. Keep a candidate open if a missing premise could change the feasibility decision.

Then compare the tracking envelope, settling, progress, resource consumption, disturbance rejection or cost that matters for the task. Use the same demand and perturbation class across candidates. An average objective cannot compensate for violating a hard constraint.

**Will the error vanish?** Determine how the nominal command evolves and what drives the tracking error in the implemented loop. For $e_{k+1}=Fe_k+g_k$ with fixed $F$, exact state feedback in CAD.3 §4.1 gives $g_k=Hz_k+Gv_k+w_k$. With the estimate in CAD.5 §4.7, include $-BK\eta_k$ in $g_k$. Check the sum, since contributions can cancel.

If $e_k\to0$, then $g_k=e_{k+1}-Fe_k\to0$. For the converse, suppose $\lVert F\rVert\le q<1$ in the chosen induced norm. If $g_k\to0$, then $e_k\to0$. The effect of the initial error and of any fixed finite number of forcing terms decays. Once the forcing stays below any chosen $\epsilon>0$ in norm, the subsequent contributions sum in norm to at most $\epsilon/(1-q)$.

Under the same contraction bound, if $g_k\to g_*$, subtract the fixed point $(I-F)^{-1}g_*$ from the error. The remaining forcing $g_k-g_*$ tends to zero, so the error approaches that fixed point. With exact state feedback, $w_k=0$, $z_k\to z_*$ and $v_k\to v_*$, a nonzero $Hz_*+Gv_*$ therefore leaves a nonzero limiting error. A bounded command domain alone establishes neither nominal progress nor zero error.

When the performance claim requires optimality, robust stability or task completion beyond these arguments, supply the corresponding result for the actual connected model. Do not infer it from the presence of MPC, a Lyapunov function for one component, or an optimizer's successful return.

#### CAD.4:4.3 - Include execution in the design equations

**When must each result be available?** Work back from the physical action, through delivery, selection and calculation, to the observations each calculation uses. Separate what can be prepared ahead of the observation from what must wait for it ([MMP.22 §4.4](../../foundational-thinking-dpf-suite/mmp/28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md#mmp2244---construct-the-changed-way-of-working)). Separate the work needed to issue the current input from a controller state update that can wait until after issue. Schedule that update before its first dependent use.

For an isolated periodic task due by its next release, a response bound no greater than its period suffices if the consumer can use delivery at that boundary. For separate feedback and planning tasks under these conditions, check both.

$$
C_{\mathrm{fast}}\leq T_{\mathrm{fast}},\qquad
C_{\mathrm{plan}}\leq T_{\mathrm{plan}}.
$$

Each $C$ bounds the elapsed time from release to required delivery. If the consumer reads first at the boundary, every delivery must precede it. A bound $C<T$ suffices. With $C=T$, determine whether arrival at the boundary is possible. An upper bound above the deadline can be too loose to decide. One admissible late job defeats the guarantee.

**Can the jobs share the hardware?** Use response bounds that include blocking, preemption, other traffic and communication. One way to establish them for a fixed periodic workload is to reserve slots over a common cycle. Start each operation when its release and all inputs are guaranteed, respecting the order of simultaneous events. Reserve enough time on each resource for the maximum required work, including transfer and scheduling overhead. Respect exclusive use and any limits on interruption. Check each delivery against its own deadline. A window in which mandatory work exceeds available capacity excludes that allocation. Enough total capacity can still leave a critical delivery late.

With variable durations, keeping early results until the assigned publication time and leaving unused slot time idle can preserve a fixed schedule. Check startup and the transition to the next cycle. If the same timing conditions recur, including release phases, queues, remaining work and time to each deadline, the schedule can repeat. More generally, find a set of such conditions covering startup and show that every permitted cycle from it meets the deadlines and returns to the set. The plant state can change throughout.

If delivery can extend past the next release, check both the sustainable rate of completions and the time from each release to its delivery. Identify the command in force while later results are still in preparation. [Section :5.2](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad452---carry-the-mathematical-result-into-execution) shows how a pipeline can meet the rate and miss the deadline.

**What does the plant receive?** Follow each sample through the actual read, publication and actuation times. With variable timing, carry the possible observation ages into CAD.5 and the resulting command sequences and delays into CAD.2. Recompute the affected margins in CAD.3. Even an early completion can change the input if the controller uses each result immediately. Preparing a future segment can absorb the delay for a predetermined reference. For a response to a new observation, count the time from the observation to the action it can still affect. Faster hardware helps only with the part of that delay the hardware can shorten.

For a design, account for unit conversions, numerical tolerances, update order, saturation and reset behavior that can affect the required duty. When assessing an installation, establish which control law the controller executes and how it handles those effects. For a layered controller, check how its lower loop turns the received command into a plant input. Use applicable evidence already available. If an unresolved effect could change the finding, the decision or its justification, bound its influence or test the implementation to establish what it does. Check whether the evidence covers the operating conditions in the claim. Even if the evidence settles the engineering question, carry out any new test prescribed for this use by the commission or an applicable rule. Include the optimizer’s constraint tolerance in the margin analysis if it can consume physical clearance.

**When must the solver stop?** An inexact result may suffice. Derive an acceptance test from the constraints, continuation and performance required of the command. Include numerical error and check the conditions at the time of use. If a later step can replace the accepted proposal or the fallback, check the command that will actually be issued. A proof covering all permitted replacements can supply this check in advance. See the command governor in §11.

Work back from when the action must take effect on each possible path. Reserve time to check and apply an accepted result, to finish a failed check and put the fallback into effect, or to detect a missing result and act. For sequential work with a common deadline, bound the total time still needed on each path. Subtract the largest of these bounds from the deadline. If finishing at the deadline counts, stopping by the resulting time suffices. For a strict deadline, stop earlier unless every possible path from that instant finishes in time. Before ruling out a later stop, check whether any path could actually miss the deadline. The separate steps may never take their longest times together.

For shared resources or parallel work, respect any prescribed schedule. Where the design leaves scheduling decisions open, choose the participants’ rules together ([MMP.21 §4.1](../../foundational-thinking-dpf-suite/mmp/27-mmp-21---compare-interacting-operations-through-mathematical.md#mmp2141---fix-the-receiving-question-and-the-actual-alternatives)). At each decision, a participant must take the same action in all cases they cannot yet distinguish. One set of rules that respects the resource limits and meets all deadlines in every permitted history establishes that the work can be scheduled. If the deadline must hold whatever choices the participants retain, check every jointly possible combination of those choices.

Mutually exclusive responses can use the same reserved slot if the schedule allows it and whoever selects the response can distinguish the outcomes in time. Allow time to obtain the outcome, select the response and switch. On each path check all jobs that can actually overlap, including preparation for alternatives that may never be used. Stop solving early enough to keep every required response available. If a path cannot fit, prepare the fallback earlier, shorten the computation or change the arrangement.

Specify what happens to unfinished work and late output. Do you cancel the late job, give it another period and skip the next release, or queue the next job behind it? If jobs can queue, include the backlog and any limit on it. When, if ever, can a late result replace the fallback? These choices affect the workload and can leave different controller states. Derive the command actually applied and the state used on the next update for each permitted sequence of misses. Return those sequences to the timing and control calculations. If every update must arrive on time, show that the schedule excludes misses even when the controller could tolerate them.

#### CAD.4:4.4 - Search jointly, with bounded conclusions

Work in both directions. For each proposed architecture, use its timing to derive what commands and observations the controller can receive. From the required motion, derive the necessary plant response and the deviation the task permits. Where planning and feedback are separate, work back through the tracking law to what the planner must deliver. Use the connected equations to express the tracking, actuator and timing limits in terms of the same design choices. Find settings that meet them together. If tuning changes execution time or the command class, update the affected limits.

One practical search enumerates a few structures and solves for the continuous settings within each. Reuse a certificate that covers the new setting or rederive the affected bound. A reachable violation excludes a setting. An empty intersection of necessary conditions excludes the family they cover. Failure of a sufficient test can leave feasible choices open.

**Which gains can support a given update period?** For a scalar integrator $x^+=x+u$ with exact current state, no disturbance or delay and $u=(1-a)(r-x)$, choose $0\le a<1$. Hold each reference for an integer $N\ge1$ feedback steps. For $e=x-r$, let $E_0$ bound $|e|$ just after the first reference is set, including any initial jump. Let $\delta$ bound the magnitude of each subsequent jump. During the hold each step multiplies the error by $a$. At the next change the new error is $a^N e-\Delta r$, starting from the previous block’s initial error $e$.

To cover every combination of an error in $[-E,E]$ and a jump in $[-\delta,\delta]$, require $E\ge E_0$ and $a^N E+\delta\le E$. The extremes with opposite signs show why both contributions count. The smallest radius for this test and the corresponding bound on required input magnitude are

$$
E_*=\max\left\{E_0,\frac{\delta}{1-a^N}\right\},\qquad
U_*=(1-a)E_*=\max\left\{(1-a)E_0,\frac{\delta}{\sum_{i=0}^{N-1}a^i}\right\}.
$$

For fixed $N$, $E_0$ and $\delta$, increasing $a$ weakens the gain. The sum in the denominator grows or stays fixed, so $U_*$ cannot rise. The factor $1-a^N$ shrinks, so $E_*$ cannot fall. An input limit therefore sets a lower bound on $a$ and an error tolerance an upper bound, unless a test accepts all settings or none. For each period the schedule permits, obtain $\delta$ and $E_0$ for the required motion and intersect the two ranges.

**Would more frequent updates help?** Keep the gain and fast tick fixed. A shorter block gives less time to correct a jump. For a fixed jump bound $\delta$, the sum in the denominator of $U_*$ loses terms, so the contribution of jumps to the required input bound can rise. For a fixed limit $|u|\le u_{\max}$, this input test requires $\delta\le u_{\max}\sum_{i=0}^{N-1}a^i$. A shorter block can therefore reduce the permitted jump.

Now fix the rate limit $v\ge0$ instead. In each block of $N$ ticks require the net change $\Delta r$ to satisfy $|\Delta r|/N\le v$. A held target can make the entire change at the block boundary, so use $\delta=Nv$. The contribution of jumps to the required input bound is now $v$ divided by the mean of $1,a,\ldots,a^{N-1}$. Shortening the block removes the smallest terms, so this contribution can fall. In both comparisons the initial error can still determine $U_*$ through $(1-a)E_0$. When switching periods, use the error reachable at the switch. Check travel, continuation and the required trajectory separately. Finite travel or correlated jumps may allow a tighter analysis than this interval test. See [the comparison at a fixed rate](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad451---compare-rates-at-the-same-requested-progression).

Compare the feasible candidates on the performance and cost measures the task supplies. Where the task gives no exchange rate between them, keep the trade-offs visible. A Pareto comparison can expose a choice between a faster design and one that needs less computation. Include the work of installing, initializing and switching to each design. Use the task’s priorities to choose among the remaining alternatives or return the unresolved trade-off to the system designer ([C.32.LCA §4.10](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca410---compare-the-whole-arrangements-and-the-work-of-changing-them)). State what the search covered. A winner on a grid, within one controller class or in a local search need not be the best architecture overall.

Investigate the active limitation. If actuator reserve fails, altering the reference interface may help more than enlarging the processor. If timing fails, a reduced model or shorter horizon may help more than increasing gain. If a reduced model loses an important mode, a larger controller budget may be unavoidable. Use the identified limitation to reopen the affected choice in CAD.1–CAD.3.

#### CAD.4:4.5 - Qualify the realization and its revision conditions

Separate mathematical consequence, model qualification and implementation observation. Simulation can reveal an omitted mode or a bad reset. Tests on the target execution arrangement can expose deadline misses. Physical experiments can challenge the model, disturbance envelope and actuator assumptions.

Before relying on the design, determine which operating changes would invalidate each conclusion and how to detect them. Trace changes in command range, disturbances, observation age, actuator capability, model order or shared load to the equation, set inclusion or comparison that relies on the old value. What would first make a required continuation impossible? What can the loop do now that keeps the system within limits and still lets it prepare for the next required manoeuvre? Work back from both requirements, checking whether an action at either time limit would still work. For example, use the error interval that must hold before a target change (CAD.2 §4.3). A controller can meet the present limit and already be unable to enter that interval in time. Where both duties apply, obtain the signal and complete the response in time for both (C.43 §4.1.5). Compare what the monitor could receive with and without the change, allowing for delay and error. If the reports can still agree, cover both cases until they can be distinguished (§4.3).

If a response depends on detecting a failure, establish who or what detects it and when the result is available to the controller. Check that this leaves enough time to act. At each step before the result is available, check that the same action works in all cases the controller cannot distinguish. From the states reachable at intervention, check the transition, continued operation or shutdown and any return to normal control ([CAD.3 §4.4](13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command)). Holding the previous reference preserves the constraints only where the resulting evolution stays admissible. Repeated holds can preserve an error bound yet miss the required arrival time. If an overrun or a residual outside the modeled disturbance set defeats a premise, rely only on results that cover the changed conditions.

The resulting control architecture returns to SYSE.6 with its feasible domain, performance, resource needs and unresolved constraints. When redesign is called for, compare changing the sensors, actuators or plant structure with retuning the controller. If the proposed response is unattainable or no longer helps, work with those affected to find what other response might serve their purpose and how to test it (SYSE.2). Take any proposed change to a commitment to those authorized to revise it.

### CAD.4:5 - Archetypal Grounding

#### CAD.4:5.1 - Compare rates at the same requested progression

Can we double the average rate of reference motion from $0.025$ to $0.05$ per fast tick? Keep the fast tick duration fixed. Use the sampled axis $x_{k+1}=x_k+u_k$ of CAD.2:5 with exact current position, no disturbance or actuation delay, and initial alignment before the first command. Keep $|r_k|\le0.9$, $|x_k|\le1$ and $|u_k|\le0.06$. Start with $u_k=(r_k-x_k)/2$. Each new position is the midpoint of the previous position and the reference, so the position limit holds without the conservative tightening of CAD.3:5.

Initialization supplies the first command. At the start of each block of $N$ ticks the data for the next block are available. A separate processor takes two ticks per command, one at a time, through checking and delivery. On a boundary tick, delivery precedes reading. A fresh command every block therefore requires $N\ge2$. The sampled model takes reference generation, feedback and actuation at the tick. Section :5.2 identifies what that assumes of the realization.

For each rate $v$, require the design to accommodate any net reference change of magnitude up to $Nv$ per block within the available travel. A held target can take the full jump at the start of the block, including the first one. Thus $E_0=\delta=Nv$ suffices in :4.4. At $a=1/2$ the error bound is $E=Nv/(1-2^{-N})$ and the input bound $E/2$ (CAD.2:5.1). For a joined segment, choose increments of magnitude at most $v$ that sum to the requested change. Equal increments keep the reference between the endpoints. The per-tick limit gives $E=2v$ (CAD.2:5.2). These are errors relative to different references. If the task prescribes position at every tick, compare both motions with that same timed trajectory.

| Command and rate over a block | N | Error bound E | Input bound | Two-tick planning time fits? |
| --- | ---: | ---: | ---: | --- |
| Held, 0.025 per tick | 1 | 0.05 | 0.025 | No |
| Held, 0.025 per tick | 2 | 1/15 | 1/30 | Yes |
| Held, 0.025 per tick | 4 | 8/75 | 4/75 | Yes |
| Held, 0.05 per tick | 1 | 0.1 | 0.05 | No |
| Held, 0.05 per tick | 2 | 2/15 | 1/15 | Yes |
| Held, 0.05 per tick | 4 | 16/75 | 8/75 | Yes |
| Joined segment, increment at most 0.05 per tick | 4 | 0.1 | 0.05 | Yes |

At the original rate the held targets at $N=2$ and $N=4$ meet the input limit and leave enough time for planning. Compare their computing costs and the resulting motion. At twice the rate, both schedules still leave enough planning time. To decide whether the large input bounds reflect a real violation, start at $x=r=0$. At $N=4$ a first jump to $0.2$ requests $u=0.1$ (CAD.3:5). At $N=2$ a jump to $0.1$ brings $x$ to $0.075$ after two steps. A further jump to $0.2$ then requests $(0.2-0.075)/2=1/16>0.06$. These commands defeat the guarantee for the chosen gain.

**Must we change the command interface?** If the gain is free, keep the held target and try :4.4. For $N=2$ at the higher rate, $0.1/(1+a)\le0.06$ requires $a\ge2/3$ for this interval test. Choosing $a=2/3$ gives a gain of $1/3$, an error bound of $0.18$ and an input bound of exactly $0.06$. With four ticks between updates, $a=0.9$ gives $E_*=0.2/(1-0.9^4)\approx0.582$ and $U_*\approx0.0582$. Both choices keep the position between the preceding position and the new target because $x^+=ax+(1-a)r$.

The joined segment at the original gain limits error relative to its own reference to $0.1$ and leaves $0.01$ of input margin. It requires a clocked generator and continuity checks. Choose among these options only after checking the tracking tolerance and motion due. The comparison leaves the benefit of additional layers open.

**Does an error bound survive stronger feedback?** For the reuse question in :4.1, now allow initial misalignment and use a joined segment with the original increment limit. Take $e=x-r$, $x^+=x+u$, $u=-(1-a)e$ and a reference increment $d$. Then $e^+=ae-d$. Assume the actuator delivers the requested input. With $|a|\le0.5$, $|d|\le0.05$ and $|e_0|\le0.1$, the error stays within $0.1$ because $0.5(0.1)+0.05=0.1$. Changing $a$ from $0.5$ to $0.25$ preserves that calculation. The feedback gain $1-a$ rises from $0.5$ to $0.75$. At an allowed start with $|e_0|=0.1$, the requested input magnitude rises from $0.05$ to $0.075$, exceeding a limit of $0.06$.

If the task allows a narrower start, the input limit with the new gain permits $|e|\le0.06/0.75=0.08$. From that interval the next error magnitude is at most $0.25(0.08)+0.05=0.07$. Thus the actuator can supply the correction at every step from those starts. A design required to accept the original starts still has to cover them.

#### CAD.4:5.2 - Carry the mathematical result into execution

At tick 0 the generator is following a four-tick segment whose endpoint at tick 4 is known. The planner proposes a segment for ticks 4 to 8. Check its applicability time, start at the planned join, travel within $[-0.9,0.9]$ and increments of magnitude at most $0.05$ per tick. Under the two-tick assumption the checked segment arrives at tick 2. Buffer it until tick 4. At the join, use it only if the time and actual reference still match. The fast controller tracks the generated reference at each tick.

Keep a hold ready at the end of the active segment. If the next segment is missing or rejected, keep the reference fixed and continue feedback. The zero increment preserves the error bound from an admitted start. But if the reference must advance from $0.2$ at tick 4 to $0.4$ at tick 8, losing even one increment defeats that deadline. Only three increments of $0.05$ remain. Discard a stale segment and check the next join from the reference actually reached.

The four-tick schedule leaves two ticks after normal delivery to prepare the switch. A two-tick schedule has no such slack. If a further serial check must finish before reading, equality no longer suffices. Account for the final selection, generation and feedback on the fast processor as well. Establish that the actual times preserve the sampled law or include the delay in the dynamics.

**What if actuation takes one more tick?** Suppose a test reveals that the plant applies the previous input, so $x_{k+1}=x_k+u_{k-1}$. Include the pending input in the state (CAD.2 §4.3). From $x_0=r_0=u_{-1}=0$ advance the segment by $0.05$ each tick. With the original gain, $u_0=0$, $u_1=0.025$ and $u_2=0.05$. At tick 3 the position is only $0.025$ while the reference is $0.15$. The error magnitude is $0.125$ and the next requested input is $0.0625$. The error already exceeds the former bound, and the actuator cannot deliver the requested input within its limit. The table still describes the undelayed model. Use the delayed equation in CAD.3 to revise the command domain or redesign the loop.

**Does throughput establish latency?** Apply :4.3 to a pipeline with one job released every 5 ms. Two stages on separate processors take 4 ms each, with immediate transfer. The first job completes at 8 ms and the second at 13 ms. Delivery every 5 ms is sustainable, but each job misses a deadline 5 ms after its release. A consumer allowing 8 ms can use this arrangement if the intervening commands are admissible and delivery precedes reading. For a different implementation, a 6 ms upper estimate alone would leave a 5 ms deadline undecided.

### CAD.4:6 - Bias-Annotation

A cost model calibrated on one processor can favor that hardware. A narrow search can make the chosen interface look indispensable. State which parameters were free to change and keep alternatives whose decisive conditions remain unknown.

### CAD.4:7 - Conformance Checklist

- Which design or family is being assessed? What must the designer choose once for the whole operating range? At each step, does the controller take the same action in all cases it cannot yet distinguish, and does it work in each? A claim of existence needs a solution or a proof that one exists. A claim of impossibility must exclude every allowed choice.
- Which settings meet the tracking, actuation and execution limits together? Establish feasibility and continuation before ranking performance. If a sufficient test fails, look for a reachable violation or a tighter bound.
- A convergence or optimality claim has its own applicable grounds.
- State the execution and communication times the design relies on. Can the work fit on the available resources, including work left from earlier releases? Can each participant make the required choices with the information available in time? Do the deadlines hold for the choices the design leaves open (§4.3)? Check which sample and command take effect at each required instant. For an installation, establish that its behavior meets those premises.
- Compare alternatives under the same duty and constraints, including the cost of changing over. State which choices were examined, which were ruled out and which remain open.
- After a failed check or a missing result, is there still time to act from the state then reached? Check constraints, progress and any required recovery for the permitted sequences of misses. Refer conclusions that depend on changed premises to the responsible designer for reassessment.

### CAD.4:8 - Common Anti-Patterns and How to Avoid Them

Combining the best designs for separate layers can destroy feasibility. Compare complete settings. Choose update periods from the motion the plant must follow and the time needed to act.

The controller can act too late even when the predicted runtime fits. To guarantee a deadline, bound the time until the action takes effect under the permitted workload and delays. Include time spent checking a result that may be rejected or waiting for a missing result. If this leaves too little time to switch, stop solving earlier or prepare another response.

Even if the fallback starts in time, the reference or the plant may reach its target too late. From every state reachable when switching begins, check the transition and the subsequent motion against the constraints and progress deadlines. Reuse an existing bound only where it covers that response.

### CAD.4:9 - Consequences

The choice can change model order, command representation, rates, controller parameters and hardware together. This broadens the search but can avoid tuning an infeasible arrangement. A bounded search may find a usable design while leaving other choices unresolved.

### CAD.4:10 - Architectural Rationale

Computation can change the age of a measurement or the instant a command takes effect. Either change can affect the tracking error and the input the controller requests. Where the change falls outside the earlier analysis, recheck which commands the loop can follow within the plant’s limits. In comparing designs, retain intermediate results such as the timing and error bounds, with their assumptions, so that the designer can reopen just the affected conclusions.

### CAD.4:11 - SoTA-Echoing

**What should change when the design misses its target or exceeds its budget?** [Verhoek, Stamouli, Pappas and Matni, 2026 preprint, §5.2, Eq. (18)](https://arxiv.org/pdf/2610.20900#page=11) couple model dimensions, sampling ratios, horizons and controller parameters in a design problem for a two-layer architecture controlling a linear time-invariant plant. Their stability, feasibility and computation constraints depend on the chosen planner, tracker and timing model. Sections :4.1–4.4 use that dependence in a bounded search. The formulation leaves the choice of search algorithm open. Include a qualified loop with modified command admission among the alternatives when it is available. The joint search can reveal incompatible local choices at the price of more settings to examine and qualify. A computation-cost estimate helps screen those settings. Delivery by a deadline needs timing evidence for the chosen implementation.

**Which work must finish before actuation?** [Cervin, *Improved Scheduling of Control Tasks*, pp. 2–4](https://www.artes.uu.se/events/gsconf99/cervin.pdf#page=2) separates output calculation from a later state update to reduce control latency. The update still consumes time and must precede its next use. [Henzinger, Horowitz and Kirsch, *Giotto*, pp. 87–88](https://ckirsch.github.io/publications/journals/ProcIEEE03-Giotto.pdf#page=5) fix when inputs are sampled and results become visible while allowing different physical schedules. Section :4.3 uses this distinction to preserve the timing of the control law when execution times vary. Waiting to publish can cost response time. For immediate publication, derive the effects of the resulting variation.

**Can we use an intermediate result from the solver?** In the notation of [Garone and Kolmanovsky, 2021 preprint, §IV](https://arxiv.org/pdf/2111.10234#page=7), let $x$ be the state of the plant and controller, $v_o$ the previous command and $r$ the desired reference. For their command governor, choose a set $P$ of state-command pairs from which holding the command satisfies the constraints now and at every subsequent step. A proposal $v$ passes if $(x,v)\in P$ and it satisfies (8),

$$
\lVert v-r\rVert_Q^2\le \lVert v_o-r\rVert_Q^2-\lVert v-v_o\rVert_Q^2.
$$

Here the positive definite matrix $Q$ defines the weighted norm. The simple rule issues the proposal if it passes and holds $v_o$ otherwise. Why can holding work even when $(x,v_o)$ lies outside $P$? Start with a pair in $P$. After one step with that command, the remaining trajectory under the same command still respects the constraints. Each accepted pair in $P$ renews this argument.

**Which command can we reach?** Let $x_v$ be the equilibrium under command $v$. Project $r$ in the same norm onto the nonempty closed convex set $R_P=\{v:(x_v,v)\in P\}$ to obtain $r^*$. The commands allowed by $P$ at the current state can differ from $R_P$. For constant $r$, [Theorem 2](https://arxiv.org/pdf/2111.10234#page=7) concerns finite-time arrival of the command at $r^*$, which equals $r$ when $r\in R_P$. Check [A2–A5](https://arxiv.org/pdf/2111.10234#page=4), initialization in $P$ and the progress condition on the issued command. Whenever $\lVert x-x_{v_o}\rVert<\varepsilon'$ in (9), the feasible command must reach $r^*$ or decrease the squared weighted distance to $r^*$ by at least the fixed amount $(\delta')^2>0$ in (10). Holding an admissible command can leave that distance unchanged.

**Which command does [Algorithm 1](https://arxiv.org/pdf/2111.10234#page=8) issue?** Compute $r^*$ first. Approximately minimize squared weighted distance to $r^*$ subject to $(x,v)\in P$. Apply the simple rule to the proposal, still using $r$ in (8). Its result $v_p$ is provisional. If the solver returns no proposal in time, use the response verified for a missed result in §4.3.

Use fixed positive thresholds. If $\lVert x-x_{v_o}\rVert\le\varepsilon'$ and $\lVert v_p-v_o\rVert_Q<\delta'$, issue the command obtained by stepping from $v_o$ toward $r^*$ by $\delta''$ in the Euclidean norm or by the remaining distance if smaller. If already there, keep $v_o$ in this branch. If either threshold test fails, issue $v_p$. In §4.3 allow time through delivery of the final command, including projection, tests and any replacement. Compare the cost of constructing $P$ and testing commands with the cost of changing the solver, hardware or tracker.

**Can the governor issue the replacement?** Check admissibility at the state of use. The equilibrium neighborhoods in A3 give a sufficient test for a step toward the projection. If $v_o\in R_P$, convexity puts the whole segment to $r^*$ in $R_P$. Take the Lipschitz constant $L$ of the equilibrium map $v\mapsto x_v$ (A2) for the command and state norms used here. Choose the thresholds so that $\varepsilon'+L\delta''<\varepsilon$, where $\varepsilon$ is the radius in A3. The step moves the equilibrium by at most $L\delta''$. Since the state was within $\varepsilon'$ of the old equilibrium, it is now within $\varepsilon$ of the new one. Thus the new pair belongs to $P$.

Check these premises at every replacement or prove them for all reachable replacements in advance. An initial pair in $P$ alone need not put its command in $R_P$. Where the test does not apply, establish admissibility another way, for instance by checking the new pair directly in $P$. If the implementation needs a different response, verify the resulting rule again for constraints, progress and timing.

**Will the issued command reach the projection?** The following argument suffices under A2–A5 for constant $r$ when Algorithm 1 runs to completion at every step. In addition to admissibility, establish (8) for the command issued on every branch. For any replacement $v$ on the segment from $v_o\in R_P$ to $r^*$ this follows from projection. The projection property gives $\langle r-r^*,v_o-r^*\rangle_Q\le0$. Since $v-v_o$ and $r^*-v$ both point along the step or are zero, $\langle r-v,v-v_o\rangle_Q\ge0$, which gives (8) by expanding the squares. Outside those premises justify the decrease separately or supply another convergence argument.

Sum (8) over time. In the weighted norm, the sum of squared command changes is bounded by the initial squared distance to $r$, so the changes tend to zero. By A5 the state approaches the equilibrium for the current command. By A2 the distance between the equilibria for successive commands tends to zero too. Eventually the state test passes at every step. If the governor still issued the provisional command because the second test failed, its change would be at least $\delta'$ in the weighted norm. Such changes must cease. Each subsequent step therefore goes straight toward $r^*$ by $\delta''$ or covers the remaining distance. The command reaches $r^*$ after finitely many steps and stays there. Establish any required settling time of the plant separately.

**Can missed updates be part of the design?** [Vreman and colleagues, extended weakly-hard model, Definitions 4–5 and pp. 3–4](https://arxiv.org/pdf/2101.11312#page=2) distinguish cancelling a job at its deadline (Kill) from giving it one more period and skipping the next release (Skip-Next). [Seidel, Maggio and Allgöwer, §§I and III](https://arxiv.org/pdf/2603.20146#page=3) incorporate permitted miss patterns and the Kill or Skip policy into controller synthesis. They discuss Queue separately. With a job waiting, both the late job and the queued job may finish in the following period. Where the task permits misses, model the chosen policy and how the actuator responds during a miss. Check that the implementation respects the modeled miss patterns and responses and that the resulting motion meets the plant constraints and task deadlines.

**When can we switch controllers?** [Wang, Di Cairano and Sanfelice, 2024, §§III–V](https://www.merl.com/publications/docs/TR2024-091.pdf) combine mode-specific admissible sets with explicit switching and Lyapunov conditions. When a fast transient and a less oscillatory final approach favor different controllers, carry the switching conditions and transitions into :4.2 and CAD.3:4.1. Check that the state reached in one mode permits the next and that the sequence preserves the required behavior. Stability in each mode alone leaves that question open. Reopen the choice when task demand, computing interference or the cost of maintaining those mode conditions changes.

### CAD.4:12 - Relations

Use the decomposition, connected dynamics and admissible commands from CAD.1, CAD.2 and CAD.3 wherever their conditions still hold. Use C.39 to construct the connected operations. Use [MMP.21 §4.1](../../foundational-thinking-dpf-suite/mmp/27-mmp-21---compare-interacting-operations-through-mathematical.md#mmp2141---fix-the-receiving-question-and-the-actual-alternatives) to check which scheduling decisions each participant can make in time and [§4.3](../../foundational-thinking-dpf-suite/mmp/27-mmp-21---compare-interacting-operations-through-mathematical.md#mmp2143---construct-the-connection-including-shared-resources) to check whether the work fits the deadlines and shared capacity. Use [MMP.22 §4.4](../../foundational-thinking-dpf-suite/mmp/28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md#mmp2244---construct-the-changed-way-of-working) to determine what each must receive, store and deliver in time. Take the resulting control design, its operating limits, performance, resource needs and unresolved constraints to the system architecture decision in [SYSE.6](../syse/27-syse-6---decide-and-reopen-the-engineering-architecture.md).

Use C.30.LCA to identify which dependencies the control structure view shows. Derive their effects on behavior in the control model. For an installation, establish which signals and commands the loop uses and how the plant responds.

CAD.5 supplies observation, internal-state and estimator alternatives with their error and execution conditions. Shared computation can change their observation age, so a different implementation can reopen that information result and the dependent CAD.3 margins.

### CAD.4:End
