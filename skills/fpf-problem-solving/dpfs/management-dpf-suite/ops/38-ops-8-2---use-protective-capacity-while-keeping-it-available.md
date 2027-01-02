## OPS.8.2 - Use Protective Capacity While Keeping It Available

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### OPS.8.2:1 - Problem frame

**Use this when** a person, machine or computing resource has idle intervals reserved for another service, and useful auxiliary work could occupy those intervals. An operator could prepare the next job or practise a skill. A machine could run an experimental batch. A computing resource could run a background analysis. For a reserve that must keep its present protection, consider activities whose interruption or completion leaves the required service available in time.

Construct a usable arrangement: eligible auxiliary work, conditions for starting it, what triggers its end or interruption, and how the resource becomes ready for the protected work. The first result can be a short timing comparison that accepts one candidate and rejects another.

Start from the protection already selected through OPS.8: what work needs which capability, amount of resource, response time and access. If an existing arrangement meets those conditions and the proposed auxiliary work changes none of them, apply it. Choosing a learning goal or an improvement experiment belongs to the corresponding development method; this pattern establishes whether its execution fits the operation.

### OPS.8.2:2 - Problem

“No work is running” and “this capacity can be promised elsewhere” describe different conditions. An auxiliary job can consume the time needed to resume the protected service, retain a required resource after suspension, or create another commitment that prevents recall.

Keeping all such intervals empty can also forgo useful preparation and development. The practitioner needs to distinguish work that preserves the selected protection from work that spends it, and to compare the useful contribution with the costs of interruption and recovery.

### OPS.8.2:3 - Forces

| Force | Practical tension |
| --- | --- |
| Useful preparation and availability | Auxiliary work can improve later service while obstructing a call that arrives now. |
| Short fragments and retained progress | Smaller units can be easier to stop, but repeated saving, switching and reconstruction can consume their value. |
| Nominal priority and actual release | A priority rule can demand a return while the required person, machine state or memory remains unavailable. |
| Development and present capability | Learning may expand future options; the protected work still needs capability available today. |
| One return and sustained service | A quick first response can conceal exhaustion, displaced recovery or insufficient capacity for subsequent calls. |

### OPS.8.2:4 - Solution

Recover the protected service → choose an auxiliary unit → construct its interruption or completion and the return to service → compare the preserved service and useful gain → operate the arrangement and revise changed conditions.

#### OPS.8.2:4.1 - Recover what must remain available

Name the protected work, the event that can call the resource, and the condition that counts as ready. Readiness includes the capability, access, configuration and inputs needed for the next protected action. Moving a person back to a workstation may precede readiness if the person still needs a handover or must reconstruct the situation.

**When does the service need to be ready?** The answer changes how you assess an interval.

- For a fixed start, work back from the time the resource has to be ready.
- For a response within a stated delay, identify the event that starts the clock. If an agreement sets that delay, use the event it specifies. When could a call come during the auxiliary work?

Work that fits before a fixed start can still leave the team unable to respond to an earlier call. In either case, check how much service the team can sustain after the return and for how long.

Separate capacity needed for this protection from capacity left over after it. An idle interval does not establish either amount. If several services rely on the same reserve, retain their relevant joint demand through OPS.10.1. Use OPS.12 to identify the human demands, recovery and relief conditions the allocation must preserve. Establish actual capability and availability from evidence for this work and period.

#### OPS.8.2:4.2 - Choose a unit that can yield the required resources

Identify a useful auxiliary contribution and its actual execution conditions. Preparation, learning, research, an improvement trial and an ordinary lower-priority job can all qualify. Compare the particular unit that can be stopped or completed and the resources it must release.

For that unit, establish how progress and resources can be released:

