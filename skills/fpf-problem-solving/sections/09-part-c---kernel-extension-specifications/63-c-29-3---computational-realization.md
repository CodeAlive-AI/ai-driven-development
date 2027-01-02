## C.29.3 - Computational Realization

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.29.3:1 - Problem frame

**Use this when** a computation is available, but the proposed executing arrangement has not yet been connected to its inputs, operations and interpretable results. The arrangement may change an input, require a different interpretation of the output or allow concurrent operations to interfere. For instance, two entrances may each respect a local limit while admitting too many people in all.

Start with the result the arrangement must deliver. For an input or history covered by the order, explain how the system is prepared, which actions perform the computation and how its result is read. Compare that result with what the recipient needs. An operating law can establish the comparison over its whole range. A particular input can expose a failure, such as a command outside the interface's range.

The first result is a realization design under stated conditions, an interpreted result from an execution, or a connection that failed or remains open, with what would repair or establish it if needed. The method helps construct and use that connection. The engineering of a circuit, controller, physical apparatus or administrative arrangement supplies the mechanisms that perform the computation.

The reader should understand the intended computation and be able to obtain explanations of the system's operations. The examples supply their arithmetic, elementary electrical account and card rules. More demanding uses need the corresponding knowledge of hardware, numerical methods, physical models or concurrent operation.

Use an adequate existing implementation when its inputs, behavior and result interpretation already meet the receiving need. Use C.29.2 when the computational procedure itself must be constructed. Use B.5.MPC when the open question also concerns which physical account and mathematical question can answer the original problem.

### C.29.3:2 - Problem

An abstract operation can be well defined while its proposed execution changes the question. Check which input distinctions reach the system (§4.2, illustrated in §5.1). Derive the operation it performs and interpret its output (§§4.3–4.5, illustrated in §5.2). For simultaneous uses, trace what is shared and what each user can still do (§§4.3, 4.5, illustrated in §5.3).

The failure can occur before execution, during intermediate actions or when the result is interpreted. More arithmetic at the middle of the calculation leaves those failures in place. A successful trace of one input can also leave another required input outside the representable range, or omit an interleaving that breaks a shared-state assumption.

A practitioner needs to construct the correspondences, establish the property needed by the receiving use and locate which part to change when the interpreted execution fails to supply that property. The useful comparison can concern a value, a bound, a probability distribution or a property maintained throughout an interaction.

### C.29.3:3 - Forces

| Force | Working tension |
| --- | --- |
| Abstract freedom and available means | A mathematical input or operation may have no preparation or execution in the proposed arrangement. |
| Useful abstraction and intermediate behavior | One logical step can be convenient for reasoning while its physical implementation has consequential intermediate states. |
| Input meaning and output meaning | The same carrier can represent different quantities at different points; preparation and readout need their own interpretations. |
| A demonstrated case and a stated range | A small case exposes mistakes, while a claim covering many inputs needs an argument or evidence that covers them. |
| Precision and useful consequence | Exact equality may be unnecessary; an unexplained error can still defeat a threshold decision. |
| Fixed computation and adaptable arrangement | Changing an interface can preserve a computation; changing its formulation can sometimes use the available arrangement more effectively. |

### C.29.3:4 - Solution

Build and compare two routes from an input to the result required by the use:

~~~text
input → abstract computation → required result

input → prepared system
      → system actions
      → interpreted result
~~~

The second route must supply the result relation needed by the receiving work. This can be equality, a bound, agreement of output distributions or a property of continuing behavior. Input preparation and output interpretation can differ.

**Recover the needed result → prepare a representable input → construct the executing actions → interpret the output or behavior → compare the routes → repair the failed connection → use the sufficient result.**

Enter at an available contribution. A known device behavior can guide a revised formulation; a settled implementation can supply an operation within a larger computation.

#### C.29.3:4.1 - Determine what the receiving work needs

Start from the work to be done with the result. Trace which inputs can arise in that work. Check the operating limits and any agreed scope, including cases specified separately for investigation. A device may accept other inputs as well, or reject one you need.

* If someone uses a value to decide, try the same decision throughout the proposed error interval. An interval can suffice even when recovering an exact value would be expensive. For a physical action, trace the command to its effect, as with the travel per wheel revolution (§5.1). If the value itself is also needed or due, obtain it to the precision called for or identify what remains unknown even when a bound settles the decision.
* For continued interaction, locate when someone could act on the result or be affected by it. If a restriction applies throughout, include every intervening state, even one the next report will miss (§5.3). A requirement confined to completion allows a different test.
* For sampling, determine how much discrepancy the receiving work tolerates in the distribution or statistic. Two adequate samplers can give different draws. For a decision in learning or control, vary the estimate within its error limits and check which actions the resulting choices would permit.

