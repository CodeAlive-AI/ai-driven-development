## A.3.3.TR - Construct a Rule for State Change

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### A.3.3.TR:1 - Problem frame

Use this pattern when you can describe a state and need to construct or revise a rule for how it can change. Where several parts contribute, how do their operations and interactions determine the change? Which changes must hold together and which are alternatives? To work backwards from observations, find out which intervening changes would fit them on the same run (§4.4). To check a guarantee, distinguish preserving a property from reaching a goal (§§4.4–4.5).

**First useful move.** Take one change. What must hold for it to happen? Which values enter it, when are they taken and what can change in between? Write what the change determines and what stays fixed. For motion, start with the forces on the body whose acceleration you need ([§5.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr52---a-fixed-connection-and-two-force-equations-determine-acceleration)). For a program, find which value each instruction actually uses ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment)).

The Method constructs a rule relating states or describing their continuous evolution under stated inputs. “Allowed” means permitted by that model. The resulting rule can support a conditional calculation, reveal competing continuations or identify a missing interaction, operation or input. A.3.3 supplies the criteria for a U.Dynamics episteme and connects its state space, transition law and observation account.

The finite examples use ordinary arithmetic and conditions. The mechanical example in §5.2 also uses derivatives and Newton’s equation. For your own subject, supply the laws or operation rules that govern its change.

If a suitable state-change rule already answers the question, apply it directly. When only compatible arrangements are needed, A.3.3.CC can supply that result before a rule of change is available. Use the present Method to construct or revise the rule.

### A.3.3.TR:2 - Problem

A state constraint and a transition rule answer different questions. Two connected carts may have to maintain a fixed separation; that condition permits many common accelerations. Forces and masses are needed to select one. Similarly, saying that a participant reads before it writes constrains local order but leaves several global execution orders possible.

A rule assembled from separately plausible statements can also be inconsistent or too permissive. An omitted unchanged value may become free to vary. Combining alternatives as if they had to occur together can eliminate legitimate behavior. Treating a desired invariant as an automatic filter can hide the failure the model was meant to investigate.

The practical problem is to construct a connected account from which the needed changes follow, while keeping visible the choices and missing information that affect the answer.

### A.3.3.TR:3 - Forces

| Force | Tension |
| --- | --- |
| Observable change and hidden steps | A large modeled step is convenient; intermediate reads, interactions or events may change the result. |
| Local rules and joint behavior | Each participant can obey its own rule while their combination violates the intended whole result. |
| Simultaneous relations and execution order | Coupled equations constrain values together; a computation must choose how to obtain a solution. |
| Constraints and interaction laws | A constraint excludes combinations, but additional laws may be needed to determine rates or successors. |
| Possibility, progress and probability | A rule can allow a result without guaranteeing eventual arrival or assigning its likelihood. |
| Detail and useful return | A complete model may be costly; one counterexample, conditional continuation or identified missing rule can already change the decision. |

### A.3.3.TR:4 - Solution

Which effects have to fit together in one change, and which could occur instead of one another? Write the contributions separately. Identify where two relations use the same quantity at the same instant. Where the instants differ, work out what can change in between. Solve for the missing values. The same relations can give the next state from the inputs or tell us which inputs and intermediate changes could account for a result.

#### A.3.3.TR:4.1 - Choose the state, step and inputs

Name what changes and the result needed from that change. Recover the admitted states, using A.3.3.CC when their compatibility is unresolved. Separate changing values, parameters held fixed and inputs supplied from outside the model.

Choose the extent of a step. For a discrete operation, try placing another permitted operation between its parts. Could it use an intermediate effect, change a value still needed or affect an observation? If so, expose those parts unless the system prevents the interference or you can show that treating the operation as indivisible preserves the answer ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment)). For continuous evolution, find where the law or its domain can change ([§4.3.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr431---combine-continuous-evolution-with-events)).

