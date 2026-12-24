## SYSE.20 - Reconcile Overlapping Engineering Work and Required Order

> **Status:** Stable

### SYSE.20:0 - Use This When

Use this pattern to establish which engineering Work may overlap, which contributions must wait and why. You can also check
whether an arrangement serves a specified use or choose whether to retain or change it. Overlap can shorten feedback. A local improvement, such as faster simulation, earlier review
or self-service tooling, may delay or weaken the integrated engineering result.

For a change to a system in service, [§4.1.7](43-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20417---change-a-system-in-service-when-the-grounds-for-the-next-step-change) connects continuing operation, the conditions of the next decision and the work needed to finish the change. Use SYSE.19 alone if revising a conclusion settles the matter.

Begin with the engineering result and the question about its use. Which operation first needs each input? Can preparation finish before that input arrives? For an actual arrangement, identify the performed Work and the Methods enacted. For a proposal, recover the intended operations and Methods from the WorkPlan or account of intended use. Check the dependencies against the work involved.

An account of required order can finish with the supported dependencies, permitted overlap and any unresolved relation.
To check an arrangement, assess whether those relations, configurations and available resources support the stated use.
The Method-and-Work architecture account records the relations and grounds needed for the question. If a choice is requested,
compare the relevant options and record the authorized outcome, including retention of the present arrangement when selected.
The account and decision can share a short record. Assigned Agents perform any subsequent implementation or test Work.
Reaching an engineering conclusion, making a decision and implementing it are distinct achievements.

The intended reader can obtain the relevant engineering Methods and interpret configuration and evidence conditions.
This pattern shows how to arrange the engineering Work. Use applicable results for inputs such as a curing time,
simulation qualification or safety permission. If a needed input is missing, seek it from the specialist, service
or authority that can supply it.

If a known applicable dependency already answers the question and no arrangement needs to change, apply it
directly. A missing engineering fact can be the whole gap in establishing the order, checking the use or choosing an arrangement.
Obtain that fact if feasible, or report what it prevents you from concluding.

Use `C.32.MWA` when the main difficulty is synthesizing several practice structures in any domain.
Use this engineering specialization to decide whether contributions may overlap for a configured System
and whether the present or proposed arrangement meets integration, evidence, platform or specialist
assurance conditions. An actual or possible conflict among those conditions may call for a change. Use Operations Management for continuing flow, queues or
throughput, Method Engineering to develop the reusable Method, and `SYSE.15` first if the engineering
Methods themselves have not been identified adequately.

#### SYSE.20:0.1 - Precision Restoration

| Name in this pattern | What it denotes |
| --- | --- |
| engineering result at issue | A named result whose use depends on the Work arrangement, such as an integration recommendation, accepted configuration, verified interface claim, released design or service condition. State what result is needed and how it will be used. |
| Method-and-Work architecture account | An episteme describing the selected Method and Work structures, the direct relations relevant to the receiving question and their grounds. When comparing arrangements, include material conflicts, alternatives and moved burdens. |
| Work overlap | A temporal relation between admitted Work occurrences whose extents intersect under a named temporal reference. Overlap alone establishes neither Work parthood nor Method composition. |
| required order | A direct dependency that makes one occurrence or condition precede another for a named use—for example a temporal meet, transformation completion, result-use guard, configuration release, or authority condition. State the governing relation. |
| Method unfolding | An organization of positions, branches, returns, or stops inside one identified reusable Method. Dated Work order supplies evidence about Work; it establishes a Method unfolding only when the Method structure is grounded separately. |
| enabling or provider Work | Separately admitted Work that changes an enabling System or supplies a needed result or service. State its dependency on engineering Work; establish any Work-part relation separately. |
| capability-development Work | Work intended to change an Agent's capability for later Work. Its earlier occurrence establishes temporal order; capability change needs its own evidence. |
| moved burden | A burden that decreases in one scope and increases in another—for example, a material cost, delay, evidence need, dependency, risk exposure, or loss of control. Identify the burden and the scope that takes it on. |
| reconfiguration alternative | Possible-future content proposing a change to one or more named relations in the engineering arrangement. |
| bounded reconfiguration decision record | An episteme recording the authorized bounded choice outcome for the named result, configuration, use and time window, with its grounds and next question. A selected change can be supplied to later implementation Work; rejection, further inquiry and rerouting retain their own outcomes. |

An Agent performs Work. Systems can participate as, for example, equipment, a platform, the engineered subject,
or part of its environment. Models are epistemes used in Work. State each direct relation, and use the more
specific Agent wording when agency matters to the claim.

### SYSE.20:1 - Problem Frame

Engineering does not normally proceed as one total sequence. Modeling can overlap implementation, evidence review
can begin before a test finishes, and provider Work can restore a service while project Work continues.
For example, a qualification trial may depend on authorization to use a particular rig configuration. A release procedure may call for evidence from that trial. A claim about a particular simulation may depend on both the model edition and the solver configuration.

Several structures can matter to one such question. Common examples are:

- a Method structure showing composition or an unfolding;
- a Work structure showing parthood, overlap, and required order;
- a subject structure showing the engineered System and enabling Systems;
- a representation-use structure showing which models and evidence refer to which configuration; and
- provider, capability-development or cultural-change structures when the answer depends on them.

Select structures that expose a relation, condition or conflict the answer depends on.
Their descriptions can correspond without lining up one-for-one.

### SYSE.20:2 - Problem

Three recurring errors hide how an engineering arrangement works and what must be reconciled before it changes.

First, a sequence-only account serializes Work that could overlap and postpones integration feedback. Second, an
“everything is concurrent” account loses guards and result dependencies. Third, a diagram turns unlike relations
into levels: a Work part, a model use, provider Work, and earlier training appear as one stack merely because they
occupy different rows.

Local optimization then hides the project result. Faster code generation can increase review and integration
delay. More simulation can strengthen a claim about the wrong configuration. A self-service platform can shorten
setup while moving maintenance and assurance burdens to a provider. The local metric improves, but the receiving
work gains no usable result.

### SYSE.20:3 - Forces

The recurring tensions are:

- Useful overlap shortens feedback, while stale configuration and provisional evidence can propagate through it.
- Required order protects identity, safety, and authority, while total serialization delays learning.
- Several Methods can be enacted together, while co-use does not by itself compose one larger Method.
- Shared models can improve correspondence, while every model preserves some distinctions and loses others.
- Provider services can reduce local effort, while availability, compatibility, and maintenance remain project
  concerns when the engineering result depends on them.
- A project can choose a new arrangement, while cultural continuation depends on later recognition, enactment,
  selection, and retention.
- More views can reveal a hidden conflict, while views that cannot improve the answer add reading and maintenance
  cost.

### SYSE.20:4 - Solution

Describe the actual or proposed arrangement through the structures that bear on the engineering question. Establish which operations can overlap, which depend on a result or condition, and why.
If the question concerns suitability, test the arrangement against its specified use, including resource conflicts and material burdens. Return the supported conclusion and its limits.
A request for one feasible arrangement can close with a construction that satisfies the stated conditions. To choose among offers or establish which arrangement is preferable, compare the relevant alternatives on the required basis. The authorized Agent decides whether to retain or change the arrangement and states the grounds and scope.

#### SYSE.20:4.1 - Pattern-Use Unfolding

Use the moves that produce the requested account, assessment or choice. Project Work can overlap, recur or follow another
order; the order of this explanation does not establish or prescribe its timing.