Assumptions can justify a conditional design. To report an execution, establish its actual conditions and observations. Carry out any required checks. For an optional test, compare what it could add to the finding, its grounds or the decision with its cost and delay (C.11.DUA §4.2).

#### C.29.3:4.2 - Construct input preparation

For each input, derive the system states you can prepare from the controls and starting conditions. Include finite range, reference point, units and uncertainty. Can two required inputs leave the executor in the same state with the same remaining information? To guarantee the result, an action based on that information must serve both. Apply [C.29 §4.1.2](60-c-29---mathematical-lens-use.md#c29412---construct-a-computation-for-the-question) to the whole group. Which distinction must reach the executor, and by when?

If the input cannot be set, try another encoding, apparatus or computation. A narrower range can suffice if it still covers the work and any agreed cases (§4.1). Otherwise give the restricted result with its limits. Treat a proposed change of scope as agreed only once those entitled to decide have accepted it. For a split command, compute the effect of the first part and apply the second to that state. Two relative moves can add. Two absolute commands may just set the last target. Express rounding and other losses in the quantity at issue. Stop at a sufficient bound. Identify the lost distinction before buying precision.

#### C.29.3:4.3 - Construct the actions that execute the operations

Start with one available action. From the states the preparation can produce, derive which states the action can leave. Compare each with what the next step needs. If something is missing, trace it back to an earlier control or try another sequence (A.3.3, A.6.1 §4.6).

* **Several actions.** Mark the last state before commitment and the first one with the intended effect. Between them, what else can happen? Include intermediate states whenever another action can use, interrupt or depend on them.
* **Shared state.** For each action, find what it reads and what it can change before another action finishes. Try interleavings that change what a participant can observe or do. Check the required property across the permitted interleavings (§4.5). For instance, to enforce a fixed capacity, issue at most one exclusive claim per unit. Require a distinct claim for each unit in use and release it only after use ends or the reservation is cancelled before use. Issue claims one at a time from a common stock or allocate disjoint stocks. At any instant, units in use are bounded by claims outstanding, including those reserved or awaiting release. To establish service as well as this bound, show how the next user can obtain a claim in time.
* **Repetition.** Compose the actual state changes in order. For an additive effect the completed increments sum. An operation that sets a target can leave it unchanged on repetition. Check interruption, completion and reset before substituting a sequence for one operation.
* **Physical evolution.** Choose preparation, controls, interval, readout and, where needed, a temporal model. A sampler may need stationarity, an estimator a transient.

**Can we start before we know the whole input?** [Work back from the possible ways to finish](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394344---which-paradigm-should-i-learn-or-invent). For a guarantee, work back from the acceptable results to the states and commands of the device that would secure one of them. Include the different ways of finishing when they could change which earlier commands will work. At each choice group the histories the performer cannot yet tell apart. Include what the performer still knows from earlier steps (C.43 §4.3). Try a single available command for each group. Drop a proposal if any possible outcome prevents timely completion. If earlier plans call for different commands on the same information, try another way of finishing, or arrange to supply the missing information before that choice. Check that a single executable rule works for the whole task. Separate successes may rely on unavailable information. For a statistical target derive the distribution or statistic the rule produces (§§4.4–4.5).

##### C.29.3:4.3.1 - Which command can I issue before I know the target?

Issue increment `x` from A, learn the exact sum `r` required from the two increments (one of the targets in R), then add an increment from B. Suppose the sets are finite, R nonempty and each target possible after any first command and every pair of commands executable (C.29.2 §4.3.1 for optional increments). The last step turns “can I hit r?” into “is `r − x` in B?” Keep x only if the answer is yes throughout R. A refusal gives a missed target. A survivor works by commanding the remainder. No survivor means no guarantee. If the first action affects B, use the B that x actually leaves.

With a membership index for B, allow one lookup per first command and target tested together. Include the cost of building the index if needed. With integers and fixed B the full interval L through U, intersect A with `[max(R) − U, min(R) − L]`. The bounds come from the largest and smallest targets (§5.1).

**What must reach the participant issuing the second command?** Suppose the final sum must be exact. The effect of the first command may still be uncertain. In each case find what it will have contributed by the required finish, even if some of it comes after the second command. Assume that contribution is independent of the second choice, the effects add and the second increment is applied exactly once. Subtract the contribution from the required sum **in that case**. Cases requiring different remainders need to be distinguishable in time. If the remainder is the same, and the performer can issue and complete it in every case, that one increment gives the required sum. We can therefore sometimes leave **both** the total requested and the first contribution uncertain. For a tolerance, [look for a common increment](../08-part-b---trans-disciplinary-reasoning-cluster/28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement) in the ranges of remainders. If one command sets a value, check which earlier effects it replaces. If the device can do either, [who selects the command, and what must the signal carry](../08-part-b---trans-disciplinary-reasoning-cluster/28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic43---which-indications-can-share-a-signal)?

**Does the order matter?** If you can change the order, repeat the test with the commands available at each decision in the new order. Even when completed additions commute, an early commitment must leave every required remainder attainable. If the report identifies the required remainder, issue that one. Otherwise check for a single feasible command that works in every case still possible on that report. If no first command leaves every required remainder attainable, could you learn the target earlier or change the operations available at either step (§5.1)?

**Who can issue the command?** Does an instruction name an amount or commit specific units? For indivisible lots, find who can identify and reserve the actual lots in time. If someone else could act on a request for the amount, check what they can tell apart then and their authority to choose (§5.4). Delegating the same choice leaves an impossibility intact if it changes neither the available information nor what can be done in time. To credit execution, trace what actually moved (§4.7).

#### C.29.3:4.4 - Construct result interpretation

**Construct the readout.** Express the available indication in terms of the prepared inputs, the system’s operation and the time of observation. Now express the requested answer through that indication. If the indication equals a known nonzero multiple of the answer plus a known offset, subtract the offset and divide by the multiplier. Divide the indication’s absolute error bound by the multiplier’s magnitude too. An uncertain multiplier or offset requires the range of answers compatible with them together ([C.16.IR §4.3](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives)).

If several outcomes still look alike, keep what follows across them all. Suppose each unit in use has one distinct claim and every other outstanding claim is reserved or awaiting release. Subtract those other claims from all outstanding claims at the same instant to obtain current usage. Without that adjustment, the total gives an upper bound. Receipt of a command leaves completion open unless the mechanism connects the two. Account for loading, resolution, disturbance and dependence among readings (C.16).

#### C.29.3:4.5 - Compare the routes over the claimed scope

Follow admitted inputs through preparation, execution and readout. Use operating rules, evidence or both. For an actual execution recover its observations and conditions. If relying on a finite calculation for a general guarantee, show why any violation in use would appear in the comparison. Even with one input, different orders of access to shared state can give different results. For a property that must hold throughout, establish it at the start. For each permitted action show why it still holds afterwards. Where the claim includes the intervening states, cover the whole action too. Include any other changes the system allows. If a step would break the property, can the system reach that step from an admitted start? [Trace it back or strengthen the argument](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr44---derive-a-change-and-test-the-required-property). Where a result must eventually arrive, [also establish progress](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr45---add-selection-progress-or-probability-only-when-needed). For a deadline, account for waiting as well as execution. Propagate approximation errors into the receiving quantity.

For a probability requirement, identify the event in the interpreted output and derive which execution histories produce it. Sum their probabilities for a finite set of histories. Compare that probability or a bound with the target and tolerance. Estimating it from observations requires sampling assumptions and an uncertainty calculation.

**Check joint behavior.** To predict how often a combination of outputs will occur, derive its probability from the way those outputs are generated together. For a finite sequence of discrete outputs, multiply the probabilities conditional on the preceding values along each possible path. Replacing these by the separate probabilities requires independence or a proof that the substitution preserves the result. To test whether the separate laws suffice, keep them fixed. Can two permitted ways of producing the outputs give different probabilities for the required event (§5.4)?

While the verdict is open, compare what each account predicts for an input and starting state you can arrange. Where they differ at an admissible endpoint, start there. Can a permitted overlap of actions or a readout error put the interpreted result outside tolerance? Use the operating rules to settle what you can. If the verdict still depends on which behavior occurs, seek evidence where the predicted observations differ. One permitted execution confirmed outside tolerance refutes a universal guarantee. For repeated use, check what connects the outputs. If both must reproduce one draw exactly, two values known to differ refute that promise. For the probability of a combination, use the joint calculation above or a justified reduction. If the law allows both outcomes together, their difference alone leaves agreement with the law open.

Separate three possible outcomes:

- The interpreted execution supplies the required result under the stated conditions.
- It supplies a weaker result, such as an interval or occupancy bound, that may still answer the receiving question.
- A connection fails or remains unknown, and its location determines the next construction, observation or restriction.

#### C.29.3:4.6 - Repair the connection and its dependents

Repair preparation for an unrepresentable input, execution for a violated operation or interpretation for a misread output. If the state omits a relevant distinction, revise the model.

Compare repairs including preparation, conversion, repeated operation and readout. A restriction may suffice if the remaining range covers the task (§4.2). Splitting commands can extend it at a cost in time. If a bound settles the action, the existing sensor may suffice.

Recheck dependent uses of the changed quantity, meaning or condition. Retain results whose premises hold. When changing both model and apparatus, ask which computation the available operations support (C.29.2) and which physical change would ease execution or improve reliability (B.5.MPC). Identify any further model or notation design needed.

#### C.29.3:4.7 - Return the result at the strength obtained

Give the usable realization and the conditions that make its result interpretable. For an execution order, prepare the specified input, perform the operations and return the interpreted result. When designing continuing service, establish how preparation, operation and readout remain available across the admitted histories and how service can resume within the promised time. When entrusted with operating it, use the available observations to act or secure the required response from its responsible operator in time. Establish whether the promised behavior continued or was restored. A claim about service already provided needs evidence from the period concerned. A question confined to the design can be settled from its operating conditions.

When it matters who made a choice, trace the result in use or the last step you can establish (A.15 §4). Distinguish who supplied the physical relation, who selected the computation, who ran it and who used the result. For a command, trace which value the controller actually used. A stored value could have produced the same command. Look for a reading or access record that distinguishes the sources (§5.1). Give only the attribution the evidence supports.

A conditional design can finish before a device is built. An observed execution can establish a result under its conditions. An identified incompatibility can stop an unsuitable implementation and open another. Further information or assurance is obtained when the receiving use requires its contribution.

### C.29.3:5 - Archetypal Grounding

These constructed cases expose different realization failures. They establish consequences of the stated models; using an apparatus also requires physical and operating knowledge.

#### C.29.3:5.1 - Carry a calculated count through a finite command interface

The controller has to deliver the requested count. To interpret that count as travel we need a motion model. A robot's supplied motion model uses rolling without slip, effective wheel radius 0.05 m, ten motor revolutions per wheel revolution and one thousand commanded increments per motor revolution. Positive motor increments produce forward travel. Successful execution completes the requested relative increment.

For a requested distance d, calculate and round:

~~~text
N = nearest integer to ((d / (2π × 0.05 m)) × 10 × 1000)
modeled displacement = N / 10000 × 2π × 0.05 m
~~~

One metre gives 31,831 increments and a modeled displacement of approximately 1.0000003576 m. Rounding contributes at most half an increment, approximately 0.0000157080 m. This bound concerns command discretization under the supplied motion relation.

The interface accepts signed 16-bit values from -32,768 to 32,767. The one-metre input is representable. Two metres require 63,662 increments, which cannot be prepared as one positive value in that field.

Suppose the interface wraps modulo 65,536 and interprets the result as signed. Then:

~~~text
63,662 − 65,536 = -1,874
modeled displacement ≈ -0.0588734463 m
~~~

The calculation of the desired count remains correct; input preparation changes the delivered count. An interface that rejects the value would produce a different failure, so the interface behavior matters.

One repair uses two completed commands of 31,831. Under the relative-addition rule, their total is 63,662 and their modeled displacement is approximately 2.0000007151 m. The preparation now supplies two representable values, and the execution argument uses addition across their completed displacements.

If a command means "reach this absolute count," repeating 31,831 leaves the same target. For an absolute interface, reconstruct the target from the initial count and check that the resulting target is representable. B.5.MPC supplies the wider comparison when the motion model or the count's physical meaning also changes.

A range restriction is another useful repair. The largest positive relative command corresponds to approximately 1.0294056648 m under this model. Whether that restriction is adequate depends on the requested motion. A deadline can make two commands unsuitable even when their displacements add.

**What if the drive must start before the wheel size is reported?** Keep the two-metre target and the relative commands. In this variation, the installed wheel has a fixed effective radius of either 0.050 m or 0.049 m. The controller must deliver the nearest whole count for the complete trip. It has time for two positive commands. Either command can take any value from 1 through 32,767. The controller has no other way to distinguish the wheels. It learns the radius after committing the first command but in time to calculate and issue the second. Assume that both commands complete and that all intermediate positions on the way are allowed.

The required totals are 63,662 and 64,961. Repeating a rounded one-metre count for the smaller wheel gives 32,481 twice, one increment too many. Keeping the earlier first command of 31,831 also fails. It leaves 33,130 for the smaller wheel, beyond the range of the second command.

In §4.3.1 both A and B are the integers from 1 through 32,767. The radius report identifies the required count in R. For a total of 64,961 the first command must supply at least 64,961 − 32,767 = 32,194 increments. For 63,662 it must supply at least 30,895. Any first count from 32,194 through 32,767 leaves a positive remainder that fits in both cases. For example, send 32,194. When the report arrives, subtract that count from the required total. Send 31,468 for the larger wheel or 32,767 for the smaller one.

Now suppose that with either wheel the report might arrive only after the second command is due. In its absence, the same two commands would have to produce different totals. That guarantee is impossible under these assumptions. An earlier report, a local way to identify the wheel or a change to the permitted procedure would reopen the calculation.

**Reverse the order.** To see why the first commitment matters, suppose the required total is 1 or 3 counts. The controller learns the total after the first opportunity to act and before the second. It can issue or skip a one-count increment at the first step and a two-count increment at the second. Issue 1 first. Skip the second increment for 1 and issue it for 3. Reverse the available increments. Issuing 2 now rules out 1, while skipping it rules out 3. Both totals are possible with either order if the target is known at the start. Section 4.3.1 asks what remains possible on the information actually available.

**Who did the calculation?** Suppose a service computes a count from a wheel radius supplied by its caller. The count alone leaves open who established the radius and whether the controller used this reply or a value it already held. Look for the measurement and for the controller’s record of the value it used (§4.7).

The result is a command procedure with a stated input range and composition rule. To assess travel, determine whether the commands were completed and use a measurement or physical relation that accounts for consequential slip and effective radius.

#### C.29.3:5.2 - Read an analog sum with the output scale it needs

An existing analog channel is intended to supply the sum of two numbers x and y in the range 0 to 10. Its input preparation sets voltages:

~~~text
Vx = x / 10 volts
Vy = y / 10 volts
~~~

Each source is connected through an equal resistor R to one common node. The supplied electrical model has ideal voltage sources, equal resistances, settled behavior and zero readout current. The resistor-current relation and current balance at the node give:

~~~text
(Vx − Vout) / R + (Vy − Vout) / R = 0
Vout = (Vx + Vy) / 2
~~~

The arrangement produces an average voltage. To obtain the intended sum, derive its readout:

~~~text
decoded result = 20 × [Vout expressed in volts]
               = x + y
~~~

For x = 8 and y = 6, preparation gives 0.8 V and 0.6 V. The node gives 0.7 V. Decoding returns 14. Reusing the input scale, ten units per volt, would return 7.

The calculated sum now agrees with the decoded voltage in the stipulated circuit model. To use a reading from an actual channel, establish that the wiring, loading and time allowed for settling justify the model. Input preparation and output interpretation use different factors because the intervening operation halves the voltage sum.

Now allow each prepared input voltage an error of at most 0.001 V. Suppose the readout indication has an additional error of at most 0.002 V under the same circuit model. Adding the separate bounds gives an upper bound for the error in the indication. The errors need not reach their limits together.

~~~text
absolute error in the indication ≤ 0.5 × 0.001 V + 0.5 × 0.001 V + 0.002 V = 0.003 V
decoded-result error ≤ 20 × 0.003 = 0.06
~~~

An absolute tolerance of 0.1 is therefore met under these bounds. A tolerance of 0.01 is not established by them. Compare better input setting or readout with a different realization. Consider relaxing the tolerance only if the receiving work permits it and any change to an agreed limit is authorized. The bound is deterministic. It assumes neither cancellation nor a probability distribution.

If the instrument loads the node or the resistor values differ, the stated averaging relation needs revision. Those changes belong in the circuit and measurement account, through C.16 where appropriate. The common realization method supplies the preparation/execution/readout comparison and the receiving error calculation. Electrical design supplies the physical law and component behavior.

#### C.29.3:5.3 - Limit admissions and estimate how many visitors are inside

A demonstration room has a capacity of three visitors. It starts empty with three distinct cards in a free stock. One card is issued to a visitor before entry; the visitor retains it inside and returns it after exit. Every entry follows this rule, each visitor inside holds one card, each card is exclusively assigned, and cards are not lost or duplicated.

At each arrival the attendant has to decide whether to admit the visitor. The rule must keep the number inside at or below three, including while other people enter and leave. The attendants can carry out this computation with the cards themselves.

A card can be Free, Reserved outside, Inside with its visitor, or Awaiting return after exit. Let F, R, I and E count those states. The fixed stock gives:

~~~text
F + R + I + E = 3
occupancy = I
occupancy = 3 − F − R − E ≤ 3 − F ≤ 3
~~~

Issuing a card changes Free to Reserved. Entry changes Reserved to Inside. Exit changes Inside to Awaiting return. Return changes Awaiting return to Free. Cancellation can return a Reserved card to Free while its visitor remains outside.

Every operation moves one existing card between states. Entry requires its exclusive reservation. Return requires that its visitor is outside. These conditions preserve both the stock and the association between visitors inside and Inside cards. They establish the capacity bound throughout permitted histories, including overlapping admissions.

After two cards have been issued, one visitor may be inside and the other waiting outside. Then F = 1, R = 1, I = 1 and E = 0. The count of unavailable cards is 2, while occupancy is 1. Reading occupancy as 3 − F would be wrong. That count is an upper bound and equals occupancy when R = E = 0.

An entrance with access to a free card can reserve it for one visitor. If all three cards are issued and none is free, another reservation must wait. The room itself could be empty with all three cardholders still outside, or full with all three inside. The total free-stock count tells whether any card remains to be issued. To issue one at a given entrance, that entrance needs access to it. With all three cards free, the room is known to be empty. When several occupancies fit the available count and the exact number matters, count the visitors inside or reconcile entries and exits to the same instant.

A second entrance can share the same stock or receive a partition of it, such as two cards at one entrance and one at the other. Both preserve the total of three. Giving the second entrance three copied cards instead permits six simultaneous admissions, despite each attendant following their local procedure.

Partitioning can cause waiting at one entrance while a card is free at the other. Moving an existing free card preserves the total; creating another accepted card changes it. This separates the capacity property from the additional question of useful service across entrances.

Under these rules at most three visitors can be inside. Subtract the number of free cards from three. This gives an upper bound on how many visitors are inside now. Some issued cards may still be outside. The administrative method supplies controlled entry, exclusive possession and return. The count works because each visitor inside has a different card from that stock and none of those cards is free.

#### C.29.3:5.4 - What the separate results leave open

**Where should we choose the lots?** Two packing lists can have the same total and name entirely different lots. If the lists have no lot in common and the sender cannot tell which list applies, the sender cannot reliably name even one lot. Can the sender request the amount and leave the selection to a storekeeper who can see the list? That works only if the storekeeper can reserve and dispatch suitable lots in time and the agreement allows that choice (§4.3.1).

**Did the sampler supply the required pair?** We need two independent fair bits. They differ on two of the four equally likely pairs, giving a probability of one half. Reporting the same fair bit twice produces two individually fair outputs that never differ. Testing each output separately would miss the failure. Return to §4.5 to derive the probability for the joint event.

### C.29.3:6 - Bias-Annotation

| Bias | Action-changing consequence | Correction |
| --- | --- | --- |
| A correct program is taken to settle its execution | A valid count is changed by preparation or readout. | Follow a required input through the encoding and interpretation. |
| Input and output are assumed to use one scale | The analog sum is read as half its value. | Derive the output interpretation from the executing relation. |
| Logical atomicity is projected onto physical actions | Reservations and unfinished returns are counted as occupants. | Represent the intermediate states or establish why they leave the required property intact. |
| Local success hides a shared resource | Two locally correct stocks exceed one room's capacity. | Recover the common stock or state and how each participant changes it. |
| Numerical precision dominates the account | Command-rounding error hides a larger physical uncertainty. | Express the consequential losses in the receiving quantity before selecting a refinement. |

### C.29.3:7 - Conformance Checklist

Apply the checks to the realization and use. Their answers can remain in the working calculation, diagram or operating explanation.

| Check | What must be recoverable |
| --- | --- |
| CC-C29.3.1 - Required result | The computation, admitted inputs and receiving equality, bound or continuing property. |
| CC-C29.3.2 - Input preparation | A way to prepare each claimed input, with its range, initial state and consequential loss. |
| CC-C29.3.3 - Executing actions | System actions and state changes that perform the operations, including relevant intermediate states and shared access. Where input arrives in stages, each choice uses only distinctions available to the performer by then. |
| CC-C29.3.4 - Interpretation | The obtainable state or indication and the relation that turns it into the result used. |
| CC-C29.3.5 - Scope of comparison | The comparison of preparation, operation and readout has grounds for the claimed inputs or histories. A case can expose an uncertain connection. A claim about completed operation has evidence for the particular work. |
| CC-C29.3.6 - Changed conditions | Which preparation, execution or interpretation must be reconsidered when range, timing, ordering or uncertainty changes. |
| CC-C29.3.7 - Usable outcome | A sufficient realization or interpreted consequence, a demonstrated incompatibility or an open connection. State what would repair or establish the connection if needed. The strength of the claim matches its grounds. |

### C.29.3:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Why it fails here | Repair |
| --- | --- | --- |
| Send an unrepresentable answer | A signed field wraps or rejects a value that is valid in the calculation. | Change the encoding or realization, or check whether a narrower input range would still cover the task (§4.2). |
| Split a command without recovering composition | Two absolute targets do not add like relative increments. | Explain the state and rule connecting the completed commands. |
| Read the carrier by its familiar scale | The circuit's physical average uses a different decoding from its inputs. | Derive and use the receiving scale. |
| Infer current use from outstanding claims | Some claims may be reserved or awaiting release. | Trace the intermediate states at the same instant. If each unit in use has a distinct outstanding claim, the claim count bounds use from above. For an exact answer count usage directly or account for every claim and how it relates to use (§§4.4, 5.3). |
| Treat one successful run as every required run | An untested endpoint or interleaving can change the result. | Supply the argument or evidence that covers the declared use. |
| Require a trial just to justify an already adequate conditional design | Its stated conditions already support that conclusion. | Return the conditional result. Complete any separately required trial. Weigh optional testing against its contribution and cost (C.11.DUA §4.2). |

### C.29.3:9 - Consequences

The practitioner can locate an implementation failure without replacing every part of the reasoning. Compare the prepared input, the actual changes of state and the interpreted result with what the computation needs at each step. Repair a failed correspondence and check what depends on it (§4.6). This can preserve the calculation when the encoding fails (§5.1), the device when interpretation fails (§5.2) or an established capacity bound while you work on delays (§5.3).

The comparison also clarifies the division of work. Identify who supplies the computation, who can carry it out and who can establish any measurement relation needed to interpret the result. These contributions may come from the same person or system. Check that preparation supplies the intended input and that the interpreted output answers the receiving question.

Constructing those connections can cost more than the displayed calculation. Reuse settled implementations and sufficient bounds. A new device, computational model or concurrency mechanism can require substantial specialist work beyond the common method.

### C.29.3:10 - Architectural Rationale

#### C.29.3:10.1 - Why realization needs its own method

Mathematical result transfer compares accounts and their operations. Computational formulation constructs a procedure for the requested result. Realization begins with that procedure and asks how an executing arrangement supplies it. Its new work is input preparation, execution by the embodied arrangement, readout and comparison under the conditions of use.

A.6.1 provides the declaration and realization relation. It leaves the design and interpretation of an executing arrangement to the method that uses the relation. C.29.3 supplies that constructive work within the mathematical-use family. The method can be entered with an available computation.

Checking a program alone is useful when its execution environment is already established. It is insufficient for the unresolved interface, readout and shared-stock cases here. The present comparison follows only connections on which the receiving result depends.

#### C.29.3:10.2 - Preparation, execution and interpretation

[Horsman and colleagues (2014)](https://arxiv.org/abs/1309.7979) distinguish abstract computation from its use through physical preparation, evolution and representation. Adopt their comparison as the basis for :4. The practical extension here is to return the equality, bound or behavior needed by the work, and to repair the connection that defeats it.

That account is one theory of physical computation. The method uses its constructive comparison. For the declared use, establish whether the interpreted execution supplies the required result under the stated conditions, using :4.5.

The examples explain why both directions matter. Input preparation asks what state can be made; output interpretation asks what result can be obtained from the state or indication. They can have different scales, ranges and physical means.

#### C.29.3:10.3 - Realization and the surrounding physical activity

A computation can contribute to physical control while the controlled system continues to evolve. [Horsman, Stepney, Clarke and Kendon (2026), §§3.3–3.4 and 5.3](https://arxiv.org/html/2604.16162v1) distinguish the compute cycle within control from the broader physical control cycle. Adopt that distinction in :4.1 and the requirement to include consequential timing in :4.3.

The robot calculation supplies a command; the command's execution and its relation to travel supply further claims. In the card arrangement, the abstract admission rule is carried through reservation, crossing and return. The physical conditions that maintain those relations must remain understandable.

#### C.29.3:10.4 - Changing model and means together

A fixed computation can be a useful constraint on the device design. A fixed device can instead suggest more suitable computational operations. [Stepney (2019), §§4–5](https://eprints.whiterose.ac.uk/id/eprint/147381/) proposes combining these directions in model-and-substrate co-design.

[Kalita and colleagues (2026), §§1 and 3–4](https://arxiv.org/html/2603.24531v1) develop the reverse direction through a bosonic-device example: capabilities of the physical system inform a computational model and language. Adapt this source contribution as the formulation return in :4.6. Developing such a language requires its own constructive repertoire; a return from realization identifies that work.

The analog example shows a small instance of the same design freedom. Keeping the averaging circuit and changing its encoding or decoding can supply a useful addition operation. The physical relation constrains which interpretation works.

Thermodynamic sampling and optical ML hardware extend this design choice to computations based on distributions or iterative physical evolution. [Melanson et al. (2025)](https://www.nature.com/articles/s41467-025-59011-x) demonstrate sampling and matrix inversion on a small stochastic circuit. [Kalinin et al. (2025)](https://www.nature.com/articles/s41586-025-09430-z) co-design an optical/electronic fixed-point computation with its learning model. Their different result and execution forms motivate the choices in :4.1–4.5. The detailed sampler, model-training and device-construction Methods supply the corresponding specialist work.

### C.29.3:11 - SoTA-Echoing

The selected answer combines a physical-realization comparison with scope-sensitive result use and a return to formulation when the available means suggest a different construction. The examples are constructed under their stated models.

| Working question | Source contribution and selected use | Comparison and limit |
| --- | --- | --- |
| How does an abstract result become obtainable through a physical arrangement? | **Adopt** preparation, evolution and interpretation from Horsman et al. (2014), as used in :4.2–4.5. | Compared with abstract refinement alone, the comparison exposes input and readout failures. The theory's general classification claims are outside this method's required conclusion. |
| How does computation participate in physical control? | **Adapt** the compute-cycle/control-cycle distinction from Horsman et al. (2026) in :4.1 and :4.3. | The preprint sharpens the timing and output question. Its broader claim about all control systems is not needed to establish these worked cases. |
| Should the device or the computational model change? | **Adapt** Stepney's 2019 co-design proposal and Kalita et al.'s 2026 substrate-to-model construction as the two-way return in :4.6. | A fixed-model implementation remains preferable when it meets the use at lower cost. The bosonic example demonstrates a methodology; it establishes no general performance advantage for every substrate. |
| How is a stochastic program realized? | **Adapt** the distinction between a target stochastic program, its compiled kernels and its interpreted readout from [Amico et al. (2026), III and V](https://arxiv.org/html/2608.01615v1), in :4.1 and :4.5. | Comparing local operations, composed output laws and receiving-task results can reveal different failures. The preprint's compilation demonstrations do not establish a general hardware energy advantage. |
| Must physical evolution reach equilibrium? | **Adapt** the finite-time approximation choice from [Thermodynamic natural gradient descent (2026), Results](https://www.nature.com/articles/s44335-025-00049-x), in :4.3. | A useful inner estimate can support the learning update before equilibrium. The reported thermodynamic timing is estimated. Choose the interval by checking when the estimate is accurate enough for the next update and when that update can still use it. |
| What must be fixed before a report? | **Adapt** the distinction between early and adjustable choices in [Ben-Tal et al. (2004), §1](https://www2.isye.gatech.edu/~nemirovs/MP_Elana_2004.pdf). | §4.3.1 derives the common first command for additive contributions. Separate solutions for known targets can require incompatible first commands. |
| How much additional checking is useful? | **Use** C.11.DUA to compare what a further observation, proof or trial could change. | A conditional design can be sufficient. An actual-performance or wider-range claim needs the grounds that its receiving use consumes. |

Reconsider the realization when a required input, observation relation, execution condition or receiving tolerance changes. A new substrate or computational model can also change which preparation, operations and interpretation are worth developing.

### C.29.3:12 - Relations

| Relation | Contribution to the work |
| --- | --- |
| C.29 - Mathematical Lens Use | Provides the general correspondence-and-return method and discovery of this realization difficulty. |
| C.29.1 - Mathematical Result Transfer | Compares operations between accounts when the computational representation itself changes. |
| C.29.2 - Computational Formulation | Supplies or revises the interpreted procedure that the arrangement is intended to perform. |
| B.5.MPC - Connect Physical, Mathematical and Computational Reasoning | Connects the local realization to the physical question, mathematical construction and useful consequence. |
| A.3.3 - U.Dynamics | Constructs the state and permitted continuations needed to reason about intermediate or repeated operation. |
| A.6.1 - U.Mechanism | Supplies operation-declaration and realization semantics when those relations are asserted. |
| A.6.3.RT - Representation Transition | Helps change the representation of preparation, operations and readout under the conventions chosen for that use while preserving the content needed for use. |
| C.16 - Measurement and Metrics Characterization | Supplies the measurement relation and the interpretation limits of a physical indication. |
| C.11.DUA - Make Advice and Evidence Demands Worth Their Burden | Distinguishes required checks from optional inquiry and weighs what further work adds to the finding or decision against its burden. |

### C.29.3:End
