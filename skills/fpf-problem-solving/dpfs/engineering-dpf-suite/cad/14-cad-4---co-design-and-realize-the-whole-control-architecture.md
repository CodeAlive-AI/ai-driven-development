## CAD.4 - Co-design and Realize the Whole Control Architecture

> **Type:** Method pattern
> **Status:** Stable

### CAD.4:1 - Problem frame

**Use this when** several control architectures appear feasible, or a change of model, hardware, rate or operating demand can invalidate an existing arrangement. Tuning each controller independently does not decide which complete arrangement should be built.

Recover what the recipient will decide. For a choice among architectures, compare feasible whole arrangements under the same demand and resource limits. To qualify one proposed arrangement, establish how its information, commands, dynamics and implementation fit together for the required duty. To assess whether a family of designs could work, identify the design choices allowed to vary and the operating conditions each must cover. A common incompatibility, or grounds excluding every allowed choice, can settle that question. An unsuccessful search leaves the configurations it did not rule out open.

For a fixed, qualified architecture requiring only a local parameter adjustment, use the relevant controller-design method directly and reopen the whole only if that adjustment changes a relied-on interface, resource or constraint.

### CAD.4:2 - Problem

A detailed planning model may improve prediction but miss its deadline. A faster tracker can use more computation or amplify measurement noise. A longer planning interval can save resources while increasing command mismatch. A design assembled from individually preferred choices may have no feasible joint setting.

The problem is to choose and realize a configuration whose control, model and resource assumptions can hold together.

### CAD.4:3 - Forces

| Force | Consequential tension |
| --- | --- |
| Fidelity, horizon and execution time | More planning information can arrive too late to be useful. |
| Strong correction and implementation limits | A gain that shrinks error can increase input, noise sensitivity or computation. |
| Feasibility and performance | Staying within limits does not establish progress, optimality or adequate tracking. |
| Design model and running system | A proven nominal schedule may differ from actual latency, sharing and failure behavior. |

### CAD.4:4 - Solution

#### CAD.4:4.1 - Form complete candidates

Use C.39 to connect the required result to its supplying operations and C.32/SYSE.6 to retain whole alternatives. A candidate specifies the decomposition, model and its operating domain, exchanged command, timing and reset semantics, controller law, feasible command domain, planning continuation and implementation resources.

For an assessment, follow each required behavior to the decisions and physical effects on which it depends. Determine which conditions must hold together, including how loads or delays can coincide and what the controller knows before acting. Choose the detail of each model by whether the distinctions it removes could change that conclusion. A plant-wide bound can answer a question about one output. A component certificate can answer a question about the whole loop when the interface and the other parts preserve its premises and entail the required behavior.

When a conclusion about control depends on what changed, distinguish a change to the controller from a change to its model. Giving a control layer its own observations, timing or authority can change how the system operates. Adding a state to an analyst’s model can distinguish two responses of the same controller to the same disturbance. Ask whether the proposed change alters a permitted action or operating arrangement, the alternatives distinguished for the engineering question, or both. A new sampling period, processor allocation, gain or tolerance matters to the comparison through its effect on a required result.

CAD.1–CAD.3 construct the decomposition, connected dynamics and admissible commands. Existing qualified results can replace repeated design work. When the law changes, check which laws, command histories, disturbances and initial states its error certificate already covers. For $e^+=ae-d$, a proof of $|e|\le0.1$ for $|a|\le0.5$, $|d|\le0.05$ and $|e_0|\le0.1$ covers a gain change from $a=0.5$ to $0.25$: the next error is at most $0.5(0.1)+0.05=0.1$. For the law in CAD.2:5.1, at $|e|=0.1$ the change raises $|u|$ from $0.05$ to $0.075$. The calculation assumes the actuator delivers the command. With a limit of $0.06$, the first command at the permitted initial error $0.1$ already exceeds it. For a narrower start, check whether $|e|$ can exceed $0.06/0.75=0.08$ before relying on the proof.

#### CAD.4:4.2 - Evaluate feasibility before ranking attractive scores

For each candidate, establish the connected error behavior, physical constraints and continuation under its own admitted conditions. Include initialization, transitions, planned modes and fallback behavior. A candidate with a missing load-bearing condition is unresolved, not numerically inferior.

