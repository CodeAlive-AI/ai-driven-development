## SYSE.20 - Reconcile Overlapping Engineering Work and Required Order

> **Status:** Stable

### SYSE.20:0 - Use This When

Do two design calculations each need the result of the other? [Which input could you supply provisionally?](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20413---construct-alternatives-by-changing-the-obstructing-relation) Which engineering work could start now? What must wait, and for what? Use this pattern when earlier feedback, a different way of building or a change in service makes the answer worth finding.

For a change to a system in service, [§4.1.7](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20417---change-a-system-in-service-when-the-grounds-for-the-next-step-change) connects continuing operation, the conditions of the next decision and the work needed to finish the change. For the transition itself use [SYSE.55](41-syse-55---plan-a-change-to-a-system-in-service.md). Use SYSE.19 alone if revising a conclusion settles the matter.

Name the operation that needs the result. Find the first point where it matters which result arrives. That may settle the order. If an established dependency already settles it, use it directly.

To decide what can actually run together, find a way to deliver the result on the right configuration with the available means and permissions. To choose among ways, compare what becomes usable when, and what extra work each choice would entail elsewhere. A choice still leaves the work to do.

Use [C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa41---eight-actions-to-explain-how-methods-performers-and-support-work-together) for how the methods, performers, systems and descriptions fit together. Use SYSE.15 to identify a missing method, Method Engineering to develop one and Operations Management for continuing flow and queues. Obtain specialist grounds for any physical, measurement or permission condition the answer needs.

#### SYSE.20:0.1 - Precision Restoration

| Name in this pattern | What it denotes |
| --- | --- |
| engineering result at issue | A named result whose use depends on the Work arrangement, such as an integration recommendation, accepted configuration, verified interface claim, released design or service condition. State what result is needed and how it will be used. |
| Method-and-Work architecture account | An episteme describing the selected Method and Work structures, the direct relations relevant to the receiving question and their grounds. When comparing arrangements, include material conflicts, alternatives and moved burdens. |
| Work overlap | The times of two occurrences of Work intersect on the chosen clock. Say whether a shared endpoint counts. Concurrent effort over an interval needs more than that endpoint. |
| required order | A precedence that holds in every feasible arrangement within the specified alternatives. Establish that there is one such arrangement and what forces the order. It can follow from a direct input, a chain or constraints on several operations together. |
| Method unfolding | An organization of positions, branches, returns, or stops inside one identified reusable Method. Dated Work order supplies evidence about Work; it establishes a Method unfolding only when the Method structure is grounded separately. |
| enabling or provider Work | Separately admitted Work that changes an enabling System or supplies a needed result or service. State its dependency on engineering Work; establish any Work-part relation separately. |
| capability-development Work | Work intended to change an Agent's capability for later Work. Its earlier occurrence establishes temporal order; capability change needs its own evidence. |
| moved burden | A burden that decreases in one scope and increases in another—for example, a material cost, delay, evidence need, dependency, risk exposure, or loss of control. Identify the burden and the scope that takes it on. |
| reconfiguration alternative | Possible-future content proposing a change to one or more named relations in the engineering arrangement. |
| bounded reconfiguration decision record | An episteme recording the authorized bounded choice outcome for the named result, configuration, use and time window, with its grounds and next question. A selected change can be supplied to later implementation Work; rejection, further inquiry and rerouting retain their own outcomes. |

Who performs each operation? A system can run the test, supply the conditions or be the subject under test. Distinguish what it did from what its model predicted, and identify who could act on the result.

### SYSE.20:1 - Problem Frame

The system and its means of production, testing and operation can change at different times. Teams develop a capability, try a change to one part and learn from work in service while other versions remain in use. What can they try separately? Which results will have to hold together for the same installation?

### SYSE.20:2 - Problem

Waiting for a whole design to settle can postpone the very trial that would change it. Starting everything at once can produce results that no one can use together. A faster operation can leave the next one waiting or move more work onto the provider.

### SYSE.20:3 - Forces

- A preliminary result can expose a mistake while it is cheap to correct. Acting on it may commit the team to a design or invalidate a trial.
- Reusing an observation saves a second run only if it supports both inferences and reaches both recipients in time.
- A service can free a local specialist while committing a provider to maintain another configuration.

### SYSE.20:4 - Solution

Find the first use of each unfinished contribution. Try to advance the work up to that point. Then ask what would let you pass it before the contribution is final.

#### SYSE.20:4.1 - Pattern-Use Unfolding

