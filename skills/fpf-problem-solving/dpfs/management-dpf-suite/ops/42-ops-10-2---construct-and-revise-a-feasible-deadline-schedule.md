## OPS.10.2 - Construct and Revise a Feasible Deadline Schedule

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### OPS.10.2:1 - Problem frame

**Use this when** particular work must deliver particular results by particular times, but a list of tasks and estimated durations does not establish whether the work fits. Two ready tasks compete for one specialist. A test needs an uninterrupted window. A delayed input changes which remaining operation can now postpone delivery.

Determine whether the required operations can fit their time and resource conditions. A feasible schedule shows how to meet the deadline. A sufficient bound or complete search can show that no such schedule exists. If neither result is available, state what is still unresolved. For a feasible plan, determine which delays it can absorb. Reconsider affected results when a condition changes.

**First useful move.** Name the recipient's completion event and deadline. Trace the remaining operations to that event, including required handovers and acceptance. Identify the performers, equipment and calendar windows shared by the operations. OPS.11.1 supplies that operating account; OPS.15.1 supplies event and clock interpretation.

**Practical gain.** The planner can state what should start when, which reservations matter, how much postponement is still possible under the chosen arrangement, and what change could recover a threatened commitment.

This method addresses finite delivery timing within the broader capacity and service question of OPS.10. Its subject is the proposed schedule, not the performed work or a new customer promise. Use an adequate existing schedule directly when its conditions still answer the question. Use OPS.10's demand and capacity analysis when the question instead concerns sustained throughput or a distribution of future delays.

The elementary cases need time intervals, arithmetic and a dependency diagram or equivalent list. A large search may need a scheduling specialist. For known jobs and durations, a deterministic calculation can answer the finite scheduling question.

### OPS.10.2:2 - Problem

A dependency diagram can allow work to proceed in parallel while both branches require the same operator’s uninterrupted attention. A resource total can fit a day while a continuous operation fits none of its open windows. A priority rule can produce a late plan even though another order meets the deadline.

A second error arises after a plan has been obtained. Its apparent spare time is spent independently by several participants, or a once-critical sequence continues to determine priorities after resource access has changed. The practitioner needs a construction that connects the proposed times, their feasibility, the reserve being used and the conditions requiring revision.

### OPS.10.2:3 - Forces

| Force | Tension |
| --- | --- |
| Early results and shared resources | Advancing one result can postpone another. |
| Compact model and consequential detail | Whole-operation durations are convenient, but attendance phases or calendar gaps can decide feasibility. |
| Fast plan and strong conclusion | A useful candidate may be easy to obtain; optimality or impossibility needs an additional argument. |
| Deferred starts and protection | Waiting can reduce aging or premature work while consuming opportunities to recover delay. |
| Stable coordination and changed facts | Keeping appointments has value, but preserving an invalid order can lose the delivery. |

### OPS.10.2:4 - Solution

Recover the recipient’s result and deadline and the operations needed to deliver it. Identify what enables each operation, which resources it occupies and the usable calendar windows. Seek a feasible schedule or a sufficient obstruction. A failed placement leaves other allowed schedules open unless a bound or complete search rules them out. For a feasible plan, calculate the start windows and delivery reserve needed to compare early work, postponement or protection. When a condition changes, retain completed facts, reconsider the affected dependencies and resource competition, and return the consequences to whoever can set priorities or authorize release.

#### OPS.10.2:4.1 - Recover the delivery question and remaining work

State the result that must be available, its deadline and its waiting origin. An internal completion can precede transport, approval or receiving acceptance. Include those operations when the promise needs them.

Distinguish the binding timing conditions from what the recipient wants to improve. Can we meet all the agreed dates? Would the recipient gain more from an earlier first delivery or from finishing the last order sooner? These choices can require different sequences ([§5.2](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10252---a-failed-short-task-priority-is-not-an-impossible-deadline)). If the recipients cannot all receive their earliest possible results, use OPS.7 for priority and any change to existing promises. For a new promise, check what the service can support (OPS.13) and who can commit it.

For each remaining operation, recover its readiness event, required predecessors, duration or bounded scenario, eligible resources, and whether it can be interrupted. Include setups, transfers and known return work when they consume relevant time. Retain completed operations and work already under way as facts; estimate only their remaining requirements.

