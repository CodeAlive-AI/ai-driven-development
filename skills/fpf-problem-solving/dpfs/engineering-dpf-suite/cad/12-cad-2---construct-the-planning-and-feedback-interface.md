## CAD.2 - Construct the Planning and Feedback Interface

> **Type:** Method pattern
> **Status:** Stable

### CAD.2:1 - Problem frame

**Use this when** a planner and a lower controller have been chosen, but their combined behavior is not determined by their separate models. A reference jump, stale state estimate, model reset or held input may be the event that makes the connection fail.

Recover the commands and exchanges the interface must support. Trace what each command means when issued, when it takes effect and how it becomes an actuator action. A general command rule can cover a whole class. An individual exchange can reveal a mismatch. If the guarantee covers successive commands or a switch of mode, establish the behavior across those transitions. The first useful result is the connected evolution of plant, planning state and interface error, including the events between updates.

If a qualified interface supplies this evolution under the current timing and command conditions, reuse it. A diagram or a matching data type is not that result.

### CAD.2:2 - Problem

Models can agree at one exchange instant while diverging between exchanges. A planning state can be initialized from the plant without representing every relevant plant state. A controller can track a smooth signal yet fail when the implemented interface replaces it by steps.

Design how the exchanged variables affect the connected system over time.

### CAD.2:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Simpler planning state and hidden behavior | Projection removes quantities that can still affect control. |
| Sparse exchange and timely correction | Holding information saves work while increasing mismatch. |
| Reinitialization and continuity | A fresh estimate can improve planning while creating a command jump. |
| Convenient implementation and faithful semantics | Units, frames, clocks and interpolation can change the implemented law. |

### CAD.2:4 - Solution

#### CAD.2:4.1 - Define the exchanged behavior

Use MMP.18 to establish meanings, units, coordinate frames, observation times, validity intervals and the operation performed between messages. A target, an input, an output trajectory and a constraint are different commands. State which one the lower computation receives.

Start with the quantities the plan must deliver. For each planning coordinate, trace how changing it should affect the plant outputs in their own units and frame. For linear reconstruction, propose a plant deviation for each unit planning deviation and use those vectors as the columns of $P$. Test their output effects below and their motion in §4.2. For a planning state z and plant state x, a reconstruction $Pz$ can define an error $e=x-Pz$. A measured projection $z=\Pi x$ is a different map. Even if $\Pi P=I$, initializing $z=\Pi x$ leaves $e=(I-P\Pi)x$, which need not vanish.

If the controlled quantity is $y=Cx$ and the planner predicts $y_p=C_pz$, then

$$
y-y_p=Ce+(CP-C_p)z.
$$

For exact agreement the sum must vanish. To remove the second term for every planning state, try solving $CP=C_p$ column by column. Otherwise bound the sum, retaining any established cancellation. State reconstruction, output matching and physical identity are separate questions.

#### CAD.2:4.2 - Derive the error instead of assuming tracking

For the linear case, express both models at the fast sampling instants:

$$
x^+=Ax+Bu+w,\qquad z^+=A_pz+B_pv.
$$

Here w is an admitted bounded mismatch or disturbance, not a name for all unknown behavior. Select an interface law

$$
u=K(x-Pz)+Qz+Rv.
$$

Substitute $x=Pz+e$ before simplifying. The error equation is

$$
e^+=Fe+Hz+Gv+w,
\quad
F=A+BK,\quad H=AP+BQ-PA_p,\quad G=BR-PB_p.
$$

$K$ changes the error correction. To cancel $Hz$ for every $z$, solve $BQ=PA_p-AP$. To cancel $Gv$ for every $v$, solve $BR=PB_p$ with the same reconstruction $P$. If $P$ is still open, keep its output conditions from §4.1. A column of either right-hand side outside the range of $B$ rules out that match for this $P$. If the plan restricts the pairs $(z,v)$, check $Hz+Gv$ on those pairs. The terms can cancel there even when neither matrix vanishes. Bound any remaining mismatch or redesign the interface. A stable F does not remove forced error from H, G or w.

Use MMP.9 to construct and qualify a reduced model before relying on it here. A fitted upper model with unexamined hidden-state memory is not made adequate by a convenient matrix dimension.