1. **Receiving question.** Identify the engineering result, configuration, intended use and time window. State whether the question concerns
   order, suitability for that use, or a choice. For a choice, name the deciding Agent and the scope of its authority.
2. **Obtaining Work and Methods.** The Agent identifies representative performed Work with its extent, performing
   Agents, assignments when attribution matters, and enacted Methods. A possible-future arrangement instead uses
   a WorkPlan or intended-use description. State what later work would be needed to establish a claim about actual performance.
3. **Direct Work relations.** The Agent states every needed Work relation—for example parthood, temporal overlap,
   required order, result use, or service dependency—through its governing pattern. A common interval is evidence
   only for overlap; a Work part supplies no Method-part claim.
4. **Companion structures.** Include subject, representation, configuration, provider,
   capability or cultural structures when the dependency, assessment or choice relies on them. State each
   included structure's subject, use, important correspondences and losses.
5. **Conflict and moved burden.** Identify any conflict or burden on which the requested answer depends. For an assessment or choice, establish whether the relevant results and
   constraints are compatible and what that means for the engineering result. State which Agent, System, decision or time interval receives any material burden moved
   by a local gain. If two recipients need a result, trace its delivery and deadline for each. One performance may serve both. Distinct operations using the same person or facility need compatible windows. A joint demonstration also needs all required participants together.
6. **Alternatives for a choice.** Identify what can vary in the work and what would make one arrangement suitable or preferable. Compare named alternatives when that is the commission. An admissible family may instead be described by a rule or a range. Develop a missing alternative
   by changing a named relation. Include the present arrangement when retaining it is feasible.
7. **Authorized choice.** The authorized Agent uses `C.11` or a domain decision Method. Establish feasibility for one suitable choice, compare the offered options for a preference among them, or justify an optimum over the specified family. Record the rule, the grounds and what the Agent decided. It may select one arrangement, retain several where a set answers the question, or reject all when the rule excludes each of them. If the Agent chooses a further inquiry or refers the decision elsewhere, state what remains to be settled and by whom. Keep the accepted losses, protected constraints, missing evidence and reasons to reopen the choice where they matter.
8. **Realization and return.** When implementation is selected, assigned Agents perform separately identified
   implementation Work. Later representative Work supplies observations about the changed arrangement and the
   engineered result. An authorized Agent uses those observations to preserve, narrow, or reopen the decision.
   A different choice outcome continues through its own named question or Work.

For a claimed constituent connection, use B.1.5.EW to recover what larger work is being performed through an action. For example, consider the station acceptance exercise in SYSE.Reference §7. When the technician samples pressure during start-up, the engineer uses those readings in the trial against the agreed peak limit. Sampling slow enough to miss a transient could still serve a steady reading. If the necessary sampling occupies the instrument during a second promised trial, compare changed windows, support or trial arrangements. Operating the instrument, designing the measurement and coordinating the two trials call for different skills. Use B.1.5.RS if the proposal replaces a constituent Method that serves several uses.

##### SYSE.20:4.1.1 - Derive the dependencies from the result that must become usable

Start at the receiving use and work backward. For example, for an integration recommendation, ask what must be true of the assembled
evidence before the lead can make it. Follow each needed result to the operation that produces it. Establish
from the available evidence, or ask its performer, which inputs are needed to start, continue
and finish the operation. These can differ. A reviewer can inspect the test procedure before measurements
arrive but needs those measurements to conclude that the measured response stays within the agreed limit.

For each wait, ask what would go wrong if work began earlier. For example, a test may need both a rig in a particular physical state and permission to use it. Find out when the rig can reach that state, who can grant permission and what that decision depends on. A simulation can depend on a particular model edition because only that edition represents the change being assessed. Two otherwise independent operations may compete for the same specialist or instrument. Establish the reason for each dependency from the Work and its records or, for a plan, from the proposed operations and the grounds for their input needs. Compare the plan with actual practice when they disagree.

Distinguish the direct input from an indirect influence. If a corrected model supplies simulation inputs and the simulation informs test settings,
retain those intermediate uses before deciding what the model change affects in the test. A Dependency Structure Matrix can help recover these relations and sequence the dependent operations. Use its
construction and sequencing methods named in :11 when coupling makes a short account inadequate. A matrix
whose relation or direction is unclear cannot settle the order.

At each receiving operation, recover the conditions its use depends on: the relevant configuration,
meaning, physical state, precision, authority or availability. A version identifier helps locate a result;
it does not establish its compatibility. Use SYSE.10 for evidence and model-use qualification, SYSE.13 for
configuration correspondence and SYSE.14 for a release or transition decision. Preserve a qualified result
already supplied by those Methods.

Stop when the account establishes the requested dependency or states what prevents establishing it. For an assessment, stop when it shows whether and under what conditions the arrangement meets the stated use.
For an assigned choice, stop refining the dependencies when they suffice to compare the options or the remaining obstacle is clear. Use that account for the requested decision. If a missing input or duration matters, identify the inquiry that could supply it.
For example, establishing that the final review needs test evidence can answer the order question without choosing a new schedule.

##### SYSE.20:4.1.2 - Separate early useful work from the use that needs a final result

For a proposed overlap, identify the work to begin and the information it would use. Split independent
preparation from the part that depends on the unfinished result. Preparing a test script against an agreed
interface may proceed while a model is corrected; making the final performance judgement still needs the
qualified evidence. This split changes the work arrangement only if the Method permits the preparation to
remain useful and the later join includes what was postponed.

When early work uses preliminary values, recover what can change and how the receiving operation responds.
A qualified engineering model, interface envelope or prior evidence may show that some changes leave the
result valid, require a bounded correction, or invalidate it. Name that basis and the affected work. Without
it, the word “provisional” provides no reason to expect reuse. A speculative run can still be useful for
learning, but compare its learning value and possible repetition separately from a qualifying run.

If a choice about starting is needed, compare starting, waiting and obtaining a discriminating result. Starting is useful when its output
can reach the receiving use under the allowed changes, or when the learning warrants its expected discarded
work. Waiting is appropriate when the final input is near and proceeding would commit expensive or irreversible
work on an unsupported premise. A small model comparison, fit trial or supplier answer is appropriate when
it can settle the particular uncertainty soon enough to affect this choice. Keep its time and support in the
same comparison. Unknown change frequency or rework cost remains unknown; do not fabricate an expected-value
calculation.

Establish how input changes reach their consumers, who interprets them and what must be reconciled
before final use. Agree any missing arrangements. A change within a qualified envelope can preserve the supported result; a change
outside it returns to the affected operation and its receivers. The reason for that distinction must remain
available to the receiving engineer. Updating a status label cannot replace the reconciliation.

Physical duration, necessary sequence and authority can constrain this choice independently. A quicker
calculation cannot shorten a qualified thermal dwell, and early review cannot issue a permission whose
evidence is absent. Seek agreement from the appropriate parties for any change to their terms. To shorten a physical dwell, establish which changed process can achieve the same result sooner and qualify it for this use.

##### SYSE.20:4.1.3 - Construct alternatives by changing the obstructing relation

When a new arrangement is needed, use the recovered limitation to develop an alternative.
Trace the result backward to its limiting contribution, change a relation that could remove that limitation,
and follow the changed arrangement forward to the same receiving result. The following moves answer different
causes; use the relevant one or a supported combination.