Then evaluate the behavior the task values: tracking envelope, settling, progress, resource consumption, disturbance rejection or cost. Use the same demand and perturbation class across candidates. An average objective cannot compensate for violating a hard constraint.

Boundedness and convergence are distinct. For example, if the nominal law makes $z_k\to z_*$ and $v_k\to v_*$, the linear error equation has forcing $g_k=Hz_k+Gv_k+w_k$. With a contractive F, $g_k\to0$ implies $e_k\to0$: the contribution of any fixed finite past decays, and the remaining tail is bounded by its shrinking forcing divided by $1-q$. If $Hz_*+Gv_*\neq0$, even zero disturbance can leave a steady bias. A bounded command domain alone establishes neither nominal progress nor zero error.

When the performance claim requires optimality, robust stability or task completion beyond these arguments, supply the corresponding result for the actual connected model. Do not infer it from the presence of MPC, a Lyapunov function for one component, or an optimizer's successful return.

#### CAD.4:4.3 - Include execution in the design equations

Use MMP.22 to turn the mathematical operation into a workable computation. Identify the data needed when the operation starts, the work that can be prepared ahead, the result required at its deadline, and what must happen if it is unavailable.

For isolated periodic tasks due by their next release, with simultaneous delivery usable at that boundary, compare certified response bounds with periods:

$$
C_{\mathrm{fast}}\leq T_{\mathrm{fast}},\qquad
C_{\mathrm{plan}}\leq T_{\mathrm{plan}},
$$

where each C includes the elapsed time from release of a task to the required delivery. If the consumer reads before simultaneous delivery, require strict inequalities. A 6 ms upper estimate for a 5 ms deadline leaves timing open if the estimate is loose. An admissible late job defeats the deadline guarantee. On a shared processor, derive response bounds with blocking, interference and communication included. If delivery may extend past the next release, compare each result with its own deadline and the sustained workload with available capacity. For example, two independent 4 ms pipeline stages can deliver one result every 5 ms with a latency of 8 ms. This arrangement needs a consumer that permits that latency and supports the intervening commands.

If planning finishes one period after its observation, model that delay and the command that controls the intervening period. Preparing a future segment can make the delay harmless for a predetermined reference but not automatically for a newly observed obstacle. A faster processor can make another arrangement feasible when computation limited timely delivery and the new arrangement satisfies the other control and execution conditions.

For a design, account for unit conversions, numerical tolerances, update order, saturation and reset behavior that can affect the required duty. For a realized controller, establish how it handles those effects and which lower law it executes. Use applicable evidence already available. Test an unresolved effect or perform a new test when the assignment requires it. Include the optimizer’s constraint tolerance in the margin analysis if it can consume physical clearance.

If an online solver returns only a partial iterate, separate the time spent solving from the test that permits applying its output. A qualified acceptance rule may allow a feasible inexact result and otherwise keep an admissible prior command or plan. Stop solving early enough to test and apply the result or switch to the fallback in time. Check progress separately. The command-governor alternative in :11 is one developed construction, not a fallback rule for every optimizer.

#### CAD.4:4.4 - Search jointly, with bounded conclusions

A practical first search can enumerate a small number of architecture choices and, within each, solve or tune the continuous parameters. For each changed setting, reuse a certificate that covers it or rederive the affected bound. Reject a setting when its required behavior is shown to fail. If a sufficient test leaves feasibility open, retain that distinction in the comparison.

Compare feasible candidates through task-relevant trade-offs and costs. Do not collapse incompatible obligations into an invented scalar score. A Pareto comparison can expose choices where one candidate is faster but more resource intensive. If the search covered only a grid, selected controller class or local optimizer, state that reach; it does not prove global architectural optimality.

Investigate the active limitation. If actuator reserve fails, altering the reference interface may help more than enlarging the processor. If timing fails, a reduced model or shorter horizon may help more than increasing gain. If a reduced model loses an important mode, a larger controller budget may be unavoidable. Use the identified limitation to reopen the affected choice in CAD.1–CAD.3.

#### CAD.4:4.5 - Qualify the realization and its revision conditions

Separate mathematical consequence, model qualification and implementation observation. Simulation can reveal an omitted mode or a bad reset. Tests on the target execution arrangement can expose deadline misses. Physical experiments can challenge the model, disturbance envelope and actuator assumptions.

