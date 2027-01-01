## SYSE.40 - Protect Software Platform Capacity and Isolate Failure

> **Status:** Stable

> **Normativity:** Guidance within the stated software capacity-protection use; examples are illustrative.

### SYSE.40:1 - Problem frame

**Use this pattern when a burst, costly task or failing dependency could prevent other work on a software platform.** Start with the [test of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). What must still finish for which agent, under which bursts or failures? Trace one demand through the operations sharing a limited resource. Include the work to control the load and restore service. You can also start with a known limit and find which tasks depend on it.

Establish the range of demand and failures the platform can handle. Return the admission, isolation, waiting and retry rules, what callers can do after a refusal or reduced service, and what remains uncertain. For a trial, report the outcomes for the affected tasks.

Keep an existing arrangement that covers the use and its failure conditions. Use [SYSE.38](60-syse-38---diagnose-and-restore-a-failed-software-platform-ta.md) for an active incident. Use [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1043---choose-the-smallest-adequate-service-analysis) for what the operation can undertake now. Here [design and test the means](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions) to provide that capability.

### SYSE.40:2 - Problem

Requests with the same name or arrival rate can consume very different CPU, memory, storage, connection or worker resources. A long queue can hide overload until every accepted task misses its useful deadline. Retries can multiply demand while the original work is still running.

Adding capacity may not repair a serial bottleneck, a downstream limit or a failure that affects every new instance. A protected front-end proxy can remain healthy while its upstream service fails and the calling agent’s task cannot finish.

### SYSE.40:3 - Forces

| Force | Practical tension |
| --- | --- |
| Utilization and isolation | Sharing resources is efficient until one class prevents another from completing. |
| Admission and task outcome | Rejecting early can protect other work while the calling agent still loses the result. |
| Waiting and usefulness | A queue smooths short bursts but can retain work that is no longer worth completing. |
| Recovery and amplification | Retry can recover a transient failure or intensify pressure and duplicate effects. |

### SYSE.40:4 - Solution

#### SYSE.40:4.1 - Recover demand, resource limits and failure coupling

**What must work together?** Which requests are the parties entitled to make together? What else can actually arrive? Set out the deadlines and tolerable losses. Trace their calls, including those issued in parallel. At each shared resource ask what can occupy it when protected work needs it. Follow unfinished work, induced retries and slow dependencies. Can the work we need to stop itself prevent detection, cancellation or recovery ([§5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse405---archetypal-grounding))?

**Where could a limit bind?** [Recover the usable capacity and load](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1042---recover-usable-time-and-required-load) for each mix, including the work of failed attempts. Separate actual capacity from configured limits and future supply. Measure a doubtful cost where it can arise. Can the same request rate and reply size conceal a change in processing, storage or connection time? Try costly variants separately and together.

**How would we tell?** Keep the same demand at the entrance. Vary where it falls inside the service. Can one destination or one caller exhaust a resource while aggregate load stays low? Can the front end stay healthy while the dependency falls behind? Find where the difference can be observed in time.

#### SYSE.40:4.2 - Choose the protected envelope and alternatives

**What should survive?** Trace each protected task to the calls it uses. Try withholding a call, then delaying it, and follow any substitute through to completion. Check proposed omissions and delays together against the commitments and deadlines (§4.3). Keep priority distinct from deadline. Establish which agents may set priority and carry it to the point of contention. If the same call serves several tasks, whose work would be lost by refusing it? Which caller has exhausted an agreed quota even if the service has spare capacity?

**Who gets the next place under pressure?** Apply the agreed priorities and deadlines first. To favour the less served among otherwise equal claims, identify the party at the admission point. For each party, how much of the limiting resource has it consumed in the agreed period, and how much more is committed to its unfinished work in that period? In common units compare their sum with the party’s positive share. Where this order is known, prefer the smaller fraction used or committed. Agree how to handle ties and uncertain costs. Equal completion counts can hide quite different claims. A preference during overload need not limit anyone while capacity is free.

Compare removing a serial dependency, adding capacity, reducing demand, isolating workloads and providing a less costly result. For the [same intended use](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions), derive the calls each design generates. Which choice sustains the work under the proposed conditions, and what else does it displace? Use [§4.6](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4046---derive-limits-from-useful-work-and-check-the-recovering-system) to size protection. Change terms only with the parties entitled to do so.