Retain what determines the continuations you need. Compare cases with the same proposed state and inputs. If their possible answers differ, restore the missing distinction or carry the alternatives forward ([A.3.3.PI §4.2](35-a-3-3-pi---retain-the-information-needed-for-prediction.md#a33pi42---compare-situations-merged-by-the-description)). Check the progress of each operation and any values saved for later use. For a law involving higher derivatives, establish which initial values of lower derivatives are needed. When measurements refer to different times, use [§4.3.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr432---can-we-use-readings-taken-at-different-times-to-choose-one-action).

For evolution over an interval, establish what information about the inputs suffices for the requested observable. Predicting a full trajectory may require an input law together with the initial state. An end value can depend only on an accumulated input, and a bound can settle a threshold. One initial input value suffices over the interval when a justified condition such as a held input makes it sufficient.

#### A.3.3.TR:4.2 - Write each contribution as a relation

For a discrete action, write its enabling condition and its relation between the values before and after the action. Write x for a value before the action and x′ for its value afterwards. Distinguish a saved value from the current one. Name what stays unchanged when the action affects only part of the state.

An action may leave several after-values possible. Keep the relation broad enough to represent them. An expression x' = f(x,u) is appropriate when the supplied state and input u determine that after-value; a relation R(x,x',u) can retain several possibilities.

For continuous evolution, state what governs each changing quantity over the interval. Use the subject law to relate its values or rates of change to the state, time and relevant inputs. Include the required initial and boundary conditions. For interacting physical parts, trace the connections ([B.5.MPC §4.2](../08-part-b---trans-disciplinary-reasoning-cluster/26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc42---propose-the-physical-account-and-the-observations-it-needs)). At each connection establish which quantities have to agree, which are related by a constraint and what the parts exchange. For each part, relate what crosses its boundary to what changes inside it. Supply the law of the part, including any dependence on its state or rates of change.

Choose what to eliminate by asking what you need to find. In an additive balance, equal and opposite contributions cancel when you combine the parts ([C.29.BB §§4.2–4](../09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb42---identify-transfers-and-internal-production-or-removal)). If you need an internal force, cut the system at that connection and retain the force in a component balance. For motion, derive which velocities and accelerations the active constraints permit. Can the connections together supply reactions consistent with that motion? Keep all solutions that satisfy their physical limits. Check other permitted modes by their own laws and conditions, especially when the assumed constraints cannot hold. Report any missing law or unresolved inconsistency ([§5.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr52---a-fixed-connection-and-two-force-equations-determine-acceleration)).

The form of an equation does not establish its physical applicability. Trace each term to the property, operation or interaction it represents. Under what conditions does the stated law apply? For a transfer, identify which side gains what and over which interval. Check the sign against that convention, and the magnitude and units against the rule for the amount or rate. If two couplings can yield the equation, inspect how the parts are joined and what they can transmit. Motion alone may leave this open (§5.2). When that account is missing, name the missing relation and return the conditional result already obtainable.

#### A.3.3.TR:4.3 - Combine jointly active relations and alternative actions

Impose together the relations that must hold during the same change. Use the same values for what they share, with consistent times, reference frames, signs and units. An interaction may enter two equations with opposite signs ([§5.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr52---a-fixed-connection-and-two-force-equations-determine-acceleration)).

When any one enabled action can take the next step, admit the successors of each. Requiring all their effects together would change the rule ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment)).

Evaluate the conditions and effects of a local action in the shared state. For a joint step establish which version of each value the actions use and how their effects combine. Each allowed outcome must assign a consistent value to each shared variable. Carry unchanged the values untouched by the entire step. Distinguish “this action leaves the value alone” from “the value must stay fixed throughout the joint step”. The latter can exclude a change by another action.

Choose a computation that satisfies the coupled equations together. A solver can evaluate them in sequence even when the physical interactions are simultaneous. Include actual delays or sequential updates in the modeled rule when they affect the result.

For a choice among the resulting continuations, [A.22.CGUS](../07-cluster-a-v---constitutional-principles-of-the-kernel/52-a-22-cgus---which-continuations-are-available-constraint-gov.md) helps expose the alternatives and their conditions.

##### A.3.3.TR:4.3.1 - Combine continuous evolution with events

When the model mixes continuous evolution and discrete events, state the flow law in each mode, where that flow is permitted, each event's condition and timing, and its reset relation. A reset specifies which values change and which remain continuous.

Resolve any immediate events already due before advancing time. Follow the flow only while permitted, up to the first required event or the end of the prediction interval. For an optional event, retain every permitted time for it and the possibility of waiting as long as allowed. After each event check again for immediate events and restart from the resulting state under the applicable law ([§5.4](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr54---a-switch-changes-the-law-within-the-prediction-interval)).

Resolve simultaneous events by the supplied joint rule, priority or allowed alternatives. Report inconsistent resets or missing rules. If a trigger would hold but has no first instant, or events accumulate within the horizon, establish how the model continues across the limit. Without such a rule, bound the prediction accordingly.

##### A.3.3.TR:4.3.2 - Can we use readings taken at different times to choose one action?

Two readings can arrive together even though the subject changed between measurements. An earlier reading that arrives in time for the choice can still settle it if you can work out what remains true when you act. Start from the condition the action needs and the instant when it must hold.

**Follow the subject and the record separately.** At each measurement, which states of the subject could give that reading? What could change before the next measurement? Which part of the record can the decision maker use by then?

