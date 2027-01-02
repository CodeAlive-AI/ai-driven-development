## CAD.Reference:4 - The layered planning-and-feedback branch

This branch applies when separate planning and feedback decisions are worth considering. Its exact-state construction remains useful when the state itself is available. The estimate-based connection is in CAD.5:4.7 and CAD.Reference:3; use it wherever the implemented law acts on an estimate.

### CAD.Reference:4.1 - The recurring whole problem

A layered control architecture divides decisions while controlling one connected behavior. The division is useful when it lets different calculations use appropriate information, horizons and execution resources. It becomes harmful when each calculation relies on a behavior that the others do not supply.

The difficult question is therefore not just which operation follows another. It is whether the chosen decomposition, models, command meanings, error bounds, feasible commands and execution arrangement can all be true of the same closed loop. A later result can change an earlier design premise. The four Methods are separately usable because these questions arise independently; their results must still agree wherever one receives another.

To check a proposed split, follow each interaction lost in separating the calculations. Derive the tracking error under the exchanged command, its timing, the loop dynamics and the allowed uncertainties. The state clearance and actuator authority needed to contain that error limit what the upper decision may request. Those limits reshape the useful model, horizon and decomposition, while the resources needed to compute and execute them change timing again. Compare and realize this connected choice under one demand, and return a changed condition to the premise it invalidates.

### CAD.Reference:4.2 - Why these four contributions belong together

CAD.1 answers a functional design question: which decisions should become distinct and why? Its result determines which interactions are no longer solved together. A long-horizon optimizer and a fast feedback law are useful only if their separation addresses a difficulty, such as calculation time or unequal access to information.

CAD.2 answers a modeling and realization question: what behavior does that separation produce? It turns a selected command into an exchange with units, time, interpolation, feedback and reset semantics, then derives the joint evolution. This can reveal that a presumed “same reference” is a different signal after implementation. The result constrains the decomposition: an upper model that cannot be related to the lower dynamics under useful conditions is a reason to retain more state, change the command or abandon that split.

CAD.3 answers a feasibility question: which behaviors can be requested without contradicting the conditions of their realization? Tracking error measures performance and consumes physical clearance and correction authority. A command envelope that makes the bound large can leave no useful actuation range; a smaller envelope can restore feasibility but prevent the required task. This result therefore constrains both the interface and the original functional choice. It also distinguishes a possible next action from a domain in which operation can continue.

Can a proposed configuration serve the required duty? Would another be worth building? CAD.4 works back from the required motion and available resources to the choices of model, command, controller and schedule that can work together. A different processor, horizon or model order can change which commands arrive on time. That can change the error dynamics and the command domain. Use [CAD.4 §4.4](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad444---search-jointly-with-bounded-conclusions) to vary the choices together or rule out a family when all its settings fail a necessary condition.

The order of use can vary. A part that relies on another part’s claim needs that claim and the conditions that make it useful. An inherited result can supply it. A changed condition can withdraw it. A missing result can block one architecture while leaving another usable.

### CAD.Reference:4.3 - Connect dynamics, decisions and computation by their actual quantities

The common quantities make the reasoning inspectable. The task sets a demanded progression, cost or reachability condition. A candidate command class S says what the planner may send. The interface yields an error evolution, such as $e^+=Fe+Hz+Gv+w$. S and the mismatch domain bound its forcing. An invariant E bounds the difference between nominal and realized behavior. The inclusions $Pz+E\subseteq X$ and $Qz+Rv+KE\subseteq U$ then restrict S. These are the exact-state formulas. When feedback uses an estimate, CAD.5:4.7 adds estimation error to both the forcing and the input allowance.

These quantities constrain one another. Enlarging S can enlarge E, which can make the proposed S inadmissible. Reducing E by changing a gain can increase the size of KE and consume more actuator authority. Reducing the planning model can shorten computation while increasing H or the mismatch set. A longer update interval can fit the computation and enlarge the change the tracker must absorb. A bigger model can remove an important residual but leave no time to use the result.

Thus “more accurate”, “faster” and “more robust” are incomplete comparisons until their quantities and costs are named. A more accurate nominal prediction does not imply a smaller implemented error if it arrives late. A smaller tracking error does not imply a better task result if the permitted command range becomes too small. A feasible computation does not imply safe execution if its output is applied at the wrong instant.

