## CAD.Reference:3 - Information, tracking and execution must describe the same loop

### CAD.Reference:3.1 - How information changes a command margin

CAD.5 constructs compatible state histories from the measurements available before the action. Past inputs must be the inputs applied to the plant; a planned input or a measured value treated as current can produce a different information set. A run-wide bound $V_\eta$ must cover startup and every allowed delivery mode, not only a favorable observation window.

When the interface is

$$
u=K(\hat x-Pz)+Qz+Rv,
$$

CAD.5:4.7 derives the estimate-based version of CAD.2's tracking equation:

$$
e^+=Fe+Hz+Gv+w-BK\eta.
$$

Use the request limits $U$ and disturbance set $W$ of CAD.5 §§4.6–4.7. If the actuator can deviate from the request, allow for this both in the plant update and when finding which requests respect the applied-input limits. CAD.3 therefore receives the effective forcing $W\oplus(-BK)V_\eta$. For every admitted nominal state and command, its state and input tests become

$$
\lbrace Pz\rbrace\oplus E\subseteq X,\qquad
\lbrace Qz+Rv\rbrace\oplus KE\oplus(-K)V_\eta\subseteq U.
$$

The separate set sums are sufficient enclosures, not assertions that tracking and estimation errors are independent. A tighter joint representation may recover a useful design that these separate margins reject. A failure of a sufficient enclosure is consequently different from CAD.5's indistinguishability proof that no action can meet the demand.

**Can the errors that would break the limit occur together?** Start with an allowed initial state and the information available at startup. Generate each sample from the plant state at sampling with an allowed measurement error. Follow the delivery schedule. At each decision update the estimate with the samples the controller uses. Calculate the input for the reference in force and advance the plant with the executed input and an allowed disturbance. Keep the same history for all these calculations. One permitted history that violates a limit rules out the guarantee for this design. To establish the guarantee, cover all permitted histories, for instance by enclosing the reachable combinations of plant state, estimate and reference at each step and checking the errors and inputs over that enclosure.

A required command range can call for fresher observations. Conversely, a sensor or estimator change can enlarge $V_\eta$, shrink the usable command range and invalidate a performance claim. CAD.4 includes the cost of obtaining and updating the estimate. If a larger planner delays a packet, check which sample the controller uses and its age at the decision. A later arrival before the same read can leave both unchanged. Reuse the previous error bound while its assumptions still hold. If they fail, return to CAD.5 for a new bound and to CAD.3 for the affected margins.

What must the planner still be free to choose? Two states may admit one command in common. To [keep every admissible command available](13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command), the planner may need to tell those states apart. To do so again at the next update, it may have to retain a distinction that changes none of today's commands.

### CAD.Reference:3.2 - A complete joint design and a changed delay

Consider the constructed scalar plant

$$
x_{k+1}=x_k+u_k+w_k,\qquad |w_k|\le .005,
$$

with $|x|\le .65$, $|u|\le .06$, initial $x_0=z_0=0$, and a requested nominal motion satisfying $|z|\le .5$, $|z_{k+1}-z_k|\le .04$. The required tracking bound is $|x-z|\le .11$, including intervals in which the nominal command uses the full rate $.04$. The lower law is $u=-.5(\hat x-z)$. Assume its update is completed every fast tick. The planner needs two fast ticks to calculate a new segment and supplies one every four ticks. Each calculation starts at least two ticks before its segment takes effect, and each new segment starts at the preceding segment's terminal nominal state. Hold $z=0$ until the first segment is available. These timing and joining conditions are premises to establish for an actual realization.

The installed scalar sensor measures the full state $x$ with error at most $.005$. Suppose that at each decision from tick 2 onward the controller uses a sample at most two ticks old. Propagating its measured value through the actual intervening inputs (CAD.5 §4.5) gives

$$
|\eta|\le r=.005+2(.005)=.015.
$$