Where several orders can [use one result](45-ops-11-2---decide-which-requests-can-share-a-job.md#ops1125---archetypal-grounding), schedule the work once only if each recipient can accept and use it in time. Where each order needs its own performance, ask which preparation or processing it could still share. Even in a batch, keep the completion and evidence needed for each order. Count common setup or equipment time once per actual use and reserve each resource for its part of the work, including any simultaneous use.

If the grouping itself is open, [choose the jobs and their times together](45-ops-11-2---decide-which-requests-can-share-a-job.md). A fully booked schedule can change when a recipient can use another job’s result.

Qualify the duration before calculating a schedule. Recover the execution conditions and whether the quoted time includes waiting or deliberate protection against overruns. A protected task commitment is not, by itself, a measure of the time the work takes. Keep work and required waiting in the timing model, and identify protection already included before reserving more time for the same delays. If that split is unknown, obtain a supported estimate or compare explicit duration scenarios; cutting every quotation by the same percentage does not recover the missing basis.

Keep the finite work list at the detail the decision needs. Separate the phases whose resource needs differ when that distinction could change the schedule. If an uncertain duration affects feasibility, the scope of the service claim or a choice between plans, compare supported bounds or obtain that particular input. A full event history is unnecessary when the supplied conditions already settle the schedule.

#### OPS.10.2:4.2 - Construct precedence, occupation and calendar conditions

**Which event has to wait?** Find the part of the work that uses the earlier result. What could begin without it? What could continue, and what could finish? For each dependency, name the two events and the minimum delay between them. A partial handover can move the first event earlier if the recipient can use what arrives. Now consider the receiving work. A decision needed to release a result can leave its preparation open.

For an uninterrupted operation i with start s_i and duration p_i, its finish is f_i = s_i + p_i. A finish-to-start link with delay l puts the bound s_j ≥ f_i + l on the next start. A finish-to-finish link puts f_j ≥ f_i + l on the finish instead. With zero delay the linked events can coincide. Use the actual events also when the earlier one is a start. At a join, satisfy each incoming bound. If part of the receiving work needs the result earlier, link to that part.

Resource sharing adds a different condition. Two operations requiring the same exclusive resource cannot occupy it at the same time. Their order is a choice unless the operation already fixes it. For a pool, check how many eligible members are needed simultaneously; one free but unqualified person does not supply the required capability.

Recover each occupation separately. For partial attendance, relate the start and end of each required attendance interval to the operation it supports ([§5.3](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10253---shared-attendance-still-permits-machine-overlap)). Apply each resource's capacity and calendar to its own intervals. Use half-open intervals, including the start and excluding the finish, when a resource can pass immediately to the next operation.

Distinguish three calendar conditions that require different placements:

- A continuous occupation must fit wholly inside an available window.
- Work that may pause can accumulate processing across open windows, with any restart cost included.
- Work during an absence requires a phase that can proceed without the absent person.

A rule allowing an operation to start during working hours does not establish that its later occupied hours are available. Where several resources are needed together, find a window in which their required occupations are jointly possible. Fix the resource assignments and other reservations. Check that concurrent phases do not exceed the resources assigned to this operation. For each assigned resource, use its uninterrupted free windows, joining any contiguous windows that permit continuous work. Suppose a phase must occupy the resource from *a* to *b* time units after the operation starts. To fit in a free window from *u* to *v*, the operation must start no earlier than `u − a` and no later than `v − b`. Every such start fits if both boundaries are allowed. Discard empty ranges. Combine the ranges from alternative windows for the same occupation. Keep starts common to all required occupations and compatible with the event bounds ([§5.4](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10254---a-calendar-gap-makes-final-margin-unusable-for-a-test)).

Check that the precedence relations can be satisfied. A finish-to-start cycle with positive total required duration and delay is an obstruction. When the work actually revisits a station, represent the later visit as a later operation rather than requiring one operation to precede itself.

MMP.10 supplies the joint formulation. Keep the operational reason for a condition recoverable: actual precedence, chosen resource order, calendar closure, admission policy or deadline. A chosen order can be reconsidered without pretending the technological route changed.

#### OPS.10.2:4.3 - Place the work and distinguish the resulting conclusions

For a small case with finish-to-start links, start with operations whose predecessors have been placed. Choose an eligible operation. Try its earliest jointly available start once ready. If the window has no first instant, try a permitted start inside it. Reserve the intervals it uses and continue. Several reservations may fit within one long machine operation when its attendance phases allow other work.

At a resource conflict, compare the competing orders. A near deadline or a long downstream continuation can guide the first attempt. Preserve alternatives when that first attempt fails or gives an inadequate result. Inserting work into a gap, leaving a resource temporarily idle, or changing an uncommitted order can permit a schedule that a simple dispatch rule misses.

With a fixed order and continuous availability, work forward through the event bounds. For finish-to-start links, take the latest of the operation's own ready time and each predecessor's finish plus its delay. For a finish-to-finish link, subtract the receiving operation's fixed duration from the bound on its finish to obtain a bound on its start. When the earlier event is a start, count the delay from that start. For fixed durations, no interruptions and an acyclic order, the largest of these bounds gives the earliest start if equality is allowed. Carry a strict bound forward through each required delay. If bounds tie, one strict bound excludes the endpoint. Include any chosen resource order. For partial attendance, connect the occupied phases. With calendars, find a window that fits and carry the new times forward.

Check the complete candidate against every required operation, precedence, occupation, calendar and completion event. A feasible assignment is a witness that the modeled work fits; the participants must still have the stated access and capability.

Use cheap necessary bounds before a larger search. A required dependency chain cannot finish faster than its ordered work permits. A resource cannot supply more mandatory occupation than its available capacity in the required window. A continuous operation cannot use several disjoint short windows as one long window. Passing these bounds does not construct a schedule.

**Where must demands coincide?** Work forward from readiness and back from the due event, including handovers and following work. A task of duration d that must finish strictly before T must start strictly before T − d. For each continuous occupation, find an upper bound s on all feasible start times and a lower bound f on all feasible finish times. When s < f, every feasible placement occupies the resource between s and f, even if neither bound is attainable. Check endpoints under the rule for release and reuse. Add the demands of all such compulsory parts on the same resource at the same time. An excess rules out the arrangement. The movable parts can still clash.

**When does capacity settle the question?** Suppose n jobs are ready together. Each occupies an equal share of one resource for the same uninterrupted duration d > 0. The resource has room for at most c jobs and can serve any c together, c ≥ 1, and each place is immediately reusable. With no other constraints, the least time needed is `d × ⌈n/c⌉`. Run successive groups of up to c. Could staggered starts finish sooner? In any feasible schedule assign jobs in start order to c places. Each new job finds a free place, since otherwise it would exceed capacity. Some place must serve at least ⌈n/c⌉ jobs in succession. Check whether a finish at the deadline counts. [How much cache space do three exports need together?](../../engineering-dpf-suite/kcae/20-kcae-compose---connect-contributions-to-a-feasible-whole-res.md#kcaecompose52---three-jobs-on-one-cache)

**How many jobs must we be able to run at once?** Start with jobs the dispatcher can place. Take a finite timetable of equal slots. Each job occupies one place for one slot. A place might be an assessor’s time or a machine that can take any of the jobs. The same number of places is available in each slot. Any free place can take any job and can move straight to another in the next slot. For each job mark the slots in which it can be done, from readiness through the last start that permits timely completion. Include any time needed for delivery in finding that last start. An empty list rules out this arrangement. Suppose each list occupies consecutive slots, with no other restrictions.

Take any block of consecutive slots. Count jobs whose **entire list** lies in that block. Divide by the number of slots in the block and round up. Even if we do every other job outside the block, we need at least this many places in parallel. Take the largest count after division and rounding over all blocks. An empty workload needs no places.

To see that this many suffice, at each slot fill the available places from the waiting jobs, giving priority to those whose last slot comes first. Suppose the first missed deadline comes at the end of slot b. Every place in b must have gone to a job due by b. Look back for the last earlier slot when we used fewer than all the places on jobs due by b. Take the block **after** that slot through b, or from the beginning if there was no such slot. Every place in the block went to jobs due by b. All of them, and the missed job, must have become ready within the block. If they had been ready before the block, the rule would have served them by the preceding slot. So the block had more jobs confined to it than places. That contradicts the choice of capacity.

This gives a minimum for the specified workload. To run the rule, we need to know the last slot of each job when we assign priority. To promise enough capacity before requests arrive, establish which bursts the promise covers. With gaps in a job’s permitted slots, [try assignments to the actual places](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp471---can-we-assign-the-work-before-we-know-who-will-have-access).

**Who chooses when a job runs?** Under the same conditions keep the dispatcher’s jobs and their windows fixed. Now add jobs for which a customer chooses the exact slot. For each such job take the nonempty list of slots on offer. The same customer may choose for several jobs. What combinations of selections must we honour? Suppose at least one is possible. The set of possible combinations must be independent of how we schedule the work. We are finding enough places for every permitted selection. An estimate of normal demand answers a different question.

**Can the dispatcher assign jobs at the start of each slot?** Suppose the dispatcher knows which jobs are ready and their last usable slots by then, including demands for that slot. For each nonempty block of consecutive slots add two counts.

* How many of the dispatcher’s jobs have to fit entirely inside it?
* How many customer jobs could be called for in it, at most, in **one** permitted combination? If the time of each job can be chosen independently, count each of these jobs whose list has at least one slot in the block. One combination can put all of them in the block, possibly in different slots. For linked choices find the largest number of jobs that can be demanded there together.

Divide the sum by the length of the block and round up. Take the greatest result over all nonempty consecutive blocks. Take a block that gave that greatest result. There is a permitted combination in which customers demand all the jobs in the second count there. Together with the first count, they rule out any smaller capacity. Why does it suffice even if later choices are unknown? A job called for in a particular slot is ready and due in that slot. Its list now has one entry even if the customer could have selected from widely separated times. In every possible course of orders, each block has room for all jobs confined to it. Give priority to the earliest deadlines as above. A miss would contradict the bound for some block. The rule never needs to see a later order.

**Must we fix the dispatcher’s entire schedule in advance?** Group the combinations by what the dispatcher can tell at the time of commitment. Take one such group. The same assignments must work for all its combinations. In **each slot** keep as many places free as customers could demand together in that slot. For a block add up these reserves, then add the dispatcher’s jobs confined to it. Divide, round up and take the greatest result over blocks as before.

Why add reserves that might never be used together? If an appointment takes a place we may need in that slot, we cannot move it when the demand arrives. Conversely, with the capacity just found, each slot has at least its reserve. Once we set the reserves aside, every block still has room for all the dispatcher’s jobs confined to it. Schedule these jobs in advance in order of earliest deadlines among the jobs ready in each slot. In the missed-deadline argument count the places **left** in each slot. The proof works even if their numbers vary. If we must set capacity before the dispatcher learns which group applies, take the largest of the groups’ minima. One dispatcher may know the totals for each hour without knowing who will come.

A choice of delivery time may still leave several slots for the work. Derive the jobs and their windows for each permitted order before trying either count. If one job can satisfy several orders, [which jobs are still due](45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11242---choose-the-work-to-share)? If only some assignments must be made early or dispatch itself changes what can be ordered, [compare what the same plan can still deliver](47-ops-13---align-commitments-resources-and-service-outcomes.md#ops134---solution).

Return the actual strength of the result:

| Obtained result | Supported conclusion |
| --- | --- |
| Complete feasible schedule meeting the dates | Those dates are attainable under the stated conditions. |
| Feasible completion C and a lower bound L on completion time valid for every permitted schedule under comparison | If a minimum exists, L ≤ earliest completion ≤ C. Even when L cannot be attained, no such schedule finishes before L. If C = L, this plan finishes as early as possible. |
| Necessary condition incompatible with the deadline, or a complete valid search excluding every permitted schedule | The deadline is impossible within that modeled arrangement. |
| Search stopped with a feasible schedule and alternatives still open | Keep the schedule and all established bounds. Whether it is best remains open unless the bounds or another argument settle it. |
| No feasible schedule found by the priority rule, restricted sequence or interrupted search, with no proof excluding all alternatives | Feasibility remains open. |

CMP.4 supplies justified search when the operational choices remain numerous. CMP.5 supplies relaxations and bounds. Use an adequate existing bound or schedule. If a specialist must develop one, supply the relevant resource and calendar conditions and the conclusion to establish.

A suitable plan or sufficient obstruction can settle feasibility. If asked for the best plan, give the grounds for optimality or state which gap remains. For optional optimization, weigh the improvement still possible in the schedule or bound against the work it would take.

#### OPS.10.2:4.4 - Derive time reserve and conditional criticality

First state the event against which reserve is measured. If the proposed final completion is C and its deadline is D, D-C is the plan's final margin. If C exceeds D, or equals a deadline that must be beaten, this plan fails. Another plan may still work.

For an acyclic network with fixed durations, inclusive bounds, continuous availability and no resource conflicts, use the early starts from §4.3. Work back from the selected final time T, retaining any earlier deadlines. **Which event on the receiving job sets the limit?** For a finish-to-start link, subtract the intervening delay from the successor's latest start. For a finish-to-finish link, subtract it from the successor's latest finish. Either gives a latest permissible finish for the preceding operation. If the link constrains its start instead, apply the bound to that start. Use the tightest of the applicable bounds, converting a finish to a start by subtracting the operation's duration. [Follow a change in the event that needs the result](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10251---a-deliverable-with-a-join-and-shared-deadline-margin).

Latest start minus early start is the total float relative to those targets. For free float, hold every successor at its early start. Work back over the links as above and find the smallest postponement allowance they leave. Check any separate deadline on the operation before using that allowance. Retain the delays between the linked events and include delivery as a final event where appropriate.

**May we use the whole difference?** With strict bounds, carry each excluded endpoint back through the subtraction, also when it ties an inclusive limit. Compare the lower and upper bounds on the start. If they coincide, a start is possible only if both allow equality. If the upper end is excluded, postponement from a scheduled start must stay strictly below the difference to that end.

When only the final event governs this calculation, setting T to the earliest final completion identifies zero-float paths controlling that completion. An earlier intermediate deadline can instead give zero float to work protecting that intermediate event; identify which event the result concerns. Using a later final deadline adds delivery margin where other commitments permit it, so an operation on the longest precedence path can have positive deadline float. Several longest paths can exist. Serial operations may draw on the same margin, so their individual floats are not independent allowances to add together.

With shared resources, retain the selected allocations and orders when making the timing calculation. For whole-operation exclusive occupations, add the chosen resource-order relations to the precedence network; its timing is conditional on those orders. For partial occupations or calendars, use the corresponding phase and window constraints. A different allowed order or calendar can change the controlling sequence.

To assess a proposed postponement, hold the stated commitments fixed, delay that start, and refit the affected work. Identify the latest feasible placement or the set of feasible start windows that still meets the protected event. Calendar gaps can make intermediate start times infeasible even when a later window exists. A backward arithmetic pass that ignores those gaps supplies no usable postponement permission.

Call a sequence critical for a stated plan, resource order and target event. Test a claimed critical operation by varying its duration or availability and recalculating that event. Shortening just one of two paths tied for last can leave completion unchanged. A throughput bottleneck limits sustained flow under a workload. A different condition can govern the first result by a deadline. Use OPS.9 to diagnose the constraint on the result in question.

#### OPS.10.2:4.5 - Choose early work, deferred starts and protection

Compare start policies inside the feasible windows. Starting earlier can reveal problems and retain recovery time. Deferring can avoid aging, premature expenditure or work invalidated by a later input. Retain the recipient's original waiting boundary in either comparison.

When protection is needed, name the event and disturbance to be absorbed. Choose an internal target earlier than the commitment, or reserve time before a consequential join. Determine its amount from the delay scenario, supported bound or risk model that matters to the decision. A final margin is available time; calling it a buffer adds a policy for preserving and using it.

When several operations protect the same delivery, compare keeping their individual protection with placing protection before the common delivery or a feeding join. Revise the operation estimates and protection together, preserving the required work, intermediate obligations and execution conditions. Size the shared protection for the joint delays it must absorb: delays that can occur together cannot be treated as mutually exclusive. Check the new plan and the participants' release and handover rules; moving reserve into one place does not make it available before every earlier commitment. Keep or restore local protection where the joint arrangement cannot protect that earlier result.

If a duration can change, distinguish when the change affects the work from when each participant can tell. At each decision, work out how far the work could have progressed in each case. Choose [one action for the cases the participant still cannot tell apart](45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11243---decide-what-to-settle-before-the-next-report). For a guarantee, that plan must meet the date in every case. For a probability target use a sufficient bound or a qualified model of durations and dependence (OPS.10.1).

**Which delays can share the reserve?** Consider a fixed acyclic order with only finish-to-start links, fixed release times at which work may start, nonnegative minimum lags that may be met exactly and no calendar gaps or further resource conflicts. The only other timing constraints are deadlines on finishes. Allow a stated set of joint increases over the planned durations, independent of the starts chosen. Task readiness and predecessor completions are observable in time to start as soon as these conditions allow.

For each deadline take every path to the required finish. Start with the release time of the first operation on that path, add the planned durations and lags along it and subtract the result from the deadline. The extra time on that path must fit this margin in every allowed combination, because work along that path cannot finish sooner than the links permit. At a strict deadline it must be smaller than the margin. Add only delays that can occur together. Check paths from intermediate releases too.

This condition suffices. Start each operation as soon as its release and all predecessor bounds permit. Each finish is the largest of the path totals to it with the actual durations: extend each incoming path by the required lag and duration and include the path starting with this operation’s own release. Thus if every path stays within its limit, this one rule meets all the dates without knowing future delays. A path that violates its limit rules out that assurance for this order ([§5.1](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10251---a-deliverable-with-a-join-and-shared-deadline-margin)).

After inserting protection, recheck resource and calendar feasibility. Earlier starts can displace other reservations. Final margin cannot restore access after an earlier closure. For independent promises, check all the delays their holders can impose together.

Return the selected target times, reserved intervals and response to reserve consumption to OPS.8 for release and protection. OPS.7 uses the delivery consequences for priorities; use OPS.14 when the start policy or its economic justification depends on a financial comparison.

#### OPS.10.2:4.6 - Reconstruct the affected remainder after a change

At the current time, retain actual starts, completions and ongoing occupations. Replace the changed duration, readiness, access window, required operation or commitment. Do not restart completed work or shorten an uninterrupted operation merely to recover the former finish date.

Follow the changed operation through both its successors and the resources it shares. A task outside its precedence descendants can still lose a resource window. Include resulting admission changes and downstream joins; widen the affected set until its remaining boundary conditions are unchanged.

Try retaining unaffected reservations and the useful parts of the former plan. Refit the affected work under those commitments. If that restricted repair fails, identify which still-changeable reservation or resource order could matter and compare a broader rearrangement with its coordination cost. Failure while preserving the old order excludes only that restricted repair.

**What will we be asked about the superseded plan?** Before moving a reservation, identify what someone will need to establish. For an earliest schedule under §4.5 with one missed inclusive deadline, keep the size of the miss. To see which single reduction could save that delivery, [find which steps every late path shared](../../../sections/09-part-c---kernel-extension-specifications/118-c-39-wi---discover-worthwhile-method-improvements.md#c39wi43---relate-local-savings-to-the-encompassing-work). How much time could we have saved at each without changing any other duration, release or dependency? A step shared by all the late paths would suffice if it could save at least the whole overrun. For several reductions together, include steps on just some of the late paths. At each join keep the latest arrival for each set of steps we may be able to shorten along the way. A joint proposal works for this deadline if the saving on each set covers the overrun of its latest path. Check that all the proposed changes can be made together. If changing the order or reallocating a resource was an option, retain the availability, authority and commitments needed to reconstruct those alternatives. For a question about actual dispatch, preserve how and when the dispatcher learnt of readiness and what triggered the start. Otherwise the new schedule can hide an option open to the dispatcher then or make a later option look available earlier.

Recompute completion times, feasible postponement windows and protected reserve. Compare alternatives for the same recipient events and deadlines. If a commitment has changed, use the terms now in force for the remaining work. Judge earlier performance under the terms that applied then. Report what that comparison establishes, such as a changed start or allocation, reserve consumed, an obtainable operating remedy, a commitment needing reconsideration, or an unresolved scheduling choice. Retain unaffected model and calculation results whose premises still hold.

### OPS.10.2:5 - Archetypal Grounding

#### OPS.10.2:5.1 - A deliverable with a join and shared deadline margin

**Example of finding the last moment to supply evidence.** A report needs preparation P, taking four hours, and evidence extraction E, taking two. Different people can perform them concurrently from time zero. Review V takes three hours and can start only after both finish. Release R takes one hour after review. These resources are independently available, durations are known, and release completes delivery. The deadline is hour ten.

| Operation | Predecessors | Earliest interval | Latest start for delivery at 10 | Total float |
| --- | --- | --- | ---: | ---: |
| P | None | 0-4 | 2 | 2 |
| E | None | 0-2 | 4 | 4 |
| V | P and E | 4-7 | 6 | 2 |
| R | V | 7-8 | 9 | 2 |

The precedence path P-V-R takes eight hours and controls earliest delivery. E has two hours of free float before its delay moves V's early start. Starting E at hour two preserves delivery at eight and may avoid producing an input earlier than useful. Starting it at four instead gives V at 6-9 and R at 9-10, consuming all final margin.

P, V and R each have two hours of total float against ten, but they share those hours. Delaying P by two moves V to six and R to nine; another two-hour delay of V would miss the deadline.

Now allow preparation and review each to take up to two extra hours (§4.5). The P–V–R path has room for two, the E–V–R path for four. If only one operation can overrun, starting each operation as soon as it is ready still gives delivery by ten. If both can overrun by two, P–V–R alone needs twelve hours. One extra hour of review and one of preparation together would still fit.

Return to the planned durations without the overruns. To preserve one hour before the external deadline, use an internal delivery target of nine. The latest starts become P at one, E at three, V at five and R at eight. They jointly give one feasible deferred plan with the intended final reserve. It does not protect against a two-hour overrun in preparation: starting at one would put its finish at seven, review at seven to ten and release at eleven. To cover that possibility with the same resources we must start preparation at zero.

**When does the reviewer need the evidence?** Keep the ten-hour deadline, three uninterrupted hours of review and the one-hour release. Change only the point at which review needs the extract. Suppose the reviewer can perform the whole review without the extract but may sign off only once it is attached. Attachment and sign-off take no additional time. The reviewer signs at the end of the three hours. Review can still run from hour six to hour nine. The extract can arrive at nine, so extraction can start at seven. If only the last hour of review uses the evidence, the extract has to arrive by eight and extraction can start at six. When the whole review depends on the evidence, the original latest start of four applies. All three arrangements give the same earliest delivery at eight. That date alone cannot tell you how long extraction can wait.

**Return to the earliest starts in the original plan**, with both inputs needed at the start of review. At hour two, preparation is found to need three further hours instead of two. E is already complete. Continue P to five, then V at 5-8 and R at 8-9. The new final margin is one hour. The changed estimate requires replanning the remaining preparation and its successors; E's completed result remains available.

#### OPS.10.2:5.2 - A failed short-task priority is not an impossible deadline

Two jobs are ready at zero. U needs three hours of one specialist followed by seven hours of unattended equipment work. V needs two hours of that specialist followed by one unattended hour. The equipment is different for the two jobs, all resources are continuously available, and both results are required by hour ten.

Doing the shorter specialist task first gives V at 0-2, its equipment at 2-3, U at 2-5 and its equipment at 5-12. That plan misses the deadline.

Doing U first gives specialist intervals U at 0-3 and V at 3-5. U's equipment runs at 3-10 and V's at 5-6. Both dates are met. U's own required chain takes ten hours, so the plan also attains the lower bound for the last completion.

In the first plan, the specialist phase of V holds up U. An extra hour of unattended work on V would still let U finish at twelve. In the second plan, V can finish well before U. That criticality was a consequence of the selected order. Five hours of specialist demand alone revealed neither the successful order nor the ten-hour completion. If we just wanted the first delivery, the shorter task first gives it at three rather than six (§4.1).

#### OPS.10.2:5.3 - Shared attendance still permits machine overlap

Five orders arrive at zero. Each needs A for two hours and then B for three, with order 1-5 on each station. Each station has one continuously available machine; there are no setups, returns or other work. B completion makes an order ready for its customer. No operation is interrupted. Admit the first two at zero and the next order immediately when a B completion frees one of the two places.

With independent station resources, earliest A intervals are 0-2, 2-4, 5-7, 8-10 and 11-13. B finishes at 5, 8, 11, 14 and 17.

Now both stations use one operator. A requires continuous attendance; B requires attendance only in its first hour and holds its machine for all three hours. The old A intervals conflict with B attendance. For a B start at time *s*, reserve the operator from *s* to *s* + 1 and the machine from *s* to *s* + 3 (§4.2). This gives the following plan:

| Order | Admission | A with operator | B with operator | B unattended | Completion |
| --- | ---: | --- | --- | --- | ---: |
| 1 | 0 | 0-2 | 2-3 | 3-5 | 5 |
| 2 | 0 | 3-5 | 5-6 | 6-8 | 8 |
| 3 | 5 | 6-8 | 8-9 | 9-11 | 11 |
| 4 | 8 | 9-11 | 11-12 | 12-14 | 14 |
| 5 | 11 | 12-14 | 14-15 | 15-17 | 17 |

At hour two, start B1 before A2; then place A2 inside B1's unattended phase. Repeating that choice keeps B working continuously. The operator's intervals do not overlap, and no more than two orders are admitted and unfinished.

B cannot begin before hour two and must process five orders sequentially for three hours each. Every completion therefore satisfies f_Bi >= 2+3i; the plan attains all five bounds. The shared operator changes starts at A without delaying any recipient result.

Customer times average eleven hours. Internal times are 5, 8, 6, 6 and 6 hours, averaging 6.2; the remaining average 4.8 hours occurs before admission. These quantities retain their different event boundaries.

#### OPS.10.2:5.4 - A calendar gap makes final margin unusable for a test

A maintenance test becomes ready at hour two. It needs a rig and an engineer together for three uninterrupted hours. A separate analyst then needs one hour to issue the acceptance result and is available throughout. The rig is available from two to ten; the engineer from zero to five and from six to ten. Acceptance is due at eight.

To leave an hour for acceptance by eight, the test must finish by seven. From §4.2, the rig allows starts from two to seven. The engineer allows starts from zero to two or from six to seven. Readiness and the deadline limit starts to two through four. The only common start is two, so the only attainable test finish meeting that limit is five.

The test fits at 2-5 and acceptance work at 5-6. The final margin is two hours, but the test cannot be postponed by one hour: 3-6 crosses the engineer's absence. The next complete test window starts at six, giving acceptance at ten. Within the original deadline, the margin can postpone the analyst's work, not the test.

Before execution, the engineer's first window is shortened to end at four. Up to the deadline bound of seven, the rig and engineer are available together from two to four and six to seven. Those three hours contain no continuous three-hour interval. This excludes acceptance by eight. The earliest remaining test is 6-9 followed by acceptance at 9-10.

The obstruction identifies a useful remedy to investigate: restore attendance through five or obtain another qualified continuous window ending by seven. Merely reporting three available engineer-hours, or silently allowing the test to pause, does not answer the stated operation. Apply §4.3 before trying a new order. Even ignoring the engineer’s calendar, the test must start by hour four and cannot finish before five. It needs the engineer throughout that intervening hour. A later opening cannot replace it.



### OPS.10.2:6 - Bias-Annotation

Finite deterministic schedules favor work whose remaining operations and durations can be specified. Discovery work or frequent unplanned returns can require scenarios, rolling revision or a different service model. Keep that uncertainty visible without withholding a useful known-date bound.

The examples assume that named people and machines are interchangeable only where stated. Human fatigue, location, recovery and skill conditions can change available occupation. Recover them when they alter the proposed plan and check that the reserved participant or resource can perform the work.

### OPS.10.2:7 - Conformance Checklist

- The completion event, waiting origin, deadlines and any optimization preference are explicit.
- Each dependency links the events that actually constrain one another. The plan includes the remaining operations and the intervals in which each resource is occupied.
- Resource sharing, capability, calendars and interruption conditions are jointly respected.
- A feasibility claim establishes a workable placement. Give the executable assignment when required.
- An impossibility or optimality conclusion has the necessary bound or complete-search basis.
- Float, feasible postponement windows and final margin retain their target and resource-order conditions.
- Protection has a named event, burden and delay basis, and the protected plan remains feasible.
- Revision follows shared-resource competition as well as precedence and preserves completed facts.

### OPS.10.2:8 - Common Anti-Patterns and How to Avoid Them

| Mistake | Consequence | Repair |
| --- | --- | --- |
| Schedule each department's copy of one person independently | The plan double-books the actual person. | Constrain that person's combined occupied intervals. |
| Keep the first priority rule after it misses a date | A poor sequence is presented as an impossible commitment. | Reconsider permitted orders or obtain an impossibility argument. |
| Spend each task's float independently | Several tasks consume the same delivery margin. | Recompute their joint postponement. |
| Treat the original critical sequence as permanent | New resource competition or delay is missed. | Recalculate conditional criticality from the changed arrangement. |
| Deduct closed hours while allowing a continuous task to span them | A nominal working-time calculation produces an impossible operation. | Place the complete required occupation in a permitted window. |
| Add a buffer without rescheduling its feeders | Earlier work competes with existing reservations. | Check the full protected assignment. |

### OPS.10.2:9 - Consequences

The planner can give the recipient a feasible schedule, the condition that excludes the deadline or the scheduling question still open. Conditional reserve also gives release and priority decisions something concrete to use.

Detailed scheduling costs inquiry and maintenance, and optimization may consume more effort than its possible benefit. A feasible plan remains dependent on the supplied work and access conditions. Reusing unaffected assignments and reopening consequential changes limits that burden without treating the first plan as permanent.

### OPS.10.2:10 - Architectural Rationale

Precedence, resource competition and calendars enter together because each can exclude a superficially plausible plan. The precedence-only calculation remains a useful reduced case and lower bound when resources are relaxed. It becomes the full answer only when the omitted conditions do not invalidate its assignment.

Before relying on a time reserve, check that the schedule containing it meets the protected requirement. Reserve is then interpreted against a specific event and selected choices, allowing early and deferred policies to be compared.

The operating construction supplies phase occupations, appointments, available windows, receiving deadlines and the changed remainder. MMP.10 and CMP provide general formulation and search. Keeping criticality conditional also lets a planner revise a local sequence without mistaking it for the sustained-flow constraint of the whole service.

### OPS.10.2:11 - SoTA-Echoing

For the question "Can this finite work meet its dates with shared resources?", adopt explicit interval feasibility and sequence choices. The [OR-Tools Job Shop account, variables and constraints](https://developers.google.com/optimization/scheduling/job_shop) supplies precedence and exclusive-resource alternatives. Read the [CP-SAT result](https://developers.google.com/optimization/cp/cp_solver#cp-sat_return_values) against the [question and stopping conditions](https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.proto#L643-L658). Even `OPTIMAL` can report success on a pure feasibility question or within an allowed gap. To claim an exact optimum, check the objective and what the final bound rules out. Adapt these constructions in :4.2-4.3 to operating attendance phases and recipient deadlines. For an acyclic network of fixed durations and minimum delays with continuous availability and no binding resource constraints, a forward pass gives the earliest completion when equality at each lower bound is allowed. With excluded endpoints check whether the bound can be attained (§4.3). In :5.2 it cannot choose the specialist order, so explicit resource choices earn their added effort. Reconsider the formulation or search method when problem size or new operating constraints make its cost or representation inadequate.

For a shared resource the [OR-Tools timetable implementation, `TimeTablingPerTask::BuildProfile`](https://github.com/google/or-tools/blob/stable/ortools/sat/timetable.cc) builds a demand profile from compulsory parts of present tasks. Use that test in §4.3 for a required occupation, including a phase of attendance (§5.4). An optional use belongs in the sum only once it is required in the alternative being tested. For the equal jobs in §4.3 the separate argument by places gives an exact bound even when the compulsory parts alone do not settle the date.

For independent jobs each taking one slot, §4.3 uses the maximum density result of Kao, Chen, Rutter and Wagner as stated in [Chen and Zhang, Definition 2 and Lemmas 1–2](https://arxiv.org/pdf/2202.08482#page=7). Their measure counts jobs confined to an interval. Work back from the actual due event to find that interval. The argument here also locates a block that would explain failure of earliest-deadline scheduling. For the two offers in §4.3, the right to choose and the time of commitment determine what each block must hold. The two counts follow by applying the scheduling argument after that choice of workload. If one job can discharge several obligations, [establish the jobs to count](45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11242---choose-the-work-to-share) before applying the bound.

[Oracle Primavera P6, *About Relationships*](https://docs.oracle.com/cd/F88966_01/English/User_Guides/p6_eppm_user/6616.htm) distinguishes links between starts and finishes and the delay on a link. In §§4.2–4.4 use the event that actually depends on the other work. A finish-to-start account suffices when the whole receiving operation has to wait. In §5.1 that choice can misstate how late the evidence may arrive even when it predicts the right delivery date. Revisit the link when a handover, approval or use changes.

For calendar feasibility, adopt the explicit distinction between elapsed interval and working duration in [IBM's Scheduling Tutorial, chapter 4](https://ibmdecisionoptimization.github.io/tutorials/html/Scheduling_Tutorial.html#Chapter-4.-Adding-calendars-to-the-house-building-problem). Its example permits suspension during days off and explains separate restrictions on starts, ends and occupied extent. Adapt :4.2 and :4.4 to choose the rule from the operation: :5.4 requires a whole uninterrupted occupation. Combining open hours would answer a different permitted-work question. The extra interval check is small and decides the example. Establish whether this test may pause from its operating conditions. Reopen when interruption, attendance or calendar rules change.

[Goldratt, Critical Chain (1997)](https://www.toc-goldratt.com/en/product/Critical-Chain), chapters 16–17, is a historical construction of moving protection from individual task estimates to project and feeding buffers, together with changed execution rules. Adopt the distinction between work estimates and deliberately placed protection in :4.1 and :4.5. Its halving example assumes already protected estimates; it does not establish a universal conversion of a task quotation into a duration or a completion probability.

For a known schedule or a named delay scenario, compare an explicit feasible plan with tested reserve against fixed critical-chain and percentage-buffer prescriptions. [Herroelen and Leus, On the Merits and Pitfalls of Critical Chain Scheduling, PMI conference paper (2000)](https://www.pmi.org/learning/library/merits-pitfalls-critical-chain-scheduling-1102), sections on critical sequences, buffers and computational experiments, supplies historical counterexample and experimental evidence. Adapt its attention to resource-dependent sequences and schedule revision; reject treating an initially selected chain or a fixed percentage as sufficient protection. This changes :4.4-4.6: preserve useful reservations, compare the delay actually being protected, and recheck resource feasibility after buffer placement. The cost is a more explicit comparison and possible coordination changes. The paper's old software comparisons and experimental percentages are not present-day performance claims. Reopen when an applicable protection policy meets the same delivery and coordination requirements with better supported burden or outcomes; probabilistic protection requires its own uncertainty basis.

### OPS.10.2:12 - Relations

OPS.10 selects the deadline or service question. OPS.10.1 constructs the capacity, mean or probability account when that question requires it. OPS.11.1 supplies the operating arrangement and resource identities; OPS.15.1 supplies event-defined time and occupancy quantities.

OPS.7 uses changed delivery consequences for priorities and commitments. OPS.8 uses feasible release times and protection; OPS.9 diagnoses what limits the stated result, including throughput or completion by a particular deadline. OPS.14 contributes financial consequences when the timing decision or the grounds for it depend on those financial consequences.

MMP.10 supplies the constraint formulation and its interpretation. CMP.4 supplies search with justified exclusions and CMP.5 supplies relaxation and bound reasoning when needed. C.29 returns the calculated schedule to its operating meaning; B.5.MPC coordinates changed subject premises, mathematics and computation. A.22.CGUS helps recover enabled alternatives before a sequence is fixed.

### OPS.10.2:End