1. Start with the possible states. From each, follow the permitted changes up to the first measurement. Keep the states compatible with the reading. Follow their possible successors to the next measurement and apply its constraint there. Continue to the time the action must work.
2. For a delayed reply, apply its constraint at the time of measurement. Follow the intervening changes again if needed. Allow the decision maker to use the reply only from the time it was available. If the request itself changes the subject, include that change. A later request can depend only on what its sender could tell at the time.
3. Carry forward every restriction from earlier steps that can still affect the outcome, including the remaining allowance for lost replies. Keep all timings consistent with the evidence. If no history fits, check the observations and the rule of change before using either.

**Could the same record call for incompatible actions?** Take everything the decision maker can tell at the choice. Bring together all the histories that would look the same then. To guarantee the result, find one action that works for every history in this group. Repeat for each group. Can the decision maker implement those choices together? If one setting governs several responses, try the available settings across all the groups they govern (C.43 §§4.2–4.3). If no single action works throughout a group, keep histories that together rule out every action. Before rejecting a real arrangement, check that these histories are possible under its actual timing, observations and constraints. Ask which step allowed the histories to diverge without the decision maker learning of it. Could another order of requests avoid that step? One way to exclude a family of schedules is to show how each can still produce a group with no common action (§5.5). Where only the combination fails, show why each schedule defeats every permitted way of linking the responses.

**Try losing the last reply.** Suppose one final choice remains. Fix everything the decision maker could learn by then apart from the last reply. In each situation still possible, could the decision maker face the same silence at the deadline? Suppose so, and suppose losing the reply leaves the available actions and their effects unchanged. Any rule that guarantees success must cope with that silence. The action it takes then would work even if the reply arrived. If there is no such action, you can rule out every last request for which the same argument holds. Check this condition again after a different sequence of replies. An earlier loss might guarantee the next delivery.

**What would a faster calculation change?** Check whether it would leave time to request another observation, choose which one to request after the first reply, or act before the subject can change again. Construct the corresponding steps and check what happens with each possible reply, including a late or missing one. Compare with using the same rule as before and obtaining the same forecast sooner. C.39 §4.3.4.1 helps choose the next question from the answer just received.

#### A.3.3.TR:4.4 - Derive a change and test the required property

**Derive a consequence.** Work from an admitted start to a successor, a rate, a short trajectory or an obstruction. Substitute what you obtain back into all the relations that must hold together. Check the inputs, initial and boundary conditions and the domain of each law. A possible step requires a predecessor, input and successor satisfying the step rule. To place it on a run, show how that predecessor can be reached and the step taken on that run.

**What could have produced the observed result?** Establish which modeled change each record can reveal. An operation can leave the recorded quantities unchanged. A pair of samples can span several changes. Check whether values taken to describe one instant could have coexisted. Apply [§4.3.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr432---can-we-use-readings-taken-at-different-times-to-choose-one-action) up to the change in question and [work back from the later evidence](36-a-3-4---u-transformation-actual-bounded-change-under-conditi.md#a34411---what-changed-when-the-reading-changed). The two parts must be possible on the same run.

One such run establishes compatibility. For a conclusion about what happened, justify the model and observations for this occurrence and [check whether all surviving histories give the same answer to the question asked](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question). Two histories with the same evidence and different answers show what is still open. Ask what other observation could distinguish them ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment), [§5.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr52---a-fixed-connection-and-two-force-equations-determine-acceleration), [§5.4](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr54---a-switch-changes-the-law-within-the-prediction-interval)). An unfinished search finding no match leaves compatibility open. If every history fails, check the law, the observations and their correspondence.

**Must a property P hold throughout?** For an inductive proof, establish P at every admitted start and show that every permitted step from any admitted state satisfying P preserves P. For continuous evolution establish P over each permitted flow segment by the law of motion and its domain. At events check the incoming state and every allowed reset, including successive resets at the same time. Include limiting states whenever the claim covers them.

If preservation fails, determine whether the failing step can be reached. A step from an unreachable state can defeat this argument without violating the property on any permitted run. Look for a condition true initially that excludes the offending states. Strengthen P with it and prove preservation of the combination. More generally, an assertion I suffices if all admitted starts satisfy I, every permitted step preserves I and I implies P. Keep the transition rule intact while repairing the argument.

**How can we find such an assertion in a finite model?** When the state contains all that determines the possible next steps, start with all admitted starts. Add each new successor of a state already included and keep a predecessor for each addition. If a state violates P, trace its predecessors back to a start. Otherwise continue until no step adds a state. Each addition uses a previously absent state, so with finitely many states and an effective way to obtain all successors this stops. Every state added is reachable by construction. Membership in the final set supplies I because the set contains the starts, is closed under every step and contains no violation.

This construction tests a property of states ([§5.3](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr53---preserving-a-value-and-making-progress-require-different-arguments)). For a restriction on transitions, check every edge, including those ending in states already visited. For a restriction involving earlier events, [retain the relevant history](../06-cluster-a-iv-a---signature-stack-boundary-discipline/01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change) when deciding which states can be treated as identical. A single stored predecessor can exhibit a path. To recover all ways of reaching a result, keep the alternatives as well.

