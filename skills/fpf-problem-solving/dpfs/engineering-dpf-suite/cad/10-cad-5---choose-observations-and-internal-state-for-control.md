## CAD.5 - Choose Observations and Internal State for Control

> **Type:** Method pattern
> **Status:** Stable

### CAD.5:1 - Problem frame

**Use this when** an engineered controller has to act before a complete, accurate observation is available. A rapid channel may reveal only part of the situation; a more complete channel may describe an earlier state. You need to choose the channels and their timing, determine what the controller must remember or predict, and establish what control those arrangements can support.

For example, an inspection result can arrive after two control updates while a simpler sensor reports one critical quantity immediately. To use both sensors, the controller must relate their observations to the same evolving system, account for actions already performed, and retain uncertainty about unobserved disturbances.

This is a specialized method for **sampled linear control with bounded uncertainty**. It constructs a sufficient information arrangement for a specified control task and a given state-feedback law or a finite set of such laws. It also supplies a stronger negative result when indistinguishable situations require incompatible actions. It does not synthesize arbitrary nonlinear controllers, identify an unknown plant, or infer biological mechanisms from a control analogy.

The intended practitioner can use state-space models, bounded sets and feedback laws. Start with the required controlled quantities, admissible state and input sets, operating horizon, a usable plant model, and realizable sensor and execution alternatives. For one workable arrangement, connect the information available at each decision to an admissible action and the required continuation. Establish that the internal state can be updated in time with the resources available. For an architecture choice, compare the arrangements against the same control task.

Retain a simpler qualified arrangement when it works. A current complete observation can remove the need to reconstruct a delayed state. An unobserved but sufficiently bounded component can remove the need for a sensor. If the only question is whether a diagram represents a constructed control structure adequately, use C.30.LCA.

### CAD.5:2 - Problem

An accurate observation of the past is not an accurate observation of the present. Between sampling and acting, the plant has evolved under the inputs actually applied and the disturbances it experienced. A record of issued commands establishes the applied inputs only under an actuation model that warrants that inference. Combining the latest values from several channels can therefore create a state that never existed. A point estimate can also hide alternatives that demand different actions.

The value of reducing estimation error depends on its effect on control. Error in a harmless direction may cost more to remove than error in a direction that exhausts an actuator margin. Conversely, a low average error can coexist with an unacceptable possible trajectory.

The design problem is to obtain enough timely information for the required action and continuation, at an acceptable sensing, communication, memory and computation cost.

### CAD.5:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Freshness and completeness | A rapid partial observation may constrain the next action more usefully than a delayed complete one; neither dominates without a plant and a task. |
| Prediction and unobserved disturbance | Known actions allow a past observation to be propagated, but prediction cannot reconstruct disturbances that no available channel distinguishes. |
| Compact internal state and retained dependence | A small representation is cheaper; discarding correlation, sample time or applied-input history can invalidate its next update. |
| Estimation and control | A sensor can improve estimation while leaving the limiting action unchanged. A smaller error bound can enlarge the set of feasible commands. |
| Rigorous bounds and execution cost | Exact feasible sets can be expensive. An outer approximation is usable if its additional uncertainty still permits control before the deadline. |
| A chosen realization and architectural necessity | Removing one internal path tests that realization. It does not establish that every controller without that path fails. |

### CAD.5:4 - Solution

Construct the possible current states from the information available at the action time. Determine whether **one action**, chosen with that information, works for all those states and admits the required continuation. Use failures of that construction to change the observation, its timing, the internal representation or the control demand. For an assessment of a given architecture, return what its available information permits. If the decision calls for a choice, compare complete alternatives under the same demand.

#### CAD.5:4.1 - Fix the action time and the control-relevant distinctions

Use the sampled plant model

$$
x_{k+1}=A x_k+B u^a_k+w_k,\qquad w_k\in W,\qquad x_0\in X_0.
$$

Here $u^a_k$ is the input applied during the update, which can differ from the requested command. Specify state or output constraints, input limits and the duration for which they must hold. The discrete guarantee covers sample instants; physical constraints between samples require a qualified intersample model and bound. A tracking problem can use deviation coordinates about a known reference; changes of that reference must remain in the model.

For the direct construction below, $A,B,W,X_0$ are known, $W$ and $X_0$ are bounded, and the executed input is available to the estimator. Known actuator queues can first be included in the plant state. Account for actuation error wherever it affects a constraint, a state update or the observations used for control. If the discrepancy is unbounded, show that its relevant effects remain bounded before relying on the bounds below.

State what is available **before** selecting $u_k$. A packet that arrives after that selection cannot support that action. Include sampling phase, transmission, computation and actuation timing in this account. Where the control argument relies on fresh updates, establish the maximum usable observation age and the gap between required samples. Delivery delay alone leaves the sampling interval open.

Ask which situations remain possible given the observations and executed commands in this history. The controller must issue the same command in situations it still treats alike. If the task is to find one command, a difference can be left unresolved when one command works throughout the set and supports the required continuation. If a planner must retain [the full choice](13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command), a difference matters as soon as it changes which commands can be used. An incompatible pair suffices to rule out a common action at that history. Section :4.6 tests the whole set and the reach of an impossibility claim.

Begin with the least elaborate plausible arrangement. Include a qualified current sensor, a fixed observer meeting the task, or no observation of a harmless stable component. Any of these can be the selected arrangement if it meets the task.

#### CAD.5:4.2 - Form realizable observation and timing alternatives

For each offered channel $j$, specify its observed quantity $C_jx$, error model, sampling rule, delivery rule and resource demand. For a nonsaturating bounded-error channel, a packet contains

