## CAD.1 - Derive a Control Decomposition from the Whole Problem

> **Type:** Method pattern
> **Status:** Stable

### CAD.1:1 - Problem frame

**Use this when** a control problem seems to call for different planning and reaction times, but “add a strategic, tactical and operational layer” does not tell you which decisions belong where. You may also have an inherited hierarchy whose purpose is no longer clear.

Establish what the whole loop must do, for how long and under which operating conditions. If the plant response is still open, follow the operation that depends on it. Vary the response and its timing and trace the consequences for those involved. Separate the responses and limits that must hold together, including through changes of mode, from preferences for comparing feasible designs (§4.1). Determine which decisions could be separated and which interactions each proposed separation would have to preserve.

Retain a qualified controller that meets the task and implementation constraints unless a different arrangement earns its added cost and risk.

### CAD.1:2 - Problem

A hierarchy can divide a diagram while leaving the original difficulty untouched. A planner assumes commands can be realized, a tracker assumes commands change slowly, and neither assumption follows from the split. Conversely, trying to solve every decision at the fastest rate can make a good control formulation impossible to execute.

The design problem is to change the organization of decisions while retaining enough of their interactions to obtain the required behavior.

### CAD.1:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Long-horizon choice and rapid correction | A larger look-ahead can improve a plan while consuming time needed for reaction. |
| Simplification and lost interaction | An easier subproblem can omit actuator limits, memory or coupling that determines feasibility. |
| Local improvement and whole performance | A better isolated planner can issue commands that make the combined system worse. |
| Functional separation and realization | Different decision rates do not require different processors; shared processors introduce interference. |

### CAD.1:4 - Solution

#### CAD.1:4.1 - Formulate the unsplit question

[Express the behavior of the whole in acceptance tests](../syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse24---solution). State the controlled quantities, objective or preference, hard constraints, operating domain, disturbances, measurements and available actions. Distinguish how fast the dynamics and disturbances evolve, how long a choice matters and how long it takes to make and execute. Faster updates help only if observation, computation and actuation support them.

Use a centralized mathematical formulation when it helps reveal coupling, even if that formulation is too expensive to run. It can be a finite-horizon objective with dynamics and constraints, a reach-and-avoid problem, or a reference-following requirement. It is the common comparison basis, not a promise that one optimizer must solve everything.

Test a qualified simple controller against the same conditions. If it already suffices, it can answer a request for a workable architecture. For a comparison, identify the benefit another arrangement would have to provide and its cost. Use a bound, analysis, operating record or trial that can settle the remaining difference.