Before relying on the design, identify the operating conditions that support it and the observations that can invalidate them. Examples are a larger reference jump, changed disturbance envelope, delayed sensor, actuator derating, altered model order or shared computing load. Reopen the specific equation, inclusion or comparison using the changed premise.

Choose detection and fallback behavior for the actual failure mode. A reference hold is justified in the running model because it lies within the admitted command class; in another plant it may be unsafe or mission-defeating. For an unexplained timing overrun or model residual beyond the admitted W, stop claiming the old bound and use only a separately qualified response.

The resulting control architecture returns to SYSE.6 with its feasible domain, performance, resource needs and unresolved constraints. That system decision can change sensors, actuators, plant structure or requirements rather than forcing every problem into controller tuning.

### CAD.4:5 - Archetypal Grounding

#### CAD.4:5.1 - Compare rates at the same requested progression

**Example of comparing update periods for the same average rate of reference motion.** Use the sampled axis of CAD.2:5 with $x_{k+1}=x_k+u_k$, $u_k=(r_k-x_k)/2$, $|u_k|\leq0.06$ and $|x_k|\leq1$. Assume exact current position, no disturbance or actuation delay, and initial alignment before the first command. Keep $|r_k|\leq0.9$ in all cases. Since $x_{k+1}=(x_k+r_k)/2$, each new position lies between the previous position and the target. This preserves the position limit without the conservative restriction of CAD.3:5. The planner takes two ticks to produce each command, one at a time, on a separate processor. Initialization supplies the first command. On a tick with a delivery, the controller reads after delivery. To use a new command every $N$ ticks the planner must finish the next one within those $N$ ticks.

Keep the fast tick fixed. Every $N$ ticks the planner sends a new target to hold or a segment to follow. Compare the allowed advance of the reference over each block, within the available travel. With the same advance per tick $v$, the jump for a held target can be as large as $Nv$. CAD.2:5.1 gives an error bound $E=Nv/(1-2^{-N})$ and an input bound $E/2$. A joined segment with increments at most $v$ gives $E=2v$ (CAD.2:5.2). These errors are relative to the references each arrangement actually applies. If the task specifies the position at each tick, compare both motions with that same timed trajectory.

| Command and demand | N | Error bound E | Input bound | Two-tick planning time fits? |
| --- | ---: | ---: | ---: | --- |
| Held, 0.025 per tick | 1 | 0.05 | 0.025 | No |
| Held, 0.025 per tick | 2 | 1/15 | 1/30 | Yes |
| Held, 0.025 per tick | 4 | 8/75 | 4/75 | Yes |
| Held, 0.05 per tick | 1 | 0.1 | 0.05 | No |
| Held, 0.05 per tick | 2 | 2/15 | 1/15 | Yes |
| Held, 0.05 per tick | 4 | 16/75 | 8/75 | Yes |
| Joined segment, increment at most 0.05 per tick | 4 | 0.1 | 0.05 | Yes |

At the original demand, the held targets at $N=2$ and $N=4$ pass both the timing and input tests. Compare their computing costs and the resulting motion. At twice the rate, both schedules still leave enough planning time, but each permits a command that exceeds the input limit. For $N=4$, the first jump can already do so (CAD.3:5). For $N=2$, two successive positive changes of 0.1 from rest produce an input of 1/16 = 0.0625 at the second change, also above the limit.

The segment arrangement admits the higher demand under the stated sampled model and margins. It adds a clocked reference generator and continuity checks. The comparison covers the held and joined commands tested here. It leaves the benefit of additional layers open.

#### CAD.4:5.2 - Carry the mathematical result into execution

The planner proposes a next endpoint and applicability time. The reference generator checks that the segment starts at the current reference, remains in $[-0.9,0.9]$, and advances by at most 0.05 per fast tick. The fast law uses that generated reference, not the endpoint held for four ticks. An unavailable segment leaves the reference unchanged; the initialization error must satisfy the bound.

A hardware test that reveals a one-tick delay in actuation changes $x_{k+1}=x_k+u_k$ into a model with an input delay. The table is no longer sufficient evidence. Return to CAD.2 to derive the delayed dynamics and to CAD.3 for the resulting margins. Retain the comparison of command meanings and the source-independent arithmetic; do not retain the unqualified physical feasibility conclusion.