| What prevents useful progress | Construction to try | What must still be supplied |
| --- | --- | --- |
| An entire activity waits although only its final inference needs the late input | Separate preparation or independent work from the final join; overlap the former | A valid split, the later interpretation and any repeated work |
| Early work is repeatedly invalidated by an upstream change | Agree a qualified interface or change envelope, shorten the interval to usable feedback, or postpone the sensitive portion | A professional basis for the envelope and a response when it is exceeded |
| Several contributions need one scarce resource | Reorder their use, reserve compatible windows, reduce the competing demand, or obtain qualified additional capacity | Setup, access, recovery and the consequences for displaced commitments |
| A provider condition blocks otherwise ready engineering work | Compare waiting, a qualified alternative service and a changed engineering Method | Compatibility, real availability, authority and continuing support for the alternative |
| Two design contributions depend on one another | Begin from an explicit provisional assumption, perform an informative iteration and reconcile both results | The assumption's permitted use, feedback, acceptance or revision condition, and a stopping decision |
| A local acceleration only moves the queue | Change the limiting receiving contribution or retain the incumbent | For a change, establish the gain at the integrated result and any burdens borne elsewhere. The incumbent can be retained when no alternative improves that result on the stated basis. |

For a feedback cycle, placing one activity first does not remove the reciprocal dependency. A DSM sequencing
method can identify the coupled group; its tearing method makes the starting assumptions explicit. Retain
those assumptions in the engineering reasoning and obtain the feedback that can confirm or revise them.
Choose an iteration when its attainable result could settle a consequential dependency, qualification or choice at a justified cost. Stop, narrow the question or change the
arrangement when another iteration cannot justify its cost or cannot meet the required use.

A proposed support replacement needs more than an available tool. Identify the compatible configuration,
qualified performer, access, service window and continuing responsibility. If the laboratory inherits
validation or maintenance from a provider, those are contributions to obtain, not consequences erased by
the word “local”. Use SYSE.12 when that support arrangement itself requires design.

Keep the feasible incumbent in the comparison. Do not generate many variants that differ only in names or
diagram layout. C.18 helps when a genuinely different alternative is still missing; C.11 compares the
resulting option set.

##### SYSE.20:4.1.4 - Follow every option through the whole resource and evidence arrangement

Place the proposed operations on the same time reference, using durations and availability supplied by the
case. At the start, allow for every input and permission needed then and for a suitable resource window. Check later arrivals against the steps that use them. For uninterrupted work with a fixed duration, add that duration to a feasible start to find the finish.
Include setup, transfer, interpretation, reconciliation, recovery and final decision work where they consume
time. If operations share a resource, choose and test their order; an unconstrained dependency graph alone
does not give a feasible schedule.

This elementary calculation assumes the stated duration and availability conditions. A multi-resource
operation needs a joint available window, not just separate dates at which each resource was once free.
Non-preemptible work needs a window long enough to finish. For substantial resource contention or repeated
flow, use an appropriate project-scheduling or Operations Management Method. Keep the engineering
dependencies and eligibility conditions as its inputs, and bring the resulting feasible arrangement back
to the engineering question it must answer.

Calculate when the whole result becomes usable, including the final join. A faster simulation leaves completion unchanged if an independent later input still governs the join and the time saved cannot help other work. If the rig trial needs the simulation to start, finishing the simulation earlier may advance both. Conversely, two individually feasible tasks can
make the whole impossible when they require the same engineer simultaneously. Include necessary provider
work and other commitments even when they belong to different Work wholes.

When demand, availability or duration is uncertain, ask what the project has promised or wants to guarantee. Trace a late arrival through the operations that depend on it. One possible delay that defeats the promise rules out that arrangement as a guarantee. A bound on completion may settle the question. A single schedule can support the guarantee if it works throughout the promised range and the project can secure the necessary resources. To rule out all arrangements, identify a constraint that defeats them all or establish what rules each one out.

**When can the team still change course?** Work back from the time the result must be usable. For each alternative, find the last opportunity to arrange its first indispensable contribution. Include any time needed for the decision, reservation, preparation and handover. When will each participant learn what to do? If that information could arrive too late, try preparing enough of the alternatives to postpone the choice. Check that all the preparations needed together can be made with the resources available by then. Which costs or commitments start with preparation and which arise only on use? That difference can change the choice even when both arrangements meet the deadline.

**What if the team is still waiting for a report?** Separate the time an event occurs from the time the deciding Agent can act on the report. At each point where waiting could lose an option, ask which reports might have arrived and what the team could still do without the others. For a guarantee, identify a course of action that works in all the situations still possible on the same information. Where reports can differ, derive each participant’s response from what reaches them. Can someone rely on preparation that another would skip? Check the responses together at this choice and the next (`SYSE.53:4.5`). If there is no such course, try an earlier observation, a decision by someone who can observe the event directly, or an alternative prepared in advance (`C.43:4.2`).

Use the agreed basis for comparing alternatives. For example, a project may prefer the least continuing support among arrangements that meet its evidence and safety criteria by the deadline. Include one-time work and rework where they affect the comparison. For a request to identify feasible arrangements, report which ones qualify and where the evidence is still missing. For a choice, apply the rule to the eligible arrangements. Which plans, if any, does the rule prefer and why? A plan with a reserve is one arrangement to assess. Could the team still use the reserve by the time it learned of the need to switch? Distinguish equal preference, a trade-off the rule leaves open and missing evidence. If the project needs a single plan, use an authorized way to settle that choice or identify the decision still needed and who can make it (`C.11:4.2.4`).

##### SYSE.20:4.1.5 - Put the chosen arrangement into use and observe its receiving result

When a change is selected, state its conditions, any permission required, the responsible performers and what would
reopen the choice. To implement it, make the necessary resources and instructions available. Use or obtain the reservations,
service configuration, input agreements and change returns it requires, and revise the applicable
WorkPlan or MethodDescription as needed.

Use existing observations of representative performance or obtain those required to follow the result into use. Did the intended inputs arrive
under their stated configurations? Could the operations share their resources as planned? What preparation
survived an update, what was repeated, and when was the integration recommendation usable?
Compare those observations with the proposed reasons for overlap. Separate a shorter preparation time from
a shorter whole result, and a technically usable result from an authorized release.

Use current evidence if it already answers the chosen question; a new trial is not mandatory merely because
the account was rewritten. Where the arrangement is new, distinguish a constructed schedule, a pilot and
evidence of recurring performance. If support or performers differ in the intended use, successful work
under richer assistance does not settle that transfer.

##### SYSE.20:4.1.6 - Return from the changed condition to the affected construction

Begin with the changed fact: a provider's latest completion, resource window, configuration, interpretation
rule, agreed limit, assumption about use or authority condition. Find the operation that relied on it, recompute or reinterpret
that contribution, and follow its direct receiving uses and shared demands. Retain an independent operation
and its evidence when their conditions still hold.

Reconsider the whole choice when the change can affect whether the arrangement meets its acceptance rule. Valid individual results can remain
too late or jointly incompatible for the required use. Conversely, a changed local estimate need not reopen
an unaffected release claim. Distinguish redoing permitted Work, changing its plan, varying or replacing a
Method, and correcting an inaccurate description.