$$
(j,\tau,y),\qquad y=C_jx_\tau+v,\qquad v\in V_j,
$$

where $\tau$ is the sample time and $k-\tau$ is its age when used. The channel's constraint on the sampled state is the set

$$
M(j,\tau,y)=\lbrace x_\tau:y-C_jx_\tau\in V_j\rbrace.
$$

If the channel quantizes the noisy reading, find the cell of readings that produce this symbol, including its rule at the thresholds. Keep a proposed $x_\tau$ if some error allowed for it puts $C_jx_\tau+v$ in that cell. For a common error set $V_j$, the possible noise-free readings therefore belong to the cell plus $-V_j$. Apply any shared error constraints across packets in §4.3. A saturated extreme cell may be unbounded; do not replace it with a small symmetric error interval. For adaptive thresholds, retain or communicate the thresholds used for that sample.

What quantity might be worth measuring? Look for a set of still possible histories that no command can serve together (§4.6), or a command the planner could lose by treating them alike. Trace back to a quantity that could differ before the deadline. Try locations and times where it could be measured. Which histories would still give the same report after allowing for sensing error, delay and loss? Where they still conflict, try a second observation or a different earlier action. Check the complete arrangement, since either change can affect what is observed next. For a specified channel and schedule, construct their timing and information conditions directly. For a choice among a finite set, construct the feasible alternatives. A bound valid across a family can settle the comparison for that family. Include the resource coupling that can change their timing: two sensors sharing a bus, for example, need not retain their isolated delivery bounds. Trace a sample from acquisition to use under that load. From the sampling rule, queue service and loss policy, determine which combinations of gaps, delays and losses are allowed. An observed maximum alone describes the runs observed. A fixed periodic schedule or an explicitly bounded family of allowed modes supplies timing conditions for the error calculation. The number of cases and the cost of set propagation still have to fit the design and execution effort. Arbitrary online sensing policies require a separate policy construction.

A rapid narrow channel, a slow complete channel and their combination are useful candidates when the problem suggests them. Future-disturbance preview is different from a delayed observation of the current plant; give it its own prediction model rather than treating its timestamp as negative measurement delay.

Determine how speed and accuracy are related for the proposed design. Use the device, encoding, bandwidth, energy or other physical constraints to establish that relationship. If a fast complete channel fits the same total budget, it may remove the reason for a heterogeneous arrangement.

#### CAD.5:4.3 - Construct an internal state that can be updated

Let $D$ be the largest allowed measurement age. A general sufficient representation retains the compatible joint set of recent states

$$
\xi_k=(x_k,x_{k-1},\ldots,x_{k-D}),\qquad \xi_k\in\Xi_k,
$$

together with the applied-input history, sample identities and the schedule or arrival mode needed for subsequent updates. At startup retain only states at nonnegative times and use $X_0$; do not invent a prehistory. The set $\Xi_k$ represents states compatible with the initial condition, model, applied inputs and all observations already incorporated.

Propagate each retained history with the executed input and the disturbances that history admits. If a bias or other shared state constrains later disturbances or measurement errors, retain the information needed to enforce that dependence. The state update is

$$
T(\xi_k,u^a_k,w_k)
 =(A x_k+B u^a_k+w_k,\mspace{5mu}x_k,\ldots,x_{k-D+1}).
$$

For a packet arriving at the next action time, intersect this predicted set with the measurement constraint on its **historical component** $x_\tau$. With several packets, intersect all their valid constraints. If delivery carries information, retain histories that could also produce the observed arrival pattern, including silence by the decision time. To rule out a threshold crossing from silence, check that every otherwise compatible history with a crossing requires some report to arrive by then. A report triggered by the crossing and guaranteed to arrive is one way to establish this. Project the updated set onto its first component to obtain $X_{k+1}=\pi_0\Xi_{k+1}$.

This construction gives a sufficient internal state. It preserves the correlation between a past observation and the present through intervening dynamics and actions. A smaller representation may also suffice. Separate marginal intervals need not preserve that correlation; using them as a Cartesian outer approximation is safe only when the ensuing larger uncertainty is carried into control.

A practical realization can use a replay buffer, an observer with equivalent sufficient memory, or a recursive outer set such as an interval, polytope or zonotope. In each case, the represented set must contain every state compatible with the stated model and data. Approximation may enlarge that set; it may not discard a possible state merely to obtain a feasible control.

#### CAD.5:4.4 - Preserve the information needed by the next update

At each action time, use the following causal order:

1. Propagate the previous representation using the executed input and the allowed disturbance.
2. Constrain the retained histories by each new packet at its sample time and by what the arrival pattern, including silence, implies under the delivery rule (§4.3). Then obtain the current-state projection.
3. Use the projection for a current-state estimate. Choose an action from the full information available by the decision time, including any dependence between past observations and future disturbances. The projection alone suffices when it preserves the admissible actions and continuations needed for the duty. Apply the action by its deadline and retain the executed input for the next update.

Once no future packet can refer to a state older than $D$, project it out if the retained representation still preserves every constraint it places on future disturbances, observations and actions. This is different from throwing away the dependence between retained states. Duplicate packets do not supply additional independent information. In a bounded-set construction, independent noise need not be assumed: common error sources must be represented jointly or enclosed conservatively. With an uncertain timestamp, use the union of the admissible timestamp hypotheses, not their intersection.

If the compatible set becomes empty, the current model, bounds, packet, timestamp or executed-input record is inconsistent. A reset to an arbitrary point would discard the inconsistency. Use a separately qualified fallback, obtain a new trusted initialization, or declare the demanded continuation unsupported. Packet loss or delay outside the allowed family likewise invalidates the relevant bound until a qualified recovery applies.

