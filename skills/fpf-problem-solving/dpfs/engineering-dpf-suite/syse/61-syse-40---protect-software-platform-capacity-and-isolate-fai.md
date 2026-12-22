## SYSE.40 - Protect Software Platform Capacity and Isolate Failure

> **Status:** Stable

> **Normativity:** Guidance within the stated software capacity-protection use; examples are illustrative.

### SYSE.40:1 - Problem frame

Use this pattern when bursts, expensive work or a failing dependency can prevent supported tasks from finishing. Start with what the users must obtain, the deadlines or loss they can tolerate, and the combinations of requests they are entitled to make. Follow those tasks through the operations sharing workers, storage, dependencies or support. Include the control and recovery work that must still be possible. A known resource limit can be a sufficient starting point when its bearing on the protected tasks is established.

Return the operating envelope supported by the available grounds and any condition still open. Identify the admission, waiting, separation and deadline limits the task needs, limits on retries, and how users can recognize a refusal or usable degraded result. If an exercise is commissioned, include its actual result.

If ordinary demand already fits a qualified envelope and no consequential coupling exists, use that arrangement. If an active failure needs immediate mitigation, use SYSE.38. Continuing allocation of operating work remains an operating responsibility; this pattern engineers the means and limits.

### SYSE.40:2 - Problem

Requests with the same name or arrival rate can consume very different CPU, memory, storage, connection or worker resources. A long queue can hide overload until every accepted task misses its useful deadline. Retries can multiply demand while the original work is still running.

Adding capacity may not repair a serial bottleneck, a downstream limit or a failure that affects every new instance. A protected front-end proxy can remain healthy while its upstream service fails and the user's task cannot finish.

### SYSE.40:3 - Forces

| Force | Practical tension |
| --- | --- |
| Utilization and isolation | Sharing resources is efficient until one class prevents another from completing. |
| Admission and user outcome | Rejecting early can preserve useful work while still being a failed attempt for the rejected user. |
| Waiting and usefulness | A queue smooths short bursts but can retain work that is no longer worth completing. |
| Recovery and amplification | Retry can recover a transient failure or intensify pressure and duplicate effects. |

### SYSE.40:4 - Solution

#### SYSE.40:4.1 - Recover demand, resource limits and failure coupling

Identify supported task classes, their demand patterns and the resources they consume through the path. Include costly variants, concurrency, fan-out, dependencies and resource use during failure, not only average successful requests.

Use applicable measurements of the relevant resource constraints. Where a relevant limit is unknown, measure it directly when feasible. A requests-per-second figure can be useful for a stable workload but cannot stand in for changing request cost. Distinguish available capacity from a configured limit and from a provider's promised future supply.

Identify the tasks that need protection and any service commitments that already cover them. Follow the work through the resources those tasks share. When does each task need the resource, and what earlier work could still occupy it then? Include the work of observing a failure, stopping it from spreading and restoring the service. For example, tests can occupy the only workers that can cancel other tests. Find out what capacity will actually be available when recovery has to start.

#### SYSE.40:4.2 - Choose the protected envelope and alternatives

Compare additional capacity, reduced offered work, a cheaper qualified result, per-user or workload isolation, and redesigning the execution path to remove an identified serialization point. Autoscaling is one possible mechanism; its start delay, quotas, dependency capacity and failure behavior remain conditions.

Choose a bounded demand/resource envelope and the supported degradation outside it. Check what users may already request together. A refusal can preserve other work and still breach a service promise. Take any proposed restriction of that promise to the parties entitled to change it. Apply the authorised decision on priority and resource trade-offs. If a new decision is needed, make it within your authority or obtain it from the holder. A queue can apply an authorised priority rule.

Define the useful outcome for rejected, delayed or degraded work. Preserve the distinction between an accepted task, a refusal before effects, an unfinished task and a partial result. Do not count overload rejection as user success merely because it protects the service.