The engineer can change an interface, spend more computation or select another sensor or actuator within the design mandate. Before narrowing the command envelope, work through the required operations together. Can one permitted policy still deliver the duty on the information available, including each option the planner must retain until a later choice (CAD.3 §4.4)? If the restriction changes the promised behavior, give the proposed restriction and its consequences to whoever may revise the mission through SYSE.6. Compare the candidates against the original mission. A design for fewer commands may reveal what limits the others. Establish separately whether the planner could still do the work with that choice removed.

### CAD.Reference:4.4 - Reuse the external foundations without losing the subject transition

C.39 supplies the reasoning from a needed result back to necessary operations and forward through their joins. Here that reasoning asks whether the result called “a feasible controller” includes a realizable command, its timing and a continued path, rather than stopping at the existence of a feedback gain.

MMP.9 supplies the account of what model reduction removes. CAD.1 and CAD.2 use that account to decide whether the missing state creates memory or forcing that the planner must retain or the tracker must absorb. Calling the lower loop “fast” does not establish that its omitted dynamics are negligible.

MMP.18 supplies the general construction of compatible exchanges and scales. CAD.2 fills its control-specific content: which signal is held, which state is propagated, what resets, and how a reference change enters the error. A well-typed exchange still needs this behavior.

MMP.22 supplies the transformation from mathematical operations to workable performance. CAD.4 consumes it when choosing what to precompute, what data are available at the deadline, what resource is shared and which result can arrive. The computation is part of realizing the selected control behavior; successful algebra alone does not enact it.

C.30.LCA then helps describe the resulting control structure adequately. It can expose an unrepresented latency or lower guarantee. It does not establish the guarantee's truth. Conversely, a valid error calculation does not ensure that a view shows the assumptions needed by the next engineer.

These foundations remain useful outside control engineering. The subject contribution here is their specific connection to control decisions, error dynamics, admissible commands and execution.

### CAD.Reference:4.5 - Several legitimate entries and their returns

An engineer replacing a communication interface can start at CAD.2. Preserve the task, qualified model and existing controller law if they remain unchanged. Derive what the new delay or interpolation does to their connection, then return only the affected error and command assumptions to CAD.3. If the new interface cannot support any useful domain, the change reaches CAD.1 or the system architecture decision.

An engineer asked to increase speed can start at CAD.3. Hold the implementation and model fixed while testing the enlarged command class. If correction authority is exhausted, CAD.2 can investigate a continuous segment instead of a larger jump. CAD.4 compares that repair with a changed gain, faster planner or different plant arrangement. Start with the uncertainty that matters and revisit the results it affects.

Moving the same software onto a shared processor? Use [CAD.4 §4.3](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad443---include-execution-in-the-design-equations) to establish when a sample is taken, which command arrives in time and when the actuator uses it, including unfinished work from earlier periods. Reuse the control result if the new arrangement preserves its premises. If the age of observations changes, revisit CAD.5. Carry any change of applied command into CAD.2 and the affected margins in CAD.3.

An engineer with a simple controller that already serves the intended use can stop before any of these expansions. That controller is the baseline if alternatives are compared. In a layered design, a guarantee for the tracking loop applies only to commands within that loop’s qualified range. Check what the planner can issue.

#### CAD.Reference:4.5.1 - Keep a qualified loop and govern its commands