Reduce the internal representation when its update and control use remain sufficient. One exact reduction is available when $s=T_rx$ has closed dynamics $T_rA=A_rT_r$, the needed observations factor as $C_j=C_{rj}T_r$, the admissible future disturbances, errors and packet arrivals can be determined from the retained state and history, and the control law and constrained quantities depend only on $s$. To construct $T_r$ for linear observations, constrained outputs and feedback, start with a basis of their combined row space. Multiply those rows by $A$ and add a basis for the new directions. Repeat until the span stops growing. Express the products in that basis to obtain $A_r$. Check the dependence of errors, disturbances and arrivals separately. Then use $s^+=A_rs+T_rB u^a+T_rw$ and the corresponding observation sets. If an omitted component influences a required future quantity, its influence must instead be retained or bounded.

Thus two histories may be merged only when the merged representation still supports every required future update and action under the allowed future observations and disturbances. Equal current estimates are not enough. A.3.3.PI develops this general sufficiency test; here the joint-state construction provides a control-specific realization.

#### CAD.5:4.5 - Obtain a usable error bound

Choose a representative $\hat x_k$ and compute an enclosure $V_{\eta,k}$ such that

$$
x_k=\hat x_k+\eta_k,\qquad \eta_k\in V_{\eta,k}.
$$

The enclosure can be obtained directly from $X_k-\hat x_k$. To qualify a continuing controller, obtain a bound valid over the whole allowed run, including startup, admissible delays, sample gaps and loss modes. A bound from one favorable packet sequence is insufficient.

For scalar propagation over $d$ steps with coefficient $a$ and known executed inputs, start with a radius $\epsilon$ **in state units** at sampling. For $y=cx+v$, $c\ne0$, $|v|\le b$, use centre $y/c$ and radius $b/|c|$. With saturation or incomplete observation, bound the compatible state set first. Given disturbance radius $q$, a sufficient propagated radius is

$$
r(d)=|a|^d\epsilon+q\sum_{i=0}^{d-1}|a|^i.
$$

Propagate the centre through the same updates, adding each executed input’s effect and the centre of the disturbance interval used for the radius $q$. For $|w|\le q$ the latter centre is zero. The second term in the radius covers uncertainty about unobserved disturbances. A more accurate old sample does not remove it.

For a multidimensional plant, a finite-window construction gives a sufficient bound without requiring every sensor to observe every coordinate. Take available samples with times $\tau_i\in[k-L,k]$, subtract their known input responses, and stack them:

$$
r_i=y_i-C_i\sum_{s=k-L}^{\tau_i-1}A^{\tau_i-1-s}B u^a_s,\qquad
r=O x_{k-L}+n,\qquad O_i=C_i A^{\tau_i-(k-L)}.
$$

The stacked noise has components

$$
n_i=C_i\sum_{s=k-L}^{\tau_i-1}A^{\tau_i-1-s}w_s+v_i.
$$

Obtain $N$ by applying these linear maps to the allowed joint disturbance and measurement-error set; separate component bounds give a conservative enclosure if the joint set is unavailable. Retain shared disturbances when practical. If $O$ has full column rank, choose a left inverse $J$, $JO=I$. For example, select independent rows with a matrix $S$ until $SO$ is square and use $J=(SO)^{-1}S$. Other choices may amplify noise less. Form

$$
\hat x_k=A^LJr+\sum_{s=k-L}^{k-1}A^{k-1-s}B u^a_s.
$$

A sufficient error enclosure is

$$
V_\eta=\left(\bigoplus_{s=k-L}^{k-1}A^{k-1-s}W\right)
       \oplus(-A^LJ)N.
$$

The Minkowski sum $\oplus$ adds all allowed elements of its operands. This enclosure may be conservative because the same disturbances occur in both terms; it does not assume their independence. If the extra uncertainty matters, substitute the stacked noise expression into the estimation error. Collect the coefficients of each shared disturbance before bounding the result over the original joint set (§5.5). Cover the admissible window and schedule modes by a common bound or by mode, including startup from $X_0$. Poor conditioning of $O$ can make a full-rank window useless for the required control margin.

Check the rank of $O$ for the samples actually available by the deadline. Full column rank gives the left inverse above. Observability with all scheduled samples does not ensure that a shorter or interrupted window has that rank. The task itself may need less. A stable hidden component may have a small enough reachable set; a reduced state from :4.4 may suffice. If the window has no left inverse, return to the compatible-set construction and the required actions rather than declaring every such design impossible.

#### CAD.5:4.6 - Establish control under that information

First establish that the observations and earlier executed inputs admit at least one history. Inconsistent observations call for checking the information model. Choose one action using the information available now and test it over all compatible possibilities. Check whether the limits apply to requests, applied inputs or both. For example, suppose a request $u$ results in $u^a=u+d$ with $d\in D$. For a limit $U_a$ on applied input, require $u+d\in U_a$ for every possible execution. In the tests below use $U$ for the requests satisfying that condition and any separate request limits. Include the effect $Bd$ in the disturbance as well. If every disturbance can occur with every execution error, replace the original $W$ by $W\oplus BD$. For coupled effects use the admitted joint possibilities or a conservative enclosure. Include persistent actuator state in the model when needed. Meeting the next-state constraint alone does not establish the applied-input limit. When any $x\in X_k$ can occur with any $w\in W$, the robust inputs for the next-state requirement $R_{\mathrm{next}}$ are