If an alternative still meets the conditions, the authorized decision maker can select it or retain a supported incumbent. Arrange implementation when authorized.
If no arrangement meets the conditions, identify any missing contribution or ask the appropriate holder to change
the receiving condition. Silence, a later date typed into a plan, and an unconfirmed supplier request are
not changed commitments. A project-local observation can enter SYSE.21 without establishing a wider cultural
change.

##### SYSE.20:4.1.7 - Change a system in service when the grounds for the next step change

A supplier changes what a check certifies. The operator can still run the plant. Can the team still replace a unit on the next shift? In continuous engineering, take the service and the proposed change together. The test for accepting the replacement may take the standby unit out of service. Conversely, keeping it available may rule out the very test on which the change depends.

*What must keep working? → What must we finish? → What will let us take the next step? → What can we arrange before we know which way to go? → After each possible outcome, where can we pick up the work? → What must we leave in place for the next shift?*

**Find the first choice that could change.** Start from the service people rely on, at the loads and for the period in question. What interruption, reduction or substitute have they agreed to? Separately, what will count as finishing the change, and by when? Leaving the old unit running might satisfy only the first undertaking. If failure calls for restoration instead of completion, establish exactly when that alternative applies, who may invoke it and what remains due.

Which configuration, interactions and support produce that service? Trace the claim used at the next decision back to the actual unit, observations, calculation and report. If a platform supplied the result, which build ran against what, and does the installation preserve the conditions the platform guarantees? Compare the old and new grounds (SYSE.19 §4.1). A change of calculation may leave usable measurements. A new sensor mapping can change which quantity they describe. A different installation can need new observations. A change of agreement can require another witnessed test with no change in the technical answer. Check separately what the person or controller may do on the evidence that will reach them.

Follow the difference to **all** the choices that used the old premise. Look in the recovery procedure too. A replacement report may still identify a spare well enough to order parts but no longer qualify it to take the load. If all the necessary conclusions and permissions hold throughout the change and the work still fits, retain the plan.

**Where can we resume the old plan?** Work back from completion and from each required recovery. At a proposed point of return ask what the remaining operations actually need. Include the load they will meet, time left, work in progress, data already written or queued, available people and equipment, and what each participant can establish and is authorized to do. Keep only distinctions the work or its justification needs. A different rig may have supplied equally good evidence. Returning to the same software version may leave a reader unable to process the new records (SYSE.34 §4.6).

Use an existing justification wherever it covers those conditions. For the rest, take the last unsupported operation first. What would let it start, keep service within bounds **while it runs**, and leave the conditions needed afterwards? Put those requirements to the preceding work. Follow a shared requirement back to every operation that can defeat it. If a proposed test needs the only spare, check the other work relying on it at that time (MNT.15). If the test needs a separate supply, who will obtain, connect and qualify that supply before the test? Apply the same reasoning to its provision until an available contribution suffices (SYSE.3).

**Build the missing part from what the team can do now.** At the first doubtful choice, which cases could still look alike to whoever must act? Include their own observations and earlier work. Can they use the same authorized action in every such case? They might establish a known configuration directly, obtain a distinction in time, or prepare several options before they have to choose. Keep any check needed to authorize the action itself. Establishing the configuration by construction can remove the need to diagnose its predecessor without removing the need to qualify its use.

For each proposal, follow what the operation can change and what the next participant will learn, including a late or absent report where possible. Which of the supported continuations could that participant use then? Different replies can lead back to different places in the plan. For cases still indistinguishable, one course must work across them. With separate decision makers, check their rules together, including cases where one cannot tell what another has done (C.43 §4.3). Their earlier preparations must fit together too. A reservation may serve either of two exclusive uses if it can be assigned in time. It cannot serve both at once.

If the operator may call for recovery during the work, try that call where interruption would be hardest. What has already taken effect, how soon can the team detect the call and stop, and what can it still use? Include the rest of an operation that cannot be interrupted. Cover every allowed call time by the argument or check the other cases separately (SYSE.11 §4.1.1, MNT.7). Start with the preparation already in place. What could the team still change after the call? If a different fixture is needed, include the time to obtain it, fit it and check it. During the switch, can the team still meet the service terms, including any further calls they cover? A missed booking deadline or an irreversible change can rule that route out. A different fixture alone does not. Establish the restored function and permission to resume use separately (MNT.10–11).

**How far back must the repair go?** Stop extending a proposed repair where every possible return meets the conditions of a supported continuation. This works because the repaired part meets the obligations up to that point and establishes exactly what the rest relies on. Check that the two parts agree on time, reservations, outstanding effects and who takes over. A plan that keeps deferring the change has no such argument.

For a bounded number of steps with finitely many relevant possibilities and a shared history of decisions and observations, build the answer backwards. Start with acceptable finishes and the conditions under which an existing continuation is already justified, including its time requirement. Count a situation as covered one step earlier if there is an allowed operation that protects service, preserves the recovery owed during it and leaves a supported continuation for **every** possible next observation, with the time then left. Treat each group of cases that still look alike as one situation for the decision. Keep the differences within it that can affect what follows. Account for at least one outcome in every case. Build each pass using only continuations covered before it began. Include waiting and preparation in elapsed time.

If every step takes one time unit, start with finishes alone and try successively longer horizons from the same starting time. The first horizon that covers your starting situation gives the shortest guaranteed time when the account and choices are complete: the first operation of any successful plan has to pass this very test, and each accepted operation leaves a shorter supported plan. For unequal durations use actual windows (§4.1.4). Branching on each report can multiply the cases at every step. For one feasible arrangement, stop when you have justified it, using a bound that covers several cases together where possible. To rule out all plans, cover the alternatives too.

**How late can we leave the check?** Distinguish the last opportunity to arrange it from the last opportunity to run it. Work back from the first use of the verdict. Which starts still let the team respond in time, including to a failed or missing check? Work forward from the installation and its changes. When will the right configuration be present, the evidence still obtainable and the reserve available throughout the test? Can the team preserve a reading now for assessment later? That may buy time, unless acceptance requires a witness at the measurement itself. Include what can change between the check and the use. A switch can destroy the only trace or make recovery too slow. Testing earlier can leave you with an expired verdict. There may be several separate windows.

If the team must set one time in advance, try the latest remaining start first. Can you get there from the present situation, keep service, obtain what you will need and still meet every obligation? If not, try an earlier one or change the arrangements.

If timing can depend on reports, can the team take one more step without starting the check and still finish after every possible reply? To promise a longer delay, try a cutoff time. Exclude starts before the cutoff and build the continuations again, keeping any preparations and decisions due earlier. Allow a route without the check only where it settles the work and meets the terms. With the same deadline and other terms, a later cutoff can only remove plans. On a finite timetable the latest cutoff that still admits a plan tells you how long you can promise to wait. The actual start need not be the same in every case. A particular report can let you wait longer. If you can dispense with the check altogether, say so.

**What could change the answer?** At a failed step, which requirement rules out each alternative? Go back before the work loses a needed reading, permission, option or reserve. Compare moving the measurement, changing the service arrangement, preparing another means of recovery and making a different change. Earlier testing helps only if the result will still apply when used. If the test itself changes the load on the shared service, reconsider both the comparison and the service available during it (SYSE.35 §4.6). Establish what will actually prevent two teams from taking the same reserve. A counter showing both withdrawals can report the conflict too late.