Even a partial search can refute a guarantee if it finds a violation on an admissible run. Check any restrictions on the whole run, including whether a proposed prefix has a required continuation. An unsuccessful search leaves the obligation open unless you can show that every possible failure would have been detected.

Keep the intended property separate from the transition rule. If an action might cross a limit, model what happens there. Exclude that step only on the strength of an enforced constraint or a justified restriction on the conditions in scope ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment)).

When no successor is found, determine what that result establishes. A contradictory set of equations, a terminal state, a disabled action, a deadlock and an unsuccessful incomplete search call for different next moves. Return the missing conditions or demonstrated obstruction that matters to the present use.

#### A.3.3.TR:4.5 - Add selection, progress or probability only when needed

State what selects among remaining continuations: an input, a scheduler, a control choice, an unresolved environmental condition or a stochastic mechanism. If the current use needs only possibility or a counterexample, the alternative set may be sufficient.

**Must the goal be reached?** A buffer can stay within capacity forever while one job waits in it. A proof that each allowed step respects the capacity limit leaves that possibility open. For a goal tested at discrete steps, first show that another step must occur whenever the goal is still ahead. To find a measure of progress, look at what remains to be processed or which options still have to be tried. Could a permitted step leave that amount unchanged, add more work or reopen a rejected option? One sufficient argument then assigns a nonnegative integer to every reachable state before the goal and proves that every step staying short strictly decreases it. An infinite descent is impossible ([§5.3](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr53---preserving-a-value-and-making-progress-require-different-arguments)).

For a complete finite graph with unrestricted scheduling, [check in the full graph for a reachable stop before the goal and look for a reachable cycle that avoids the goal](../06-cluster-a-iv-a---signature-stack-boundary-discipline/01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change). Follow paths only up to their first arrival at the goal. Include permitted steps that leave the state unchanged. If no premature stop or such cycle is possible, [the longest remaining path to the goal](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent) gives a decreasing count of steps. A deadline also needs bounds on elapsed time.

With scheduling restrictions, establish which infinite postponements are still possible. Weak fairness requires an action that stays enabled to occur eventually. If it is enabled infinitely often and disabled infinitely often, weak fairness alone allows it to be missed every time. Strong fairness for that action rules this out. Identify the action that would make progress and what enforces the needed condition.