| Auxiliary arrangement | What must be established |
| --- | --- |
| Finish before a known protected start | The unit, cleanup and restoration fit the available calendars before that start. |
| Pause and resume later | A permissible stopping point can be reached; the needed resources are released; sufficient state remains for resumption. |
| Abandon and later restart | Abandonment is permissible, resources can be recovered in time, and lost work and any remaining effects are included in the choice. |
| Transfer the auxiliary work | Who may transfer the work? Who can take over with the necessary access and authority? Allow time for any approval still needed and for the handover. Use the recipient’s rate for the remaining work. Can both the transferred and the protected work obtain the resources they need in time? |

**What has to be released and what must survive?** Work back from the state the protected operation needs. When can the equipment stop? Allow for indivisible work, unloading, cleaning and restoration. A computing job can stop executing while still holding memory, an accelerator or a licence. Check what the actual suspension releases ([§5.3](38-ops-8-2---use-protective-capacity-while-keeping-it-available.md#ops8253---suspending-a-background-ai-job-leaves-its-accelerator-occupied)).

For work to resume later, establish what the next performer must know. For a person resuming, a short note on progress, the next move and an open question may suffice. Use existing material where it already supplies that information. Count the time to leave it and the cost of repeated interruptions. A saved state can help resumption without freeing the resources.

What could still take effect elsewhere after the stop? Account for requests in flight before assigning the resource or repeating an operation. If a reply is missing, [establish what the provider can still do](../../engineering-dpf-suite/syse/47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable).

#### OPS.8.2:4.3 - Construct the return to protected work

For a call, follow the actual operations from the event that starts the clock until the resource is ready. For a fixed start, work back from readiness to find when to initiate the return. How long does it take to detect a call or notice the time and recognize that the work has to stop? Is the performer already authorized to interrupt the work? Include any time still needed to secure that decision, reach a stopping point, preserve or discard unfinished work, release the resource, move or hand it over and restore the protected configuration or context.

For a simple serial return with the supporting resources immediately available, add the times of the operations that apply.

**Return delay = detection and recognition time + time to obtain any further authorization + time to reach a permissible interruption + time to save or discard work and release the resource + transfer time + time to restore readiness.**

Count each duration once. If stopping already saves the work and releases the resource, the time to stop covers both.

Where operations can overlap or must wait for a performer, tool or access window, construct their precedence and resource placement through OPS.10.2. Adding durations alone then does not determine the return time. End the schedule when the protected work is ready to start. Include any restoration still required after a pause or transfer.

Will the resource be ready in time for the protected work (§4.1)? If a call can come at any time, check how long the return can take from each stage of the auxiliary work, including setup and the longest segment that cannot be interrupted. For a fixed start, allow enough time to finish or interrupt the auxiliary work and restore the resource by that start. Use the information each participant can have at the time of the decision. In a replay, make the start decision with only the information then available. If waiting for a fresh instruction would lose the response, [find what the local agent must be able to decide](28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan).

Use a bound, a finite set of scenarios or a joint probability model according to the service question. A typical transition time does not establish a maximum or a percentile. OPS.10.1 supplies the corresponding uncertain-capacity comparison. If a material duration remains unknown, retain what the comparison does establish and decide whether obtaining a better estimate could justify or change the choice enough to warrant the work. For a guaranteed response, a valid upper bound within the allowed delay suffices. If the sum of separate upper bounds exceeds it, check which delays can occur together under the proposed rule. One permitted return that misses the deadline defeats the guarantee. A loose bound may only leave it open.

Finally, check that the returned resources can perform the protected work for its required duration. If the arrangement fails, change the auxiliary unit, preparation, recall timing or supporting allocation, or leave this capacity available. Spending some protection is a different operating choice that requires reconsidering the affected commitment through OPS.7 or OPS.13.

#### OPS.8.2:4.4 - Compare useful gain with the whole interruption cost

Compare feasible auxiliary candidates with leaving the interval unused. Retain the result each candidate could supply and the work needed to obtain it, including preparation, interruptions, lost partial progress, later auxiliary resumption and any new obligations.

An already-paid salary does not make those consequences vanish. Use OPS.14 when the choice or its economic justification depends on the financial comparison. Use OPS.12 when repeated transitions can impair continuing human service. Observe a trial through OPS.16 or A.3.1.WT when an unresolved operating effect justifies one; do not demand a new experiment when the available comparison already settles the choice.

If development is the intended gain, C.40.OI and C.40.DC construct the opportunity and transition. For a human capability goal, use HCD.2 to arrange the required practice, feedback and support. For current ability, examine the learner’s own work under the support allowed later. A claim of acquisition also needs grounds about what the learner could do before. Use HCD.14:4.2.1 when the question is how much the exercise contributed. An interruptible activity can fit the reserve and still teach little. C.39.MF and A.3.1.WT support a method-improvement question and its trial. Use the development results to assess the intended gain. Check its compatibility with the operation by calculating the full return to protected service.

Choose the simplest adequate arrangement. The choice may favor a short useful unit, preparation outside the protected resource, another resource, a later window or continued availability.

#### OPS.8.2:4.5 - Operate the start, recall and resumption conditions

Before starting the auxiliary work, check that it can occupy the interval while the protected service remains available when needed. The existing queue and work instructions can carry the arrangement.

**How will you know when to stop?** Work back from readiness through the return in §4.3. For a fixed start, choose a stopping point that leaves time to return and work out how the performer can recognize it in time. Use the last such point if one exists and the extra work is worth doing. For a call, how much time is left to recognize it? What will the performer or controller be able to tell by then? Include a late or missing message if that can happen.

**Could you begin before you know?** Use what the performer can tell at each choice. Try a preparation allowed in all cases still possible. Check how much time and which means remain for each possible continuation. At the next commitment, group the possible courses of work by what the person or system deciding then could tell. Include courses an earlier dispatcher could distinguish but this performer cannot. Try one move for a whole group. Check these choices together, revisiting earlier preparations if necessary. Repeat until the job is done or you can show where this plan fails. If no reply comes, compare the permitted continuations, including a stop where allowed. For a guarantee the same choice must preserve service throughout the remaining possibilities. For a probability target bound or estimate the chance of success under one rule using only the information then available (§4.3). If meeting the target requires different actions before the performer can tell the cases apart, find out who can distinguish them and whether they can decide or inform the performer in time (C.43:4.3, 5.2).

Check who may release the resource. A standing rule can let the performer interrupt the work on recognizing the occasion. If someone else decides, what could alert them in time? Allow for any request they must receive, the time to decide and the time for the instruction to reach the performer. Check the return again with that delay (C.32.LCA:4.7–4.8).

Establish in advance how late a change can still help and who may authorize it. If a resource or the work needed to restore it has changed, check the time again. Use an authorized alternative that still fits. If the service itself would have to change, take that question to whoever can decide it.

If you plan to resume, decide before you leave what will bring you back in time. Count any time spent setting up a reminder or leaving a note in §4.3. The note might tell you where you stopped even if nothing prompts you to open it.

On recall, carry out the selected interruption and restoration. Start the protected action at the permitted time once its inputs, authorization and other prerequisites are in place.

**When can you resume the auxiliary work?** Once the protected service can spare the resource again, find out where the auxiliary work stopped and what has changed since. Continue from a still-valid checkpoint, revise the plan, restart or discard the unit as the applicable rules or agreements allow. Account for work already done and any effects it has had.

**What happened during the interruption?** This question can arise later even for work nobody planned to resume. Look for evidence of what the earlier action set in motion. Follow an intended action to what it achieved. For a message, establish what the recipient actually received ([A.15.8:4.2.1](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/23-a-15-8---work-performance-configuration-and-recovery-testing.md#a158421---recover-the-past-and-remember-what-to-do-in-time)).

Reopen the arrangement when call timing, service demand, resource access, capability, auxiliary stopping behavior, restoration or repeated interruption costs change. Stop elaborating once the operation has a usable choice under the conditions it needs to protect.

### OPS.8.2:5 - Archetypal Grounding

#### OPS.8.2:5.1 - Practice during an operator's reserve interval

**Example of working back from a response time.** An already-qualified operator has a 45-minute interval in which to practise. Whenever a service call comes during that interval, the operator has five minutes from the call to be ready at the protected workstation. Once back, the operator and equipment can sustain the service. The exercise uses a separate training setup and has frequent stopping points. The operator may stop on recognizing a service call.

The constructed timing assumptions are maximum durations under this arrangement:

| Return operation | Minutes |
| --- | ---: |
| Detect and recognize the service call | 1 |
| Reach a stopping point and leave the needed resumption note | 1 |
| Move to the protected workstation | 1 |
| Recover its current situation and prepare the next action | 2 |
| Total, with these operations serial and no additional waiting | 5 |

With these bounds the operator can be ready within five minutes of the call. To judge the exercise's learning value, check what the operator can learn through the practice and feedback (§4.4).

**Could the operator tell when to leave?** Suppose a warning and a recall sound alike. Under the standing rule the operator continues practising on a warning and can interrupt the exercise only on a recall. If the operator can tell which it is by reading a message within the first minute, the timing stands. Now suppose the operator can first tell the messages apart three minutes after the call. Suppose the remaining four minutes of work can begin only after recognition and all four are needed on this call. The operator will be ready after seven minutes. The dispatcher could label the two messages at the outset. Check whether the operator can notice and use that distinction within the first minute while practising.

**What could the operator do while waiting?** In a different exercise, the operator records progress at a regular pause. Suppose that minute of work also prepares the resumption note, costs no practice time beyond the scheduled pause and leaves only the move and workstation preparation after a recall. Suppose the signal sounds at the start of the first minute. The pause occupies the second. If the operator learns which message it is by the end of that pause, the three remaining minutes suffice. If the operator has to wait until then to begin the note and needs the full four minutes in sequence, the response takes six minutes in all. Check where a call can fall relative to the pauses before promising this result for the whole interval.

A live lesson with a 25-minute segment that cannot be left can exceed the entire five-minute allowance before transfer or restoration begins. Its fit within the 45-minute interval does not make it suitable for this anytime-call protection.

**What if the return itself takes longer?** Suppose a call takes one minute to recognize, followed by one minute to stop and leave the resumption note, one minute to move and five minutes to restore the workstation. This return takes eight minutes and misses the deadline. If eight is only the sum of separate upper bounds, establish which delays can occur together before rejecting the exercise. Preparing a faster handover changes the arrangement. Include its time and cost when comparing that option with another activity or keeping the reserve free.

#### OPS.8.2:5.2 - A free machine but an unavailable setter

A machine must be ready for its protected job at 09:30. Readiness for an earlier call is unnecessary here. An auxiliary trial needs five minutes of setup by a setter, twenty minutes of unattended machine time and five minutes of restoration by that setter. The setter is available from 09:00 to 09:20 and then from 09:40. The protected job's operator is available at 09:30.

The durations total thirty minutes. Setup at 09:00–09:05 and running at 09:05–09:25 leave restoration waiting until 09:40–09:45. The trial does not fit the protected start.

If a separately useful ten-minute trial is available, setup at 09:00–09:05, running at 09:05–09:15 and restoration at 09:15–09:20 fit both calendars. Can we keep the full trial if a different qualified setter may now restore the machine? With the handover complete by 09:25 and the substitute ready then, five minutes of restoration fit exactly. Seven would delay the protected job until 09:32. Lowering the trial’s priority gains no time ([§4.2](38-ops-8-2---use-protective-capacity-while-keeping-it-available.md#ops8242---choose-a-unit-that-can-yield-the-required-resources)).

The shorter trial protects the 09:30 start. It does not permit immediate recall during the indivisible machine cycle.

#### OPS.8.2:5.3 - Suspending a background AI job leaves its accelerator occupied

A protected computation needs an accelerator and its memory. A background job uses that allocation while the protected queue is empty. The scheduler can suspend the job's execution, but under this configuration suspension retains the accelerator allocation. Starting the protected job requires that allocation to be released.

A “suspend on arrival” rule therefore fails to provide the needed resource even if the suspension command is immediate. For example, Slurm's generic-resource documentation states that resources allocated to a suspended job remain unavailable to other jobs. Use a release mechanism supported by the actual application and scheduler, such as checkpointing followed by termination and later restart.

Suppose the protected computation has to start within three minutes of the call. For example, allow one minute to receive the call, checkpoint the background job and terminate it. Allow another minute to release and clean up the allocation and a third to load the protected computation. With those serial bounds and resources available, the computation can start on time. The protected computation's subsequent capacity needs are also assumed to fit.

Additional cleanup waiting can take the return past the deadline. A permitted run requiring the full three minutes of work plus that wait rules out the three-minute guarantee. When the separate maxima need not coincide, use a supported joint bound or examine the timing that remains possible. Include the cost of restarting the auxiliary computation and the consequences of any external actions already taken.

Before suspension the background job asked another service to start an evaluation. The checkpoint saved the request identifier but no reply. Terminating this job need not stop the evaluation. On resumption [check the original attempt](../../engineering-dpf-suite/syse/47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable) before ordering another. If that evaluation could itself claim the protected resource, account for it before admitting the background job ([§4.2](38-ops-8-2---use-protective-capacity-while-keeping-it-available.md#ops8242---choose-a-unit-that-can-yield-the-required-resources)).

### OPS.8.2:6 - Bias-Annotation

A utilization display makes idle time conspicuous while the protection it supplies may be invisible. Conversely, a label such as “reserve” can discourage useful work even when the resource can return to service in time and sustain the work that follows.

A successful short return can hide later costs. Repeated interruption may waste auxiliary progress, exhaust a person or occupy supporting resources. Assess the protected service and the auxiliary result over the relevant interval, including the costs of interruptions.



### OPS.8.2:7 - Conformance Checklist

- The plan identifies what counts as ready, when readiness is due and how much continuing service the resource can provide.
- The auxiliary unit has a usable completion, interruption, transfer or abandonment mechanism.
- The return includes consequential resource release, supporting calendars and restoration.
- The claimed protection covers the relevant call times and auxiliary states under the selected bound, scenario or probability model.
- Auxiliary benefit is compared with transition, restart and continuing-service costs.
- Whoever decides to interrupt the work can recognise the occasion and has authority to do so. The interruption can take effect in time, including any delay in passing the decision on. Suspension and resumption account for existing commitments and effects already produced.
- A changed return condition can change the start or recall decision.

### OPS.8.2:8 - Common Anti-Patterns and How to Avoid Them

| Mistake | What fails | Repair |
| --- | --- | --- |
| Filling every idle interval | Protection disappears when the call arrives. | Recover the protected service and fit the whole return before promising the interval. |
| Treating priority as interruptibility | An indivisible operation or retained allocation prevents recall. | Identify the actual stopping and resource-release mechanism. |
| Ending the calculation at “paused” | Travel, cleanup or restoration delays readiness. | Calculate through the first ready protected action. |
| Fitting duration without fitting calendars | A needed setter or handover participant is unavailable. | Place return operations with their required resources. |
| Treating an easy-to-stop lesson as capability gained | An operating fit substitutes for practice and transfer. | Retain HCD's learning and capability question separately. |
| Counting only the first successful return | Repeated transitions damage auxiliary progress or sustained service. | Compare the whole relevant operating interval and its actual burden. |

### OPS.8.2:9 - Consequences

Useful preparation and development can occupy otherwise idle intervals without spending the selected protection.

The construction can also justify leaving an interval empty. It exposes which change would make another use feasible: a smaller auxiliary unit, earlier preparation, a different resource, faster restoration or a revised service commitment.

### OPS.8.2:10 - Architectural Rationale

Protective capacity is useful through the work it can perform when needed. Its availability depends on capability, timing, location, access and state. The same idle machine or person can therefore be available for one protected service and unavailable for another.

The auxiliary unit, its interruption and the restoration form one operating construction. Keeping them together prevents an attractive auxiliary result from hiding the work needed to resume service. Preserving the auxiliary state and restoring the protected state remain separate contributions.

The method uses ordinary scheduling and capacity comparisons for the return. Its particular contribution is selecting and operating auxiliary work around that return, including the effects that remain after interruption.

### OPS.8.2:11 - SoTA-Echoing

The selected approach compares a complete return with the protected service, then evaluates the auxiliary contribution and its burden. Simpler alternatives remain useful: keep the resource ready, or use only capacity established as excess to protection. Temporarily occupying protective capacity needs the additional construction in sections 4.2–4.5.

Steve Tendon, *The Book of TameFlow* (2022), printed pp. 226–229, distinguishes productive, protective and excess capacity and uses excess capacity for preparation and development. Adopt that distinction. Applying it to temporary use of the reserve adds an explicit interruption and restoration construction; the source's use of excess capacity does not itself establish that permission. Its fixed-expense argument also leaves transition burden, consumables, lost alternatives and changed service consequences to the receiving comparison.

Hopp and Spearman, *Factory Physics*, third edition, §4.4.3 and §§7.4.2–7.4.3, show how to move preparation outside machine downtime and how workers can take over one another’s jobs. Their comparison of direct handoffs with workers staying with jobs (p. 256) assumes equal working speeds and no handoff delay. Adapt both arrangements to the actual calendars in §§4.2–3. Recalculate when a change of performer changes the time to hand over or finish (§5.2).

[Van Zoonen and Scharp, *Managing Daily Work Intrusions* (2025)](https://doi.org/10.1037/str0000362), describes a ready-to-resume planning intervention. Adopt the small state-and-continuation aid when it reduces reconstruction. Their field study reports reduced attention residue alongside increased general exhaustion, so include the intervention's burden and do not infer a universal response-time benefit. Sections 4.2 and 4.4 keep those two effects in the choice.

The Slurm documentation makes computational resource release concrete: [suspension](https://slurm.schedmd.com/preempt.html) can retain memory and licenses, and [generic resources](https://slurm.schedmd.com/gres.html) remain allocated to suspended jobs. [Requeueing](https://slurm.schedmd.com/sbatch.html) restarts the batch script, so application recovery must be supplied separately. [Backfill scheduling](https://slurm.schedmd.com/sched_config.html) protects expected starts using runtime limits; that is a different timing requirement from an unknown call. [Prolog and epilog behavior](https://slurm.schedmd.com/prolog_epilog.html) adds real preparation, cleanup and failure conditions. Adapt these mechanisms to the selected configuration rather than inferring released capacity from a generic pause command.

Reopen the arrangement when a different auxiliary unit or return mechanism improves useful service at acceptable cost, or when call timing, allocations, interruption behavior or restoration changes.

### OPS.8.2:12 - Relations

Use OPS.8 to establish the purpose and amount of protection. OPS.5 applies a start rule; OPS.7 and OPS.13 handle an incompatible priority or commitment. OPS.8.1 treats earlier work that can return after a release; this method treats the auxiliary work occupying resources needed for protection.

OPS.10.1 supplies capacity and uncertainty comparisons; OPS.10.2 places interruption and restoration with precedence and calendars. OPS.11.1 recovers the operating arrangement, and OPS.15.1 keeps occupancy and waiting intervals distinct.

Use OPS.12 for human capability and workload conditions, OPS.14 for the financial comparison and OPS.16 for an operating trial. C.40.OI and C.40.DC guide the development choice. For human learning, HCD.2 guides arranging practice and feedback. C.39.MF and A.3.1.WT guide a method trial when that is the proposed auxiliary work.

C.11 supports the choice between useful gain, retained protection and unresolved risk. MMP.10 and CMP supply the constraint and obtaining methods used by the scheduling contribution when the simple comparison no longer suffices.

### OPS.8.2:End