**What must be ready before the shift?** For one workable plan, obtain what its first operation needs and what must be arranged now for each later outcome. For procurement, several plans may matter. If the means are reusable, compatible and harmless to add, combine what the first operation needs with one sufficient set for each possible reply. Count common items once. Try alternative combinations: the larger of two sets for one outcome can share more with what another outcome requires. Repeat for the alternative first operations. Drop a strict superset when asking only which sets suffice with nothing to spare (B.5.RR §4.3.1). Keep separate promises of faster completion or wider use. For crews, shared equipment or expiring grants, put their actual use back on the clock. Compare the cost of recovering and qualifying a plan with using another available one or designing afresh.

Give the incoming shift the supported service and change, the test or action each finding permits, and how to recognize the last opportunity to act. Can they get the report, obtain control of the reserve and carry out the choice in time? Check the arrangement with their access and authority. Preserve alternatives that could matter under foreseeable changes of support. Two ways to proceed can be equally fast today but depend on different grants. Withdrawing one grant at a time can miss the need for another way when several lapse together.

**Why a check can rule out its own use.** Consider a replacement controller. The existing controller runs the main drive until transfer. A separate standby drive covers failures. The installation report used to certify that the replacement controller and the main drive could work together. Now it reports only that the controller is installed. The team can still use the existing transfer and removal instructions once it has a current favorable verdict for the installed pair. In this example each operation takes one shift, including its result and handover. The check is decisive and an authorized reset always establishes a compatible setting. Neither the setting nor the conditions of use drift. The operator still requires a check of the resulting pair before transfer.

If the team can reset immediately, it can reset, check, transfer and remove in four shifts. If only a negative verdict authorizes reset, it must check first. A pass lets the team resume at transfer. A failure requires reset and another check before the same transfer and removal. With only those operations, no overlap and both initial settings possible, the second rule requires five shifts for a guarantee. The equipment and task times are identical. The right to take the first action differs.

Both calculations assumed the checks could run. Suppose the operator can demand return to standby duty throughout a check. The test rig borrows the standby drive’s supply for a whole shift and the test cannot be interrupted. Reconnecting and qualifying the standby takes another quarter shift. The operator allows half a shift from a call. Checking at the end alone suggests time to spare. A call just after the start leaves almost a shift of testing **before** the quarter shift can begin. Neither order meets the agreement. Another shift in the schedule would not cure the shortfall. An independent supply for the rig could. Before ordering one, ask which test conditions depend on that supply and what would qualify the result for the installed pair.

#### SYSE.20:4.2 - Record the Result

Give the receiving engineer the account, assessment or authorized choice requested. Use the table for the details needed
to recover that result. A short existing account can carry them.
Reuse adequate accounts and models. Explain an omission when the recipient could otherwise mistake it for a consequential gap.

| Result position | What the receiving engineer needs |
| --- | --- |
| use boundary | Engineering result, receiving question or Work, configuration, intended use and relevant time window. For a decision, identify its holder and authority. |
| Method and Work structures | Representative performed Work or a prospective plan, performing Agents, enacted or proposed Methods, Work wholes where claimed, and the direct relations on which the answer depends. |
| companion structures | Structures on which the answer relies, with each structure’s subject, use, consequential correspondences and losses. Section 1 gives examples. |
| order and suitability | State the supported overlap or required order and the grounds for each material relation. If assessing suitability, state what the arrangement can deliver for the specified use and what a remaining conflict or unknown prevents. |
| moved burdens | Each material burden, the scope that loses it, and the scope that receives it. |
| alternatives and choice, when a decision is requested | Offered options or a defined family of arrangements, changed relations, comparison basis, rule and grounds for the authorized outcome. Record the selected arrangement, including any switch to a reserve. For a set retained under the rule, state which options tie or remain incomparable. For rejection, further inquiry or referral, state the reason and what, if anything, remains to be resolved. Retain accepted losses and protected constraints. |
| continuation | Identify the supplied result and its receiving use. State any missing contribution, further question, permitted Work or change that would require reconsideration. Include implementation and later representative Work when the choice calls for them. |

When an authorized choice has been made, its bounded record states the outcome and reason. A dependency or suitability account can independently supply
a design constraint to `SYSE.12` or a project-local Method variant to `SYSE.21`. Each receiver uses it within its own remit.

#### SYSE.20:4.3 - What Changes in Practice

Engineers can establish which Work may overlap, what must wait, which Methods are enacted and
whether the arrangement serves its intended use. For a requested arrangement they show how its parts can work together. For a comparison they examine the alternatives and burdens transferred to other work,
with implementation and assessment conditions made explicit. The account preserves the reasons for those dependencies so they
remain visible when a diagram or process label changes.

### SYSE.20:5 - Worked Case: Power-Converter Integration

This example illustrates three questions about overlapping Work. Which operations actually ran together? What could the team conclude from their results? How late could it wait before committing to another way of obtaining the evidence? The durations, resource commitments and qualifications belong to this example.

#### SYSE.20:5.1 - Recover the failure before making the plan

A team prepares an integration recommendation for a power converter. A separate decision determines whether to authorize release.
The team records the following Work in its diagnostic run:

| Work occurrence | Interval on the run clock | Directly relevant relation |
| --- | --- | --- |
| physical-model correction | minutes 0–25 | overlaps simulation during minutes 10–25 |
| numerical simulation | minutes 10–35 | uses named model editions and depends on a compatible solver service |
| rig reconfiguration | minutes 30–50 | must finish and receive rig-release authority before closed-loop test |
| closed-loop test | minutes 50–75 | uses the released rig and named converter configuration |
| evidence review | minutes 70–90 | begins before test completion; its final inference needs the test evidence |

The provider performs solver-service recovery during minutes 32–43. That Work remains separately identified;
its overlap does not make it a constituent of the project Work. Earlier laboratory training is neither
simultaneous with nor part of this run. Evidence of capability under the relevant conditions is needed;
the training date establishes only temporal order.

Each occurrence has a performing Agent and enacted Method, with assignment and authority recovered where
the claim uses them. The five intervals establish temporal relations, not that five Methods compose one
Method. The rig-release condition and solver-service dependency require their own grounds.

The engineers connect three descriptions: the Work relations; the converter, control board, power stage,
rig, load bank and platform under their subject and service relations; and the model editions, solver
configuration, simulated results, measured traces and criteria under their representation-use relations.
These are the structures needed here. For the diagnostic run the review procedure calls for a simulation of the corrected model with a compatible solver. The run record identifies the earlier model. There is no basis for extending its results to the correction. The service incident also leaves solver performance open. The recorded overlaps answer which work ran together.
Checking suitability gives a further result: the recommendation written at minute 90 lacks the evidence needed for use. Neither conclusion requires choosing how to run the work next.

#### SYSE.20:5.2 - Obtain the inputs that determine possible overlap

For the next run, the lead needs a qualified recommendation for converter configuration C7 by minute 105.
The relevant specialists supply these conditions:

| Contribution or condition | Qualified case input and its consequence |
| --- | --- |
| Model and simulation | Model correction takes 25 minutes. A qualifying simulation takes 25 minutes on the final model with a compatible solver. No qualified change envelope permits an earlier simulation to stand for it. |
| Shared provider | Recovery finishes no later than minute 43; compatible capacity is reserved continuously after recovery for this run. A health and configuration check is included in admitting the simulation result. |
| Rig and test | Rig setup and its release take 20 minutes and depend on already fixed C7 rig instructions, not the unfinished model correction. The test takes 25 minutes after both rig release and the qualifying simulation have become usable. |
| Interpretation | After simulation, a two-minute configuration and evidence check interprets its result for this C7 test. Include this work in every alternative. |
| Review | The applicable review Method permits 15 minutes of procedure and available-evidence preparation followed by a five-minute final inference after the test evidence arrives. A review done wholly after the test takes the same 20 minutes. |
| Performers and equipment | A modeler, a simulation operator, a test operator and an authorized reviewer are distinct qualified participants. One laboratory engineer performs rig setup, the two-minute check and any local-service setup, one operation at a time. All have confirmed availability during minutes 0–135, and rig and test equipment remain available through that interval. |
| Local solver alternative | A compatible local service is already qualified for this use. Setting it up takes the laboratory engineer 15 minutes. Using it transfers configuration, security and validation responsibility to the laboratory and adds two hours of maintenance each week; that capacity and authority are available if chosen. These are current case facts, not consequences of installing software. |

The lead's rule is to meet C7 evidence eligibility, rig and authority conditions, and the minute-105 deadline;
among eligible options, prefer lower additional continuing service burden. Setup and interpretation durations
are included in the schedules. Other immediate costs are accepted within the lead's stated budget and do
not distinguish the options in this case.

The current unqualified overlap is excluded: its early result lacks the required support. A feasible current
arrangement would remain an option, but retaining a failed premise is not the incumbent.

#### SYSE.20:5.3 - Construct and compare three complete arrangements

First preserve all dependencies in a serialized option A. Then examine each wait: rig setup need not wait
for the model or simulation, and the first 15 minutes of review need not wait for test completion. Moving
only that independent work earlier constructs B. Finally replace the unavailable shared-service interval
with the qualified local alternative to construct C, including the laboratory engineer's competing setup.

The schedules use the shared provider's latest qualified ready time. They show completion bounds under the
stated durations and availability; earlier recovery may allow an earlier start.

| Operation or result | A — serialized | B — independent preparation overlaps | C — qualified local solver |
| --- | --- | --- | --- |
| Model correction | 0–25 | 0–25 | 0–25 |
| Local-service setup | none | none | 0–15 |
| Qualifying simulation | 43–68 | 43–68 | 25–50 |
| Configuration and evidence check | 68–70 | 68–70 | 50–52 |
| Rig setup and release | 70–90 | 0–20 | 15–35 |
| Closed-loop test | 90–115 | 70–95 | 52–77 |
| Review preparation | 115–130 | 80–95 | 62–77 |
| Final review and recommendation | 130–135 | 95–100 | 77–82 |
| First usable recommendation | minute 135 | minute 100 | minute 82 |
| Additional continuing service maintenance | none | none | two laboratory hours per week |

A is eligible as an evidence arrangement but its schedule does not meet the deadline. In B, the test starts
by max(20, 68+2) = 70. Review preparation finishes with the test, so the recommendation is ready by 95+5 = 100.
Every required result is joined; early review is preparation, not early release.

For C, placing local setup at 0–15 and rig setup at 15–35 avoids simultaneous demands on the laboratory
engineer and lets simulation begin when the final model is available at 25. The test starts at
max(35, 50+2) = 52 and the recommendation is ready at 77+5 = 82. Reversing those two setup tasks would delay
local-service availability to 35, simulation to 35–60, the test to 62–87 and the recommendation to 92.
Thus even this small example needs a resource order as well as an information order.

Both B and C meet the deadline. The lead selects B because C adds continuing laboratory maintenance. The earlier finish under C would matter under a rule that values it. Loss of the maintenance capacity would instead remove C. Compared with A, B makes the same qualified result available 35 minutes earlier. The team cannot count the minute-90 output of the diagnostic run as a usable recommendation.

**Example of a choice the comparison can leave open.** Suppose the lead wants to know which plans meet the deadline. Both B and C do. If earlier guaranteed delivery and lower maintenance both matter, B saves two hours of maintenance a week and C brings the guaranteed finish forward by 18 minutes. Which matters more here? The team can report both results and ask the lead to settle the trade-off if one plan has to be chosen. Under the original rule in §5.2, meeting the deadline settles the timing question and B wins on maintenance.

The lead authorizes implementation of B. The project reserves the resources and updates the plan and review instructions. In the next run, follow the work through to a usable recommendation. Use SYSE.12 to check whether the platform and provider can support the reserved run. An observation from the run can enter SYSE.21.

#### SYSE.20:5.4 - Change one provider condition and retain the valid work

Before execution, the provider reports that recovery could take until minute 60. The team revises its forecast. It checks the agreement separately to establish what the provider undertook to supply and when. Keep the other durations and resources unchanged.

If recovery takes until minute 60, B now gives simulation 60–85, interpretation 85–87, test 87–112, preparation 97–112 and final review 112–117. Can rearranging the independent work save B? The simulation, check, test and final inference take at least 25 + 2 + 25 + 5 = 57 minutes in sequence. The service has to be usable by minute 48 to meet minute 105. With the model ready at 25 and the other reservations intact, readiness by 48 suffices if the operator can use the service immediately at 48. The new forecast leaves a later recovery possible.

C can still finish at 82 if chosen at the outset. Could the lead wait until minute 48 to find out whether B will work, then start preparing C? With no local setup yet, even an immediate decision would put the local service at minute 63 and the recommendation at 120. The team needs to distinguish **starting preparation** from **choosing which service to use**.

For the example, suppose the lead can reserve both services, authorize local preparation in advance and switch at minute 48 with no further delay. The lead agrees in advance with the laboratory engineer and the simulation operator on when to prepare each service and when to use it. Both see the provider's confirmation as soon as the service is ready and can act on it immediately. The laboratory engineer completes rig setup and obtains release by minute 20. Working back from 48 leaves time for the 15-minute local setup if it starts by minute 33. If the laboratory engineer has no confirmation at 33, the engineer starts local setup then. As in §5.2, once ready the shared service stays reserved for the run. At 48 the operator uses the shared service if confirmed and the prepared local service otherwise. In either case the simulation can run at 48–73, the engineer can check the result at 73–75, the test can run at 75–100 and the reviewer can prepare at 85–100 and conclude at 100–105.

If using the local service triggers the maintenance commitment, a recovery between 33 and 48 can still spare the laboratory two hours of work each week. If setup itself creates the same commitment, that advantage disappears once setup starts. Check the actual terms and allow for any switching time before relying on this alternative. If the local service cannot be obtained or supported, seek another way to meet the date or ask the deadline holder to reconsider it. Check what the provider agreed to before counting on an earlier recovery.

**Example of allowing for the time it takes to learn of recovery.** Keep the two reservations and the agreed instructions. Now confirmation reaches both participants five minutes after recovery. The operator may start a shared run only on confirmation. As before, the operator can start a run on the prepared local service immediately. At minute 48 there may be no confirmation either because recovery occurred at 44 or because the service is still down. Waiting for the report in the first case would push completion to 106. The engineer's instruction to start local setup at 33 unless already notified still works. At 48 the operator uses the prepared local service if confirmation has yet to arrive. To rely on the shared service alone, the team would need recovery by 43 with this reporting delay. A commitment to restore the service by 48 would leave out the time the operator needs to learn of it.

For an arrangement already under way, use the work completed and the time and resources still available. Carry forward the model, rig Method and review split while their grounds hold. In any project, compare the time when the deciding information can arrive with the time when waiting would lose an alternative. That comparison tells the team what to prepare before the choice is known.

