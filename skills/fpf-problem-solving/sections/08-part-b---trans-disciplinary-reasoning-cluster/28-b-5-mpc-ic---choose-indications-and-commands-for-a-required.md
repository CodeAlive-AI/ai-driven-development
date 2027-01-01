## B.5.MPC.IC - Choose Indications and Commands for a Required Physical Effect

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Guidance within the stated applicability

### B.5.MPC.IC:1 - Problem frame

Use this when **what to measure depends on how you can give the order**. You know the physical effect you need, but the same indication may call for different settings. Before asking for a better instrument, find out which orders you could carry out on the information you can already get.

Start with a reading. Trace it back to the physical conditions and possible instrument errors. Could a different situation still give the operator that reading? Work out what each command would do in the situations you find. For a guarantee, check the whole group the operator cannot tell apart in time. A working command for each pair need not give one for all. Start with the commands that work in one situation. Strike out each one that fails anywhere else in the group. If the operator must still be free to use either form of command, find a working setting for each form. Can whoever enters the value tell which form applies? If several forms remain possible, [look for one input that works across them](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic42---decide-when-the-form-of-command-may-change).

The result is a choice of observation, report and rule for acting on it, with the conditions under which they secure the effect. You may instead find which cases the present instrument must distinguish but cannot, or which demand on the equipment to change. The operator can be a controller, a person or a team acting under a decision rule. You need a physical account of how the equipment works and enough arithmetic to follow the settings back to their effects.

Use an established setting directly if it already covers the job. To interpret an indication without choosing an action, start with [C.16.IR](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir4---solution). To explain a discrepancy in an existing arrangement, [trace the failed connection](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr4---solution).

### B.5.MPC.IC:2 - Problem

A reading can determine the current position exactly and still leave the required move open. Conversely, a coarse indication may suffice if we change the form or timing of the command. How can we specify what has to reach the operator while we can still change both the instrument and the means of acting?

### B.5.MPC.IC:3 - Forces

* A measurement takes time and can change the state from which we act.
* A command to reach a value can absorb earlier motion. A command to add to it leaves that motion in the result.
* Early commitment can simplify execution. It can also make a distinction necessary which a later choice would spare us.
* Giving the operator one workable instruction can cost less than leaving the operator a choice. Evidence of what happened can require yet another observation.

### B.5.MPC.IC:4 - Solution

**What must happen, and by when? → What can each command still do? → Which situations could give us the same indication? → Who can choose the form of command, and when? → What must the instrument tell us? → Can we still obtain, send and use it? → What will show what actually happened?**

#### B.5.MPC.IC:4.1 - Work back from the physical effect

Identify the original reference, what counts as completion and the range of acceptable results. Which limits also hold on the way? Does the result have to last? Follow any earlier instructions that could still take effect. Two actions can commute in their final effect and pass through different intermediate states ([C.43.CT §4.4](../09-part-c---kernel-extension-specifications/148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct44---fit-the-last-and-first-interventions-together)). Section 5.2 tests a limit along the way.