$$
\mathcal U(X_k)=
\lbrace u\in U:A X_k\oplus\lbrace Bu\rbrace\oplus W\subseteq R_{\mathrm{next}}\rbrace.
$$

This inclusion also supplies a sufficient test when the product $X_k\times W$ encloses the possible pairs. For a halfspace $h^\top x\le b$ of $R_{\mathrm{next}}$, the product-set test is

$$
\sup_{x\in X_k}h^\top Ax+h^\top Bu+\sup_{w\in W}h^\top w\le b.
$$

Evaluate the suprema for the constraint directions using the sets' support functions where available. Require the proposed input to be available for every compatible history. When state and disturbance are coupled, let $J_k(u)$ be the set of pairs admitted by those histories under that input. A superset can certify an upper limit but can also contain a violating pair that is impossible in operation. The exact halfspace test is $\sup_{(x,w)\in J_k(u)} h^\top(Ax+Bu+w)\le b$. For example, suppose $x\in\{-1,1\}$, $w=-x$ and $x^+=x+u+w$. Then $u=0$ gives $x^+=0$ for both states. Combining the separate ranges allows the impossible pair $(1,1)$ and loses that conclusion. A failed outer bound is a reason to recover the dependence when it matters to the design.

One feasible step does not establish a continuing guarantee. A sufficient construction for a specified feedback $u=K\hat x+g$, with constant $g$ in the selected operating mode, uses $F=A+BK$:

$$
x_{k+1}=F x_k+B g+w_k-BK\eta_k.
$$

Find a set $R$, containing the allowed initial states and contained in the required state set, for which

$$
F R\oplus\lbrace Bg\rbrace\oplus W\oplus(-BK)V_\eta\subseteq R,
\qquad
K(R\oplus(-V_\eta))\oplus\lbrace g\rbrace\subseteq U.
$$

With the applicable input and execution conditions included as above and a valid uniform error bound, these conditions prove state and input admissibility by induction. For a stable $F$, one constructive candidate is the reachable sum of the forcing set $D_f=\lbrace Bg\rbrace\oplus W\oplus(-BK)V_\eta$:

$$
R_\infty=\bigoplus_{i=0}^{\infty}F^i D_f.
$$

Use a finite outer approximation with a bounded tail, and enlarge it for the specified initial set if necessary; verify the inclusions after enlargement. For example, if an induced norm satisfies $\lVert F\rVert\le q_F<1$ and $D_f$ lies in a ball of radius $d_f$, the ball of radius $d_f/(1-q_F)$, enlarged to contain the initial ball, is invariant. A Euclidean norm larger than one does not prove that no other norm or set works.

These are sufficient conditions, not a universal synthesis algorithm. A stable hidden mode may be handled without measurement; an unstable or tightly constrained uncertain direction may exhaust the input or state margin. Failure can mean excessive approximation, a poor given feedback, an infeasible information arrangement, or an infeasible demand. Distinguish them.

For a feasible observation history, intersect the admissible action sets for all histories still indistinguishable at the time of choice. An empty intersection rules out a guaranteed next action at that point. Pairwise checks can miss this failure. Suppose an unobserved planar integrator $x^+=x+u$ can start at any vertex of an equilateral triangle of side 2, and its next state must lie in the unit disk. A translation can place any two vertices at opposite ends of a diameter. The smallest circle containing all three has radius $2/\sqrt{3}>1$, so no translation meets the requirement for the full set.

To exclude an information arrangement from initialization, show that every permitted causal policy can be forced to fail. Earlier actions can change which observations will be available. For a sufficient obstruction start with possible histories giving the same initial information. For each common command still allowed, carry forward possible continuations giving the same next information. If every permitted choice can be met by such a continuation up to a decision where no command serves the remaining histories together, no rule using those observations can guarantee success. Keep the histories consistent with the whole command sequence. A conflict after just one earlier choice can rule out that choice alone. To look for an earlier command that avoids the conflict, propagate all the histories under a candidate command. Group them by the information that could be available at the next choice, including any possible silence. Check the continuation for each group. The command may separate conflicting histories or make a common continuation feasible. A counterexample shows why that earlier choice matters. In the scalar integrator $x^+=x+u$, let $x_0$ be 1 or 3, observe its sign at each tick, allow $|u|\le3$, and require $x_2=0$. If the first command is 0, both states remain positive and need different final commands. To separate their signs, subtract a value strictly between 1 and 3. Choosing their midpoint gives command $-2$ and states $-1$ and 1 with distinguishable signs. The next command can bring either to zero. In :5.2–:5.3 the adverse disturbance histories remain indistinguishable for any earlier common commands. That is what allows the negative result there to cover the channel arrangement.

#### CAD.5:4.7 - Connect the information result to a layered control construction

The method can be used without a layered architecture. When CAD.2 supplies a nominal state $z$, command $v$, reconstruction $P$ and control interface, replace its exact-state feedback by the implemented estimate:

$$
u=K(\hat x-Pz)+Qz+Rv,\qquad e=x-Pz,\qquad \eta=x-\hat x.
$$

For $x^+=Ax+Bu+w$ and $z^+=A_pz+B_pv$, the derived error dynamics are

$$
e^+=F e+H z+G v+w-BK\eta,
$$

where $F=A+BK$, $H=AP+BQ-PA_p$, and $G=BR-PB_p$. The additional forcing $-BK\eta$ is the effect of acting on the estimate.

Use the effective disturbance set $W\oplus(-BK)V_\eta$ in CAD.3's invariant-error construction. Take $W$ and $U$ as in §4.6, including any execution error in both affected tests. To certify the constraints using separate bounds, check every allowed nominal state and command for $\lbrace Pz\rbrace\oplus E\subseteq X$, and