For a likelihood, establish how the choices are made. In a finite tree, multiply conditional probabilities along each path and add the probabilities of disjoint paths giving the outcome. Equal weights at successive choices need not give equal weights to complete histories ([§5.1](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr51---two-correct-local-increments-can-lose-a-global-increment) and [A.3.3 §5.9](32-a-3-3---u-dynamics-state-space-and-transition-law-episteme.md#a3359---possible-execution-orders-do-not-supply-a-probability-law)).

For a numerical calculation, name the approximation or update method used to obtain the model's consequence. Check the result at the resolution and accuracy the question needs. A numerical step can introduce behavior absent from the subject law; C.29.2 supplies the broader construction and comparison of computations.

#### A.3.3.TR:4.6 - Return the usable rule or the missing contribution

Return the rule with the state meanings, applicable inputs and conditions of use. If the rule is incomplete, what can the calculation, design or explanation still use? State the missing contribution and which conclusions depend on it.

If a changed question requires previously hidden steps, forces, state information or observations, reopen those contributions and retain the unaffected ones. B.5.MPC.R coordinates revision across the physical, mathematical and computational accounts. C.11.DUA helps decide whether resolving a remaining uncertainty can improve the choice enough to justify the work.

### A.3.3.TR:5 - Archetypal Grounding

#### A.3.3.TR:5.1 - Two correct local increments can lose a global increment

Participants A and B each read an integer counter and later write the saved value plus one. Individual reads and writes are atomic. Each participant reads before it writes. Initially x = 0.

Use the state x, positions pA and pB in the two local procedures, and saved values rA and rB after their reads. Positions 0, 1 and 2 mean before read, after read and finished. Initially pA = pB = 0 and rA = rB = 0; each participant overwrites its saved value before using it.

The four action rules are:

| Action | Enabled when | Changed values | Other values |
| --- | --- | --- | --- |
| ReadA | pA = 0 | rA' = x; pA' = 1 | x, pB and rB retain their values |
| WriteA | pA = 1 | x' = rA + 1; pA' = 2 | rA, pB and rB retain their values |
| ReadB | pB = 0 | rB' = x; pB' = 1 | x, pA and rA retain their values |
| WriteB | pB = 1 | x' = rB + 1; pB' = 2 | rB, pA and rA retain their values |

The next step is any one enabled action. From pA = pB = 0 there are six complete histories respecting the local orders. ReadA, WriteA, ReadB, WriteB and its A/B reversal finish at x = 2. In the other four, both reads precede either write. Both saved values are zero, so the final value is one. In particular, after A writes 1, B can still write rB + 1 = 1 even though x + 1 would give 2.

**What does x = 1 tell us?** If x was sampled after both writes had finished and these are the only operations, both reads must have preceded the first write. Which read came first is still open. A sample taken after the first write can arrive after the second. Then x = 1 in the report is even consistent with a serialized run ending at 2 ([§4.3.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr432---can-we-use-readings-taken-at-different-times-to-choose-one-action), [§4.4](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property)).

The result identifies how interference defeats the intended total. Serializing the two read-and-write pairs or supplying an indivisible increment changes the transition rule and removes these lost-increment histories. If serialization introduces waiting, a claim of eventual completion still needs its scheduling conditions.

If the scheduler chooses uniformly among enabled actions at each step, a serialized history has probability ½ × ½ × 1 × 1 = ¼. Each history with both reads first has probability ½ × ½ × ½ × 1 = ⅛. The four together have probability ½. Drawing a whole history uniformly gives ⅔ instead. [A.3.3 §5.9](32-a-3-3---u-dynamics-state-space-and-transition-law-episteme.md#a3359---possible-execution-orders-do-not-supply-a-probability-law) shows why the second operation alone settles whether an update is lost.

If this counter reports occupancy of a one-place buffer, a final value of one cannot prove that only one item was accepted. Clipping the count at one conceals overflow too. [Check](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property) what prevents both writers from taking the last space or model what happens if both do.

#### A.3.3.TR:5.2 - A fixed connection and two force equations determine acceleration

Two carts of positive masses m1 and m2 move on an ideal frictionless straight track. A massless rigid connector keeps their positions q1 and q2 at q2 - q1 = L with L > 0. Signed external forces along the track are F1 and F2. The connector exerts equal and opposite signed forces, written -lambda on cart 1 and +lambda on cart 2. What is the acceleration? What load must the connector carry? Could a taut cord do the job?

The positional constraint alone permits many common motions. Differentiating the constant-separation condition gives v2 = v1 and a2 = a1 = a for compatible motion. To predict that motion, draw the boundary around both carts and the connector. The connector forces cancel within it, so the net external force gives the centre-of-mass acceleration `a = (F1 + F2)/(m1 + m2)`. Rigidity makes this the acceleration of each cart.

For the load, draw a boundary around either cart. The respective force balances under the stated sign convention are

    m1*a = F1 - lambda
    m2*a = F2 + lambda

Substituting `a` into either balance gives `lambda = (m2*F1 - m1*F2)/(m1 + m2)`. The split between the external forces matters to this answer even at the same total force.

For m1 = 1 kg, m2 = 3 kg, F1 = 4 N and F2 = 0, we get a = 1 m/s² and lambda = 3 N. Substitution gives 4 − 3 = 1 N on cart 1 and 0 + 3 = 3 N on cart 2. If F1 = 0 and F2 = 4 N, the acceleration stays 1 m/s² while lambda becomes −1 N. Both balances still hold. Start at q1 = 0, q2 = L with both velocities zero. Under either constant loading, q1(t) = t²/2 and q2(t) = L + t²/2 in metres for time in seconds. Both velocities are t metres/second.

**Can the cord exert these forces?** A massless inextensible cord of length L can pull the left cart to the right, so −lambda must be nonnegative while taut. Under the second loading, tension of 1 N maintains the motion. Under the first, a rigid connector pushes the carts apart. A cord goes slack. Without the constraint the left cart accelerates at 4 m/s² and the right at zero, so their separation initially decreases. The calculation for constant separation found the force that would be needed and thereby identified when to give up that constraint ([§4.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr42---write-each-contribution-as-a-relation)).

**What if the forces vary?** The net external force determines the acceleration of the centre of mass. For its final velocity, divide the net external impulse by the total mass and add the initial velocity of the centre of mass. A bound may suffice to settle a threshold. For its trajectory, also obtain the initial position and how the resultant varies in time. While separation stays fixed, both carts share the velocity of the centre of mass. Once the cord slackens, each cart needs its own balance. If the connector stretches or has appreciable mass, include its behavior in the rule. A smaller numerical time step cannot supply that missing law.

**Can I recover the load from the motion?** The two constant loadings on the rigid pair give identical trajectories and opposite signs for the connector force. Measuring F1 at the time of the acceleration reading gives lambda = F1 − m1·a. An earlier F1 reading can serve if we know it held until that instant. Otherwise follow its possible changes under [§4.3.2](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr432---can-we-use-readings-taken-at-different-times-to-choose-one-action).

#### A.3.3.TR:5.3 - Preserving a value and making progress require different arguments

**A failed proof of preservation.** Take states {0,1,2}, start 0 and transitions 0→0, 1→2 and 2→2. The step 1→2 defeats direct preservation of x ≤ 1. Starting at 0, [the search in §4.4](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property) finds only 0 again. This gives the stronger invariant x = 0, which implies x ≤ 1. The permitted loop keeps it true forever.

**A computation that must finish.** For nonnegative integers a and b with `a >= b > 0`, use integer division `a = k*b + r`, where k and r are integers and `0 <= r < b`. Take the transition `(a,b) -> (b,r)`. Every common divisor of a and b divides `r = a - k*b`; every common divisor of b and r divides `a = k*b + r`. The integer quotient makes both implications valid. The transition therefore preserves the common divisors and hence the greatest common divisor. At `b = 0`, stop and return a.

From (30,18), the successive states are (18,12), (12,6), (6,0). The terminal result is 6. The second component is a nonnegative integer and decreases at every nonterminal step, establishing termination.

Keep the same inputs and stopping condition. A rule that returns `(a,b)` unchanged whenever `b > 0` preserves every common divisor at every step. From any such input it runs forever. What establishes termination for the Euclidean rule is the decrease of `b` within the nonnegative integers.

This is a transition account for a mathematical construction. An implementation must supply integer operations with the assumed meanings; using a bounded machine representation introduces its own arithmetic conditions.

#### A.3.3.TR:5.4 - A switch changes the law within the prediction interval

Consider a temperature model with T in degrees Celsius and heater mode OFF or ON. While OFF, temperature falls at 1 degree/minute; while ON, it rises at 2 degrees/minute. OFF at T<=18 switches immediately to ON. ON at T>=20 switches immediately to OFF. A switch changes the mode and preserves T.

Start at T=19, OFF. The requested result is temperature and mode at 1.5 minutes. In OFF mode, flow is permitted while T>18. The trajectory T(t)=19-t reaches 18 at minute 1; the event then switches the mode to ON. The new law gives T(t)=18+2\*(t-1) until T reaches 20. At 1.5 minutes the result is **19 degrees, ON**.

At minute 2, the upper-threshold event switches to OFF; the next segment uses T(t)=20-(t-2). This continuation follows from retaining the mode and restarting the evolution after each event.

Keeping the initial OFF law through the whole first interval would give 17.5 degrees. Checking the switch only at the interval's end describes a controller that samples at those times, with different behavior from the supplied immediate-event model. A real controller's sampling or delay therefore belongs in its modeled timing.

**Could the temperature have exceeded 19.5 degrees?** Suppose only the initial and final temperatures are known, both 19, 1.5 minutes apart. The OFF start above gives a minimum of 18 and never exceeds 19 in that interval. From an ON start, T reaches 20 after half a minute, then falls to 19 in OFF mode. Both histories fit. At minute 1 the temperatures are 18 and 19.5 respectively. Suppose the two endpoint readings are exact and the extra measurement affects neither temperature nor switching. Its possible readings separate the histories for any absolute error bound below 0.75 degrees. If errors of either sign up to 0.75 are possible, 18.75 fits both ([§4.4](34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property)).

#### A.3.3.TR:5.5 - Example of a guarantee lost between readings

Return to the dispatch question in A.3.3.CC §5.5. In each round exactly one of three stations A, B and C is busy. In each of two fixed rounds the dispatcher asks one station whether it is busy. Each reply gives the status in that round. Either reply can be missing in any history of the stations, but at least one arrives. The dispatcher knows by the second request whether the first reply arrived. The dispatcher has to send the job to one station in the second round, just after the second reply or its timeout. The selected station must be free then. Station status can change only between rounds. No station can be reserved. The dispatcher has only these observations.

Suppose first that the same station stays busy. One reply suffices. Send the job to the reporting station if it is free and to either other station if it is busy.

**Can we repair the rule by changing the order?** Now allow any station to be busy in the second round regardless of which one was busy in the first. Suppose the first reply arrives and the second is missing. For any first reply and any choice of the second station, each of the three stations could now be busy. Each destination fails in one of those histories. Even choosing the second request in response to the first reply cannot give the guarantee. The limit comes from the missing second reading together with the allowed change.

**Could the earlier reply still suffice under another law of change?** Suppose the busy position advances one place in the cycle A, B, C, A between requests. Use the second reply if it arrives. If it is missing, take the station named in the first reply and move one place along the cycle. Its successor now has the status that the first station reported. This gives one current status, enough to choose a destination.

**How would you choose the first station under a different transition rule?** Try each first station. For each status it could report, find all stations that could be busy in the second round. If the list includes all three, the second reply could be missing and no destination would be safe. Reject that first station whatever you planned to ask next. Otherwise choose a station outside the list when the second reply is missing. When the first reply is missing, the second must arrive. A current reply always suffices. This test assumes that asking leaves the stations unchanged.

**Back to the transition rule.** To justify using the older reading, derive the condition required at the time of action from the earlier reading and the permitted changes. In this example the dispatcher can guarantee acceptance without identifying the busy station on every run. For an actual dispatch, trace which replies the dispatcher used and which command reached the station (A.3.3 §5.1).

### A.3.3.TR:6 - Bias-Annotation

The continuous example uses an ideal Newtonian model with supplied masses, forces and constraints. Another phenomenon needs its own account of the interactions. The concurrent example distinguishes possible orders of atomic reads and writes. To infer their actual order, find a history compatible with the readings and when they were taken. Check which ordering relations hold in every compatible history (§§4.4 and 5.1). Choose the granularity from the interactions and intermediate effects that can change the answer.

Finite examples can make complete exploration look inexpensive. Large state sets and continuous systems may require abstraction, symbolic reasoning, approximation or a less detailed conclusion. The Method permits a useful conditional result before that larger work.

### A.3.3.TR:7 - Conformance Checklist

- **CC-A3.3.TR-1 - Working change.** The subject, needed result and modeled step are recoverable.
- **CC-A3.3.TR-2 - State and inputs.** The rule retains the values it reads, separates held parameters and states input assumptions over the interval being modeled.
- **CC-A3.3.TR-3 - Connected effects.** Jointly required relations share their variable meanings; alternatives remain alternatives; unchanged values are stated where omission would permit unintended changes.
- **CC-A3.3.TR-4 - Subject contribution.** The physical interactions or operation semantics used by the rule are supplied, or their absence is the returned limitation.
- **CC-A3.3.TR-5 - Worked consequence.** An application obtains a continuation, rate, behavior, obstruction or missing contribution relevant to the question. Test any proposed solution against the jointly required relations. A claim about what occurred has evidence for the claimed distinction among possible histories.
- **CC-A3.3.TR-6 - Required property.** A claimed invariant or progress property has the corresponding argument over the claimed cases. A failed induction step is distinguished from a reachable violation; testing and incomplete search retain their actual reach.
- **CC-A3.3.TR-7 - Choice and likelihood.** A selection, progress or probability claim has its own needed conditions. For a choice based on readings, check which readings the decision maker can use and what could change between measurement and action.
- **CC-A3.3.TR-8 - Changed use.** A change to granularity, constraints, inputs or subject laws reopens the affected rule and its consequences.

### A.3.3.TR:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Why it changes the result | Repair |
| --- | --- | --- |
| Replace saved-value updates with updates of the current value | Interference between read and write disappears from the model. | Retain the saved value and instruction position, or justify an atomic operation. |
| Conjoin alternative actions | The model demands incompatible changes at once and can lose legitimate executions. | State the alternatives and the condition enabling each one. |
| Leave a local action's other state values free | A model can introduce changes no participant performs. | State the unchanged values or the joint action that changes them. |
| Filter away violations of the property being investigated | The model excludes the failure instead of explaining whether the implementation prevents it. | Model the behavior or derive the prevention rule, then test the property. |
| Infer progress from preservation | An invariant can hold in a cycle with no useful completion. | Show strict decrease in a well-founded order or justify progress under the scheduling or other conditions in force. For completion, also exclude stopping short of the goal (§4.5). |
| Repair a missing interaction law by changing a numerical setting | The computation still lacks the relation needed to determine the modeled change. | Repair the subject account and then select a computation for it. |

### A.3.3.TR:9 - Consequences

The reader can obtain a connected rule from local contributions, expose interference or missing interactions, and choose a useful return before constructing a larger model. The same construction makes assumptions about step size, inputs, alternative selection and progress available for revision.

The result's usefulness depends on the supplied subject account and the distinctions retained in the state. Extending the prediction horizon or changing what is observed can require more state information or a different approximation.

### A.3.3.TR:10 - Architectural Rationale

The independently useful result is a rule for modeled change. Configuration construction establishes compatible arrangements; prediction sufficiency asks whether retained information supports the needed future distinction. Neither contribution by itself connects the interactions and operations that produce allowed continuations.

A relational description keeps joint constraints and unresolved alternatives available before a computation chooses how to solve or explore them. This supports physical, mathematical and computational reasoning together. It also lets a reader alter the inputs or seek a different unknown without discarding the already useful relations.

Atomic actions, continuous equations, event resets and stochastic transitions have different semantics and can use different temporal scales. Their shared construction requires explicit participating quantities and effects; their specialized solution and validation Methods retain the substantive differences.

### A.3.3.TR:11 - SoTA-Echoing

**Which relations can we leave out?** Keep an existing executable update when its order and effects already describe what matters (§1). Choosing one order too early can hide interference in §5.1. Eliminating an internal force can simplify the prediction in §5.2 but lose the answer about the connector. Sections 4.1–4.4 show where to separate the alternatives and which relations to solve together.

**Discrete operations and proof.** Lamport’s [*Specifying Systems*](https://lamport.azurewebsites.net/tla/book-02-08-08.pdf), chapters 2–3 and §5.7, gives the before/after actions, unchanged values and distinction between reachability and inductive proof used in §§4.2–4.4. See [§14.3.1](https://lamport.azurewebsites.net/tla/book-02-08-08.pdf#page=259) for exploration by TLC. Sections 8.4 and 8.6 distinguish the fairness assumptions used in §4.5. In TLA+ apply them to steps of the indicated action that change the specified state expression. Stuttering leaves that expression unchanged.

**When can a recorded execution test the rule?** Cirstea et al., [*Validating Traces of Distributed Programs Against TLA+ Specifications*, §§3–4](https://arxiv.org/pdf/2404.16075), match recorded updates to allowed behaviors even when only some variables are logged. Howard et al. [§§6.4–6.5](https://www.microsoft.com/en-us/research/wp-content/uploads/2024/07/nsdi25spring-final392.pdf#page=8) could stop at one matching behavior for trace validation. To identify an unrecorded fact in §4.4, ask whether a different answer still fits. [MongoDB’s account of its trace experiment](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs) shows why the step choice in §4.1 matters. The model combined the old leader stepping down and the new one taking over into one step. The code took the two steps in succession. A mismatch can call for revising the correspondence itself.

**Constrained interaction.** Tong’s [*Classical Dynamics*, §2.3](https://davidtong.org/teaching/classical-dynamics/dynhtml/S2) shows how to retain the constraint force or eliminate it using suitable generalized coordinates. In the Newtonian construction in §§4.2 and 5.2 we can eliminate the internal force for the motion. Restoring it also lets us decide whether a different connector can maintain that motion.

**Coupled equations and events.** The [Modelica 3.7 specification, chapter 8 and §9.2](https://specification.modelica.org/maint/3.7/MLS.pdf#page=137) supplies rules for initialization, simultaneous equations and connections. In ordinary physical connectors, connected potentials agree and signed flows sum to zero. The parts still need their own laws (§4.2). In the [DAE representation](https://github.com/modelica/ModelicaSpecification/blob/v3.7/chapters/dae.tex#L130-L161), integration stops at an event and resumes after its relations are resolved. The example in §5.4 uses this immediate switching convention (§4.3.1). Check the device’s actual timing before adopting this convention.

**How can earlier readings constrain the current choice?** LaValle, [*Planning Algorithms*, §11.2.2, equations (11.29)–(11.31)](https://lavalle.pl/planning/ch11.pdf#page=10), propagates a set of possible states through a transition and intersects the result with the states consistent with an observation. Section 4.3.2 applies this construction at the time each reading describes. The decision maker may learn that reading later. For repeated choices Fu, Dimitrova and Topcu, [*Abstractions and sensor design in partial-information, reactive controller synthesis*](https://arxiv.org/pdf/1405.1630), use a failed control guarantee to investigate sensing limits and the model abstraction. The direct argument in §5.5 assumes the possible changes and omissions are known. In a coarser model check that the histories used to rule out a schedule are possible in the system of interest.

Reconsider the construction if another one retains the same consequential continuations or interaction result at lower effort, or if an observed missing interaction, intermediate effect or event defeats the rule. Methods for efficient exploration, proof, differential-equation solution and protocol design can develop the result when the constructed rule requires that work.

### A.3.3.TR:12 - Relations

- **A.3.3 - U.Dynamics** identifies a supplied state-and-law account and compares retained information with the prediction being attempted.
- **[A.3.4 §4.1.1](36-a-3-4---u-transformation-actual-bounded-change-under-conditi.md#a34411---what-changed-when-the-reading-changed)** reconstructs the changes compatible with earlier and later observations. **[C.16.IR §4.4](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question)** tests how much the readings settle.
- **A.3.3.CC** constructs the compatible configuration description from which state-change work can begin.
- **B.5.FM** constructs a first model for the working question; **B.5.MPC** connects the physical, mathematical and computational contributions.
- **B.5.MPC.R** revises the affected contributions when the question or conditions change.
- **A.22.CGUS** exposes alternatives and case conditions when continuation comparison is needed.
- **C.29.1** tests whether another mathematical representation still lets you carry out the operations the answer requires, such as using an earlier observation, calculating the next state, inferring an input or recovering the load on a connection; **C.29.2** constructs the computation that obtains the needed result.
- **C.11.DUA** selects worthwhile additional information and support for the decision being made.

### A.3.3.TR:End