Start at either end. For a change in use, take the [expected behaviour under the stated conditions](23-syse-2---develop-linked-use-and-system-concepts.md#syse24---solution) including the tests of [the characteristics that matter](../../../sections/09-part-c---kernel-extension-specifications/47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading). What must be ready together to obtain and observe that behaviour? For a new capability of a [system that builds or tests the product](33-syse-3---plan-the-next-system-realization-action.md#syse34---solution), ask which operation it lets you undertake sooner or for the first time. Follow its result to the first use it could change.

For work already done, recover who performed each operation, when, by what method and on which configuration. For a proposal, [start with the problem you have decided to work on](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e1814---solution). Which result must the work supply to settle it? State what would still have to be observed. Use [C.32.MWA §4.1](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa41---eight-actions-to-explain-how-methods-performers-and-support-work-together) when the answer depends on how several structures fit together. Try the same schedule with a different configuration, report arrival or support assignment that still fits the descriptions. If the work could no longer finish on the same grounds, establish the missing distinction.

Separate a necessary dependency from a choice of order (§4.1.1). Check what a proposed arrangement would make possible at the point of use (§§4.1.2–4). For a change, compare the alternatives and follow the authorized choice into practice (§§4.1.5–7).

For a claimed constituent connection, use B.1.5.EW. What larger work does the performer do through this action? Which contribution makes it a part of that work? Could the action still serve one use if you changed how it was performed for another? Compare the skills needed to perform it, design its method and coordinate the uses ([§5.6](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2056---does-one-measurement-serve-both-trials)). Use B.1.5.RS if the proposal replaces a constituent Method that serves several uses.

##### SYSE.20:4.1.1 - Derive the dependencies from the result that must become usable

Work back from the first use of the result. What physical state, information, evidence and permission must be available then? Find what supplies each and who can establish it. Trace the proposed operation with each input withheld until the first step that would need it. For a disputed dependency, look for an alternative way to supply that step (§4.1.3). Which inputs does it need to start, which only to continue or finish? Split or regroup operations until you can point to the step that would fail without the contribution. For work already done, compare the plan with the records of what actually happened. Seek a missing observation if it could settle a question about performance ([§5.1](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2051---recover-the-failure-before-making-the-plan)).

**Does this work have to come first?** Start with a feasible arrangement. Try omitting the proposed predecessor or letting its result arrive too late for that use. Can another means supply what is needed, or can you defer that use? The order is necessary across the permitted arrangements only if each would otherwise lack a condition at the point it matters. Say when the order holds only for the chosen method. If nothing works even in that order, identify the obstruction first.

A shared facility can rule out simultaneous work yet permit either order. To show that operations can actually run together, give a feasible arrangement with a common interval of activity (§4.1.4). Meeting at one endpoint allows a handover, not concurrent effort. For past overlap, check the actual intervals on a common clock.

**What has to match?** For each input recover its meaning, configuration, precision, authority and period of use. Follow the direct connections. At each intervening operation how could a different input alter its result or the grounds for using it? Use SYSE.10 for evidence, SYSE.13 for configuration and SYSE.14 for release. A version name alone cannot establish correspondence.

For several interacting operations, a Dependency Structure Matrix (§11) can show which supply a direct input to which others. Put the same operations on both axes. In each receiving operation’s row, mark the columns for its direct suppliers. Identify the input needed at each mark. Check the direction if reusing a matrix with another convention. If following the connections takes you back to the starting operation, find what can start an iteration (§4.1.3).

Stop when you have established the requested relation. If a fact is missing, say what you can conclude and obtain any evidence still due. To assess suitability or choose an arrangement, continue through the constraints that could change that answer.

##### SYSE.20:4.1.2 - Separate early useful work from the use that needs a final result

**When could a finding still change the design?** When can the team still make and qualify a correction? Work back from those opportunities to the finding the team needs. The design may become costly or impossible to change well before acceptance. Which assumption in the test programme could you already challenge by examining a description or testing a combination now available? Get the finding to the participants while their choices are open. Bring an independent reviewer in early where useful. Preserve any required independence and leave conclusions that need the final configuration for that configuration ([SYSE.11 §4.1.1](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression)).

**Can the team proceed without that finding?** Compare the possible versions of the unfinished input. For each, work back from a usable result to the preparation that would let you obtain it. What can you commit to before you know which version will arrive? Check the first irreversible commitment, including a reservation that excludes other work.

To guarantee the result, the same preparation must work in all cases that look alike to the one who commits to it. The continuations need not be identical. At each later choice, can whoever decides tell which correction to make, and can the performer learn and carry it out in time? If not, find a continuation that works across the remaining cases or delay the commitment. See [§5.4](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2054---change-one-provider-condition-and-retain-the-valid-work).

For a preliminary input, use a qualified model, interface limits or prior observations to find which changes preserve the result, require a bounded correction or force repetition. Include the correction or repetition in the comparison. A trial that will have to be repeated for acceptance may still settle a design choice while it is open.

If the team can choose, compare starting, waiting and obtaining an early observation that would change the choice ([C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua4---solution)). Include the cost of discarded work and the effect of delayed feedback. Without grounds for frequencies or costs compare the consequences under stated conditions. Keep an irreversible step behind the evidence and permission it needs.

**What ends the wait?** Can the process itself finish earlier? Can the performer learn sooner that it has finished? Can the deciding party prepare its judgement in advance? A faster report may advance the decision but cannot shorten the physical process. To shorten the process, qualify the faster method. To change a commitment, seek agreement ([§5.2](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2052---obtain-the-inputs-that-determine-possible-overlap), [§5.6](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2056---does-one-measurement-serve-both-trials)).

**Can the results be used together?** If changes may enter service in a known order, you can try successive combinations in parallel before deciding which to keep, provided you can reproduce the configurations and isolate each trial. If a change drops out, rebuild the affected combinations. Before accepting the combined behaviour, identify which versions each trial exercised. Trace the assumptions to everyone who used them. When the actual input arrives, check the proposed reuse against it and perform the deferred work. Can you still reproduce the test conditions? A new means of observation can require fresh readings under the same conditions. If the combination has changed, which conclusions carry over ([SYSE.19 §4.1.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work))? Exercise the interactions still in doubt on the configuration to be used. Where the parts can change independently in service, include the intermediate combinations that can actually occur ([SYSE.6](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse64---solution)).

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
| The work is otherwise ready, but the team cannot count on a provider’s contribution in time | Compare what the provider has undertaken with what it can deliver and the team may use by then. Compare securing the missing access or provision, waiting, a qualified alternative service and a changed engineering Method | Compatibility, real availability, authority and continuing support for the alternative |
| Two design contributions depend on one another | Where a provisional input is allowed, state the assumption, try one pass and reconcile both results. Otherwise try solving the conditions together | Limits on any assumption, feedback, criteria for acceptance or revision and a decision on when to stop |
| A local acceleration only moves the queue | Change the limiting receiving contribution or retain the incumbent | For a change, establish the gain at the integrated result and any burdens borne elsewhere. The incumbent can be retained when no alternative improves that result on the stated basis. |

**How can we start when each result depends on another?** First divide the work where each result becomes available and where it is first used (§4.1.1). Two activities can exchange early results before either finishes. Use the following argument for a finite set of operations, each needing all its stated inputs at its start and supplying its outputs on completion. Fix a supplier for each and check that outside inputs can be obtained. For each input still needed, ask what work could start on a provisional value or range. Try one drawn from comparable earlier work, design limits or the supplier’s estimate. What could the receiving operation produce on that assumption for the supplier to check or use in turn? Check which actions the estimate allows. It cannot supply physical readiness or permission. Mark each input that can be supplied provisionally for this pass. Replacing inputs with ready estimates removes the circular wait only if it replaces an input on every loop of direct dependencies. Otherwise someone in that loop must still go first without a needed input. Try another method or supplier separately.

To find such a set, take an unresolved loop and try each eligible input on it in turn. For each choice repeat on the remaining loops. Once every loop is broken, can you obtain a consistent, permitted set of estimates that includes the chosen ones? Allow for inputs supplied only together. If not, try the next choice. If an unresolved loop admits no such substitution, no operation on that loop can start on these estimates. With no loops left, take an operation with all its inputs available and continue. There must be such an operation among those waiting only on one another: following missing inputs indefinitely in a finite set would revisit one. This establishes an information order. Check resources and time separately (§4.1.4).

Compare the work at risk of repetition, not just the number of estimates. If no permissible set works, change what is done together, solve the coupled conditions jointly or obtain an independent observation. Can you revise both contributions together and still meet the same test of the whole? Obtain agreement for any change to what was promised. Return the actual results to every operation that used an estimate. Which can stand? Which must change together? Complete any checks still due or agree a change with those entitled to make it. Take another discretionary pass only if what it can establish in time warrants the effort ([§5.5](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2055---resolving-a-coupled-design-question-with-a-trial)).

If the obstruction is in a service, compare a small change for the affected task with changing how the service is provided ([SYSE.12](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse124---solution)). Could [changing the means of testing](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production) remove the dependency itself? Is the alternative compatible and available, including the support to keep it working? What work would transfer from the provider? Test it through the task, including the feedback that enables the performer to correct a problem.

Keep the present arrangement in the comparison if feasible. Could an earlier attempt supply the missing alternative (C.18 §4.3)? To develop a variation use C.40 §4.1. Use C.11 for the choice.

##### SYSE.20:4.1.4 - Follow every option through the whole resource and evidence arrangement

Take the results still needed for the decision (§4.1). Use [OPS.10.2](../../management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10242---construct-precedence-occupation-and-calendar-conditions) for shared occupations and calendars. Include setup, handover, interpretation, reconciliation, recovery and the decision. Can one run supply both trials under compatible conditions and deliver both findings in time? Check whether the uses call for the same occurrence or for separate performances. If one run is required, try obtaining both results from it with compatible means. Where separate runs are allowed, check the feasible orders and any overlap the resources and test conditions permit. For recurring work [assess the flow](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1043---choose-the-smallest-adequate-service-analysis). What configurations, tests and permissions can these arrangements supply? For shared runs check joint availability for the whole time needed. If none suffice, [what could we build or change](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions)?

**Which dependency would we have to change?** Apply the [earliest start calculation](../../management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10243---place-the-work-and-distinguish-the-resulting-conclusions) through the final decision and permission to use the result. For fixed input arrivals, durations and availability windows, include all waits, handovers and exclusive uses in an acyclic order. Suppose each input stays usable once ready, each operation needs all its inputs at the start and earlier completion can only relax later constraints. From the agreed origin take each operation after its predecessors. Once all inputs have arrived and all predecessors have finished, find the earliest permitted start with a long enough window.
This is earliest for the first operation and remains so at each step: no required input could arrive earlier. A missing window rules out that order. Advancing one input cannot advance a start still held back by another. Does the released resource speed up anything else? Recompute after any acceleration: which work still has to wait, and what can make use of the time saved ([§5.3](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2053---construct-and-compare-three-complete-arrangements))?
This test assumes the earliest allowed start exists whenever starting is possible. With excluded endpoints retain the feasible times themselves (C.27.RTA §4.4.1). If an input expires, shared capacity imposes further limits or early completion commits other work, find a joint schedule under those conditions. Include providers even where their work belongs to a different whole.

**An input first used partway through.** If the input is first needed exactly `d` time units into uninterrupted work and the input stays usable from `r`, this dependency permits a start at `t` exactly when `t + d ≥ r`, or `t ≥ r − d`. The input must be ready by first use. Apply the other constraints too. If the work can pause, split it there and allow for keeping, resuming and checking the preparation.

For uncertain durations or availability, establish what is promised. Is the deadline for a finding, for a favourable result or for entry into service? A trial can finish on time without settling the question. Allow for every outcome the promise covers. A fixed schedule that works throughout the range can suffice. To rule out the guarantee show how every permitted way of responding could fail, possibly on different outcomes.

**When can the team still change course?** For each alternative, start from when the result must be usable. When will the team need each contribution? Work back through handover, preparation, reservation and decision. A later operation may need an earlier booking. If one decision must secure several contributions, which opportunities to decide lie in all their windows? When will each participant learn what to do? If that information could arrive too late, try preparing enough of the alternatives to postpone the choice. Check that all the preparations needed together can be made with the resources available by then. Which costs or commitments start with preparation and which arise only on use? That difference can change the choice even when both arrangements meet the deadline.

**What if the team is still waiting for a report?** Separate the time an event occurs from the time the deciding Agent can act on the report. At each point where waiting could lose an option, ask which reports might have arrived and what the team could still do without the others. For a guarantee, identify a course of action that works in all the situations still possible on the same information. Where reports can differ, derive each participant’s response from what reaches them. Can someone rely on preparation that another would skip? Check the responses together at this choice and the next (`SYSE.53:4.5`). If there is no such course, try an earlier observation, a decision by someone who can observe the event directly, or an alternative prepared in advance (`C.43:4.2`).

Use the agreed basis for comparing alternatives. Distinguish what every plan must achieve from grounds for preferring one eligible plan over another. Include one-time work and rework where they affect the comparison. For a request to identify feasible arrangements, report which ones qualify and where the evidence is still missing. For a choice, apply the rule to the eligible arrangements. Which plans, if any, does the rule prefer and why? A plan with a reserve is one arrangement to assess. Could the team still use the reserve by the time it learned of the need to switch? Distinguish equal preference, a trade-off the rule leaves open and missing evidence. If the project needs a single plan, use an authorized way to settle that choice or identify the decision still needed and who can make it (`C.11:4.2.4`). See [§5.3](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2053---construct-and-compare-three-complete-arrangements) for the choice and [§5.4](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2054---change-one-provider-condition-and-retain-the-valid-work) for the delay that could reverse it.

##### SYSE.20:4.1.5 - Put the chosen arrangement into use and observe its receiving result

Put the chosen change into effect when authorized. Confirm the performers, equipment and reservations. Arrange how changes in inputs will reach those relying on them; revise the plan or method description where necessary. Revisit the [grounds for reuse](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work) each time an input changes. Send early findings back as soon as someone can act on them.

Use existing observations of representative performance or obtain those required to follow the result into use. Did the intended inputs arrive
under their stated configurations? Could the operations share their resources as planned? What preparation
survived an update, what was repeated, and when could the recipient first use the result?
Compare those observations with the proposed reasons for overlap. Separate a shorter preparation time from
a shorter whole result, and a technically usable result from an authorized release.

Use current evidence if it already answers the chosen question; a new trial is not mandatory merely because
the account was rewritten. Where the arrangement is new, distinguish a constructed schedule, a pilot and
evidence of recurring performance. If support or performers differ in the intended use, successful work
under richer assistance does not settle that transfer.

##### SYSE.20:4.1.6 - Return from the changed condition to the affected construction

Follow the changed condition through [the decisions that used it](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation). What preparation, evidence and permissions can you still use? Distinguish repeating work, changing its plan, varying the method and correcting its description.

Repeat the comparison if feasibility **or preference** can change. Several options can remain feasible while the cost of support reverses the choice ([§5.3](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2053---construct-and-compare-three-complete-arrangements)). If none works, identify what is missing or ask the appropriate party to change the terms. A revised date in the plan cannot change an agreement.

A decision to change the arrangement needs implementation. A project observation can inform [SYSE.21](45-syse-21---decide-whether-and-how-to-change-systems-engineeri.md#syse214---solution). What would establish that the practice spread or persisted?

##### SYSE.20:4.1.7 - Change a system in service when the grounds for the next step change

**Will the rest of the work still fit?** Follow the changed result to the first operation that needs it. Which preparation can still proceed, which step now has to wait and what means will be unavailable in the meantime? Include the work that keeps the service running. Where the change also needs the reserve, can one performance serve both uses? From the calls the operator may have to cover, work back to when the reserve must be available. Allow for releasing it from the change and making it ready again. Check the booking against those times. Even an operation that finishes on time can leave the team unable to respond ([SYSE.55 §5](41-syse-55---plan-a-change-to-a-system-in-service.md#syse555---archetypal-grounding)).

**Can we still follow the changeover plan?** To plan the transition, use [SYSE.55 — Plan a Change to a System in Service](41-syse-55---plan-a-change-to-a-system-in-service.md). Use it even with a fixed order of work when you need to meet service and recovery terms on the way to completion. [Find where to resume the plan](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5542---where-can-we-resume-the-old-plan), [cover calls during the work](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5543---can-we-get-there-from-here) and [work out when to book and when to start](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5544---how-late-can-we-leave-the-check).

Bring back one way to proceed, including what each participant can know and do. For each outcome take the time, configuration, evidence, authority and reserve available together under that same proposal. Which other work could still start then? If the two jobs fit separately but conflict together, [reconsider which checks can wait](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5545---which-checks-can-we-put-off-together) or revise the provision for both jobs (§4.1.3). An order question can end with the dependency. A transition plan must also provide a way to honour it.

#### SYSE.20:4.2 - Record the Result

Keep the answer with the existing plan or observations. Which operation has to wait for which contribution, and why? What can still proceed? Identify the configuration, use, timing, participants, methods, conflicts, transferred burdens and limits of the evidence where they affect that answer.

For a choice, state the alternatives or permitted variations, what must be protected, the rule used and why it selects one arrangement, retains several or rules them out. Establish optimality only against the whole specified family. Identify the deciding party, its authority, the outcome and accepted losses. If the choice has to wait or go elsewhere, who still needs to decide what, and what would settle it? Include work actually undertaken and any condition for revisiting the decision.

#### SYSE.20:4.3 - What Changes in Practice

Teams can try an idea early without mistaking it for an accepted result. They know what they can already carry forward, where they must wait or repeat work and which observation would change the order.

### SYSE.20:5 - Archetypal Grounding

**Power-Converter Integration.** This example illustrates three questions about overlapping Work. Which operations actually ran together? What could the team conclude from their results? How late could it wait before committing to another way of obtaining the evidence? The durations, resource commitments and qualifications belong to this example.

#### SYSE.20:5.1 - Recover the failure before making the plan

A team needs an integration recommendation for a power converter. The test programme specifies how far the output voltage may depart from its operating band and how soon it must return after each prescribed load change. The exact load settings for this rig come from the simulation. The recommendation concerns this response on the specified configuration. Release is a separate decision.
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

The laboratory engineer released the rig at minute 50. The test operator used the load settings supplied by the simulation operator. The reviewer had the simulation plots at minute 70. They did not identify the model edition. Only comparison with the run record revealed which one the solver had used. The five intervals give the timing. They cannot tell us whether the methods are parts of one method ([C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa5---archetypal-grounding)).

The engineers connect three descriptions: the Work relations; the converter, control board, power stage,
rig, load bank and platform under their subject and service relations; and the model editions, solver
configuration, simulated results, measured traces and criteria under their representation-use relations.
These are the structures needed here. For the diagnostic run the review procedure calls for a simulation of the corrected model with a compatible solver. The resulting simulation must determine the load settings for the closed-loop test. The run record identifies the earlier model. There is no basis for extending its results to the correction. The service incident also leaves solver performance open. The recorded overlaps answer which work ran together.
Checking suitability gives a further result: the recommendation written at minute 90 lacks the evidence needed for use. Neither conclusion requires choosing how to run the work next. Return to [§4.1.1](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20411---derive-the-dependencies-from-the-result-that-must-become-usable) for the dependence of the test settings on the corrected model through the simulation.

#### SYSE.20:5.2 - Obtain the inputs that determine possible overlap

For the next run, the lead needs a qualified recommendation for converter configuration C7 by minute 105.
The lead needs an answer on whether to proceed, favourable or not. Assume the test returns usable traces, including the voltage peaks and settling times, even if the converter fails. The timings exclude a lost record or an additional run. A handover can take place when one operation finishes and the next begins. The specialists supply these conditions:

| Contribution or condition | Qualified case input and its consequence |
| --- | --- |
| Model and simulation | Model correction takes 25 minutes. A qualifying simulation takes 25 minutes on the final model with a compatible solver. No qualified change envelope permits an earlier simulation to stand for it. |
| Shared provider | Recovery finishes no later than minute 43; compatible capacity is reserved continuously after recovery for this run. A health and configuration check is included in admitting the simulation result. |
| Rig and test | Rig setup and its release take 20 minutes and depend on already fixed C7 rig instructions, not the unfinished model correction. The test takes 25 minutes after both rig release and the qualifying simulation have become usable. The simulation determines the load settings used in the test. |
| Interpretation | After simulation, a two-minute configuration and evidence check interprets its result for this C7 test. Include this work in every alternative. |
| Review | The applicable review Method permits 15 minutes of procedure and available-evidence preparation independent of the test outcome followed by a five-minute final inference after the test evidence arrives. A review done wholly after the test takes the same 20 minutes. |
| Performers and equipment | A modeler, a simulation operator, a test operator and an authorized reviewer are distinct qualified participants. One laboratory engineer performs rig setup, the two-minute check and any local-service setup, one operation at a time. The test interface is fixed, so the team could prepare the test script without the corrected model. The script is ready at minute 0. All have confirmed availability during minutes 0–135, and rig and test equipment remain available through that interval. |
| Local solver alternative | A compatible local service is already qualified for this use. Setting it up takes the laboratory engineer 15 minutes. Using it transfers configuration, security and validation responsibility to the laboratory and adds two hours of maintenance each week; that capacity and authority are available if chosen. These are current case facts, not consequences of installing software. |

The lead's rule is to meet C7 evidence eligibility, rig and authority conditions, and the minute-105 deadline;
among eligible options, prefer fewer additional weekly hours of laboratory maintenance. Setup and interpretation durations
are included in the schedules. Other immediate costs are accepted within the lead's stated budget and do
not distinguish the options in this case. Under [§4.1.2](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20412---separate-early-useful-work-from-the-use-that-needs-a-final-result), the script and the simulation result have different dependencies even though both serve the same test.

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
by max(20, 68+2) = 70. For uninterrupted review, the 15 minutes of preparation put the earliest start at 95 − 15 = 80 if the test evidence arrives at 95 (§4.1.4). To finish by 100, the 20 minutes of review must start by 80. With a pause the reviewer could prepare earlier if the work remained usable. The final five minutes still have to wait for the evidence.

For C, placing local setup at 0–15 and rig setup at 15–35 avoids simultaneous demands on the laboratory
engineer and lets simulation begin when the final model is available at 25. The test starts at
max(35, 50+2) = 52 and the recommendation is ready at 77+5 = 82. Reversing those two setup tasks would delay
local-service availability to 35, simulation to 35–60, the test to 62–87 and the recommendation to 92.
Thus even this small example needs a resource order as well as an information order. The recommendation times are the earliest attainable under the respective orders and readiness times, by [§4.1.4](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20414---follow-every-option-through-the-whole-resource-and-evidence-arrangement).

Both B and C meet the deadline. The lead selects B because C adds continuing laboratory maintenance. The earlier finish under C would matter under a rule that values it. If the provider agreed and had the means and authority to take over that maintenance at no extra charge, the laboratory would need no extra hours. Its preference would no longer decide between B and C, even though the provider would now have work to do. Loss of the laboratory’s capacity without a replacement would instead remove C. Compared with A, B makes the same qualified result available 35 minutes earlier. The team cannot count the minute-90 output of the diagnostic run as a usable recommendation.

**Example of a choice the comparison can leave open.** Suppose the lead wants to know which plans meet the deadline. Both B and C do. If earlier guaranteed delivery and lower maintenance both matter, B saves two hours of maintenance a week and C brings the guaranteed finish forward by 18 minutes. Which matters more here? The team can report both results and ask the lead to settle the trade-off if one plan has to be chosen. Under the original rule in §5.2, meeting the deadline settles the timing question and B wins on maintenance.

The lead authorizes implementation of B. The project reserves the resources and updates the plan and review instructions. In the next run, follow the work through to a usable recommendation. Use SYSE.12 to check whether the platform and provider can support the reserved run. An observation from the run can enter SYSE.21.

#### SYSE.20:5.4 - Change one provider condition and retain the valid work

Before execution, the provider reports that recovery could take until minute 60. The team revises its forecast. It checks the agreement separately to establish what the provider undertook to supply and when. Keep the other durations and resources unchanged.

If recovery takes until minute 60, B now gives simulation 60–85, interpretation 85–87, test 87–112, preparation 97–112 and final review 112–117. Can rearranging the independent work save B? The simulation, check, test and final inference take at least 25 + 2 + 25 + 5 = 57 minutes in sequence. The service has to be usable by minute 48 to meet minute 105. With the model ready at 25 and the other reservations intact, readiness by 48 suffices if the operator can use the service immediately at 48. The new forecast leaves a later recovery possible.

C can still finish at 82 if chosen at the outset. Could the lead wait until minute 48 to find out whether B will work, then start preparing C? With no local setup yet, even an immediate decision would put the local service at minute 63 and the recommendation at 120. The team needs to distinguish **starting preparation** from **choosing which service to use**.

For the example, suppose the lead can reserve both services, authorize local preparation in advance and switch at minute 48 with no further delay. The lead agrees in advance with the laboratory engineer and the simulation operator on when to prepare each service and when to use it. Both see the provider's confirmation as soon as the service is ready and can act on it immediately. The laboratory engineer completes rig setup and obtains release by minute 20. Working back from 48 leaves time for the 15-minute local setup if it starts by minute 33. If the laboratory engineer has no confirmation at 33, the engineer starts local setup then. As in §5.2, once ready the shared service stays reserved for the run. At 48 the operator uses the shared service if confirmed and the prepared local service otherwise. In either case the simulation can run at 48–73, the engineer can check the result at 73–75, the test can run at 75–100 and the reviewer can prepare at 85–100 and conclude at 100–105.

If using the local service triggers the maintenance commitment, a recovery between 33 and 48 can still spare the laboratory two hours of work each week. If setup itself creates the same commitment, that advantage disappears once setup starts. Check the actual terms and allow for any switching time before relying on this alternative. If the local service cannot be obtained or supported, seek another way to meet the date or ask the deadline holder to reconsider it. Check what the provider agreed to before counting on an earlier recovery.

**Example of allowing for the time it takes to learn of recovery.** Keep the two reservations and the agreed instructions. Now confirmation reaches both participants five minutes after recovery. The operator may start a shared run only on confirmation. As before, the operator can start a run on the prepared local service immediately. At minute 48 there may be no confirmation either because recovery occurred at 44 or because the service is still down. Waiting for the report in the first case would push completion to 106. The engineer's instruction to start local setup at 33 unless already notified still works. At 48 the operator uses the prepared local service if confirmation has yet to arrive. To rely on the shared service alone, the team would need recovery by 43 with this reporting delay. A commitment to restore the service by 48 would leave out the time the operator needs to learn of it.

For an arrangement already under way, use the work completed and the time and resources still available. Carry forward the model, rig Method and review split while their grounds hold. As in [§4.1.4](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20414---follow-every-option-through-the-whole-resource-and-evidence-arrangement), compare the time when the deciding information can arrive with the time when waiting would lose an alternative. That comparison tells the team what to prepare before the choice is known.

#### SYSE.20:5.5 - Resolving a coupled design question with a trial

The pipe designer needs the bracket position to choose a route. The bracket designer needs the route to set the support. Follow the two inputs as in [§4.1.3](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20413---construct-alternatives-by-changing-the-obstructing-relation). Would a joint geometric calculation settle the clearance? Here the assembled position under load is too uncertain.

The team has a pipe mock-up and a qualified fixture that can move the bracket but cannot reproduce arbitrary new routes. A tentative bracket position lets the pipe designer choose a route the mock-up can represent. The bracket designer can then use that route to set the support. If the setting differs from the estimate, the pipe designer must check the route against the actual setting. A drawing made first gives neither designer that check.

Before drilling, apply the specified load on the fixture and compare the measured clearance with the agreed minimum. Send the result to both designers. Enough clearance permits the next design decision. Too little clearance calls for a change to the route, the support or both. Outside the fixture's qualified range obtain another means of testing or revise the design. Keep irreversible drilling behind the fit check and authorization.

#### SYSE.20:5.6 - Does one measurement serve both trials?

For the [station start-up](08-syse-reference-7---a-method-has-several-structures-work-can.md), an acceptance engineer must establish that the pressure stays below the limit. A controls engineer needs the steady value under the same load. A slow instrument could miss a brief violation. The faster recorder captures the peak but fills its memory before the pressure settles. When can the technician reduce the sampling rate? What observation or timing bound available before memory fills [rules out a violation between later readings](../../../sections/05-part-a---kernel-architecture-cluster/38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a442---which-departures-from-the-design-could-a-replacement-instrument-miss)? If the task is to determine the peak itself, even a higher value below the limit matters. Can the recorder preserve the necessary detail through start-up and the steady interval and deliver both results on time? If that is still in doubt, check before bookings close whether a second qualified instrument can operate alongside the first, observe the same start and deliver the missing result in time. Reserve it where needed and permitted. If neither arrangement works, keep the affected conclusion open. A second run is an alternative only if both decisions allow evidence from separate starts ([§4.1.4](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20414---follow-every-option-through-the-whole-resource-and-evidence-arrangement)). Computing the peak faster cannot shorten a required dwell at a specified temperature.

Operating the instrument, choosing how to measure and arranging access for the two trials call for different skills. If the controls engineer can use a result supplied by the acceptance team, does the second trial include the sampling operation itself? Return to [§4.1](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse2041---pattern-use-unfolding) to check which trial calls for the performance of that operation.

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
- [ ] For observed overlap identify the intervals. For proposed overlap show what can start, the conditions for doing so and what must be checked again before using the result.
- [ ] Show that shared resources, timing and support permit the proposed work, including interpretation and any necessary repetition. For a guarantee, can each participant make the right choice with the reports available then, including when late or missing? What has to be prepared or booked already?
- [ ] During a change in service, can the team still meet service and recovery terms during an unfinished check, a switch or a delay? Include the means and time to change course after a call.
- [ ] Give the recipient any limits on use and what would reopen the conclusion. Keep the choice, its implementation and any evidence of wider adoption distinct.

### SYSE.20:8 - Common Failures and Repairs

| Recurring failure | Repair |
| --- | --- |
| A first–then procedure is presented as levels | Keep the direct temporal or transformation relation; recover Method organization separately. |
| Overlapping Work is treated as proof of Method composition | Identify each Method and require an obtaining Method-part relation before claiming a composite Method. |
| A Work part is placed inside the engineered System | Keep the Work structure and subject structure separate; relate their descriptions through named uses. |
| A connected model is treated as the integrated engineering reality | Trace one simulated exchange to the equipment and operating records for that run. Compare what the next operation actually received with what the models assume. If no run occurred, keep the prediction and identify what still needs testing. |
| A platform service is assumed usable whenever dependent Work runs | Identify the provider’s work. Check when the team can use the service, for how long and on what evidence of capacity, compatibility and access. Check any undertaking separately and identify who takes on the maintenance work. |
| One local activity becomes faster while the engineering result still waits | For a plan, follow the changed duration through the remaining waits and constraints. When could the recipient use the result (§4.1.4)? For an actual gain, compare observations of readiness for use (§4.1.5). Identify what still holds up the result and any burden moved elsewhere. |
| A selected option lacks a comparison rule or authority | Recover the eligible arrangements, grounds for the required choice, deciding Agent and authority before calling it a decision. Name a next probe only when further inquiry is the selected continuation. |
| A preliminary result is accepted because it is labelled provisional | Recover its allowed use, change sensitivity and reconciliation; wait or obtain the missing qualification when these cannot be supplied. |
| Separately feasible tasks require the same resource simultaneously | Could one run serve both uses? If separate runs are needed, try different windows, a change of method or additional capacity. Check the combined load, including preparation and recovery, and recompute when the whole result becomes usable (§§4.1.3–4). |
| A feedback arrow is removed from a drawing and the dependency is forgotten | Trace where each result is first needed. If provisional inputs can break the wait (§4.1.3), state the assumptions, run the work they permit and reconcile the results using the actual inputs. Otherwise try a joint operation or an independent source. |
| A decision is reported as changed practice | Identify later implementation Work and representative observations separately. |
| One project choice is reported as cultural success | Supply it as one project observation to `SYSE.21`. A qualified current account can finish there; claims about recognition, enactment, selection or retention need their own applicable evidence, without automatically commissioning new Work. |

### SYSE.20:9 - Consequences

Reconstructing the connections takes effort. Keep the ones that can change what the team does or concludes. The result may justify bringing a trial forward, changing the means of testing or leaving the present arrangement alone. An apparent speed gain can disappear once someone has to repeat the work.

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

**What can start before a design is settled?** Adopt the DSM community’s [construction](https://dsmweb.org/building-and-creating-a-dsm/), [sequencing](https://dsmweb.org/sequencing-a-dsm/) and [tearing](https://dsmweb.org/tearing-a-dsm/) for direct inputs, coupled groups and provisional estimates (§§4.1.1–3). Merely choosing a sequence can conceal a circular wait. A small set of estimates or a short loop is worth trying, but says little about the cost of repeating a physical trial. Check what the estimate actually permits. Adapt the negotiated design changes in Flow Engineering’s [Iterative Systems Engineering Handbook I](https://www.flowengineering.com/handbook/iterative-systems-engineering/volume-1), chs. 2 and 4, to preserve the test of the whole. That proposal gives no authority to change an external limit.

**What makes early work useful?** [Aurora](https://aurora.tech/newsroom/the-offline-executor) described in 2019 how it built driving scenarios before implementing the capability and tested perception and planning separately and together. Its [2026 account of virtual testing](https://ir.aurora.tech/sec-filings/all-sec-filings/content/0001828108-26-000016/aur-20251231.htm) (“Repeatability”) distinguishes recreating a situation from relying on recordings made with earlier sensors. [GitHub](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/) reported testing proposed groups of changes in 2024. [GitLab’s merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/) show why removing an earlier change can require a new test of a later one. Adopt the question in §4.1.2: which combination will actually run? Frequent integration with repeatable tests and repair ([DORA CI](https://dora.dev/capabilities/continuous-integration/)) and early independent feedback ([change approval](https://dora.dev/capabilities/streamlining-change-approval/)) shorten the route to that answer. Keep the evidence and permissions that can only come later. The cadence of software integration gives no grounds for shortening a physical trial.

**What did the platform improve?** Adapt [DORA’s platform guidance](https://dora.dev/capabilities/platform-engineering/) in §§4.1.3–5: try limited provision for a specific task, check the entire use and what it takes to maintain it. [DORA 2025](https://dora.dev/research/2025/dora-report/) (platform engineering chapter) reports gains alongside delivery instability. [Check both in use](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse1241---perform-the-move), including for AI-assisted work (SYSE.15). The report cannot establish either effect for this team.

**What must remain possible in service?** For §4.1.7 use [SYSE.55 §§4.2–7](41-syse-55---plan-a-change-to-a-system-in-service.md#syse5542---where-can-we-resume-the-old-plan). It adapts [plan repair](https://www.aronde.net/uploads/tx_pubdb/mags2015-KomendaEtAl.pdf#page=8) (§3) and [timed rollback](https://tum-esi.github.io/publications-list/PDF/2022-INDIN-Rollback_Sequences_for_Dynamic_Reconfiguration_of_IEC_61499.pdf#page=3) (§III) to finding where the plan can resume and whether service can be recovered, including by a substitute where allowed. [Chatterjee et al., Theorem 3.4](https://arxiv.org/pdf/0706.2619#page=9) supports reasoning from observations for a common decision, not giving separate crews information they lack. Check [interference with the comparison](https://sre.google/workbook/canarying-releases/) and [what actually limits concurrent disruption](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) before sharing means or evidence.

Use an existing method directly where it already settles the question. The calculations in §§4.1.4 and 5 are conditional deductions. Reopen the comparison when a change to the product, method, evidence or provision changes what can proceed together, what can be reused or who bears the cost.

### SYSE.20:12 - Relations

- `SYSE.15` supplies compatible engineering-Method repertoire claims. Availability alone supplies no fit or
  enactment claim.
- `A.3.1` governs Method identity, multiple-parent classification, participation in several whole Methods,
  refinement, and replacement. `B.1.5` governs any claimed Method composition.
- `A.15.1`, `F.6`, and `C.27.TA` govern performed Work, attribution when needed, and direct temporal claims.
- Use `A.22` and `C.30` to identify structures and architecture claims, `C.30.STRAT` to interpret a level or stack label and `C.32.MWA` to relate the structures.
  When a design choice improves one result at the expense of another across scales or uses, `C.30.ILC` locates the remaining conflict. Use `C.32.MLAO` when the decision calls for alternative designs to reduce it.
- Use C.11 to choose among alternatives, C.18 to recover an earlier attempt and C.40 to develop a variant. Use C.24 to plan the calls to tools or services for a particular action.
- `C.2.1`, `C.29`, and the applicable model-use, evidence, configuration, and assurance patterns govern the
  epistemes and correspondences used to establish the answer. SYSE.10 supplies evidence qualification, SYSE.13
  configuration correspondence, and SYSE.14 the separate release or transition decision.
- `SYSE.20` can supply a bounded platform-design constraint to `SYSE.12`. It can supply a project-local Method
  variant observation to `SYSE.21`, where cultural continuation is evaluated.
- Operations Management retains continuing-flow specialization; Organization Change Engineering retains
  organization capability and assignment changes; application DPFs add the physical, computational, clinical,
  legal, safety, or other specialist distinctions that change their engineering action.

### SYSE.20:End