$$
\lbrace Qz+Rv\rbrace\oplus K E\oplus(-K)V_\eta\subseteq U.
$$

These sums are conservative enclosures, not assertions that tracking and estimation errors are independent. A joint set can retain their correlation when the separate bounds are too costly.

CAD.4 compares the memory, communication and worst-case completion time each estimator needs, the packet timing it tolerates and the error bound it guarantees at each decision. After a sensor change or extra load on a shared processor, check the samples actually available, their errors, ages and gaps against the estimator’s assumptions. A replacement sensor or even an increase in age within the established limits can leave $V_\eta$ valid while changing the cost or time left to act. If the guarantee no longer applies, derive a new error set. Check what this changes in $E$, the input margin and the nominal motion the planner can request. Consider a tighter joint set when separate bounds would exclude a useful option.

The added result is the construction of observation availability, internal information state and estimation uncertainty. Use CAD.1–4 for decomposition, operational interfaces, tracking bounds and the whole architectural comparison.

#### CAD.5:4.8 - Compare whole alternatives and return to the failed dependence

When comparing channel-and-schedule alternatives, establish for each relevant alternative the information update, its cost and delay, the error bound and the control conclusion. Keep the demanded behavior, initialization and resource accounting on a comparable basis. A bound that excludes a family can settle its part of the comparison. If a sufficient design test fails, determine what remains open about feasibility. To test what a particular realization owes to an internal path, remove that contribution while keeping the rest of the law fixed where this is feasible. To challenge necessity for the task, try a permitted alternative without that path. For example, retune the remaining gains and test the resulting law against the same requirement. A successful alternative refutes necessity for the task it meets. Failure of one alternative leaves the others open (§5.4).

For an order asking for one workable arrangement, give a feasible design, its cost and its margin under the stated conditions. To claim it is the best of a finite family, compare the same objective and rule out improvement by any alternative, through a direct comparison or a bound covering several alternatives. Otherwise return the best qualified member found and the unresolved alternatives. A stochastic design can instead minimize an explicitly selected expected cost, but its covariance or a finite successful simulation is not a deterministic bound for this method's hard constraints.

Return according to what failed:

| Observed failure | Useful design return |
| --- | --- |
| The whole set of histories compatible at this decision has no common admissible action | Check whether an earlier permitted action can avoid that information state. If the conflict is unavoidable, change the observations, their timing or the actuation, or seek an authorized change in the required behavior. |
| A feasible set is too large only after coarse approximation | Retain a useful correlation or use a tighter representation; include its execution cost. |
| Estimation uncertainty fits, but the given feedback violates an input limit | Evaluate another feedback and its continuation, a feasible physical redesign, or a revision of the demand by the party authorized to change it. Do not label this a sensor impossibility. |
| A longer observation gap or shared-resource delay breaks the bound | Restore a qualified timing arrangement or recalculate the information and control sets for the changed timing. |
| A stable unobserved component fits the task without intervention | Retire a channel and its history only if the remaining observations still support every required decision. |
| A mode switch changes the permitted error or invariant set | Prove that the actual state and information representation enter the new qualified set, or retain a common valid bound. |

#### CAD.5:4.9 - Make the result executable and reusable

For a feasible arrangement, return the channel meanings and timing, initialization, internal state and update, control law, and the argument for admissible behavior under the plant and resource conditions. For an impossibility result, give the conflicting histories or other grounds for exclusion. State whether they rule out an action at one decision history, the specified law, or every permitted policy from initialization. A failed sufficient calculation can leave feasibility open. For a comparison, explain which alternatives qualify, which are excluded and which remain undecided.

Connect sample timestamps and identities, executed inputs and the estimator's update to the components that supply and use them in the implementation. Qualify computation and transport deadlines under the proposed shared load. Select an already qualified behavior for missing data, inconsistent data and late completion; “hold the last command” is not automatically safe.

For a specified arrangement, explain what the available observations and retained state permit and which changes would invalidate that conclusion. When commissioned to design the arrangement, identify the sensing and memory choices the designer made and how each supports the required action.

### CAD.5:5 - Archetypal Grounding

#### CAD.5:5.1 - A rapid partial observation and a delayed complete observation

A control engineer has to choose sensors and decide which earlier measurements and inputs the controller should retain. A fresh measurement of only part of the state and an older measurement of the whole state can each leave a relevant uncertainty. The following design compares using either source alone and using them together against the same state, input and budget limits. The plant has two normalized deviation coordinates:

$$
x_{k+1}=
\begin{bmatrix}1.2&0\cr 0&0.8\end{bmatrix}x_k+u_k+w_k,\qquad
|w_{1,k}|\le0.04,\quad |w_{2,k}|\le0.02.
$$

The initial state is known to be zero. At every sample the requirement is $|x_1|\le0.08$, $|x_2|\le0.06$, with $|u_1|\le0.12$, $|u_2|\le0.08$. Inputs are executed without delay and their executed values are available. All specified packets and computations finish before the relevant input selection. These are assumptions of a mathematical design case, not measurements of a physical installation.

The offered sensor packages are:

| Package | Observation available before $u_k$ | Error bound | Sensor-resource cost |
| --- | --- | --- | --- |
| F | Current $x_{1,k}$ only | $0.01$ | 1 |
| S | Both coordinates at $k-2$, at every tick after startup | $0.005$ per coordinate | 1 |
| H | Both current coordinates | $0.005$ per coordinate | 3 |