#### CAD.2:4.3 - Add the clock, held values and reset events

Specify the fast interval, slow update interval, which variables evolve between slow updates, and the event order at a shared instant: observation, computation, command acceptance and actuation. Apply each update to the values then available, carrying unchanged variables forward. If the timing allows either event to run first, derive both orders. To identify the order used in a run, trace the sample and command identifiers through acceptance to the drive. Equal readings alone can leave the order open.

When $z$ and $v$ are held for $N$ fast steps, derive the dynamics for constant $z$ by setting $A_p=I, B_p=0$ in the residual equation. With F, H and G for that mode, repeated substitution gives

$$
e_N=F^Ne_0+\sum_{i=0}^{N-1}F^i(Hz+Gv+w_{N-1-i}).
$$

When the next planning state is $z_{\mathrm{new}}$, the same physical x gives

$$
e_{\mathrm{new}}=e_N+P(z-z_{\mathrm{new}}).
$$

A reset is an error input even for a stable tracker. For a planning state propagated every fast step, use :4.2 instead of the held model.

**How far may the planner move the target?** At reset the target moves and the plant stays put. In one coordinate let `e` be the signed tracking error just before the jump (state minus target), `d` the target shift and `E` the allowed error magnitude just after. To keep `|e − d| ≤ E`, choose a shift between `e − E` and `e + E`. If the planner only knows that `e` lies in `[l,u]` with both ends possible, the largest error sets the lower limit and the smallest sets the upper. This leaves `[u − E, l + E]`. [Reverse the design](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) for a planner free to choose any shift in `[a,b]`. The tracker must first bring the error into `[b − E, a + E]`. Reversed bounds leave no common choice.