#### SYSE.40:4.3 - Construct admission and bounded waiting

Start from the time by which the user needs the result. Allow for the remaining work, including the time to return the answer. How much of the interval is left for waiting? Compare that allowance with how long earlier work can hold up this task. Include time the new request would take from work already admitted. If accepting it would leave too little time for any protected task, use the agreed response for overload. A waiting place in a queue alone cannot make the promise feasible.

Apply the resource and concurrency limits across simultaneous arrivals. Check the waiting arrangements against cancellations and the time needed to release occupied resources. Include the cost of holding and refusing requests.

Separate workload or user classes where their coupling would violate the protected use. Reserve or independently provide control, health observation and recovery capacity when that is necessary. Verify that a shared downstream resource does not invalidate the apparent isolation.

Expose a useful response when work cannot be admitted. Give the user enough information to distinguish a refused attempt from one that may already have effects. A retry indication must reflect the qualified path, not encourage an immediate synchronized retry storm.

#### SYSE.40:4.4 - Bound retry and dependency failure

Identify every participant that can try again, the work each can start, and who is permitted to do so. Determine which calls belong to the same user request and when the result is due. Check whether an earlier call could still complete. If it could duplicate or overwrite the result, resolve its effect first or use a repeat procedure that preserves the intended result even if the calls overlap. SYSE.34 and SYSE.41 cover changes to data and running software.

Bound the calls the participants can make together. Delays and jitter can spread the calls over time while earlier calls still hold resources. A limit on the total number of calls leaves open how many can run at once and for how long. Check all three against the shared resource. When the useful time expires, stop starting work that can no longer help. Cancel outstanding work where permitted and effective. Allow for completion or recovery of work that can still have effects.

Protect both the component receiving pressure and the dependency receiving calls. A local resource monitor, a dependency concurrency limit and a fallback can address different failure mechanisms. Check that the selected controls protect the path through its dependencies.

#### SYSE.40:4.5 - Exercise overload, isolation and recovery

Use applicable tests, qualified bounds or an operating argument for the ordinary demand, bursts, dependency failures and delays admitted by the claim. Exercise a condition when the decision still depends on its outcome or the exercise is due. Identify any condition that remains unqualified. Check the resource observations and the accepted, rejected, delayed and partial task outcomes when the claim concerns measured performance.

Verify that the protected class still obtains its qualified result, queues stay bounded, and other tenants or downstream Systems are not made worse in an unaccepted way. Check the control/observation path under pressure; repair the arrangement if its state cannot be observed or admission cannot resume under the selected recovery conditions.

When recovery is part of the promise, use applicable observations, a qualified bound or an operating argument to establish that useful queued work can drain, admission can resume and returning clients can be served within the recovering capacity. For a claim about an actual recovery, establish what happened to the users’ work. A lower resource chart alone leaves that question open.

Return the supported operating envelope, chosen limits, response behavior and conditions still open. Use SYSE.36 to retain user-visible failure and delay in measurement, and SYSE.38 for unresolved active failures.

#### SYSE.40:4.6 - Derive limits from useful work and check the recovering system

Develop a capacity model at the limiting resource on the task’s path. For a reasonably stable task class, measure resource demand per completed task and its variation, then combine it with the anticipated arrival and concurrency pattern. Include work consumed by unsuccessful attempts. If you already charged their cost to the completed task, count it only once. Distinguish sustained demand from a burst and include service time while a dependency is slow. A mean CPU cost can help estimate a baseline; it does not bound a costly tail or a separate memory, connection or storage constraint. Establish which resource becomes limiting under each relevant workload mix.

Use those observations to choose headroom and an admission rule. Headroom covers selected variation and failure conditions, such as one worker unavailable or a dependency taking longer to respond. It is not a universal percentage. A limit based on active concurrency can protect a connection pool better than a request-rate cap when calls become slow. A rate cap can protect a service from excessive arrivals even when each finishes quickly. Some paths need both, together with a bounded waiting population. Follow the request into shared dependencies before concluding that either local limit is sufficient.