The sensor budget is 2. Estimator execution and transport capacity are assumed separately qualified for F+S; the sensor cost is not a claim about total implementation cost. Compare F, S and F+S under this budget, and retain H as the simpler alternative if the budget changes.

With F+S, check where the delay in S would exhaust the error allowance. Only F can report the first coordinate without delay. Use F there and propagate S’s second coordinate using the executed inputs.

$$
\hat x_{2,k}=0.8^2y_{2,k-2}+0.8u_{2,k-2}+u_{2,k-1}.
$$

For this implementation, retain the two applicable input values and the delayed packet's sample time. The uncertainty bound is

$$
r_1=0.01,\qquad
r_2=0.8^2(0.005)+(1+0.8)(0.02)=0.0392.
$$

Before the first delayed packet arrives, propagate the known initial state and inputs; the second-coordinate uncertainty is at most $0.02$ after one update and $0.036$ after two. The same bound $0.0392$ therefore covers startup. Incorporating S's first-coordinate information as an additional intersection is permissible but unnecessary for the following guarantee.

Choose $u_i=-a_i\hat x_i$, with $a_1=1.2,a_2=0.8$. Then $x_i^+=a_i\eta_i+w_i$, so

$$
|x_1^+|\le1.2(0.01)+0.04=0.052<0.08,
\qquad
|x_2^+|\le0.8(0.0392)+0.02=0.05136<0.06.
$$

Whenever the required state bounds hold,

$$
|u_1|\le1.2(0.08+0.01)=0.108<0.12,
\qquad
|u_2|\le0.8(0.06+0.0392)=0.07936<0.08.
$$

The initial state is admissible, and these inequalities establish the state and input requirements for every subsequent tick and every disturbance and measurement error within the stated bounds. This is a continuing conditional guarantee, not an inference from a plotted trajectory.

One run makes the internal information visible. Let measurement errors be zero and take $w_1=0.04,w_2=0.02$ at every update. At $k=1$, $x_2=0.02$, but no S packet has arrived and its prediction is zero. At $k=2$, $x_2=0.036$, while S reports $x_{2,0}=0$. At $k=3$, S reports $x_{2,1}=0.02$; the propagated center is $0.0128$, not the current $x_{2,3}=0.0488$. The difference $0.036$ is due to the two unobserved disturbances. The controller applies $u_{2,3}=-0.01024$. On the next tick its prediction includes this executed input. Reusing the old observation without that input would no longer implement the qualified update.

#### CAD.5:5.2 - Why the individual channels do not suffice

With F alone, the second coordinate is never observed and does not influence the observed first coordinate. Consider two runs with opposite second-coordinate disturbances and otherwise identical information. The controller chooses the same second-coordinate commands in both. After five updates, half their separation is

$$
0.02(1+0.8+0.8^2+0.8^3+0.8^4)=0.067232>0.06.
$$

No common center can place both states inside the required interval. This excludes every causal controller using F alone under the stated assumptions, not just $u=-A\hat x$.

With S alone, the latest two first-coordinate disturbances are unobserved when the next command is chosen. Even with perfect older observations, the next first-coordinate interval has unavoidable half-width

$$
0.04(1+1.2+1.2^2)=0.1456>0.08.
$$

The same indistinguishability argument rules out the required all-time bound. Improving the old measurement's accuracy cannot recover these disturbances before their consequences matter.

F+S is therefore sufficient where either offered channel alone is insufficient, under the same sensor budget and timing assumptions. The benefit of combining channels is specific to this task and the packages compared. The comparison leaves open whether another package would do better.

#### CAD.5:5.3 - Increase the delay, then change the design or the demand

Suppose bus contention changes S's age from two ticks to four, while F and the requirements remain unchanged. The reconstructed second-coordinate radius becomes

$$
r_2(4)=0.8^4(0.005)+0.02(1+0.8+0.8^2+0.8^3)=0.061088.
$$

The same controller's next-state bound is $0.8r_2(4)+0.02=0.0688704$, which exceeds $0.06$. More decisively, four unobserved disturbances plus the next one yield the half-width $0.067232$ from :5.2 even if S's old measurement is exact. F still reveals nothing about the second coordinate. Thus a different filter or gain using the same available information cannot restore this hard bound.

The required behaviour cannot be guaranteed with these channels and timing. For a redesign, consider restoring the qualified two-tick transport arrangement or obtaining a timely observation of the second coordinate. A change to the required behaviour or to the plant calls for the corresponding authority. If the sensor budget becomes 3, H alone supports the same feedback with next-state bounds $0.046$ and $0.024$; its input bounds are $0.102$ and $0.052$. H needs no delayed-observation reconstruction. It is now a simpler sufficient choice.

A different task can also justify less information. If the allowed second-coordinate deviation becomes $0.12$, retain F and set $u_2=0$. The unobserved stable second coordinate has the invariant bound

$$
|x_2|\le\frac{0.02}{1-0.8}=0.1<0.12.
$$

S, its delayed packet processing and its input-history reconstruction are then unnecessary. This is sufficient for the changed task; it is not a cheaper solution to the original $0.06$ requirement.

#### CAD.5:5.4 - What an internal-path ablation does and does not establish

For the scalar noiseless plant $x_{k+1}=a x_k+u_k$, with a one-tick delayed observation $y_k=x_{k-1}$, the predictor

$$
\hat x_k=a y_k+u_{k-1},\qquad u_k=-a\hat x_k
$$

