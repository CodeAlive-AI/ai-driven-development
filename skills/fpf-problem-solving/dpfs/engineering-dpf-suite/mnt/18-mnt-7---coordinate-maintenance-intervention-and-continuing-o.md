## MNT.7 - Coordinate Maintenance Intervention and Continuing Operation

> **Type:** Method
> **Status:** Stable

### MNT.7:1 - Problem frame

Use this pattern when maintenance and operation need one feasible arrangement for access, service continuity and return to use. A repair estimate fits the outage, but shutdown, testing and restoration have not been counted.

Compare the full demands of the selected intervention with the service each user or dependent system needs and what the operator must maintain or restore. Return a workable schedule and operating arrangement, or identify the conflict that prevents one or the evidence still needed to judge feasibility. A recommendation can finish before this coordination is complete. Several jobs that compete across shared resources additionally need [MNT.15](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md)'s whole-combination reasoning.

### MNT.7:2 - Problem

A task duration is not an outage duration. Preparation may occur during operation, while isolation, intrusive work, controlled tests and restoration can consume the service-loss window. Concurrent work can share an access opportunity but also interfere or remove a fallback.

Ignoring the ending conditions is especially costly: a mechanically completed repair can leave the operator without the evidence, configuration or control needed to resume use.

### MNT.7:3 - Forces

A longer permitted window leaves more room for delays. Whether users lose service depends on the time spent in each operating state, demand during that time and what the remaining equipment can deliver. A standby unit may cover the full demand. Preparation before shutdown can shorten the outage while consuming scarce support. Check the load and duration the fallback can sustain. The arrangement must account for uncertainty without counting the same allowance twice.

### MNT.7:4 - Solution

Trace the service to each point of use over the period in question (MNT.1 §4). Establish demand and the effect of any reduction. From operating rules and any commitments, establish what must be maintained or restored, what reduction is permitted and who may change those limits. Identify the fallback on which the plan relies, if any. Use a qualified capacity result such as [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md) where relevant. Do not substitute a pump's nameplate rating for the operation's service claim.

Lay out the intervention's dependency and time demands. Separate preparation that can occur without the outage from work that requires shutdown, protected access or a changed operating state. Include the necessary testing and return to control. For activities that could overlap, place the intervals in which each actually needs the person, equipment or access on one timeline. Compare the simultaneous demands with the capacity available then. Check that all required protection conditions can hold together.

**Will service continue through each change of configuration?** Trace what supplies the required service before, during and after each change. Check which connections and controls the work takes out of use, even briefly. Could the same isolation disable the fallback? For each period, compare the demand with the capacity still available to the users concerned. Check any shortfall against the permitted extent and duration of reduced service. Include repeated interruptions if the limit applies to their total. A capacity assessment covering the whole sequence can settle this directly.