Relate waiting to the task's remaining useful time. For example, suppose six jobs arrive together and service starts immediately on two free workers. Each job takes at most two seconds including delivery, with no delay between jobs. Four queued jobs behind two just-started jobs can complete in three waves, by six seconds. Suppose the promise is five seconds from admission. If all six can take two seconds in the same run, the last pair can finish a second late. The team cannot promise five seconds for the batch on those grounds. If the conditions instead permit at most one two-second job in the six and all others take at most one second, group the jobs into three pairs. Allow both jobs in a pair to finish before starting the next pair. At most one pair takes two seconds and the other two take at most one each, so the batch can finish within four seconds. Use the joint service conditions the system can actually encounter. Reduce accepted work, shorten qualified service time, add usable capacity or change the promise with its holder. If service time is only an average, this deterministic bound is unavailable. Bring a proposed probabilistic or observed service objective to whoever may change the promise.

Compare strict reservation with borrowing. Strictly separate pools make a protected class easier to reason about but can leave capacity idle. Borrowing can improve utilization if the protected class can reclaim sufficient capacity within its response bound. Non-preemptible long jobs can make that reclaim promise false. Separate execution pools also do not separate a shared database lock, network limit or provider quota. Choose the mechanism at the point of interference, including priority propagation where the downstream system supports it.

Design admission and recovery as one feedback arrangement. When measured pressure rises, reduce offered work soon enough to preserve the selected useful tasks. When it falls, resume in a way that does not immediately recreate the overload. Hysteresis, a gradual increase or a limited trial population can prevent rapid oscillation, but each needs a trigger and observation appropriate to the mechanism. Autoscaling can provide later capacity without protecting the interval before new workers are ready; a scaling request is not available capacity.

Extend the two-worker example with a constructed recovery trace. Each job can still complete within two seconds, including dependencies and result delivery; scheduling is FIFO, and the admission gate's acceptance and completion records are current. At second 0, four jobs are accepted and admission pauses: two start immediately and two queue. An empty-system observation sampled at second −1 arrives at second 1 because resource reporting takes two seconds. At second 1, six clients whose earlier requests were refused before effects return with original task deadlines at second 6. The gate admits or refuses this burst by second 1.1 using separately qualified control capacity. If the controller reopens admission for all six from the stale observation, and this recovery history permits every job to take the full two seconds, they finish in pairs at seconds 2, 4, 6, 8 and 10. The last four newly accepted jobs miss both their original deadline and the five-second bound from admission.

Instead, use the current accepted work and its remaining service bound to admit at most two of the six in this recovery trial. The gate enforces that total across the simultaneous arrivals and closes the trial after those acceptances; the other four receive refusal before execution effects. The earlier jobs finish by seconds 2 and 4; the admitted new pair finishes by second 6, within five seconds of admission and its original deadline. In that same two-second history, at second 4 even the next pair queued behind the still-accepted pair has a completion bound of second 8. The four refused tasks with original deadline 6 therefore cannot be readmitted on that basis. A later trial can serve other offered work only if its remaining useful time fits.

If one worker becomes unavailable during the trial, the two-worker calculation no longer supplies the promised bound. Stop further admission and identify the affected accepted tasks for recovery through SYSE.38; preserving their deadlines now requires another feasible arrangement.

Keep the service accountable for the resulting user outcomes. A cheaper response counts as a good degraded result only if that meaning was agreed for the task; stale data can be acceptable for one display and unacceptable for another. Expiring a queued task does not cancel an effect that has already begun. A recovery exercise must show both restored new-task admission and resolution or explicit limitation of earlier accepted work. Track retries and resumed demand during that exercise: a healthy idle service can fail as soon as all waiting clients return together.