### CAD.4:6 - Bias-Annotation

A convenient cost model can favor the hardware at hand. A small parameter search can make its winner look universal. State the tested choices and preserve alternatives whose decisive conditions remain unknown. The running case illustrates how changing the interface can meet the demand.

### CAD.4:7 - Conformance Checklist

- An assessment answers the stated question about the proposed configuration or design family. A comparison uses the same required behavior and constraints for each alternative.
- Connected feasibility and continuation are established before performance ranking.
- A convergence or optimality claim has its own applicable grounds.
- A design conclusion states its execution, communication and timing premises. A conclusion about an installation establishes the premises that matter there.
- Search limits and unresolved candidates are visible.
- When conditions change or a fallback is used, establish which qualified conditions hold. Refer any conclusion whose premises have changed to whoever is responsible for reassessing it.

### CAD.4:8 - Common Anti-Patterns and How to Avoid Them

Optimizing each layer and connecting the winners can destroy feasibility; compare complete settings. Choosing rates from “fast” and “slow” labels hides dynamics and execution costs; derive their effects. A predicted runtime is not a deadline guarantee. A fallback that was never part of the model does not inherit its bound.

### CAD.4:9 - Consequences

The choice can change model order, command representation, rates, controller parameters and hardware together. This broadens the search but can avoid tuning an infeasible arrangement. A declared bounded search yields a defensible local decision, not a universal optimum.

### CAD.4:10 - Architectural Rationale

Control behavior and execution are coupled: computation changes latency, latency changes error, and error changes admissible commands. The whole design must therefore be the unit of comparison. Keeping each intermediate result explicit lets an implementation change reopen only the dependent reasoning.

### CAD.4:11 - SoTA-Echoing

**What should change when a complete control arrangement misses its demand or resource limit?** Compare complete candidates across coupled architecture and tuning choices. When a qualified fixed loop is available, include the option of modifying its commands locally while retaining the loop. The joint design uses the formulation in [Verhoek, Stamouli, Pappas and Matni, 2026 preprint, §§3–7](https://arxiv.org/html/2610.20900v1): model dimensions, sampling ratios, horizons and controller parameters affect the same feasibility problem. That construction fixes a two-layer LTI setting and specified delay and controller classes; efficient general optimization remains open. Sections :4.1–4.4 adapt the comparison to a bounded candidate search and require implementation timing rather than treating a computation-cost proxy as a deadline bound. The gain is avoiding incompatible local optima; the cost is a larger search and repeated qualification of coupled choices.

When the lower loop has the required local performance, first compare changing its command admission or solver. [Garone and Kolmanovsky, §§3–4 and Algorithm 1](https://arxiv.org/html/2111.10234) develop command-governor logic permitting inexact optimization and a non-invariant inner admissible set, with stated feasibility and progress conditions. Adopt the separation between accepting a computed command and merely obtaining a solver output in :4.3; neither an arbitrary partial iterate nor an unqualified hold inherits that result. This can be preferable to buying faster computation or redesigning the tracker, but command progress and admissible-set computation remain costs to compare.

Switching among existing controllers is another architectural alternative. [Wang, Di Cairano and Sanfelice, 2024, §§III–V](https://www.merl.com/publications/docs/TR2024-091.pdf) combine mode-specific admissible sets with explicit switching and Lyapunov conditions. Adapt that comparison when a fast transient and a less oscillatory final approach favor different controllers; carry the guards and transitions into :4.2 and CAD.3:4.1. Separate stable modes alone do not supply the switched guarantee. Reopen the choice when task demand, computing interference or the cost of maintaining those mode conditions changes.

### CAD.4:12 - Relations

CAD.1, CAD.2 and CAD.3 supply candidate decomposition, connected dynamics and admissible commands. Their results are dependencies of the whole comparison, not mandatory fresh work for every application. C.39 supplies general Method construction; MMP.22 supplies the mathematical-to-practical transformation. SYSE.6 receives the control result within the system architecture decision. C.30.LCA tests the resulting view's coverage, not the control theorem.

CAD.5 supplies observation, internal-state and estimator alternatives with their error and execution conditions. Shared computation can change their observation age, so a different implementation can reopen that information result and the dependent CAD.3 margins.

### CAD.4:End