**How old can the tracker’s report be at the jump?** Let `[l,u]` now bound the error at the instant the report describes. Count the age `t` up to application of the new target. Suppose the proposed shift does not affect the timing or the motion before the jump. Over this interval let the error change by a known amount `c` plus a remainder bounded in magnitude by `rt`, with `r ≥ 0`. Use [the input actually applied](10-cad-5---choose-observations-and-internal-state-for-control.md#cad544---preserve-the-information-needed-by-the-next-update) where known. Include uncertain execution in the bound.

The error just before the jump lies in `[l + c − rt, u + c + rt]`. The shifts covering that interval therefore satisfy `u + c + rt − E ≤ d ≤ l + c − rt + E`.

A known change `c` moves both limits equally. Check the required shift against both. To keep **every** shift in `[a,b]` available, require the lower limit to be at most `a` and the upper at least `b`. Thus `rt` may not exceed the smaller of `a + E − u − c` and `l + c + E − b`. Use the change `c` for the age being tested. For **some** real shift to cover the interval, the lower limit must not exceed the upper. This gives `(u − l) + 2rt ≤ 2E`. If `u − l > 2E`, even a fresh report gives too wide a bound. Otherwise this test allows an age up to `(2E − (u − l))/(2r)` for positive `r` and imposes no age limit for zero `r`.

For a shift command, intersect the intervals for the update phases still possible at the decision. Taking only the longest delay can miss a different `c`. An empty intersection may reflect loose bounds. Two possible errors more than `2E` apart at the jump, indistinguishable to the planner, rule out every common shift. No interval of radius `E` can contain both.

**Could we change the command instead of waiting for confirmation?** When planning changes hands, the successor may be unsure which target the regulator is following. Suppose the receiver applies the command exactly once. For each history the successor cannot yet rule out, take the plant coordinate `x` and the active target `s` **together**, just before application.

* Sending a shift `d` gives the target `s + d`. The shift must lie within `E` of `x − s`.
* Sending an absolute target `q` leaves error `x − q`. The value sent must lie within `E` of `x`.

Intersect the intervals for the **value to send**. When the bounds on `x − s` or on `x` are at most `2E` apart, their midpoint meets the corresponding error limit. The plant could have followed several targets closely, leaving little spread in `x − s` even when `x` varies widely. Conversely, uncertainty about the target alone can rule out a common shift while leaving an absolute command available.

Check which values the interface admits and which meet the plan in every history. One shift can produce different targets. If the format changes the delay, or if we wait for an acknowledgement, derive the possibilities again. This test covers the jump alone. [Check the motion up to it and the continuation afterwards](13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command).

Model a known delay through the state and commands available to the controller. Replacing $x_k$ by $x_{k-\tau}$ changes the law for a delay of $\tau$ steps. Augmenting the state with the necessary history lets us derive the resulting dynamics. If an estimator supplies x, include estimation error and its qualification. A full-state result cannot simply be relabeled output feedback.

A variable delay or missed update needs an explicit admissible timing set and an error model covering it. A bound for one fixed period does not establish a bound for arbitrary switching among periods.

#### CAD.2:4.4 - Return an interface that can be tested and changed

Give CAD.3 the combined evolution, initial-error condition, admissible command class, mismatch class and exact moments at which each required constraint must hold. Use any form that conveys these design values and preserves the meaning and time convention of every exchanged quantity.

A failed error bound has several possible repairs: change the reconstruction, retain an omitted mode, alter feedforward, reduce command jumps, supply an interpolated segment, shorten latency or choose another split. The error equation identifies which change addresses the failure. Do not reflexively raise every update rate.

For a design, determine the effect of boundary events admitted by the interface contract, such as a simultaneous update, delay, reset or missing command. For a claim about an implementation, establish how it handles the events relevant to the duty. Exercise an event when its effect is unresolved and the test can distinguish the alternatives, or when the test itself is required. To design the test, propagate the competing event orders or command rules from the same allowed initial conditions. Try a permitted command change. For a test that must tell the rules apart, collect what could be observed under each, allowing for measurement error and all starts and disturbances still possible on what the tester knows. Do the two sets overlap? A difference for each fixed start can disappear when the start is unknown. A shared observation leaves the rules open on that outcome. If outputs coincide, try observing the internal update or its time. Such a test can expose a discrepancy with the interface model.

### CAD.2:5 - Archetypal Grounding

#### CAD.2:5.1 - A held reference

A planner updates the actuator’s reference less often than its feedback loop runs. Use the jump between two held references to derive how much tracking error the interface must allow.

For the constructed plant $x_{k+1}=x_k+u_k$, choose

$$
u_k=(1-a)(r_k-x_k),\qquad a=\tfrac12.
$$

With a held reference r, $e_{k+1}=ae_k$. Let the reference change by $\Delta r_j$ between the end of block $j$ and the start of block $j+1$, after $N$ steps. The error immediately after that change obeys

$$
e_{j+1,0}=a^Ne_{j,0}-\Delta r_j.
$$

At reset the possible errors before the jump and the allowed shifts have centres zero and radii $a^N E$ and $\delta$ respectively. The [compatible range in :4.3](12-cad-2---construct-the-planning-and-feedback-interface.md#cad243---add-the-clock-held-values-and-reset-events) gives invariance for every initial block error in $[-E,E]$ and every $|\Delta r_j|\leq\delta$ exactly when

$$
a^N E+\delta\leq E,\qquad\text{equivalently}\qquad E\geq E_{\min}=\frac{\delta}{1-a^N}.
$$

Here $a=1/2$. The fast steps between jumps contract the error, so this check covers them too, provided $|e_{0,0}|\leq E$. With $N=4$ and $\delta=0.1$, the least radius meeting the inequality is $8/75$. A tolerance of $0.12$ also passes with an initial error within that tolerance.

#### CAD.2:5.2 - A continuous reference segment

Now let the fast computation generate r from a timed segment and let $d_k=r_{k+1}-r_k$, with $|d_k|\leq v_{\max}$. The same plant and gain give

$$
e_{k+1}=ae_k-d_k,\qquad
E=\frac{v_{\max}}{1-a}.
$$

The planner can still update every four ticks. What changed is the command trajectory between updates. At $v_{\max}=0.05$, $E=0.1$. Include any handover jump in the actual increment $d_k$. A planned increment of 0.02 and an additional jump of 0.01 give 0.03 at that tick. The same sampled bound holds while every actual increment stays within 0.05 and the initial error is within $E$. A command contract requiring continuous joins also requires checking continuity at handover.

If a new segment is unavailable, holding the current reference gives $d=0$, which remains within this command class. This is an error-bound argument for that fallback, not evidence that holding position satisfies every mission requirement.

### CAD.2:6 - Bias-Annotation

A common output makes unlike models appear interchangeable. Check the mapping and missing dynamics. The linear branch makes exact substitution easy; nonlinear models need the same semantic work but may require set propagation or different Lyapunov constructions.

### CAD.2:7 - Conformance Checklist

- The command's meaning, applicability time and between-update behavior are explicit.
- Projection, reconstruction and controlled-output comparison are distinguished.
- The error dynamics include the mismatches, updates, resets and transitions admitted during the duty covered by the claim.
- The stated initial set and timing class match the implementation being considered.
- Estimation or delay is represented wherever the law uses it.
- For a guaranteed reference change, the command works across the histories indistinguishable to the planner. The bound covers the age of the report at application and uncertainty about which commands have taken effect.

### CAD.2:8 - Common Anti-Patterns and How to Avoid Them

Matching array dimensions does not match quantities; recover their meanings and maps. Resetting the upper model does not reset the plant; derive the new error. Using a continuous reference in analysis and a held target in code changes the architecture; analyze the implemented exchange. Independent stability of two components does not establish stability of their connection.

### CAD.2:9 - Consequences

The interface becomes a design object whose consequences can be calculated and tested. A small change to interpolation or initialization may replace an expensive change to controller bandwidth. The cost is modeling events and time conventions that a block diagram suppresses.

### CAD.2:10 - Architectural Rationale

The reconstructed state provides a mathematical reference for comparing the planning model with plant behavior. Substitution exposes both the desired correspondence and the residual terms. Making update events part of the same evolution allows feasibility to be established for the connected system.

### CAD.2:11 - SoTA-Echoing

**Which relation between planning and realization is sufficient to use?** For the stated linear branch, define the state reconstruction and tracking interface, then derive the residual and event equations. The tracking law follows the form used by [Stamouli, Tsiamis, Morari and Pappas, §3.2, Theorem 1](https://arxiv.org/html/2504.10461): feedback on the reconstructed-state error with nominal and input feedforward terms. A matching-model alternative is a discrete-time simulation-function construction; its usable output-distance guarantee needs a verified invariant sublevel set, not only decrease outside it. Section :4.2 adapts the law by retaining nonzero nominal mismatch H and bounded w; :4.1 also retains the output-matching residual. These substitutions do not inherit the source theorem: CAD.3 derives the bound for the resulting equation.

This choice makes a failed exact match actionable, at the cost of bounding more forcing and possibly shrinking the usable command domain. If the existing closed-loop model supports a governor, use that whole model as explained in [CAD.Reference:4.5.1](04-cad-reference-4---the-layered-planning-and-feedback-branch.md#cadreference451---keep-a-qualified-loop-and-govern-its-commands); adding a reduced planning model and P is unnecessary unless it supplies a useful decision or computational gain. The held-value and continuous-segment cases in :5 are constructed applications of the residual equation, not interchangeable implementations of one reference.

For partial observations, [Castroviejo-Fernandez and colleagues, §§3–6](https://arxiv.org/html/2401.02054v1) describe an alternative based on state and disturbance estimation with time-dependent error bounds for reference governing. Adopt their requirement to carry observer error into constraint predictions when choosing that branch; its extra observer and set computations replace the full-state premise, not merely the notation x. Section :4.3 therefore returns an estimator-based implementation to the connected-dynamics derivation. Reopen the interface when its measured quantities, reconstruction, hold, interpolation, reset or delay changes; compare bounds and computation for the same exchange behavior and timing before choosing between these constructions.

### CAD.2:12 - Relations

CAD.1 supplies the decomposition and lost interactions. MMP.9 supplies a qualified reduction; MMP.18 supplies exchange and scale compatibility. CAD.3 consumes the derived error and timing modes. CAD.4 returns implementation changes that require this derivation to be reopened. C.30.LCA can then test whether a control-structure view exposes the relations that the construction uses.

CAD.5:4.7 supplies the estimate-based version of the interface when exact state is unavailable. It derives the additional forcing from estimation error; the observation model and timing must describe the same implemented loop.

### CAD.2:End