For each request outside the protected range, what can the caller still obtain? Count a reduced result as success only where it qualifies for that task. An authorised refusal can count as a failed task. A technical limit does not cancel an obligation.

#### SYSE.40:4.3 - Construct admission and bounded waiting

**Where can we refuse work?** Start just before the resource at risk. Can the service recognise the protected calls? Can it afford to reject the others? Move earlier in the path. What cost would disappear? [Which calls could we still distinguish](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together)?

**How many calls can reach the service?** Suppose n calls arrive together. The service must answer every call by a common deadline, including those it refuses. After earlier commitments and control work, one processor has C uninterrupted units of time until then. Serving a call costs c and refusal costs r, including the decision in each. With fixed costs c > r > 0, serving at least k of them takes at least k × c + (n − k) × r. Each extra completion adds c − r. If k × c fits, at most floor((C − k × c)/r) other calls can reach the service. With no other constraints, serving k and refusing the rest in sequence attains this limit. If refusal is free, this constraint alone places no limit on their number. When c ≤ r, more refusals save nothing here.

**How much must an earlier gate know?** Suppose it sees the batch and can forward any subset at once, dealing with the rest separately without using this processor. Exactly k particular calls need service, and the service can recognise them. Given everything the gate can tell at that moment, collect every call that could be one of those k. Omitting any of these could lose protected work. With c > r > 0 and no other constraints, forward just this set if serving k and refusing the rest of the set fits C. The service can now make the final choice. If that does not fit, no larger set can work. What further information could the gate obtain in time? Count the actual cost of obtaining it ([§5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse405---archetypal-grounding)).

**Who enforces the bound?** To limit work before sending, give callers shares or have them [claim from one allowance](../../management-dpf-suite/ops/28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan). To slow sending in response to refusals, distinguish attempted calls, including those held back, from calls sent and accepted. After a pause, how will the caller find out when service resumes? Check the first burst, sparse reports and bypasses. Count the cost of identifying requests and consulting a shared counter.

**Can the work wait?** Subtract the remaining execution and delivery time from the time left to the original deadline. Can earlier work hold this task up longer? What would admitting it cost the others? If admission starts a second clock, meet both deadlines ([§5.1](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4051---how-many-returning-jobs-can-we-admit)). Test simultaneous arrivals together with all work still entitled to service. Include the cost of waiting, cancellation and release. If the work cannot fit, use the agreed overload response. [Tell the caller](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable) what was refused before effects, what may still run and what can be used or tried again.

#### SYSE.40:4.4 - Bound retry and dependency failure

**What could change on a retry?** Another worker may be free while this one is busy. Do all routes still need the same overloaded resource? Allow for unfinished work and the time through delivery on each route. Check what each agent can learn before the retry is due. Give the choice to one who can justify it across the cases still possible. Pass a stop decision back to callers that could start the work again. [Check earlier effects](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable) or use a repeat procedure that preserves the result even if calls overlap. See SYSE.34 for data changes and SYSE.41 for deployments.

For nested attempts, count the initial call in each limit. Multiply limits down a path when every parent attempt can start that many children. Add over distinct branches, counting shared calls once. This bounds starts. The bound need not be reached if the branches compete. To impose one budget, allocate from its remaining balance before each start, including retries. Carry the balance across attempts. See [§5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse405---archetypal-grounding) for the difference between an unused allowance and permission to repeat.

**What can the whole stream afford?** Apply [§4.3](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4043---construct-admission-and-bounded-waiting) to retries alongside new arrivals. Set and enforce a combined allowance where they compete. A fraction of calls limits their load only with bounds on cost. Delay and jitter can spread retries without releasing resources. Check overlap, holding times and whether one timeout brings everyone back together. Stop starting work that cannot help. Cancel where permitted and effective. Allow for completion or recovery of work that can still have effects.

**What does one permit cover?** Follow the code that acquires it through each branch. Which threads, connections and remote jobs can it occupy together? Which outlive its return? Count work outside that path separately. Expiry alone may leave the original call running. Delay reuse until the protected resource is free or retain a charge for the outstanding work. A limit protecting the proxy need not protect the service it calls.

#### SYSE.40:4.5 - Exercise overload, isolation and recovery

**Test the change in behaviour.** From [§4.2](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4042---choose-the-protected-envelope-and-alternatives) express the isolation sought as a [fitness function](../../../sections/09-part-c---kernel-extension-specifications/84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution). Which tasks must still succeed, within what limits, as competing work changes? Include control and recovery. Keep that test across revisions. Revisit it when use changes.