uses the executed-input history. Removing that input term while retaining the remaining gains gives $u_k=-a^2x_{k-1}$. At $a=1.2$, the resulting characteristic polynomial is $\lambda^2-1.2\lambda+1.44$; its roots have modulus $1.2$, so this ablation is unstable.

It does not prove that every controller lacking that input-history path is unstable. Retuning the memoryless delayed-output law to $u_k=-0.6x_{k-1}$ gives roots of $\lambda^2-1.2\lambda+0.6$, both with modulus $\sqrt{0.6}<1$. The latter establishes stabilization of this noiseless model, not the original predictor's performance or a bounded-disturbance constraint guarantee.

Use the first comparison to explain why the tested realization depends on its internal path. Use an impossibility argument such as :5.2–:5.3 when claiming that the available information cannot meet a requirement under any controller in the stated class.

#### CAD.5:5.5 - Recover two coupled coordinates from observations at different times

The general construction in :4.5 is not a coordinate-by-coordinate delay correction. Consider

$$
A=\begin{bmatrix}6/5&1/5\cr 1/10&4/5\end{bmatrix},\qquad B=I,
$$

with disturbance radii $(.04,.02)$ and measurement-error radius $.005$. At time $k=2$, use a first-coordinate observation sampled at time 0 and a second-coordinate observation sampled at time 1. Both samples and the applied $u_0,u_1$ are available before this estimate is used. After subtracting the known input response,

$$
r=\begin{bmatrix}y_{1,0}\cr y_{2,1}-[0\ \ 1]u_0\end{bmatrix},
\quad
O=\begin{bmatrix}1&0\cr 1/10&4/5\end{bmatrix},
\quad
J=O^{-1}=\begin{bmatrix}1&0\cr -1/8&5/4\end{bmatrix}.
$$

Thus $\hat x_2=A^2Jr+A u_0+u_1$. The second measurement contains $w_{02}$, the second coordinate of the first disturbance, so it is related to the uncertainty in the subsequent propagation. Writing $w_0=(w_{01},w_{02})$, $w_1=(w_{11},w_{12})$, and the two measurement errors as $v_1,v_2$, substitution gives

$$
\eta_1=\frac65w_{01}-\frac3{10}w_{02}+w_{11}
       -\frac{141}{100}v_1-\frac12v_2,
$$

$$
\eta_2=\frac1{10}w_{01}-\frac1{40}w_{02}+w_{12}
       -\frac{47}{400}v_1-\frac{33}{40}v_2.
$$

The exact coordinate radii for the stated box of original uncertainties are $(.10355,.0292125)$. Using the separate Minkowski enclosure in :4.5 gives the larger radii $(.11155,.0612125)$: the same $w_{02}$ was allowed to vary separately in two occurrences. Both enclosures are valid; retaining the shared variable can save a margin that a conservative test would spend.

This calculation supplies a finite-window error set, not a controller or an all-time guarantee for this new plant. The next use is :4.6 with the required actions and continuation, or :4.7 when a planning-and-feedback interface is already selected. Repeated use also needs the other allowed sample windows and startup to be covered.

### CAD.5:6 - Bias-Annotation

The finite model and channel catalog can omit a better physical realization. Sensor-resource prices are contextual, and error or delay bounds need engineering grounds. An exact mathematical result cannot establish those grounds.

The bounded-set construction favors robust guarantees and can be conservative. A stochastic expected-cost problem may favor a different sensor schedule or estimator. Neither answer should be presented as the optimum for the other's criterion.

A compelling biological or organizational analogy can suggest a useful design question without supplying the engineered plant, uncertainty set or execution guarantee. Internal information reuse also admits different mathematical and physical realizations; a chosen block diagram is not evidence of a unique anatomy.

### CAD.5:7 - Conformance Checklist

- The controlled task, action time, initialization and allowed uncertainty are explicit, including the meaning of an executed input.
- Each observation constrains the state at its sample time; admissible sample gaps, delivery modes and resource coupling are included.
- The internal representation can be updated without discarding a control-relevant dependence; approximations enclose all compatible states.
- The control conclusion uses one action for the available information, and a continuing guarantee includes a valid error bound and continuation argument.
- One arrangement meets the commission when its information, admissible actions, required continuation and implementation fit the stated plant and resource constraints. A comparison considers alternatives under that same demand.
- A changed delay, observation or internal-state reduction returns to the affected calculation.
- An ablation, a failed sufficient bound and an information-based impossibility have different stated scopes.

### CAD.5:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| Treating the most recently received values as simultaneous current state | Retain sample times and propagate their constraints through actual intervening inputs and disturbances. |
| Selecting sensors solely by total estimation error | Calculate the actions, constraints and continuation that the remaining uncertainty permits. |
| Assuming a complete delayed observation removes uncertainty | Retain the disturbances accumulated since the sample; test whether any action can tolerate them. |
| Keeping only an estimate and losing the means to update it | Construct sufficient history or an equivalent recursive state; verify the next update after the proposed reduction. |
| Turning a smaller covariance or successful simulation into a hard bound | Use the stated stochastic conclusion or derive a separate bounded-set guarantee. |
| Calling a conservative test failure a physical impossibility | Recover the admissible joint histories. Establish the incompatible actions and which earlier policies can reach or avoid the conflict. |
| Removing an internal path, keeping all gains, and concluding the path is universally necessary | To look for a counterexample, try retuning without that path under the same requirement (§5.4). To establish necessity, exclude every permitted alternative without the path (§4.6). |
| Adding a second sensor without including shared transport and compute load | Recalculate timing and the resulting error under the joint realization. |

### CAD.5:9 - Consequences