For example, the six test slots in section 5 can admit the same number of jobs after a change that increases memory per job. Those jobs together could now exhaust memory used by the controls. Introduce the relevant memory bound or a distinct class, qualify its effect on the shared dependency, and reconsider the accepted waiting population. Preserve the control reservation only if it still protects the end-to-end control task.

### SYSE.40:5 - Archetypal Grounding

This example illustrates how to size a reservation and decide whether another class may borrow it. A constructed ParcelWorks platform has eight execution slots. Long tests can occupy all eight. The team wants to keep short delivery-control tasks usable during a test burst.

The platform can reserve slots, but the team still has to check the shared database and artifact store. Start with the proposed service of completing six control tasks within six seconds of their simultaneous arrival. Suppose a free dedicated slot can complete one task every two seconds including all overhead and delivery. Each slot can then handle three tasks in time. If all six can take the full two seconds together, the service needs at least two such slots. The service owner permits refusing excess requests for this trial.

Could tests borrow a control slot until a request arrives? Suppose one borrowed slot takes a second to reclaim while the other is free. In the two-second case, the free slot finishes tasks at seconds 2, 4 and 6. The borrowed slot finishes at seconds 3, 5 and 7. Only five tasks finish by second 6. The team keeps both control slots free of tests. If each task instead takes at most 1.5 seconds, the last task on the borrowed slot finishes by second 5.5 even with that delay. Borrowing then fits the proposed time.

This leaves six slots for heavy tests. The team proposes a waiting limit of twelve heavy tests, subject to their remaining useful time. The following table counts places for an initially empty platform with no borrowing. The trial admits up to six control requests. Two start at once and four wait. Assume the requests meet the class and access criteria and have sufficient time remaining. Check that timing assumption below.

| Simultaneous burst into an initially empty arrangement | Running | Waiting | Refused before execution |
| --- | --- | --- | --- |
| 20 heavy test requests | 6 | 12 | 2 |
| 8 control requests | 2 | 4 | 2 |

Eighteen heavy and six control requests are accepted, while four requests receive explicit refusal without execution effects. The total of eight running tasks respects the slot limit. A refusal is not counted as a successful developer task.

Check the two-second bound under this combined load, including any wait for shared dependencies, control overhead and delivery. Check the heavy tests’ deadlines as well. The counts describe admission. If the time available cannot cover the work, consider additional capacity, shorter tasks or a narrower offer. Take any change to existing terms back to the parties entitled to decide.

For ordinary load, representative tasks complete and their results are observed. Under the burst, control work still has its reserved slots while the heavy class reaches its own limit. If all control tasks nevertheless block on an exhausted shared database connection pool, the apparent isolation fails at that downstream resource and the arrangement must be revised.

In a second adverse history, a client times out while a deployment may already have changed its target. The retry policy first queries the existing attempt. It does not treat every timeout as a refusal with no effects. Only a qualified repeat is allowed, with a bounded total attempt budget across client and service layers.

For example, to set a limit across participants, follow one user request. A client can call the service three times. Each invocation can call the dependency twice, including initial calls in both counts. The dependency may receive 3 × 2 = 6 calls.

Instead, the trial gives the whole request four downstream calls and ten seconds from the original entry. Each call takes one unit from the common allowance before being sent. Neither allowance resets on a retry. If the first two service invocations each use two units, the third cannot call the dependency. Waiting also consumes time. Start another call only if it can still finish in time and its effects are permitted.

In a separate run, only two calls have been sent. The second may already have changed the target. Two units remain, but a repeat could change the target twice. Check what happened to the second call or use a procedure that avoids duplication even if that call completes late. The limit bounds demand. The recovery procedure determines what can be tried again.

After pressure falls, the test verifies that waiting useful work completes, expired work is resolved according to its rule, and admission resumes without a synchronized flood. Observation and recovery operations must themselves remain available.