#### SYSE.20:5.5 - Resolving a coupled design question with a trial

This second example illustrates a dependency in both directions. Consider a pipe route whose clearance depends on a bracket position, while the bracket design depends on
that route. Starting either drawing earlier leaves their mutual fit open. A joint geometric calculation could settle the question if it represented the installed positions accurately enough. In this prototype the assembled position under load is uncertain, and the specialists have qualified an adjustable fixture and pipe mock-up for checking the fit under that load.
They select the initial route and bracket setting within the fixture's permitted range, check the joint
fit, and return the measured interference or clearance to both designs. The fit criterion and fixture
qualification come from the assembly specialists.

A successful joint fit permits the specified final-design step; an interference returns to the affected
geometry. If the needed movement exceeds the fixture's permitted range, its qualification no longer
supports that trial: obtain another means or revise the proposal. The fixture work may be reversible while
drilling final holes is not. Keep drilling behind the required fit and authorization condition.

### SYSE.20:6 - Bias Annotation

Watch for these recurring interpretation biases:

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| lifecycle or maturity bias | A familiar stage diagram or maturity ladder becomes the Work architecture. | Recover the obtaining Work, Methods, and direct relations before retaining any structure. |
| software-transfer bias | Software evidence sets cadence, assurance, and release conditions for physical engineering. | Transfer only the supported contribution and retain the physical configuration, specialist, safety, and test conditions of the receiving case. |
| official-source bias | Publication or institutional prominence is treated as enacted prevalence or effectiveness. | State the supported source claim and use bounded observations or qualified expert estimates for actual practice. |
| human-only or AI-replacement bias | A job title is assumed to perform all Work, or one AI-produced result is treated as autonomous whole-project engineering. | Identify the performing Agents, their bounded Work and capability, the participating Systems, evidence use, and decision authority. |

### SYSE.20:7 - Conformance Checklist



- [ ] The account states the supported overlap or required dependency and its grounds. When the question concerns whether the arrangement preserves that relation, it gives the supported conclusion and any material conflict or uncertainty.
- [ ] The result answers the question about dependencies, the suitability of the arrangement, or the requested choice, to the extent its grounds permit. If a choice was made, the account
      also identifies the deciding Agent, authority, outcome and reasons, whether in the same account or a separate decision record.
- [ ] Performed Work has its temporal extent, performing Agent and enacted Method; a prospective arrangement
      states its planned operations and qualifications. Assignments are stated where attribution matters.
- [ ] Method composition, Method unfolding, Work parthood, Work overlap, and required order use separate claims.
- [ ] Provider or enabling Work, capability-development Work, and cultural change keep their own relations.
- [ ] Each selected structure supports the requested answer. Its consequential correspondences and losses are clear.
- [ ] Every local gain names any material moved burden and its receiving scope.
- [ ] For a choice, the allowed variations, receiving criterion, sufficient grounds and authority support the selected result. When alternatives are being compared, the comparison uses the stated basis and rule. State whether the comparison establishes suitability, ranks the alternatives or leaves a choice open.
- [ ] An observed overlap identifies the intersecting Work intervals. For a proposed or assessed overlap, the account states which work can start, the conditions
      for that start and any reconciliation needed before the result is used. It identifies any consequential limit of preliminary information. If the choice depends on later information, show how long each option can be kept available and what the preparation already commits the project to. For a promised result, check what the team can still do if reports arrive at different times or fail to arrive, wherever the promise covers that case.
- [ ] When the answer depends on the feasibility of the whole arrangement, it accounts for shared resources, support, interpretation
      and applicable rework. Local completion times alone cannot establish feasibility.
- [ ] For a proposed change to a system in service, the assessment states whether the plan can meet the agreed service and recovery terms throughout the work, including during a check or an unfinished switch. It explains any conflict or uncertainty that affects the answer. It accounts for the time and means needed to change the preparation after a call. For a proposed delay it considers what the team could still do in time with the information and authority it would then have.
- [ ] Where a choice was made, the account distinguishes it from implementation Work, later observations and cultural continuation.
- [ ] The receiving Agent gets the requested conclusion and its grounds, including the authorized outcome if a choice was made. Any missing evidence, next question, permitted Work or material condition for
      reconsideration is clear where it applies.

### SYSE.20:8 - Common Failures and Repairs



| Recurring failure | Repair |
| --- | --- |
| A first–then procedure is presented as levels | Keep the direct temporal or transformation relation; recover Method organization separately. |
| Overlapping Work is treated as proof of Method composition | Identify each Method and require an obtaining Method-part relation before claiming a composite Method. |
| A Work part is placed inside the engineered System | Keep the Work structure and subject structure separate; relate their descriptions through named uses. |
| A connected model is treated as the integrated engineering reality | Name the model epistemes, their subjects, correspondences, losses, and receiving uses. |
| A platform service is assumed usable whenever dependent Work runs | State the provider Work, service condition, compatibility evidence, access, and moved maintenance burden. |
| One local activity becomes faster while the engineering result still waits | Use an adequate measurement of the receiving result or obtain one. Identify the limiting contribution and any burden moved elsewhere. |
| A selected option lacks a comparison rule or authority | Recover the eligible arrangements, grounds for the required choice, deciding Agent and authority before calling it a decision. Name a next probe only when further inquiry is the selected continuation. |
| A preliminary result is accepted because it is labelled provisional | Recover its allowed use, change sensitivity and reconciliation; wait or obtain the missing qualification when these cannot be supplied. |
| Separately feasible tasks require the same resource simultaneously | Construct a joint resource order or obtain qualified capacity, then recompute the first usable whole result. |
| A feedback arrow is removed from a drawing and the dependency is forgotten | State the starting assumption, perform the informative iteration and reconcile the coupled results. |
| A decision is reported as changed practice | Identify later implementation Work and representative observations separately. |
| One project choice is reported as cultural success | Supply it as one project observation to `SYSE.21`. A qualified current account can finish there; claims about recognition, enactment, selection or retention need their own applicable evidence, without automatically commissioning new Work. |

### SYSE.20:9 - Consequences

The project can retain productive overlap while preserving the conditions on which each use relies, including required order, configuration
identity, evidence status and authority. The selected structures, their direct relations and their correspondences support
the requested dependency finding, an assessment of suitability or a bounded engineering choice. Platform and capability dependencies become visible before a local gain is
accepted.

The cost is recovery of the Work occurrences, Methods, configurations, result uses, and authority needed by the
question. Judge diagrams by the relations they let the receiver establish. Some local improvements will lose
priority when their moved burdens become visible.

### SYSE.20:10 - Rationale

Method organization, dated Work order, and simultaneous Work answer different questions. A Method unfolding says
how a reusable way of doing is organized. A temporal relation says when admitted Work occurs. Work parthood says
which occurrence contributes constitutively to another Work whole. Treating them as interchangeable destroys
either useful overlap or necessary order.

Engineering adds a recurring domain difficulty to the general `C.32.MWA` problem: several contributions must
produce a result about one configured engineered System while using models, evidence, specialist decisions, and
enabling Systems with their own identities. Connecting those structures to the receiving use explains required order, what can overlap and
whether a given arrangement works. When a choice is requested, those findings supply its engineering grounds.

### SYSE.20:11 - SoTA and Source Use