The result connects observation selection to the actions and continuation the controller can achieve under the remaining uncertainty. It can justify a combination of channels, a retained internal history, a tighter representation, or the removal of unnecessary sensing.

The cost is explicit modeling and calculation. Exact joint sets can grow too expensive, and robust outer sets can reject useful designs conservatively. The result remains conditional on the model, bounds, timing and implementation. It supplies neither a general guarantee for learned perception nor a complete treatment of nonlinear, state-dependent sensing and actuation.

### CAD.5:10 - Rationale

Information matters through distinctions the next action must respect. A measurement can refine an old state while leaving recent disturbances unresolved. Applied-input history makes predictable change available to the controller; it does not create missing information about unpredictable change.

The method therefore joins three constructions: compatible state histories, a sufficient internal update, and a common action with a qualified continuation. In §5.1 the two channels suffice together because the rapid channel restricts a direction whose uncertainty grows too quickly, while the delayed complete channel is sufficient for the slower direction. Under the relaxed limit in §5.3 the unobserved direction stays within that limit without intervention.

This separates two ideas often discussed together. **Diversity-enabled sweet spots (DeSS)** concern a favorable whole arrangement of components with different limitations under a specified task and resource model. **Internal feedback pathways (IFP)** concern reuse of internal action, prediction or state information in a controller's realization. One does not prove the other; the information and control calculations must establish how the two are connected in the controller under study.

### CAD.5:11 - SoTA-Echoing

How can a designer choose realizable observations and sufficient internal memory for bounded-error sampled control? The method joins state estimation and robust control constructions through their information, timing and admissibility conditions.

- [Nakahira, Liu, Sejnowski and Doyle, 2021, “Diversity-enabled sweet spots in layered architectures and speed–accuracy trade-offs in sensorimotor control”](https://doi.org/10.1073/pnas.1916367118) supplies a historical model of complementary pathways. Retain its demand for a whole-task and resource comparison; do not universalize its speed–accuracy relation or infer IFP from that DeSS model.
- [“Internal Feedback in Biological Control: Architectures of Diversity and Delays,” 2022 version](https://arxiv.org/pdf/2109.11752v3) supplies a related mathematical contrast between fast partial and delayed observations. Its selected-model and ablation comparisons do not establish necessity across all retuned architectures. Sections :4.6 and :5.4 retain that distinction.
- [Li, Sarma, Sejnowski and Doyle, 2023, “Internal feedback in the cortical perception–action loop enables fast and accurate behavior”](https://doi.org/10.1073/pnas.2300445120), especially its estimation and attention constructions, makes the role of internally available actions and predictions explicit. Adapt that mechanism, with its stated model limits. Do not adopt its asserted scalar no-IFP optimum: in the one-tick-delay, unit-white-noise model of pp.3/11 at $a=1$, the proposed gain $k_1=-1/4$ yields stationary state variance $80/27$, while $k_1=-1/2$ yields $12/5$; both closed loops are stable. This comparison uses the article's state-only cost, not a control-effort penalty. The guarantees here use the separately stated bounded-disturbance criterion.
- [Casini, Garulli and Vicino, “Adaptive Threshold Selection for Set Membership State Estimation with Quantized Measurements,” author copy linked to the 2025 publication](https://www3.diism.unisi.it/casini/pdf/TAC_2025.pdf), §§3–6, develops feasible-set updates and adaptive quantization ([IEEE Transactions on Automatic Control](https://doi.org/10.1109/TAC.2025.3545704)). Adopt the set interpretation and explicit outer-approximation cost. Its higher-dimensional threshold choice targets output uncertainty, so control constraints and heterogeneous delivery timing still need the construction here. In particular, output uncertainty and its asymptotic boundedness are not the same requirement as the all-time state and input constraints in :4.6.
- [Dutta, Wilde and Smith, 2023 version, “A Unified Approach to Optimally Solving Sensor Scheduling and Sensor Selection Problems in Kalman Filtering”](https://arxiv.org/pdf/2304.02692v2), §§II–IV, offers an alternative when the selected criterion is weighted expected estimation or LQG cost under finite-horizon resource constraints. Its mixed-integer construction can compare schedules under that stochastic formulation. Do not relabel its covariance result as a hard feasible-state bound; use it when its criterion is the required one.

Choose between these approaches by the required conclusion, permitted uncertainty model and executable cost. A fixed observer or current complete observation can remain preferable. Reopen the construction when the demanded constraint, admissible timing, sensor model, available computation or a relevant stronger result changes the design conclusion; a later publication date alone does not establish dominance.

### CAD.5:12 - Relations

[SYSE.5](../syse/26-syse-5---develop-an-engineered-system-s-functional-organizat.md) develops the engineered system's functional organization and bearer alternatives. This method supplies a specialized construction for its observation, internal information and control-use contributions. Its qualified alternatives and limitations can enter SYSE.6's broader architecture decision; they do not decide that whole architecture.

C.32.LCA supplies the general construction and comparison of a control architecture. This specialized method develops the mathematical information construction for the bounded class stated in :1. C.30.LCA qualifies the corresponding control-structure view rather than deriving the estimator or controller.

A.3.3.PI supplies the general test for retaining information needed by future prediction and update. Sections :4.3–:4.5 construct sufficient internal state and error bounds for the present control problem.

[CAD.1–4](11-cad-1---derive-a-control-decomposition-from-the-whole-proble.md) supply the connected quantitative construction of decomposition, interfaces, tracking bounds and whole control alternatives. Section :4.7 provides the explicit composition: estimator error enters their forcing and input constraints, while their execution arrangement constrains this method's observation age and computation time.

### CAD.5:End