Try an existing arrangement if you have one. Otherwise start with one permitted situation. Work back from the required effect to a setting the device accepts. Vary the conditions within the job’s limits. If the command works throughout, check what further choices or observations you owe. Where it can fail, try another command or trace the difference to a quantity an instrument could detect in time to act. Establish what the instrument responds to, when it responds and which indications it can give, including errors and a missed reading. Use the [measurement relation](../09-part-c---kernel-extension-specifications/28-c-16-mr---construct-a-measurement-relation.md#c16mr4---solution). Include the effects of the observation itself. Who gets to see the reading, what else do they know and what can they still change by then?

For each situation work back from the required effect through the physical operation to the settings that the device accepts. Include units, range, rounding, timing, reference changes and any restrictions on use. With an uncertain response keep a setting for a guarantee only if **every** response it can produce achieves the intended effect within the stated limits. If the setting changes the possible responses, use its own continuations. For a limit on risk rather than a guarantee, [compare the chances and consequences](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4344---compare-whole-continuations-from-the-starting-conditions) under each proposed rule.

#### B.5.MPC.IC:4.2 - Decide when the form of command may change

For a guarantee, take the situations that the operator could still face on **one and the same information**, including what the operator knows about the job. Within each form of command keep the settings that work throughout this group. Compare what remains for different groups.

* **Fix the form before the report.** Keep a form only if it leaves a setting in every group still possible when we commit. We may use different settings on different reports.
* **Choose the form on receipt.** In each group select a form with a working setting there. The form can vary from group to group.
* **Leave the operator free to choose a form.** In each group supply a setting for each form we promise. If the operator may also choose the setting, check every setting on offer.

At each choice one answer must serve all situations the decision maker still cannot tell apart. A missing setting therefore defeats that choice. Conversely these instructions suffice for one decision if we can put them into effect together, the report reaches the operator in time and the choices in different groups are independent. One arrangement must actually provide the modes on offer. A switch can take time or change the reference. Include that operation before comparing commands. If committing to a form changes what can be observed, determine the possible readings and settings anew for each commitment.

**Who sets the value?** If one agent selects the mode and another sets the value, what can each tell and [who can issue or override the order](../07-cluster-a-v---constitutional-principles-of-the-kernel/12-a-13---the-agential-role-agency-spectrum.md#a1341---the-core-definition-agential-participation-through-an-exact-system-role-assignment)? Group the cases by what the first agent can tell in time. Where the designer can prescribe a choice, try a mode for each group that is available throughout it. Where the first agent is free to choose, include all promised options together. Follow each through the equipment and the messages. A switch may take effect late. If the choice of mode itself is promised, check that it takes effect too. Group all the resulting situations by what the second agent can tell in time. Include the mode only if that agent can establish it. Keep the inputs the second agent can give that work throughout the group under the mode in force in each case. The same input can have different effects in different modes. An empty list defeats that choice or offer because every input can fail in some case in the group. If choices across groups are independent and the agent can select and apply a surviving input for each group in time, every case is covered. Otherwise check the [joint restrictions](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) too. Where the designer can choose, try another rule for selecting the mode. To rule out the division, exclude every allowed assignment. The same test applies within one organisation. When one controller makes both decisions, check what it retains from the first.

**Which reports could we replace with the same signal?** Hold the other information, timing and means of acting fixed. For each report list the commands that work throughout its group. If the signal no longer tells the operator which of these reports occurred, the commands that remain are exactly the intersection of the lists. A command missing from one list can fail when that report occurs. A command on every list works regardless of which report occurred. If the operator must remain free to choose the form, look for each promised form **after** intersecting the lists. A form available on every report separately may have no single setting that survives. Where the test fails, which cases must the instrument or another source still separate in time? Section 5.1 shows what the sender must still be able to distinguish. Receiving several readings together is a different change. Keep only situations that could give the whole set of readings and find the commands that work throughout those situations. A combination ruled out by the model needs no command in the plan. If it occurs, check the readings and the model (C.16.IR §4.4) before relying on either.

If a command must go out before the last reading, apply the same test to what can be done now. Keep an early move only if the remaining work is possible after each outcome with the information then available. Check for [commitments shared by several decisions](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions).

#### B.5.MPC.IC:4.3 - Which indications can share a signal?

Separate what the instrument can tell from what it passes on. Start with one final command, a fixed physical arrangement and a finite choice of instructions. Suppose the sender can assign any reliable signal to each possible reading, the operator gets only that signal and the assignment changes nothing else. Count different signals, including any meaning assigned to silence at a known time.

For each reading, which instructions work in all situations that could give it? An instruction names a form and a setting, or one setting for each form the operator may choose. Before counting signals, check that the appropriate entry can be used for each form. If the form remains hidden from the agent entering the value, [check for a common input](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic42---decide-when-the-form-of-command-may-change). The sender cannot base the signal on an unobserved fact, even if it would be easy to act on that fact.

For each instruction list the readings it serves. Select enough lists to cover every possible reading. **Each selected instruction needs just one signal.** Agree on its meaning in advance and send the signal of a selected list containing the actual reading. Conversely every successful scheme using only the signal tells the operator what to do for each signal, so its instructions must cover the readings. The fewest lists covering them give the fewest signals. If the form must be fixed first, solve separately for each possible form and compare.

For a small problem take a reading still uncovered. Try each instruction serving it, dropping all readings that instruction serves. Continue until all are covered or a reading has no instruction. Compare the completed choices. Any cover must have taken at least one of the alternatives at each such step. A set of readings no two of which can share an instruction gives a lower bound. Matching it suffices. Pairwise compatibility alone need not give one instruction common to the whole group.

**How much margin would another signal buy?** Suppose we need to stay within a closed tolerance and prefer more room for error. With a finite nonempty set of readings and instructions, find for each feasible pair the margin we can guarantee. Use the least distance, on a common scale, to a tolerance boundary over all compatible effects, including every choice we owe the operator. Use the greatest lower bound if there is no least distance. Compare margins only among instructions that still meet the other terms of the job, including any limits during execution, deadlines or prior commitments about who chooses the form of command.

For a proposed margin keep a reading on an instruction’s list only if the pair guarantees at least that margin. Can we still cover the readings with the available signals? If even zero fails, we cannot promise the tolerance. Otherwise try the distinct margins in decreasing order. The first one we can cover is best: the guarantee of any assignment is the smallest margin among its assigned pairs. Adding a signal helps precisely if it permits a cover at a higher margin. Even with a distinct signal for every reading we cannot exceed the best margin at the most restrictive reading. To preserve the best result **at each reading**, retain only instructions attaining that reading’s own maximum and cover again. Respect any prior commitment to a form throughout (§5.1).

**What if the operator will know more?** Give each signal the meaning of a [rule for using that later information](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943413---what-can-i-prepare-without-knowing-the-answer). For each later fact choose an instruction that works whenever that fact and the signal can occur together. Cover the sender’s possible readings with these rules. Keep earlier commitments the same across the later facts they precede.

Suppose the operator will know the required move when choosing the setting. If the sender knows it before reporting, we can reuse signals for different moves. With free independent assignments the largest of the separate minima suffices and the most demanding move needs that many. If we must fix one form before learning the move, find that largest minimum **for each fixed form**, then compare the forms. Choosing the better form separately for each move could leave us with no single mode to install. If the sender must report before learning the move, each signal needs a rule for all moves still possible with it.

If some signals cannot be given or might arrive alike, follow the proposed assignment through the actual channel. At each received indication repeat §4.2 with everything that can produce it. When changing the report also changes preparation or timing, [compare the resulting arrangements](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) afresh.

#### B.5.MPC.IC:4.4 - Should we set a position or add a movement?

For each form, establish what remains of earlier changes. A target replaces their effect on the quantity it sets only if the operator can reach it. An increment adds to the value then present. Trace later changes and any limits along the way for both.

Suppose a device executes one command exactly once and without error: it reaches the absolute position `q` or adds the increment `c`. Use integer counts on one axis without wraparound. Both operations finish in time. Apply the limits below to the net movement from the specified start to the specified deadline. With a known distance `h > 0` per count and inclusive limits `L` and `H`, round `L/h` up to `m` and `H/h` down to `n`, leaving integers unchanged. If `m > n`, no whole count will do.

For each possible history express the original start as `x` counts from the zero used for execution. Let `u` be the signed movement already made when the new command acts and `v` the further movement after it finishes up to the deadline. Assume no other movement during execution. Neither the possible histories nor their timing depends on the choice of command here.

* **Set the position.** The device ends at `q + v`. Subtract the start. To have `m ≤ q − x + v ≤ n`, set `q` between `m + X` and `n + X`, where `X = x − v`.
* **Add a movement.** The total is `u + c + v`. Choose `c` between `m − U` and `n − U`, where `U = u + v`.

Keep the contributions of **one history** together before taking extremes. For bounded counts still possible on the operator’s information, intersect the intervals. The largest lower limit and smallest upper limit give

* `m + max(X) ≤ q ≤ n + min(X)`;
* `m − min(U) ≤ c ≤ n − max(U)`.

Check for an executable command in each interval you need. With unrestricted integer settings a spread of at most `n − m` in the relevant quantity is necessary and sufficient. For a variable scale or a restricted range, recover the allowed settings in each situation first. If the command affects what else can happen, start again from §4.1.

**Would an exact position reading settle the choice?** If we know the position `y = x + u` from which the device will act, then `X + U = y`. Setting `q = y + c` gives the same endpoint as adding `c`. We still have to find one of them. Knowing the sum need not tell us either term. Moreover a command that fits as a target might not fit as an increment. Check the time available for conversion and execution and any limits on the way.

A delayed instruction to add a known amount can be part of `u` or of `v`. If it will act once by the deadline either way, moving that contribution from one to the other leaves `U` unchanged. The absolute command replaces the earlier position, so only the part **after** the setting still adds to the endpoint. If the earlier instruction can itself set a position, follow [both orders](../09-part-c---kernel-extension-specifications/148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct44---fit-the-last-and-first-interventions-together) instead of counting it as an addition. Section 5.2 compares the two forms when the order is unknown.

##### B.5.MPC.IC:4.4.1 - What does the freedom to choose cost in signals?

Require the same exact move of `k` counts throughout. Suppose a finite nonempty set of pairs `(X,U)` remains possible. The sender can determine the pair when reporting. The operator knows `k` and has no other clue to the pair. Use the free assignment of §4.3. All settings needed below are available, in time and on either route.

Make a table with one row for each possible `X` and one column for each possible `U`. Mark just the pairs that can occur. Across a row one setting `q = k + X` works. Down a column one increment `c = k − U` works. With the same required move throughout, no target serves two rows and no increment serves two columns.

* **Fix the form first.** To set positions we need one signal per occupied row. To issue increments we need one per occupied column. We can choose the smaller number if either commitment is open to us.
* **Let the signal select the form.** Cover the marks with as few rows and columns together as possible. Each signal can direct one target or one increment and so can cover at most one such line. Conversely give each selected line a signal and send either one where two cross.
* **Leave both forms to the operator.** The signal must supply both the row and the column. A separate signal for each occupied cell is necessary and sufficient when the setting for the chosen form can be applied. Suppose instead that one agent picks the mode freely and another must enter a number without learning which mode will apply. Even knowing the cell, that agent needs the same number to work both ways (§4.2). Here `q − c = X + U = (x − v) + (u + v) = x + u`. The same number works in that cell exactly when the count just before execution is zero.

For the middle choice try a row or a column through any uncovered mark and continue as in §4.3. Marked cells in distinct rows **and** distinct columns require different signals. If you find as many such cells as lines in your cover, you have proved the minimum. For a large table use [bipartite matching](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf#page=2). A mark joins a row to a column. A matching selects marks with neither end in common. By Kőnig’s theorem a maximum matching has as many marks as a minimum cover has lines. Given a maximum matching, start from the unmatched rows. Follow marks outside the matching from rows to columns and matched marks back to rows until no further line is reached. Take all unreached rows and reached columns. Every mark from a reached row leads to a reached column. For a matched row, its matched column is the one from which we reached it. Each reached column brings its matched row with it if it has one. A reached unmatched column would give a path on which swapping matched and unmatched marks increases the matching. Thus each selected line meets a different matched mark and all marks are covered. Compare the three choices on the same observations in §5.1.

**What can the sender establish?** Even a sender with the raw readings may have no way to anticipate a later movement. Group the cells by the readings that could actually reach the sender. Still assume the operator has only the signal to go on. For each reading crossing rows, a position setting is out. If it crosses columns too, no command works. If it lies in one column but crosses rows, we have to take that column. Likewise take each forced row. For the middle choice, cover the remaining single cells that still need an instruction. This works because every reading spanning several cells has already forced its only line. For a nonzero tolerance a command can serve several rows or columns. Use the intervals in §4.4 and cover readings with the instructions they actually admit.

#### B.5.MPC.IC:4.5 - Where must a calibration display change?

A calibration service can measure the effect of one step before learning which move the operator will need. A code can tell the operator which command to use for each move. How few codes can we offer?

Suppose the service knows the exact value of one parameter on a bounded closed range, every target is possible throughout and each usable command works on a single closed interval for its target. Take finite lists of targets and commands. A rule covers the intersection of its commands’ intervals. To minimize the number of reliable signals, cover the range with as few such intervals as possible. Any successful scheme covers it. Conversely the reporter can send the signal for any selected interval containing the parameter.

Start at the left end. Among intervals containing it, choose one reaching furthest right. Continue from the end reached until the range is covered. Replacing a shorter extension by this one preserves everything still needed to its right ([C.29.1 §4.4.2, “How few records suffice?”](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn)). With finitely many closed intervals, reaching further without a gap requires an interval containing the end reached. If none covers the start or none extends a still incomplete cover, the guarantee fails. If the commands can be chosen independently, take the furthest reach from that point for each target. The shortest of those reaches is both attainable and the limit for a single signal. If choices constrain one another, compare only feasible combinations. [B.5.MPC §5.1](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc51---construct-a-robot-command-from-a-motion-question) works through the cover and the display test.

**Can the instrument make the switch?** Suppose the selected rules cover successive closed intervals, and two neighbours overlap on `[L,R]`. If every reading error from `−e` to `e` is possible, which true values can give a reading at the switch `t`? For an interior switch with the full error range, the values run from `t − e` to `t + e`. Readings on either side can come arbitrarily close to the same extremes. Both rules must cover that whole interval. Hence `L + e ≤ t ≤ R − e`. Either rule works at the switch. For a rounded display put an actual boundary there. Choose the boundaries together in order. Near a range limit or with restricted errors, use the actual compatible values for each reading. Failure to place the switches rules out that arrangement. To exclude every choice based on the display and target, find a displayed value and target for which no command works throughout.

To design the codes with reading error already known, try covering the possible **readings** instead of the true values. For each reading use only commands that work over the whole range of true values it admits. If these new ranges of suitable readings for the rules are closed intervals, the same argument applies. With a stepped display and finitely many ordered readings, take the first uncovered reading and extend as far as possible, provided each rule serves consecutive readings. If a rule can serve two readings but not one in between, return to §4.3.

#### B.5.MPC.IC:4.6 - Can we rely on the result?

Follow the proposed instructions forward. Work back from the required effect to times when the operator can still act, then through decoding, communication and measurement. Recompute the remaining movement at those times. A longer measurement may reduce reading error but leave too little time to issue a correction.

What would we still have to observe to establish delivery, the order of events or the reason for a failure? An indication sufficient for choosing the command can omit the very distinction needed for that other purpose. Before removing a reading, [check who else uses it](../../dpfs/foundational-thinking-dpf-suite/mmp/28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md#mmp2244---construct-the-changed-way-of-working). If two histories would give the same final reading, [look for a trace](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr43---locate-the-incompatibility-without-guessing-its-cause) before they become indistinguishable.

Stop when a feasible arrangement meets the commission. To recommend one, compare the cost and time of measuring, communicating, keeping command forms available and executing them against the alternatives. If all fail, use the incompatible demands to decide what to change. A smaller stock of signals alone need not save a single operation or shorten the response time.

**What could we afford to pay for another mode?** Compare two workable plans for the same jobs, deadlines and rights. Before crediting a purchase, ask how much work we could already dispense with using the present equipment. Against the best such plan, which observations would actually disappear? Suppose the extra mode costs `F` to provide for the period. On each of `N` occasions it would save an observation costing `a` and require switches costing `b` altogether, including any return to the original mode. If all other costs agree and these costs add, we can pay at most `N(a − b)` without losing money on the change. For `a > b` the fewest such uses needed to recover `F` is `F/(a − b)` rounded up to a whole number. If `a ≤ b`, no number of uses recovers a positive `F`. The saving must cover `F` even at the least favourable possible use if we promise no loss. Count any time spent switching against the deadline on each occasion. If costs are shared or the jobs change, [compare the whole alternatives](../09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction). Section 5.1 shows when the purchase changes which observations we can dispense with.

### B.5.MPC.IC:5 - Archetypal Grounding

#### B.5.MPC.IC:5.1 - A stage has to advance ten divisions

A technician prepares the moving stage of a microscope. Count from the position at the beginning of preparation. The stage must advance ten divisions in all, including any movement while preparing it. Each division corresponds to the same travel. Suppose both forms of command work exactly, the instrument observes the stage just before execution, and there is no further motion except the command.

Each job comes with one of two preparations. In the first, the scale zero is at the original start and the stage may already have advanced zero, one or two divisions. In the second, the stage is clamped at the start and the scale may have been reset so that the start reads zero, one or two. The clamp can be released without moving the stage. Neither preparation changes the spacing of the divisions. The technician knows which preparation was used and can read the scale. The operator sees only the agreed signal. How much must it say?

Here `v = 0`. The row tells us the count `x` for the original position on the scale now in use. The column tells us the movement `u` already made. Each occupied cell shows **target / increment**. A dash marks an impossible combination. Apply §4.4.1 to the occupied cells.

| Start on this scale | Moved 0 | Moved 1 | Moved 2 |
|---|---:|---:|---:|
| 0 | 10 / 10 | 10 / 9 | 10 / 8 |
| 1 | 11 / 10 | — | — |
| 2 | 12 / 10 | — | — |

A report of the current position alone can fail. Reading 2 can mean the end of the first row or the foot of the first column. Even with a choice of form, neither target nor increment works for both.

* **Set the mode before preparation.** Either mode needs three signals. In target mode send the original position’s count on the scale now in use. In increment mode send the movement so far.
* **Let the signal determine the mode.** Send “set 10” for the first preparation and “add 10” for the second. Either works in their common cell. The two cells giving current position 2 have neither row nor column in common, so one signal cannot suffice. The technician need only report the preparation.
* **Leave both modes open to the operator.** All five cells give different pairs of settings. The technician can identify the cell from the preparation and the reading. Send its index.

Suppose the technician knows only the preparation and the operator still gets only the signal. Two signals still solve the middle job. No increase in the number of signals will let the operator demand either mode: the technician would have to supply three different increments on the same information in the first preparation, or three different targets in the second.

**Would one signal suffice for a less exact move?** Keep the two preparations. The operator still gets only the agreed signal. Allow nine to eleven divisions, inclusive, and let the signal specify the mode and setting. Setting 11 gives a move of 11, 10 or 9 as the original position on the current scale runs from 0 to 2. One signal suffices. It cannot give a positive margin: with whole divisions only a move of ten would do, and we have shown why one instruction cannot always give ten. The two signals selecting the mode restore a full division of margin, the most the tolerance allows (§4.3).

**Should we buy the second mode?** If nine to eleven still suffices, setting 11 in target mode already saves the reading. **Require exactly ten divisions again.** Suppose we can prescribe the instruction. We have a drive that accepts only targets. We cannot change the preparations. Each job must start and end in target mode. For the first preparation, set 10 without taking a reading. On a clamped job the only way to learn the starting count is to read the scale. The three possible counts require three different targets, so we must pay for that reading on every such job. We could buy an increment mode, switch to it on clamped jobs and add 10 on release. Suppose both plans can send the signals they need at the same cost and meet the deadlines. Each reading costs €5, switching including the return to target mode costs €2 and adding the mode costs €30 for the term. Other costs agree. Only the jobs prepared with the clamp save a reading. Ten such jobs would pay for the mode. At €4 for both switches together we save €1 per job and need thirty. With fifteen such jobs the new mode therefore saves €15 at the first price and loses €15 at the second, with the same two signals. At €4 for each switch the pair costs €8. The purchase can never pay for itself by avoiding €5 readings. If someone can pass on the starting count for free, or the reading is required anyway, there is no reading cost left to save. Reconsider the purchase under §4.6 whenever the best use of the existing drive changes.

#### B.5.MPC.IC:5.2 - Could we stop counting the people coming in?

A gallery attendant has to bring the number of visitors in the room to 30 for a demonstration. At the start there are 24. A colleague has already admitted a party of four to the passage. They will all enter by the start of the demonstration. The attendant can admit people from another queue. There are enough volunteers, no departures and no other arrivals. We can keep both queues waiting while counting.

Suppose the attendant has to stop admitting from the second queue at a **specified room count**. If all four have arrived before the count and we hold the passage closed while admitting, stop at 30. If none has arrived, stop at 26 and let all four enter. A party divided between the room and the passage requires a setting in between. The final room count is the setting plus the number still to arrive. Can someone tell the attendant that number in time and hold it fixed?

Instead give the attendant two tickets for the second queue. Admit one person per ticket and collect the ticket. Now the total will be `24 + 4 + 2` however the groups interleave. The [balance](../09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) rests on the commitment of all four to enter and on exclusive use of the tickets. A count of four invitations would not suffice.

Now suppose the gallery adds a rule for admission during setup. At most 29 visitors may be inside until the demonstrator takes up a post. Even two valid tickets could let the thirtieth person in too early. Hold back the second ticket until the post is occupied. This works if the demonstrator arrives in time to complete admission and the attendant can tell when to release the ticket. If a different helper brings each ticket, who knows which one to hold? Return to §4.1 before allowing the attendants to act independently.

### B.5.MPC.IC:6 - Bias-Annotation

The instrument designer can see both the test setup and the raw reading. The operator may know the job and see only a lamp. For each indication and job known to the operator, derive the commands that work in every situation still possible. Can the instrument select a signal on what it senses alone? Each signal must leave the promised choices open across the readings compatible with that signal and what else the operator knows (§§4.2–4.3). A reconstruction after the run can silently give both parties the benefit of hindsight.

### B.5.MPC.IC:7 - Conformance Checklist

* Which physical effect is required? What has to hold before it, after it and at the next decision?
* What alternatives were possible at each observation? Which ones can still produce the same report, including an absent or late report?
* At each commitment, who chooses the form and the setting? How can each decide on the information available in time? Do their choices together keep every promised option open?
* What establishes that the observations, computation and settings can be used together? Where does the argument use independence from the command?
* For a minimum, which smaller alternatives have been ruled out? For an assertion about an actual run, what observation supports it?

### B.5.MPC.IC:8 - Common Anti-Patterns and How to Avoid Them

| Temptation | What could go wrong | What to try |
|---|---|---|
| Give one code to each true state. | The sender may have no way to identify that state. | Assign codes to obtainable readings. |
| Keep the best command for each case. | The operator may have to choose before learning the case. | Start with the whole group left open by each report. |
| Combine the largest movements before and after the command. | The same old movement can get counted twice. | Take the total within each history before finding the largest one. |
| Buy the finer display. | The missing distinction may already be lost at the sensor. | Try the command with the full indication first. |
| Let the operator switch modes freely. | The report may suffice for only one mode. | Check each mode through the switch. Can whoever enters the value distinguish the modes in time or use one input across the modes still possible (§4.2)? |

### B.5.MPC.IC:9 - Consequences

An operator can sometimes act without estimating the quantity that first seemed indispensable. A supplier may then be able to offer a simpler indication. But the saving can depend on keeping two modes available or giving up the right to select one. Revisit that price when equipment, rights, timing or acceptable error changes.

### B.5.MPC.IC:10 - Architectural Rationale

A physical model and a measurement relation can both be adequate while no available reading tells the operator what to do. Starting with a fixed command form can hide an alternative with a different need for information. Work back from the same physical result through each operation still open. This makes it possible to change the instrument, the way of acting or the time of commitment without silently changing the job.

The same comparison works for the stage and the gallery because the admitted movements or arrivals support an addition, a target overrides an earlier value where it can actually be reached, and the timing determines which effects remain. The readings, the means of stopping at a target and the evidence of completion have to be established anew.

### B.5.MPC.IC:11 - SoTA-Echoing

**Must we reconstruct the physical state?** [Sakcak, Weinstein, Timperi and LaValle, *Minimally sufficient structures for information-feedback policies*, Theorem 3](https://arxiv.org/pdf/2502.13852#page=13) relate a sufficient sensor for a reactive policy to the decisions it must distinguish. Sections 4.1–4.2 **adapt** that test to look for a workable command before commissioning state recovery. Retain the richer estimate when other decisions or a required explanation need it. If the same reading calls for different actions at different stages, check what history the controller must keep.

**How small a report can we use?** [Wang and Javed, §3.2, Proposition 2](https://www.mdpi.com/1424-8220/26/23/7745) cover observation histories by feasible final control sequences. Section 4.3 **adopts** that minimum for freely assignable signals, with one remaining command here. In their §5.7, Figure 7b, three distinct messages suffice for recovery in two comparisons at the known calibration phase `1/8` with the same earlier control policy. Both use the latest temperature bin to select the message. When the choice also uses the exact actuator state reconstructed from the applied commands given the initial state and actuator response time, a fourth option increases the attainable margin. With just one optimally chosen threshold bit about that state alongside the bin, it does not. The same bit need not suffice at another phase. To find how many signals a specified margin requires, use the same distinction here. Repeat the cover at the tighter tolerance, keeping open every form of command the operator may choose (§§4.2–3, 5.1). Using one code per observed history may be simpler but can retain irrelevant distinctions. For the two exact command forms, §4.4.1 **adapts** this construction, turning the search into the row and column problem in [Goemans, Theorem 1 and its construction](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf#page=2). That shortcut relies on a single row or column for each command. Reopen it when tolerances widen or the equipment couples the choices.

**What if we owe the operator a choice?** [McFassel and Shell, *Reactivity and statefulness*, Definition 13](https://cse-robotics.engr.tamu.edu/dshell/papers/ijrr2022abs.pdf#page=12) allow an observation to offer a set of actions, each of which can make progress. Section 4.2 **adapts** this idea to a promised choice of command forms. Instead of choosing one feasible action, find a setting for every promised form on the same report. For the exact move in §5.1, leaving the operator both forms takes five signals instead of the two that let the sender choose the form. Recompute the offer if using a mode changes the next observation or the remaining work.

### B.5.MPC.IC:12 - Relations

* [B.5.MPC §4.3](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression) connects the settings to an interpreted mathematical relation. When the sender must report before learning the target, use §4.5 above to place each switch where the rules on both sides still work despite reading error. The [calibration example](26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc51---construct-a-robot-command-from-a-motion-question) tests whether the display can make those switches. [B.5.MPC.R §5.4](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr54---a-motion-command-changes-its-unit-and-starting-point) compares what to hold fixed to use a target or an increment when a change of zero could conceal motion.
* With the required distinction known, [C.16.IR §4.5](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir45---choose-the-useful-return) takes it back to what the instrument can resolve. [C.29.3 §4.3.1](../09-part-c---kernel-extension-specifications/63-c-29-3---computational-realization.md#c293431---which-command-can-i-issue-before-i-know-the-target) works back through execution to what can be sent before learning the target.
* If the report changes who can act, [C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) revisits the division of decisions. [C.28.IE §4.3](../09-part-c---kernel-extension-specifications/59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie43---which-interventions-can-we-allow) helps arrange the intervention so that someone else can establish what happened.

### B.5.MPC.IC:End