When an existing loop tracks and rejects disturbances adequately, but abrupt or excessive commands violate constraints, command admission can be the remaining problem. [Garone, Di Cairano and Kolmanovsky's survey, §2.1 and §6.1](https://merl.com/publications/docs/TR2016-102.pdf) develops reference and command governors as additions before a stabilized loop. They modify commands using the current closed-loop state and predicted constraint admissibility, rather than merely applying a fixed low-pass filter.

For the basic held-command construction, use a model whose state includes the plant and controller. For each candidate command, hold it fixed in that model. From each proposed starting state, check the current limits and follow all allowed trajectories through the required interval. For continuing sampled operation, one way to cover an indefinite interval is to start with state-command pairs that meet the current limits. Keep the command unchanged. Remove a pair if the model permits no next step with that command or if any allowed transition leads outside the remaining set. Repeat. For an initial pair in a set that passes this successor test, induction justifies continued holding at the sampling instants. An unfinished elimination alone cannot justify it ([CAD.3 §4.4](13-cad-3---construct-a-jointly-admissible-command-domain.md#cad344---construct-a-continuation-not-only-one-permitted-command)). A scalar reference governor selects an admitted step (the largest if attained and desired) along the line from the previous command toward the desired one; a command governor can optimize the command vector. The previous command supplies continuation only under the construction's admissibility and initialization conditions. Scalar search is smaller, while the restricted search direction can sacrifice response.

As a control architecture option, a governor can preserve a qualified lower controller and avoid introducing a reduced planning model. Compare its reference distortion, progress and computation with the required task. If filtering makes the requested arrival time unattainable, constraint satisfaction alone has not solved that task. After a change to the lower controller, sensor or timing, check whether the governor model and its admissible sets still cover the realized behavior. Revise the model or sets wherever their premises no longer hold.

Later constructions change different premises: observer-dependent domains in CAD.2–CAD.3, online cost adaptation in CAD.1, and inexact computation or controller switching in CAD.4. Use those developments only with their corresponding models and conditions.

### CAD.Reference:4.6 - Worked joint revision

Return to the exact-state, disturbance-free axis of CAD.2:5 and CAD.3:5. Feedback runs every tick. The planner needs two ticks to prepare and deliver a checked command. Given this division of work (CAD.1), should we hold a target or send a timed segment? Double the requested average advance of the reference from 0.025 to 0.05 per tick while retaining the four-tick planning interval.

CAD.2 derives how a jump at a block boundary and smaller increments at each fast tick affect error. CAD.3 turns that difference into actuator reserve. With the original gain of 0.5, the first jump from $x=r=0$ to a held target of $0.2$ requests an input of $0.1$, above the limit of 0.06. If the joined segment advances by at most $0.05$ in either direction at each tick and the starting error has magnitude at most $0.1$, the sampled model gives $|u|\le0.05$. If the next segment is missing, keeping the reference at the last endpoint without a jump preserves that bound. The reference can then miss its progress requirement. If the gain can change, [CAD.4 §5.1](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad451---compare-rates-at-the-same-requested-progression) shows how to keep even the four-tick held target at the cost of a larger tracking error allowance.

For the segment design, check the starting error and every increment seen by the fast controller, including the handover. The interface also requires a continuous join. With the data available one block ahead, planning fits the four-tick interval. Check the timing of the generator, feedback and actuator too. [CAD.4 §5.2](14-cad-4---co-design-and-realize-the-whole-control-architecture.md#cad452---carry-the-mathematical-result-into-execution) shows why one tick of actuation delay can defeat the input limit even when the segment arrives in time. The reason for separating planning from feedback can still hold.

The error margin helps determine which commands the planner can issue. When the requested rate of advance changes, check whether those commands still let the reference advance that fast within the actuator limit. That test can change the choice of architecture even if the tracking error bound still holds.

### CAD.Reference:4.7 - Recognition, assurance and the cost of the arrangement

An engineer can recognize a candidate organization from a layered diagram and a candidate behavior from a plausible trace. Mathematical invariance establishes a conditional property. Before physical reliance, match model steps to sampling, command delivery and actuation in the installation. Compare the model’s predicted change under the applied input with the observed change, accounting for measurement error. A discrepancy can expose an inadequate model or disturbance bound. For a guarantee, justify those bounds and the execution conditions throughout the promised range. Use the grounds the intended claim requires.

Compare what cheaper or more specialised local decisions gain with the cost of keeping them compatible. Retain an adequate direct controller when the extra benefit would not justify that cost.

A whole-use inspection therefore asks whether the selected split has a useful reason, whether the derived exchange is the one realized, whether its command/error dependence closes, whether continuation and performance are distinguished, and whether implementation conditions fit. These questions use the full constructions of CAD.1–CAD.4.

### CAD.Reference:4.8 - Source boundaries, bias and future change

The constructions compared in the patterns answer different quantitative questions. To combine two results, derive the premises of the receiving calculation from the first result and the other assumptions for this same loop. State any additional premise still needed. The cost-elimination branch, sampled linear margins, continuous error-based safety transfer, reference governing and a specific two-layer co-design each retain their own models and qualifications. The direct derivations and explicit returns here make a first use possible without claiming complete coverage of control engineering.

The running linear case makes computations transparent but can bias intuition toward easy matching, full-state access and deterministic timing. Its general lesson is to derive and reconnect the consequences of a split. Its numerical margins, feasible domain and fallback remain local to the stated model.

When a source revises a relied-on condition, reopen that condition and its consumers. When a physical model or execution fact changes, reopen the claims that use it even if no source publication changed. A new paper can improve a method; a failed application can expose a missing family of problems. Either can justify revising the framework's scope, while an unchanged adequate supplier remains available.