**When must the crew make an observation?** For each observation still needed ([MNT.9 §4](20-mnt-9---perform-and-record-the-maintenance-intervention.md#mnt94---solution)), find when the equipment will be in the required state. What would make the evidence unavailable or end access to it? Allow time to make the observation while the evidence is accessible in that state. When does each recipient need the observation or the finding? Allow time for interpretation and delivery by the applicable deadline, even if the repair is already selected. If a choice depends on the finding, it must reach the decision maker, including any service applying the rule, in time to act. If the finding is needed only for a later inquiry, preserving the evidence now can let the analysis wait. Check that the equipment can remain in the required state long enough for the observation, with protection and service maintained.

**How long does the outage last?** Count from the first change covered by the operating limit until its end condition is met. Add the durations of successive activities and any gaps inside that interval. If the limit concerns reduced capacity, count any wait for permission that keeps capacity below the required level. For overlapping activities, place each step after its prerequisites, finding a start that gives it each resource and access for the part of the step that needs it. From the return to service trace back which completion, release or opening set each start time. If a step could have started earlier, account for the wait separately. Follow ties too. Which waits could be shortened, and would another path still set the same return time? A different order can change it. Identify whether task estimates already include contingency before adding another allowance. Labour-hours, access-hours and elapsed service-loss time are different quantities.

A mandatory chain longer than the available window can rule out that plan even before the other activities have been placed. For work that must fit entirely inside the window, first consider fixed durations and only finish-to-start dependencies with no mandatory delays or cycles. In this calculation, start tasks with no predecessors at the opening of the window and each other task as soon as all its predecessors finish. Work back from the return to service through the finishes that set each start. Each chain of greatest total duration leading to that return is a critical path for this calculation. Why? An unblocked task can start at once. Every other task must wait until all its predecessors have finished. Add its duration to the latest of their earliest finish times. The task extends a longest chain ending at the predecessor that finishes last. Repeating the calculation gives a chain that accounts for the full time to each finish. No schedule can be faster because the tasks on that chain must run in sequence. Even when it fits, two simultaneous jobs may require the same person. To show that the plan fits, schedule the work from preparation to completion against the actual calendars for people, equipment, access, protection and permission. Check that the necessary conditions hold together through each step and any wait.

**Can the crew choose the right continuation in time?** For a guarantee, begin with the first commitment, including any preparation before shutdown. At each decision, group the possible courses of events by what the party or system making that choice can tell apart at that moment. Choose one authorized action for the group and check what remains possible in each case. Repeat at each later decision, including after a break. Regroup the cases if new information arrives or earlier information is no longer available. Can the crew follow these instructions and meet the commitment in every case? If no common action works, revisit earlier choices or obtain the distinguishing information in time. Where several parties may choose independently, check every combination they could actually produce together. A separate schedule for each eventuality cannot establish a guarantee if choosing among them would require information that arrives too late.

Compare the resulting demand with the whole available service envelope. If it does not fit, change a real variable: another window, another supported intervention, qualified fallback, additional capable provider, permitted rate adjustment or a justified deferral. A smaller written estimate does not change the work.

**Can the operator change the duty before the next maintenance opportunity?** Find when the operating rate can change and when maintenance can start. For each permitted rate under consideration, use condition evidence for that load to assess deterioration up to the next opportunity. Check what the other units would have to carry and whether the combined service would meet demand throughout. If the condition or service limit would be reached too soon, reconsider the operating arrangement or the timing of the work. A schedule alone cannot establish either limit.

Agree what happens when a condition changes during the window. The relevant response can be a safe hold, restoration to a supported condition, a separately permitted extension or a revised operating decision. Before a step that could rule out a return to service, identify what the crew would have to do to restore service from the state that step would leave. Allow time to stop the current job, prepare the response, establish the required protection, restore the equipment, verify its functioning and return control. Include any further steps needed to resume the required service. Keep required checks in the plan even when time runs short. If the next step would close the only way back in time, obtain a viable alternative before taking it. Count on an extension only once it is authorized and effective.

**How late can we start restoring service?** If access is intermittent, start with the final step. When can the crew perform it with the equipment, access, protection and permission it requires? An uninterrupted step must fit in one interval and finish by the service deadline. If the last interval is too short, try earlier ones. Work back through the steps to the decision to stop. Keep a proposed start only if the crew can finish that step, maintain the required service and protection through any wait, and carry out a feasible continuation from the resulting state. Allow for any delay in handing over or releasing equipment.

For a fixed sequence of uninterrupted steps with known durations and fixed availability, suppose any wait between steps can be extended without losing access, support, protection or the required service. Where a latest feasible start exists, place the step there. Any earlier work that fitted before the original start still fits before the later one. The extra wait is allowed by assumption. If waiting would change what can be done next, retain the alternative start times and the conditions each would leave. For shared resources, work that can pause or a changed order, use [OPS.10.2 §§4.2–4.4](../../management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10242---construct-precedence-occupation-and-calendar-conditions) to fit the work to actual calendars. A time that leaves sufficient margin need not be the last possible choice. For uncertain durations, an excluded endpoint or a choice that depends on a report, see [MNT.6 §4](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt64---solution).

Return the coordinated arrangement to those responsible for controlling operation and maintenance. Give them the service assumptions, resource commitments, protection transitions and stopping conditions they need. Include any times by which evidence must be collected or findings delivered. Those conditions support the feasibility of the plan. An interruption can still occur.

### MNT.7:5 - Archetypal Grounding

The following is the whole-outage calculation for the constructed PS17 application. It is a reasoning example, not an equipment procedure or a time standard. The qualified operating result allows four hours, or 240 minutes, of the stated reduced-capacity operation.

| Selected activity | Elapsed minutes inside the outage | Basis in this constructed plan |
| --- | ---: | --- |
| Controlled shutdown and establishment of isolation | 30 | The applicable protected-access work is included. |
| Selected bearing intervention | 95 | Parts, tools and provider are ready before shutdown. |
| Controlled testing and functioning verification | 45 | Includes the 30-minute run in [MNT.10 §5](21-mnt-10---verify-restored-functioning-after-maintenance.md#mnt105---archetypal-grounding) and the necessary test-state transitions. |
| Final restoration, hand-back and return to service | 25 | In this plan the operator takes control, the controller authorizes that operator to resume the duty and the installation returns to the required capacity within these 25 minutes. |
| Explicit contingency | 30 | This is additional to the task estimates, which exclude it. |
| **Whole planned demand** | **225** | Sequential demands; no unsupported overlap is assumed. |

The team completes 90 minutes of preparation before shutdown, so those minutes use none of the four-hour allowance. The plan leaves 15 minutes beyond the explicit contingency within the 240-minute operating bound. The operating assessment covers each transition with the specified fallback. If isolation also deprived the standby of power, the same 225 minutes would still fit the clock. The team would need to establish what service remained during isolation before relying on this plan.

Suppose an additional inspection has to take place between removal and installation, with the same crew and access. If it adds 20 minutes to the sequence beyond all included allowances, the demand becomes 245 minutes and no longer fits. The team revisits the operating or intervention arrangement. It keeps the required testing and hand-back time.

If the team has yet to receive the required confirmation that the spare is suitable, postpone replacement. If isolation cannot be established, the affected work cannot start. Check whether a revised arrangement still allows the recommended repair in time with the required service and protection. If it does, the advice can stand. Otherwise reopen the choice of response.

**How can access move the decision earlier?** In the [workshop in MNT.6 §5](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt65---archetypal-grounding), suppose the reserve is ready and the technician can leave the inspection immediately. Service is due by 14:00. This time the ten-minute switch needs uninterrupted access, available from 13:30 to 13:48 and from 13:54 to 14:00. Finishing at either closing time is allowed. The last six minutes cannot accommodate the switch. Working back ten minutes from 13:48 gives 13:38. With no finding by then, the technician must start the switch by 13:38 to retain this way of meeting the deadline. Waiting until 13:50 would lose it.

### MNT.7:6 - Bias-Annotation

Repair estimates often reflect the technician's direct work and omit operator preparation, controlled testing or waiting for a release. Name whose time and service loss are counted. A successful previous outage can also hide favourable conditions that are absent now.

### MNT.7:7 - Conformance Checklist

Compare the service each user or dependent system needs through each transition with what the remaining equipment and any fallback can deliver. Check any shortfall against operating limits and any service commitments. Can the crew make each outstanding observation in the required state before losing access or evidence? Will each required observation or finding reach its recipient by the agreed time and before any decision that needs it? Which event ends the interruption or restriction? Does the plan account for preparation, protected work, testing, restoration, hand-back, any wait for release and contingency without double counting? Are overlaps compatible with actual resources and protection? Which proposal does the calculation support or exclude? Does the reason for exclusion apply to all permitted plans? To promise a response under changing conditions, how will each participant choose and complete an authorised action in time on their own information? Will those actions work together? Does that arrangement cover every case promised?

A single conflict can rule out a plan. To rely on a proposed plan, establish what service it can sustain, any gap against what users need, and whether the work fits the operating limits and commitments. Give any findings due in their own right. Identify missing evidence and what it leaves open. If a workable arrangement was commissioned, give those responsible a feasible course of action (§4) or report what still prevents completion. Include the timing of any finding due separately from restoration.

### MNT.7:8 - Common Anti-Patterns and How to Avoid Them

“The repair takes three hours, so it fits” excludes the rest of the outage. Compare complete elapsed demand with the service envelope. Preparation is assumed to overlap operation even though it needs the same isolated machine. Check the dependency before removing it from the outage.

Waiting for the window to expire can leave too little time to restore service. Reconsider the plan while the crew can still stop and complete an authorized return. If the plan has already expired, refer the actual state and remaining work to whoever can revise the operating decision. Follow the applicable arrangements for holding or restoring the equipment. Keep the required checks in the time allowed for the return. An extension counts only when authorized and in force.

### MNT.7:9 - Consequences

The operator and maintainer can see which work fits the service commitment and what would force a change. Some preparation may move earlier or the work may need another window. A limit that already rules out the proposal can save the effort of scheduling the rest.

### MNT.7:10 - Architectural Rationale

This Method coordinates one intervention with continuing operation. Repair and testing can each fit the window when approved separately, yet together leave too little time to restore service. Even work that fits the window can disable a shared supply on which the fallback depends. [MNT.15](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) extends that reasoning when several jobs and support arrangements impose simultaneous demands.

A simple bound may settle the question. Rate adjustment and more advanced scheduling remain options.

### MNT.7:11 - SoTA-Echoing

What can change to make the intervention fit the operating commitment? [Gan and colleagues](https://journals.sagepub.com/doi/abs/10.1177/09544054251350538) consider overlapping maintenance preparation with production. [Kasuya and Jin](https://www.sciencedirect.com/science/article/abs/pii/S095183202600342X) retain periodic maintenance planning while allowing changes of production speed as equipment deteriorates. Which choices in these models do the installation and operating rules allow? Use local evidence for times, service capacity and authority to change duty.

[IAEA guidance on outage planning](https://www-pub.iaea.org/MTCD/Publications/PDF/TE1806web.pdf#page=31) relates the critical path to the schedules of the work involved. Also check service through each change of configuration. The comparison can establish that a proposed arrangement fits under the stated conditions or identify what rules it out. To exclude all arrangements, the grounds must cover every permitted alternative. If the search is incomplete, report what remains open. Actual performance needs its own evidence. Use optimization or another scheduling model when the improvement it could yield in the plan or decision warrants the effort. Reassess the plan when demand, preparation requirements or operating capacity change.

### MNT.7:12 - Relations

[MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) supplies readiness and [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) the selected intervention. [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md) supplies qualified capacity where used. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md)–[MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) govern the actual protection, work, functioning and hand-back returns whose time this Method includes. [MNT.15](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) handles simultaneous shared demands. A changed service concept returns to operation or engineering rather than being inferred from this maintenance plan.

### MNT.7:End