Until the first sample is used, propagate the known $x_0$ through the executed inputs. At tick $k$ the resulting error radius is at most $.005k$ because only the disturbances are unknown. Propagation from $x_0$ alone gives a radius at most $.01$ through tick 2 and $.015$ at tick 3. Thus the uniform bound $.015$ covers startup. Even a first use at tick 4 would suffice if the controller uses a sample at most two ticks old at every decision from tick 4 onward. Check both the first use and the ages thereafter. Only delayed measurements are available here. A current reading with the same accuracy would give a smaller radius without retaining past inputs for this reconstruction.

CAD.2 models the timed segment by $d_k=z_{k+1}-z_k$, so

$$
e_{k+1}=.5e_k-d_k+w_k+.5\eta_k.
$$

CAD.3 obtains the invariant radius

$$
E=\frac{.04+.005+.5(.015)}{1-.5}=.105.
$$

The initial error is inside it. The input bound is $.5(E+r)=.06$; the state bound is $.5+E=.605\le .65$; the required tracking bound is met. At the end of a nominal motion, holding $z$ sets $d=0$, which stays inside the same admitted increment set and preserves the continuation. The conclusion is conditional on the stated sample, plant and timing bounds.

If the planner needs two more ticks after it receives an observation, it cannot use that observation in a plan due one tick later. If alternatives can be prepared in advance, check whether selection, verification and delivery can finish in time for the next read (CAD.4 §4.3). The joined segment permits an advance of $.04$ each tick with one plan every four ticks. Could a held target do the same? A jump of $4(.04)=.16$ would give the same advance over a block but violate the per-tick limit. Even if only the block advance mattered, a jump from alignment with zero estimation error would request $.08$ of input, above $.06$. Use CAD.4 to compare the resulting design with designs using another controller or a faster planner. Include the cost of each option. A sensor giving current readings becomes a candidate only if the equipment choice can be reopened.

Now suppose shared computation increases the maximum observation age to four ticks. If the first sample is still used by tick 2, CAD.5 gives $r=.025$. The same construction gives $E=.115$ and an input bound of $.07$. It no longer establishes the tracking and input limits. Reducing the allowed increment to $.03$ gives $E=.095$ and an input bound of $.06$ but gives up the required $.04$ rate.

Can this controller actually miss the tracking limit? Suppose the controller first uses the tick 0 sample at tick 2 and keeps using it through tick 4. At each decision from tick 5 through tick 10 it uses the sample taken four ticks earlier. Estimate the state by propagating that sample alone with the executed inputs (CAD.5 §4.5). Hold the plant and reference at zero for four ticks with zero disturbances and measurement errors. Prepare two joined segments in time to start at ticks 4 and 8. Each advances the reference by $.04$ per tick. From tick 4 on, take each disturbance to be $-.005$ and each measurement error at sampling to be $+.005$.

For $k=4,\ldots,10$ the executed inputs cancel in $\eta_k$, leaving the sum of the four intervening disturbances minus the error of the sample taken at $k-4$. At ticks 4 through 7 this gives $0,-.005,-.01,-.015$, then $-.025$ at ticks 8 through 10. The tracking equation gives $e_8=-.095$, $e_9=-.105$, $e_{10}=-.11$ and $e_{11}=-.1125$. Through tick 10 the largest input magnitude was $.0425$. At tick 11 the plant is at $.1675$ and the reference at $.28$. The tracking error exceeds the limit before the next input is applied.

This history rules out the guarantee for that estimator and feedback law if the schedule admits it. If the schedule excludes it, check the histories it permits. A tighter joint bound may then suffice. With the installed sensor, check whether rescheduling can restore the old age bound. Compare that change with revising the interface or controller. Where a change of equipment is possible, return the cost and benefit of fresher measurements to the system design decision (SYSE.6).

When computation is shared, check whether the observations used by the controller still meet the timing and error assumptions of CAD.5 §§4.5–4.7. If the previous estimate of uncertainty no longer covers them, propagate the revised uncertainty through the feedback law (CAD.2) and recalculate the affected tracking and actuator margins (CAD.3). Does the resulting command range still admit the required motion (CAD.4)?