When a qualified existing loop has adequate tracking and disturbance rejection but requested commands violate constraints, compare adding a reference or command governor before redesigning that loop. Use the joint plant-controller model, admissible initial conditions and qualified command-update rule described in [CAD.Reference:4.5.1](04-cad-reference-4---the-layered-planning-and-feedback-branch.md#cadreference451---keep-a-qualified-loop-and-govern-its-commands). Trace the delayed or modified command through the loop. Check whether the command and the response respect the limits and deliver the performance specified in §4.1. If so, keep the candidate and compare the effects of delay or distortion on the objectives. Otherwise use the missed response or violated limit to specify what another interface, planner or controller must achieve.

#### CAD.1:4.2 - Separate decisions because their information and effects differ

Start from the inputs available to the unsplit controller. Change one allowed choice and propagate both responses under the same conditions. Follow the difference through the duty or until its remaining effect can no longer matter to the duty. Vary what the controller cannot tell apart before acting. For each possible history, work out which commands could still meet the duty. Look for one command common to all those histories and a way to continue on each subsequent report. If the planner needs the full choice, compare the sets of commands themselves (CAD.5 §§4.1, 4.6). Bound the cost of obtaining the needed observations and computing the command. Group decisions when their information, effects and timing support one useful calculation or law. For each proposed group, distinguish the control function, the operations that implement it and the equipment that executes them. Several functions may share a processor, and one function can depend on operations performed by several devices. Check the control or execution relation that matters to the original problem before drawing a part–whole conclusion from the layer diagram.

**Would faster decisions help?** [Work back from when the correction must take effect](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4345---connect-choice-to-an-effect-that-can-occur-in-time). Find when an uncorrected response could first miss the target or breach a limit. From the plant dynamics determine when the drive can still correct it. Work back through the steps that must wait for the sample, allowing for queues and concurrent work (CAD.4 §4.3). Subtracting separate upper bounds for sequential steps can give a sufficient cutoff. Before excluding a later sample, check whether the delays can occur together and whether the correction would then be too late. Try planning without the faster dynamics and bound their effect under tracking (§4.3).

When choosing an architecture, consider a single loop. Allow for communication as well as computation. Do the delays justify [separating the decisions](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)? Could faster computation bring a joint decision back within time? On an inherited hierarchy, trace the interactions its guarantees must cover. An incompatibility can finish an assessment. For a redesign derive [which commands the tracker can accept](12-cad-2---construct-the-planning-and-feedback-interface.md#cad243---add-the-clock-held-values-and-reset-events).

#### CAD.1:4.3 - Expose what the split removes

To construct a split, give the formerly coupled decisions separate variables. State exactly how the quantities on the two sides must agree to solve the original problem. Only then relax that relation to obtain separately solvable subproblems (§5).

For each relaxation, recover its price. Replacing equality by tracking allows an error; removing full dynamics requires a realizability condition; replacing continuous interaction by periodic exchange introduces stale information and intersample evolution. Removing future disturbance information requires a prediction or uncertainty treatment.

Use MMP.9 when reduction is involved: derive the retained evolution and identify terms depending on omitted state, past inputs or unresolved quantities. A term does not disappear because the upper model has fewer states. Decide whether it is retained through memory, bounded as mismatch, supplied by a lower closed loop, or left as an unresolved limitation.

The first candidate is complete enough to continue when every removed interaction has a proposed receiving treatment in CAD.2 or CAD.3. A treatment may fail; naming it does not establish it.

#### CAD.1:4.4 - Make the slow decision account for fast consequences

Do not optimize the slow part as if the faster part were free. Eliminate or approximate the fast response inside the slow objective when the model permits it.

For each proposed slow action, insert it into the fast dynamics. Work back from the required response to fast commands that can still achieve it, given the information and limits at each decision. Put their effects, delays and costs back into the slow comparison. If several responses remain, establish who can select one. Where the slow plan relies on a guarantee, retain only responses enforceable by a single feasible rule across the unresolved conditions. Recheck the margins during the transient and over the admitted forecast errors.

**When can the fast loop cancel every disturbance?** Start at zero. In a linear model, holding the state at zero requires $0=B_s s+B_f f+w$ at each step. Keep $s$ fixed for a block. If $B_f$ is invertible and the fast controller knows $s$ and the current disturbance $w$ in time, the only possible correction is

$$
f=-B_f^{-1}(B_s s+w).
$$

For a proposed $s$, the least fast input bound in the chosen norm is the supremum of the required magnitudes over the admitted steps and disturbances. Keep $s$ only if that bound fits. This suffices for exact cancellation when each such correction can be made immediately and independently at every step. If the fast controller cannot distinguish two cases requiring different corrections, even more actuator capacity cannot restore exact cancellation.

**Which feasible action costs least under the forecast?** Charge both input norms at each step. Among feasible slow actions minimize the cost for the $k$ forecast disturbances $\widehat w_i$ in the block.

$$
k\lVert s\rVert_s+\sum_{i=1}^{k}\lVert B_f^{-1}(B_s s+\widehat w_i)\rVert_f.
$$

**How much could the forecast change the choice?** Put $D=\sum_i\lVert B_f^{-1}(w_i-\widehat w_i)\rVert_f$. By the triangle inequality the cost for each fixed $s$ changes by at most $D$. Before the block, bound $D$ by maximizing each term over its admitted disturbances and adding the upper bounds, or use the joint forecast-error set. After the block, measured disturbances can give the realized $D$. A forecast advantage greater than $2D$ survives. The forecast minimizer costs at most $2D$ more than the best action for the realized block in the same feasible set. If twice the bound on $D$ already fits the permitted cost excess, this comparison needs no finer prediction. A larger bound alone cannot show that a new forecast would pay.

For coupled inputs, delay or saturation, check the whole sequence and what the controller can tell in time. When exact elimination fails, use a qualified response model, a bound or joint optimization. State what the approximation leaves open and test the combined result.

#### CAD.1:4.5 - Preserve the whole question through the next design move

Pass each candidate's controlled behavior, reason for separation and lost interactions to CAD.2. Specify what the receiving controller is to achieve at and between command times.

Keep candidates comparable under the same task, disturbance class and resource limits. A slower update with a smaller demanded reference change may look better only because the task was weakened. Retain a whole alternative until its decisive incompatibility or disadvantage is understood.

### CAD.1:5 - Archetypal Grounding

A constructed actuator model is $x_{k+1}=x_k+u_k$, with $|x|\leq1$ and $|u|\leq0.06$. An existing fast law follows a reference. A planning calculation takes two fast sampling periods on a dedicated resource that finishes one plan before starting the next, so it cannot produce a new result every fast tick. Planning remains useful because it chooses future reference segments; the fast law supplies inexpensive execution.

Let the planner choose a trajectory $z$ and the tracker correct deviations. First require $x=z$ at every tick. A target position alone leaves the time of arrival open. A timed trajectory fixes the requested positions. A velocity segment needs a starting position and timing to determine those positions. For a symmetric tracking error allowance, subtract the magnitude of each requested position from 1. The smallest remaining margin along the trajectory limits the common allowance. Check that the tracker can deliver it within the input limit (§4.3 and CAD.3 §§4.1–4.3).

One candidate sends a new held value every four ticks. Another sends a timed segment whose intermediate values the fast task can generate. They differ in the interaction removed by planning: the first assumes a jump can be tracked within the input limit; the second assumes a known continuous segment and a reliable clock. CAD.2 derives those consequences. Neither candidate has yet earned a safety claim.

Suppose the only task is stabilization around one fixed equilibrium and the existing fast law meets every limit. Keep the simpler controller until a slower decision offers a benefit.

**How large a fast actuator would we need?** Start at $x_0=0$ and hold zero for four ticks. Use $x_{i+1}=x_i+s+f_i+w_i$. The added input $s$ stays fixed. At each tick the fast controller learns $w_i$ before setting $f_i$. Permit any $s$ between $-0.08$ and $0.08$ and each $w_i$ between 0 and $0.10$. For a forecast of zero throughout, charge $|s|/2+|f_i|$ per tick. Choosing $s=0$ would cost nothing under the forecast but demand $|f_i|=0.10$ at the upper extreme.

With the original fast input limit $|f|\le0.06$, §4.4 requires both $|s|\le0.06$ and $|s+0.10|\le0.06$. The endpoints suffice because every intermediate correction lies between them. This leaves $-0.06\le s\le-0.04$. The forecast cost is $6|s|$, least at $-0.04$. If all four disturbances turn out to be $0.10$, the cost becomes $0.40+2s$, least at $-0.06$. Both decisions keep the state at zero.

To minimize the required fast capacity instead, take $s=-0.05$. The extreme corrections differ by $0.10$, so one must have magnitude at least $0.05$. Centering them attains it.

### CAD.1:6 - Bias-Annotation

Organizational hierarchies and biological analogies make layered pictures persuasive. They do not determine a control decomposition. The linear example favors a tractable model; nonlinear or partially observed plants can require a different split and different assurance.

### CAD.1:7 - Conformance Checklist

- The unsplit behavior, constraints, information and resource conditions are recoverable.
- Each proposed separation serves a control need. An assessment of an existing separation identifies what it preserves, what it loses, and how that affects the requested behavior.
- Removed interactions have explicit receiving treatments or remain visible gaps.
- Slow choices include material fast consequences.
- The compared candidates serve the same demand.

### CAD.1:8 - Common Anti-Patterns and How to Avoid Them

“Slow is accurate; fast is inaccurate” merges optimization quality, model fidelity and tracking error. State the quantity and comparison. “Three layers are necessary” replaces construction with a diagram; try a single loop when designing the controller. Which decisions can share the available observations and still take effect in time, including communication and computation (§4.2)? Separate them only where needed. When planning and tracking are separate, check which commands the tracker can execute with the available actuator capacity and constrain the plan accordingly.

### CAD.1:9 - Consequences

The result is a smaller set of explainable architecture candidates. The whole-problem comparison can rule out a split before tuning even when its individual controllers look promising. The cost is retaining the original problem long enough to compare whole behavior instead of judging each box independently.

### CAD.1:10 - Architectural Rationale

The method starts from coupled behavior because a decomposition is a change to that coupling. Introducing agreement before relaxing it makes the lost condition recoverable. The subsequent error and feasibility calculations must account for the condition lost in the split.

### CAD.1:11 - SoTA-Echoing

**When should the decisions be separated?** Sections :4.1–4.3 derive the split from the whole problem. The alternatives include retaining a qualified loop, adding a governor if needed, or using a single constrained controller. Separation earns its additional interface and assurance work when differences in information, prediction horizon or execution resources prevent those simpler arrangements from meeting the same demand. If a single MPC formulation can retain the relevant coupling and meet the deadline, decomposition still has to offer a gain that outweighs maintaining its interfaces.

**Adopt** [Matni, Ames and Doyle, §2.2](https://arxiv.org/html/2401.15185) on decomposing the problem and relaxing coupling. Check what the split can lose (§4.3). **Adapt** [Goel, Chen and Wierman, §§II–IV, equations (4)–(5)](https://arxiv.org/html/1704.07785v2) to charge the slow decision for the fast corrections it entails. Their two-rate performance bound does not determine a layer count or cover actuator limits. In §4.4 we test feasibility first. Our forecast comparison keeps the same feasible actions and exact cancellation on both sides. It gives no comparison with an unrestricted controller that can let the state depart from zero.

A contemporary alternative is to keep the stabilized dynamics fixed and combine online optimization of references with a governor. [Nonhoff, Al Torshan and Müller, 2026 preprint, §§II–IV](https://arxiv.org/html/2601.23160v1) construct this combination for disturbed linear systems under strong convexity of the steady-state costs, compact convex constraints and their bounded-disturbance and initialization assumptions. Their performance statement concerns regret against varying optimal steady states; it is not a solution for arbitrary trajectory or mission objectives. Retain that alternative when changing costs, rather than preview-dependent motion, create the upper decision. The governor comparison in [CAD.Reference:4.5.1](04-cad-reference-4---the-layered-planning-and-feedback-branch.md#cadreference451---keep-a-qualified-loop-and-govern-its-commands) explains when the existing loop can remain.

Reopen the split when measured computation, required preview, available observations or permitted command distortion changes. A newly feasible single-loop or governor solution can remove the reason for a larger architecture; a missed task requirement can justify developing it.

### CAD.1:12 - Relations

C.39 supplies the general construction of a way to obtain a result; CAD.1 supplies the control-specific decomposition. MMP.9 supplies model reduction. CAD.2 consumes the selected candidate and makes its exchanges operational. CAD.4 compares whole candidates, including the unsplit alternative. SYSE.5 consumes the resulting functional organization when developing the engineered system.

### CAD.1:End