Use existing observations, bounds or an operating argument where they suffice. Exercise the system where a trial is due or the decision still depends on it. First [reproduce](55-syse-33---provide-reconstructible-software-development-and-t.md#syse3341---define-the-environment-for-its-task) the starting commitments. Try bursts and sustained excess. Compare increasing demand at fixed capacity with losing capacity under steady demand. These need not put the same load on dependencies. Slow one dependency. Can one caller alone harm others?

In a controlled trial increase demand past the first refusals. Count [useful completions](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3641---define-the-subject-and-the-good-task-result) by class, both per unit of time and as a fraction of all eligible attempts. Include refusals before entry, delays and partial results in the account. Output per unit time can hold while the fraction falls, then drop as refusals consume capacity. Time successful completions separately: prompt refusals can lower the overall mean.

**Test the protection itself.** Which signal changes the limit? Can the controller observe, decide and act under that load? Could it shed enough work to hide the need for more capacity from another controller? Check both the protected service and its dependencies. Under the same demand, try relaxing the limit. Could it serve work it now refuses?

Follow recovery until useful queued work drains, effects of expired work are resolved or explicitly left open and callers can return together. Exercise reopening with work still in progress ([§5.1](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4051---how-many-returning-jobs-can-we-admit)). For an actual recovery establish what happened to the tasks. Report supported limits, observed results and open conditions. For a continuing incident use SYSE.38.

#### SYSE.40:4.6 - Derive limits from useful work and check the recovering system

**Where is headroom needed?** At each [limiting resource](../../management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10142---construct-usable-service-and-a-first-load-bound), measure demand per completion and its variation. Count failed attempts separately unless already included. A mean can inform sustained provision. Which burst, failure or change of mix puts a task at risk? What extra capacity would it need then?

**How much can we admit?** Take independent, interchangeable jobs ready together with the same inclusive deadline. For each worker find a time by which admission, readiness and release from earlier work are assured. Divide its uninterrupted time from then to the deadline by a positive upper bound per job including handover, recovery and delivery. Count whole jobs, zero if no time remains. Each worker can deliver this many in succession. Add over workers where the scheduling rule can enforce those assignments without further contention. For interruptions use [actual windows](../../management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10143---build-the-finite-or-changing-regime-account).

**Could we guarantee more?** Suppose one permitted run prevents every earlier start and requires every job to take its full time. If each job requires exclusive, uninterrupted use of one worker up to delivery, no worker could finish another whole job. This excludes a larger guarantee with those workers and that prior allocation. If earlier work can move, check the other allocations too ([§5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse405---archetypal-grounding)).

**Rate or concurrency?** To infer concurrency from an arrival limit, find how long a call can remain outstanding. Bound arrivals in any interval as long as the maximum holding time, including bursts. Add prior work outside the cap that could still be present. Slow calls can accumulate at a steady rate. Conversely, limiting concurrency helps bound occupancy ([§4.4](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4044---bound-retry-and-dependency-failure)) but can allow too many short calls per second. Apply both limits where needed and bound waiting too.

**What if service times vary together?** For each proposed order, if a group starts together and the next must await its last finish, use its longest duration. Add these waits within each possible history, including delays for earlier work, starts and transfers. Bound those sums over all permitted histories. Adding separate maxima can overstate the time needed ([§5.1](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4051---how-many-returning-jobs-can-we-admit)). A late finish rules out a guarantee for that order if that history can occur. Before changing load, capacity or service times, try other orders, allowing later choices to depend only on information available then. An excessive upper bound alone leaves feasibility open. Obtain agreement before replacing a guarantee by a probability or measured target.

**Can another class borrow the reserve?** Try strict separation first, including the means of observation, cancellation and recovery. Check shared locks, connections and quotas. If lending could put idle capacity to use, include [recall and restoration](../../management-dpf-suite/ops/38-ops-8-2---use-protective-capacity-while-keeping-it-available.md#ops8243---construct-the-return-to-protected-work) in the start time above. Which jobs can yield every resource in time? Compare what can still finish after a recall with what the reservation protects ([§5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse405---archetypal-grounding)).

**When should the limit change?** Keep a fixed limit where it covers the promised work at acceptable cost. Otherwise use the checks above to find which limits could serve each situation. If one situation admits none, a signal alone cannot help. If each admits some but no limit works throughout, find a group that rules out every fixed limit. For a short list try removing situations while the conflict persists. What can the controller learn in time about arrivals, waiting or release? Try a signal that divides the group. For each reading, including a missing report, find one setting that works across all situations it leaves open. Check the resulting choices together over time (§4.4 and SYSE.53 §4.5). A rise in local scheduling delay can justify cutting concurrency. A remote slowdown may call for the same cut before local pressure rises. A quiet idle service tells little about opening further. Before raising the limit, fit existing commitments and the extra work into the time left as described below. Include what could arrive before a new limit would take effect. If no permitted schedule can protect the commitments, change the plan. For an unresolved question about actual performance, use applicable records or a controlled trial under demand (§4.5). Carry out any agreed trial on its terms. Separate the conditions for cutting and restoring admission if the response itself would trigger a reversal.

**What is still committed when a report arrives?** From the [time of observation](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice), account for the intervening starts, completions, retries and outstanding effects once each. Use current records or cover every situation still possible. If neither suffices, the report cannot justify reopening. Which [local limit](../../management-dpf-suite/ops/28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan) protects the work until the next correction can take effect? Allow for observation, decision and propagation at their [respective rates](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43415---control-between-plan-updates-multirate-layers-and-internal-feedback). Lowering a limit need not stop work in progress. For scaling, include start delay, quotas and the ability of dependencies to support the extra load.

**How far can we reopen?** Fit earlier work and all proposed admissions into one schedule enforceable on the controller’s information. Test all protected deadlines and resources. For interchangeable requests try larger batches. To claim a maximum exclude every larger batch. Enforce the resulting allowance across simultaneous arrivals. What change would invalidate it ([§5.1](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4051---how-many-returning-jobs-can-we-admit))?

On a loss of capacity, stop further commitments where needed. Find which accepted tasks can still finish and which need intervention ([SYSE.38](60-syse-38---diagnose-and-restore-a-failed-software-platform-ta.md)). For the next [operating decision](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1046---return-the-capacity-result-and-when-to-revisit-it), state what load the arrangement can sustain, what it owes, and what cannot be protected. After a change in workload, execution path, retry rule or the version or settings of the controls, return to [§4.1](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4041---recover-demand-resource-limits-and-failure-coupling).

### SYSE.40:5 - Archetypal Grounding

**Can the platform cancel a test at full load?** At ParcelWorks, long tests can occupy all eight execution slots. A release operator needs short control jobs to get through during a burst. If cancelling a test requires one of those slots, what can start the cancellation? Apply [§§4.1–4.3](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4041---recover-demand-resource-limits-and-failure-coupling).

**How many slots?** Six priority control tasks must finish within six seconds of arriving together. Each holds one slot exclusively until delivery, at most two seconds including overhead. Reserved slots are available continuously from arrival. The next task can start immediately. Each slot can thus finish three in time. If all six tasks can need two full seconds together, two slots are necessary. They suffice if the bound holds under the combined load. For this trial the service owner allows refusal of excess requests.

**Can tests borrow one?** Suppose it takes a second to reclaim. In the two-second case the free slot finishes tasks at seconds 2, 4 and 6. The recalled slot finishes at 3, 5 and 7. Only five finish on time. Keep both slots free of tests. With a bound of 1.5 seconds instead, the third task there would finish by second 5.5. Borrowing could work ([§4.6](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4046---derive-limits-from-useful-work-and-check-the-recovering-system)).

**What can we admit?** Reserve both slots. With six others for heavy tests the team proposes waiting places for twelve tests and four control jobs. All the requests qualify by type and access. The gate can recognise the operator’s six priority requests at submission. The counts alone leave deadlines open.

| Simultaneous burst into an initially empty arrangement | Running | Waiting | Refused before execution |
| --- | --- | --- | --- |
| 20 heavy test requests | 6 | 12 | 2 |
| 8 control requests | 2 | 4 | 2 |

Eight jobs start. Eighteen heavy tests and six control jobs are accepted. Four receive explicit refusals without execution effects. These count as lost tasks. Can the accepted tests meet their own deadlines? If not, compare more capacity, shorter tasks and a narrower offer. A change of terms needs the parties’ agreement.

**Test the isolation ([§4.5](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4045---exercise-overload-isolation-and-recovery)).** Submit the six priority jobs alone, then with the two lower-priority calls and all the heavy tests. Check each two-second service bound, including waits for shared dependencies, and all six deliveries by second six. Keep this test as the platform changes. Now let the test jobs take all the shared database connections. If that breaks the bound, try reserving connections too and repeat. Check the artefact store the same way.

After an update, six tests can still start but together use memory the controls need. Bound memory too. Check the memory used by waiting work and compare a smaller queue with moving the heavy class to another pool. If the controls can fall back to a cached status, try a change of deployment since that status was read. A historical display may still be correct. A decision to cancel the running version needs its current identity.

A client times out after a possible deployment. It asks what happened to the original attempt. The timeout alone cannot tell whether the target changed.

**What can a retry cost?** For [§4.4](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4044---bound-retry-and-dependency-failure) follow one deployment request. A client can call the service three times. Each invocation can call the dependency twice. Including initial calls in both counts, the dependency may receive 3 × 2 = 6 calls.

Instead, allow four downstream calls in ten seconds from the original submission, including waits. Charge a unit before dispatch. No retry resets either limit. If each of the first two service calls uses two units, a third cannot reach the dependency. Even with units left, can it finish in time?

Now suppose only two calls have been sent, but the second may yet change the target. Two units remain. A third could make the change twice. Resolve that uncertainty or make repetition harmless even on late completion.

On reopening, check the observer and the return to useful service under renewed demand. Can queued jobs finish, and have the effects of expired jobs been resolved?

**What does the proxy protect?** Envoy's [overload manager](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/overload_manager.html) can reject requests to protect the proxy itself. Inspect the installed version, monitored resources, thresholds, update interval and actions. Do any listeners bypass them? Slow the upstream service with the proxy still healthy. Does its own limit or the proxy’s circuit breaker protect it in time?

**Where must the caller hold back?** In a separate trial the service has 100 ms on one processor to answer every call it receives, including refusals. A completion takes 4 ms. Twenty calls must be served. Each refusal takes 1 ms on the same processor. With no other constraint, it can handle 20 refusals too ([§4.3](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4043---construct-admission-and-bounded-waiting)). If 50 calls arrive together, it needs 110 ms even if it refuses all 30 optional calls. Keep at least ten away. The gateway can recognise ten calls that are certainly optional. It holds those back, sends the other 40 and lets the service identify the 20 it must complete. Now give the gateway less information. If each of 41 calls could need protection on what it knows, it would have to forward all 41. The service could not answer them all in time. Here the gateway works separately, without consuming the service’s allowance or delaying the burst.

#### SYSE.40:5.1 - How many returning jobs can we admit?

**Can six finish?** In a separate queue the promise is five seconds from admission. Admit six jobs together on arrival. Two continuously available workers start immediately. Each job occupies one worker exclusively until delivery, at most two seconds. The worker can immediately take the next job. If all six can take two seconds in the same run, each worker can finish only two jobs by the deadline. The last pair finishes at second six. Instead, suppose at most one job can need two seconds and all the others need at most one. Start the jobs in pairs, waiting for both to finish before starting another pair. At most one pair takes two seconds and the other two take at most one each. Four seconds suffice ([§4.6](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4046---derive-limits-from-useful-work-and-check-the-recovering-system)).

**What does the gate know on reopening?** Return to the case allowing all jobs to take two seconds. Keep the same rules for occupying a worker. Take jobs in arrival order. At second 0 the gate accepts four and pauses admission. Two start and two wait. A report sampled at second −1 takes two seconds to arrive. At second 1 it reports an empty system. Six callers refused earlier without effects now return. They need delivery by second 6. The gate can respond by second 1.1 using separate capacity. Admit all six on the old report and the jobs could finish in pairs at seconds 2, 4, 6, 8 and 10. The last four miss both second 6 and the five seconds from admission.

Use the gate’s current acceptance and completion records instead. Allow for the first four jobs until seconds 2 and 4. Admit two more across all callers, then close the gate. Those two finish by second 6 and within five seconds of admission. In the full-duration run even one more would have to wait until second 6 and finish at second 8. Refuse the other four before effects. Revisiting them at second 4 with both workers still committed to second 6 would not help. Check the time left for each new offer.

**What if one worker fails?** Stop new admission. Check which accepted jobs can still meet both deadlines with the remaining worker ([§4.3](62-syse-40---protect-software-platform-capacity-and-isolate-fai.md#syse4043---construct-admission-and-bounded-waiting)). For those that cannot, seek another way to finish through SYSE.38.

### SYSE.40:6 - Bias-Annotation

Average throughput can conceal expensive requests and a small class losing all service. A provider can also report a healthy system after turning away most callers. Inspect task outcomes by relevant class, including recovery/control work, and retain the cost of reserved or unused capacity.

### SYSE.40:7 - Conformance Checklist

- The constrained resources and workload/failure conditions are identified.
- The protected envelope has supporting grounds, and priority trade-offs reflect a decision by their authorised holder.
- Admission and waiting reflect the receiving operation’s deadline, the remaining effort and deadlines of all admitted work and how soon any borrowed capacity can return.
- Isolation includes consequential downstream and control-path dependencies.
- Repeats preserve the intended effects. The combined limits cover call counts, overlap and resource use for the work that can still run.
- Rejected, delayed and degraded work remains visible in the results reported for each affected task and caller class.
- The capacity and response claims have adequate support for the demand, overload and recovery conditions promised. Identify the result of any exercise required for reliance and any condition that remains open.

### SYSE.40:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Size everything by average requests per second. | Find which calls can compete for the same resource before protected work is due. Include bursts, costly variants, outstanding calls and the cost of refusal and recovery (§§4.1, 4.3, 4.6). |
| Add an unbounded queue to avoid rejections. | When could we still start and deliver on time? Check whether finishing at the limit counts. Before admission, include the wait and make sure the new work fits with all prior commitments (§4.3). Report work that cannot finish in time. |
| Assume autoscaling solves a shared dependency limit. | Qualify the bottleneck and the time/capacity available to scale. |
| Let each caller retry independently. | Identify work still running, check whether a repeat would preserve the result and bound the combined calls, overlap and waiting. |

### SYSE.40:9 - Consequences

Protection can sustain useful service and explain refusals. It costs capacity and maintenance, can reduce peak utilisation and may expose an untenable promise. Compare buying capacity or reducing demand.

### SYSE.40:10 - Rationale

Overload depends on the work offered, what it consumes and what can finish in time. Judge admission, isolation and any retries by their combined effect on the task. Even a refusal needs enough capacity to reach the caller in time.

### SYSE.40:11 - SoTA-Echoing

**Where to turn away work?** Adapt [Google SRE, “Handling Overload”](https://sre.google/sre-book/handling-overload/), especially “Client-Side Throttling” and “Deciding to Retry”. A service can spend its capacity on refusals. A caller relying on its own recent attempts may have too few. Carry priority from the task to its calls (§4.2). Bound retries for the task and the stream (§4.4). We use the costs to derive what an earlier gate must distinguish (§4.3).

**Which load calls for intervention?** Adapt [Uber’s experience with storage](https://www.uber.com/do/en/blog/from-static-rate-limiting-to-intelligent-load-management/). Equal reply sizes hid unequal work. A healthy leader could have lagging replicas. Compare [Databricks’ admission controller](https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems). It uses local scheduling delay to adjust concurrency, recent and active work to prioritise tenants. A handler’s own pool can escape that limit. The fraction in §4.2 is our rule for agreed shares, not a reconstruction of their weights. In §§4.1, 4.4 and 4.6 choose the observation and the paths subject to the decision together. Neither installation supplies a deadline guarantee for another workload.

**What to exercise?** Adopt the fitness test for a specified operation under load (Levenchuk, *Systems Engineering*, ch. 5). Adapt [Amazon’s overload tests](https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/) in §4.5. Count useful work and test whether rejection masks the signal for scaling. For [Envoy](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/overload_manager.html), compare local with upstream protection. Use the [configuration guide](https://www.envoyproxy.io/docs/envoy/latest/configuration/operations/overload_manager/overload_manager) to identify the controls to test on the installed version. Reopen the comparison when costs or dependencies change.

### SYSE.40:12 - Relations

SYSE.26 defines the supported task result, SYSE.33 the exercise conditions, and SYSE.36 its measurement. SYSE.38 handles active failure. SYSE.34 and SYSE.41 cover stateful recovery. SYSE.24 compares obtaining alternatives when capacity changes that choice. [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1046---return-the-capacity-result-and-when-to-revisit-it) returns the resulting capability to the operating decision.

### SYSE.40:End