An implementation comparison is Envoy's [overload-manager architecture](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/overload_manager.html): it connects resource-pressure observations to configured actions protecting the proxy. Its own-resource protection is distinct from upstream circuit breaking. The linked latest/development documentation is not a pinned production configuration; identify the deployed edition and establish which configured monitors and actions are qualified for the task. Qualify any missing part before relying on it.

State the limits on accepted work and on the response to overload. Even two named queues can compete for one downstream connection pool. Check whether the protected class can finish within the proposed or agreed envelope and whether admitted work can recover after a burst.

### SYSE.40:6 - Bias-Annotation

Average throughput can conceal expensive requests and a small class losing all service. A provider can also report a healthy system after rejecting most users. Inspect task outcomes by relevant class, including recovery/control work, and retain the cost of reserved or unused capacity.

### SYSE.40:7 - Conformance Checklist

- The constrained resources and workload/failure conditions are identified.
- The protected envelope has supporting grounds, and priority trade-offs reflect a decision by their authorised holder.
- Admission and waiting reflect the user’s deadline, the remaining effort and deadlines of all admitted work and how soon any borrowed capacity can return.
- Isolation includes consequential downstream and control-path dependencies.
- Repeats preserve the intended effects. The combined limits cover call counts, overlap and resource use for the work that can still run.
- Rejected, delayed and degraded work remains visible in the results reported for each affected user class.
- The capacity and response claims have adequate support for the demand, overload and recovery conditions promised. Identify the result of any exercise required for reliance and any condition that remains open.

### SYSE.40:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Size everything by average requests per second. | Inspect resource use per task and supported expensive variants. |
| Add an unbounded queue to avoid rejections. | Bound waiting and expose work that cannot finish usefully. |
| Assume autoscaling solves a shared dependency limit. | Qualify the bottleneck and the time/capacity available to scale. |
| Let each caller retry independently. | Identify work still running, check whether a repeat would preserve the result and bound the combined calls, overlap and waiting. |

### SYSE.40:9 - Consequences

Capacity protection can preserve useful service during pressure and make refusals more intelligible. It can reduce peak utilization, require reserved resources and expose an inadequate service promise. Isolation has a maintenance and cost burden; additional capacity or reduced demand may be the better choice for a particular envelope.

### SYSE.40:10 - Rationale

Overload is a relation between offered work, its resource cost and the available means of completion. An arrival-rate or component-health limit protects the task only when it controls the relevant resource demand and preserves the required completion. Bounded admission, separation and replay behavior preserve a meaningful task result or an explicit refusal when unlimited service is impossible.

### SYSE.40:11 - SoTA-Echoing

For resource pressure, **adopt and adapt** the 2016 [SRE Handling Overload](https://sre.google/sre-book/handling-overload/) treatment. Resource-sensitive demand, quotas, client throttling and differentiated criticality are part of the source’s approach to handling overload. Sections 4.1–4.6 connect those choices to useful task deadlines, retained effects and recovery of accepted work. Derive the limits for the service from its workload model.

**Compare** the chosen controls with Envoy's [overload-manager architecture](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/overload_manager.html) and [configuration](https://www.envoyproxy.io/docs/envoy/latest/configuration/operations/overload_manager/overload_manager) when that mechanism is used. Local proxy protection differs from upstream protection. Strict reservation, reclaimable borrowing, extra capacity and reduced demand have different utilization and response consequences.

Reopen the envelope when request cost, workload mix, shared dependencies, retry layers or deployed mechanisms change. Latest documentation is not qualification of an installed version; a burst count alone is not a task-deadline guarantee.

### SYSE.40:12 - Relations

SYSE.26 defines the supported task result, SYSE.33 supplies controlled exercise conditions, and SYSE.36 measures rejected/delayed work. SYSE.38 handles active failure. SYSE.34 and SYSE.41 qualify state-changing recovery. SYSE.24 compares whole obtaining alternatives when capacity changes that larger choice; operating allocation remains with the relevant OPS work.

### SYSE.40:End