Competent engineering practice already includes dependency recovery, iterative design and resource-aware
scheduling. Use an adequate existing arrangement directly. This pattern's narrower contribution is to
construct and qualify overlap for one configured engineering result, including preliminary-input use,
evidence joins, provider conditions and shared resource demands. Its worked timings are a conditional
construction, not a comparative field study.

| Source | Retained contribution and use here | Limit or difference |
| --- | --- | --- |
| Current FPF A.3.1, A.15.1, A.22, B.1.5, C.27.TA, C.30.ILC, C.30.STRAT, C.32.MWA, C.32.MLAO and C.36 | Method and Work identity, temporal and constituent relations, selected structures, architecture synthesis, locating a remaining architectural conflict, developing alternatives and cultural continuation. | C.32.MWA supplies the general account; this pattern develops the engineering construction and the assessment or bounded choice that depends on it. |
| Dependency and Structure Modeling community: [building a DSM](https://dsmweb.org/building-and-creating-a-dsm/), [sequencing](https://dsmweb.org/sequencing-a-dsm/) and [tearing](https://dsmweb.org/tearing-a-dsm/) | Recover direct input dependencies with their explanations, identify coupled groups, and expose provisional assumptions used to begin an iteration. These supply the dependency and cycle treatment in :4.1.1 and :4.1.3. | These established Methods expose real dependencies and starting assumptions. Their application still needs the case's engineering, resource and authority qualifications. |
| [DORA Continuous Integration](https://dora.dev/capabilities/continuous-integration/), “How to implement CI”, “Objections” and “Common pitfalls” | Frequent integration, repeatable builds, feedback and repair belong together; the useful result includes review, integration and testing. This informs the distinction between early local completion and usable whole results. | A software contribution with implementation prerequisites; no universal cadence or physical-test substitution is transferred. |
| [DORA Platform Engineering](https://dora.dev/capabilities/platform-engineering/), updated 12 January 2026, implementation and impact sections | User-journey construction, an initially limited platform, extensibility and task feedback make qualified service support a substantive alternative. They inform :4.1.3 and its return to SYSE.12. | Practitioner guidance already concerns end-to-end use. The pattern adds case-specific engineering compatibility and support comparison. |
| [DORA Streamlining Change Approval](https://dora.dev/capabilities/streamlining-change-approval/), updated 30 October 2025 | Peer review, early feedback and differentiated treatment of consequential changes inform the early-preparation/final-decision split. | The guide retains authorization and separation-of-duties purposes. It supplies no permission to bypass physical, specialist or external release conditions. |
| [DORA 2025, State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/), v.2025.2, pp.68–72 | The report relates platform quality to whole developer experience and reports performance benefits alongside delivery-instability trade-offs. It supports comparing the receiving result and residual burden in SYSE.20:4.1.4–SYSE.20:4.1.5. | Reported software estimates and interpretation do not establish the converter timings or hardware safety. Use the capability guides above for their implementation guidance. |
| Flow Engineering, [The Iterative Systems Engineering Handbook, Volume I](https://www.flowengineering.com/handbook/iterative-systems-engineering/volume-1), chapters 2 and 4 | Cross-functional negotiation, provisional design assumptions, feedback and whole-project trade-offs inform construction of coupled alternatives. The account itself retains iteration boundaries and external constraints. | Provider-authored practice proposals and cases; claims of universal iterative superiority or organizational prevalence are not adopted. :4 explains the permitted assumption and return in the receiving engineering case. |
| Current AI-engineering evidence qualified in SYSE.15 | Compatible observations can inform a bounded alternative involving AI-capable Systems and its actual support. | An output or local speed gain supplies no whole-project capability, configuration correspondence or decision authority. |
| [Komenda, Novák and Pechouček, *Multiagent Plan Repair by Combined Prefix and Suffix Reuse*, §3](https://www.aronde.net/uploads/tx_pubdb/mags2015-KomendaEtAl.pdf#page=7) and [Prenzel, Hofmann and Steinhorst, *Rollback Sequences for Dynamic Reconfiguration of IEC 61499*, §III](https://tum-esi.github.io/publications-list/PDF/2022-INDIN-Rollback_Sequences_for_Dynamic_Reconfiguration_of_IEC_61499.pdf#page=3) | In §4.1.7, find conditions for resuming an existing plan and work out how far a promise of recovery can extend under timing and reversibility constraints. | Reusing instructions requires the conditions of the actual remaining work. A contractual recovery can use another system or a substitute service where the agreement permits it. |
| [Chatterjee, Doyen, Henzinger and Raskin, Theorem 3.4](https://arxiv.org/pdf/0706.2619#page=9), C.43 §4.3 and C.39 §4.3.4.17 | Plan from the possibilities left by each observation. Build back from acceptable results for a bounded guarantee. | The finite construction in §4.1.7 needs a shared basis for the decision. A planner with all reports can have options unavailable to separate crews. |
| [Google SRE Workbook, “Dependencies and Isolation”](https://sre.google/workbook/canarying-releases/) and [Kubernetes, “Disruptions”](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) | A trial can affect its control through a shared dependency. A PodDisruptionBudget can count unavailability during a rolling upgrade without limiting that upgrade. | Check both the inference and the actual coordination of competing uses in §4.1.7. The mechanism that can prevent the conflict depends on the installation. |

Compared with direct DSM use, this pattern keeps its relation recovery and cycle construction, then joins
them to the engineering result's eligibility and available means. Use the fuller DSM treatment for a coupled
network that needs it. Compared with competent DORA or iterative-engineering practice, the gain is an
obtainable engineering account of what may start, what must be joined, and what a changed condition reopens.
Where a project's existing Method already supplies that account, repeating the pattern adds no new result.

Reopen the affected claim when a later source or representative Work changes the relied-on Method, relation,
qualification or burden. Source publication status alone does not establish a changed engineering answer.

### SYSE.20:12 - Relations



- `SYSE.15` supplies compatible engineering-Method repertoire claims. Availability alone supplies no fit or
  enactment claim.
- `A.3.1` governs Method identity, multiple-parent classification, participation in several whole Methods,
  refinement, and replacement. `B.1.5` governs any claimed Method composition.
- `A.15.1`, `F.6`, and `C.27.TA` govern performed Work, attribution when needed, and direct temporal claims.
- Use `A.22` and `C.30` to identify structures and architecture claims, `C.30.STRAT` to interpret a level or stack label and `C.32.MWA` to relate the structures.
  When a design choice improves one result at the expense of another across scales or uses, `C.30.ILC` locates the remaining conflict. Use `C.32.MLAO` when the decision calls for alternative designs to reduce it.
- `C.11` governs the bounded choice after alternatives are available; `C.18` governs alternative generation and
  `C.24` later implementation sequencing when those questions are current.
- `C.2.1`, `C.29`, and the applicable model-use, evidence, configuration, and assurance patterns govern the
  epistemes and correspondences used to establish the answer. SYSE.10 supplies evidence qualification, SYSE.13
  configuration correspondence, and SYSE.14 the separate release or transition decision.
- `SYSE.20` can supply a bounded platform-design constraint to `SYSE.12`. It can supply a project-local Method
  variant observation to `SYSE.21`, where cultural continuation is evaluated.
- Operations Management retains continuing-flow specialization; Organization Change Engineering retains
  organization capability and assignment changes; application DPFs add the physical, computational, clinical,
  legal, safety, or other specialist distinctions that change their engineering action.

### SYSE.20:End
