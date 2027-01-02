## A.21.AU - Put Authority Checks Where They Can Still Govern Action

**Type:** Method
**Status:** Stable

### A.21.AU:1 - Problem frame

**Use this when** deciding where to check authority, how long a finding can be relied on and what must happen if the basis changes. Start from the first act a change could affect.

### A.21.AU:2 - Problem

A current decision can arrive too late. A timely copy may no longer justify acting. How can the arrangement allow the exercise that is due and prevent the one that is excluded?

### A.21.AU:3 - Forces

The deciding party may lack local facts. Local performers may not see a withdrawal or another exercise. Requiring fresh clearance for every step may make a right unusable.

### A.21.AU:4 - Solution

#### A.21.AU:4.1 - When can a check still govern the action?

Identify who would do what, for whom, on which object and under which rule. Establish [who can confer, limit or withdraw authority](../05-part-a---kernel-architecture-cluster/18-a-2-8-rt---establish-who-can-require-or-change-what.md#a28rt4---solution). If checking conditions cannot settle an exercise of discretion, obtain the required decision from its holder. Separate permission to decide, to check, to disclose the answer and to act.

For the stages that apply, establish what has to be true when someone makes a request, decides, starts, exercises the right again or finishes. Include the effect of a change on work already authorised. Find when the responsible participant can still prevent, alter or safely interrupt the governed action. Check whether acting exactly at the limit suffices. Work backwards through communication and execution to when the answer must be usable. If the check must finish strictly before an event, there may be no last permissible time. Find when the assessor could settle the issue and the performer could still act on the answer. For a continuing condition, repeat this for the first use a change could affect. If no response after learning of a change can arrive in time, alter how authority takes effect where empowered, protect the transition in advance or restrict the action.

#### A.21.AU:4.2 - Construct the evidence available at that point

For each decision maker, take a condition of the rule or a decision left to its holder (§4.1). Vary the facts or the decision within the possible histories. When timing matters, try placing the change just before the act and just after it, where both orders are possible. Apply the rule to each history. Trace a difference that affects the available courses to a witness or record capable of establishing it, including the order of events where needed. Check that the decision maker can obtain the distinction in time within the permitted disclosure. Try sending a narrower decision instead of the underlying facts. Include the action, parties, object version, conditions and period necessary to apply it without enlarging its scope.

If two histories still look alike, start with the courses permitted in one. Eliminate each that fails a duty or violates a restriction in either. Include waiting only if waiting itself is allowed and leaves enough time. Now strike out any course barred in even one of the other histories the decision maker cannot tell apart. If none remains, provide an earlier distinction, move the decision or change the arrangement. A local copy of an old answer cannot resolve this. Where several parties choose, try their local rules together under [C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence). One party may have to select the first alternative to cover a case it cannot distinguish while another must select the second. Check that the choices agree wherever agreement is required.

#### A.21.AU:4.3 - Compare where to decide and how to keep the result usable

- A common assessor can use the current facts. How many checks can proceed together? Can the answer become stale before effect? If necessary, make the decision and the governed transition one indivisible operation under the applicable rule.
- A local assessor can act sooner. What evidence excludes an unseen change already in force? Establish an effective guarantee for the period of reliance, a way to determine current status with the required ordering, or limits on local action until confirmation. An expiry time alone does not exclude earlier revocation.
- A shared assessment can establish a common premise. For each use, find which terms or events remain local. Reuse [one assessment](../../dpfs/management-dpf-suite/ops/45-ops-11-2---decide-which-requests-can-share-a-job.md#ops1124---solution) only where its scope, validity and the rule permit it. If one exercise consumes an allowance, coordinate consumption or allocate distinct allowances before independent use.

Test a withdrawal between assessment and effect, a delayed grant, loss of communication and the return of an old decision after a replacement. For each, establish what becomes effective first, which decisions can still be acted on and what must now be stopped, completed or remedied. A change that takes effect immediately cannot be enforced by occasional updates alone if an affected action could intervene.

#### A.21.AU:4.4 - Check timely exercise as well as restraint

**What belongs in the queue?** Count the decisions still to make. Include retries, renewals and changes. Which requests can [one finding serve](../../dpfs/management-dpf-suite/ops/45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11242---choose-the-work-to-share)? Count any checks of local facts still due on each exercise. One policy can be evaluated by many assessors. Many terminals can all be waiting for one decision maker. Compare bursts with service times, concurrent capacity, the cost of coordinating assessors and the time left for delivery and action ([OPS.8](../../dpfs/management-dpf-suite/ops/36-ops-8---coordinate-queues-and-buffers.md#ops84---solution)).

**When could we do each check?** Work forward to when the assessor could have sufficient evidence and power to decide. Work back from when the intervention could still have the required effect (§4.1). Would an intervention at the limit count? Which of the available times for the check would leave a finding the performer can still rely on? A decision made earlier may need renewal. Account for that work as well. If the evidence can change at any moment, find what keeps the decision and the act in the right order (§4.3). More assessors alone cannot fill an empty window.

**Who controls the appointment?** Establish [which times the holder can insist on](../05-part-a---kernel-architecture-cluster/18-a-2-8-rt---establish-who-can-require-or-change-what.md#a28rt43---return-to-what-can-be-done). By when must the decision arrive? Can the holder also insist on a particular time of receipt? For each permitted choice of when to act or receive the decision, derive the usable times for the check. Can we prepare one finding in time for all of them? Would it still be valid? If the holder chooses the check time itself, a plan that serves them at another time can fail even when every decision arrives before the act.

Suppose the service sets the check times on a finite timetable of equal slots. The same authorised assessors are available throughout. Each distinct check takes any one of them for one slot. If each check’s usable slots are consecutive and nothing else links the checks, [count the decisions confined to each block of slots](../../dpfs/management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10243---place-the-work-and-distinguish-the-resulting-conclusions). Divide by the length in slots, round up and take the largest result. That many assessors suffice. At each slot identify the ready checks and their last usable slots, then serve those with the earliest closing times first.

**What if some holders choose the check time?** For a guarantee, include their demands even when no request has arrived yet. Keep the checks the service can schedule and their windows fixed. For every other check suppose the holder selects one exact slot. Take all combinations the holders can require together. Suppose these do not depend on how the service assigns its checks. What is the largest number of these checks the holders could require within each block in one permissible combination? Count each distinct check, including several for the same holder. If the service can still assign the work when the demands on the current slot are known, add that number to the confined service checks before dividing. If all the service appointments must be fixed at once, keep enough free places in each slot for the largest demand still possible there on the information available at commitment. [How to calculate both staffing levels](../../dpfs/management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10243---place-the-work-and-distinguish-the-resulting-conclusions).

Start again if local facts or a withdrawal change the workload. For a guarantee across possible changes, establish what the assessors can decide on the information available at each assignment (§4.2). A different feasible timetable in hindsight for each history may leave no common way to start.

Try a legitimate urgent exercise behind other work. Check who can act if a decision is missing or contested. What would the time of a check itself reveal? Where that matters, [choose a timetable the observer can see](../../dpfs/conf/06-conf-1---arrange-the-work-without-giving-away-the-protected.md#conf144---change-what-the-work-reveals) without learning what must remain protected.

Supply the specific finding, scope and unresolved conditions to [A.21 §4.4](49-a-21---gate-decisions-from-independent-check-results.md#a2144---complete-check-set-and-independent-results) where a gate applies. Check the actual action separately. If protected exercise cannot be made available in time, take that limit back to whoever can change the undertaking, the delegation, its proof or the means of exercise.

### A.21.AU:5 - Archetypal Grounding

Four theatres must each learn whether they may start a reading. All four requests arrive together. Each distinct decision takes two minutes. Delivery takes another minute, leaves assessors free and can proceed simultaneously for all four. Each answer must arrive within five minutes. One assessor, working serially, can deliver two answers by then. Two independent assessors with the same authority and full evidence can deliver all four at minutes three and five. One list of rules is compatible with either arrangement.

If the same licence determination covers all four and the rules allow it, one assessment followed by simultaneous delivery may suffice. Now suppose the licence allows one reading in total. Every theatre can learn in time that the licence is valid and still be unable to start on that basis. Reserve the exercise for a specified theatre under a valid allocation, or have one decision settle which request consumes it. Check any obligation to the other theatres again.

Return to the licence covering all four readings. Suppose withdrawal bars new starts but preserves readings already begun. A withdrawal after the common answer and before one start matters for that theatre. For a theatre relying on an earlier start, compare evidence of that start with the effective withdrawal. If both records give only the same minute, look for a common event log. Check how each entry was made. Could a delayed notice put an earlier start after the withdrawal in the log? Use the log order only if it establishes the order that governs the reading. If the order remains open, apply §4.2. If withdrawal also ends ongoing use, there must instead be a timely means to end it under the rule.

### A.21.AU:6 - Bias-Annotation

Fast decisions for frequent users can conceal the inability of an occasional holder to exercise or challenge a right. Include them in the timing test.

### A.21.AU:7 - Conformance Checklist

Which change can still reach which action? Who can establish its order relative to that action? What happens to the last legitimate request in a burst, to a second exercise and to work in progress?

### A.21.AU:8 - Common Anti-Patterns and How to Avoid Them

**Can more copies serve more requests?** Check which decisions can be made independently with current evidence and authority (§§4.3–4.4). **Does passing the gate suffice?** Apply the rule for that actor, action and time. A pass may complete the conditions for acting or leave a separate permit outstanding (A.21 §4.5).

### A.21.AU:9 - Consequences

Moving the decision can reduce disclosure or delay. It may require a different undertaking or a protected period of reliance, neither of which the checker can invent.

### A.21.AU:10 - Rationale

A timely rule must be executable with the evidence available while the decision can still govern the action. Histories requiring incompatible responses expose the missing evidence or control. Shared allowances also constrain combinations of locally permitted actions.

### A.21.AU:11 - SoTA-Echoing

[NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) concerns evaluation using attributes. [Park and Sandhu's UCON model](https://profsandhu.com/cs5323_s17/UCON-2004.pdf) addresses continuing decisions and changing attributes. [Pang et al., Zanzibar](https://www.usenix.org/conference/atc19/presentation/pang), relate the order of authorisation decisions to changes in permissions and content. The practical comparison here includes when a holder could still exercise the right. The distributed implementation is evidence for one design, not a universal requirement.

### A.21.AU:12 - Relations

Use [A.2.8.PER](../05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per4---solution) to distinguish grant and exercise, [A.21 §4.5](49-a-21---gate-decisions-from-independent-check-results.md#a2145---aggregate-and-action-meaning) for gate decisions and [CONF.1](../../dpfs/conf/06-conf-1---arrange-the-work-without-giving-away-the-protected.md#conf14---solution) when the evidence or the work of checking it could reveal something protected.

### A.21.AU:End
