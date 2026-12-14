## SYSE.38 - Diagnose and Restore a Failed Software-Platform Task

> **Status:** Stable

> **Normativity:** Guidance within the stated software-platform recovery use; examples are illustrative.

### SYSE.38:1 - Problem frame

Use this pattern when a practitioner cannot obtain a supported result from a software platform, or receives an uncertain result after a failed attempt. Start with the affected attempt. What result did the user expect, what happened and what would still help? Locate the last part of the work you can confirm.

The first result can be the restored user task, a usable result with stated limits after mitigation, or a request to a specialist that identifies the unresolved cause or effect and the specific result needed. Mitigate the impact as soon as the available grounds permit, even while the cause remains uncertain.

When a qualified repair procedure covers the known failure, use it and verify the result. For a major incident that needs coordinated investigation, repair or communication, use section 4.5 with the local assignments.

### SYSE.38:2 - Problem

“The platform is down” can conceal several different failures: a request never entered, work is waiting, a provider failed, a runtime changed only partly, or the result was produced but not returned. Blind retry can duplicate resources or repeat irreversible effects.

Diagnosis can also become an uncontrolled sequence of restarts and configuration changes. When the service later recovers, nobody knows which explanation survived, whether the original task completed or whether data was restored.

### SYSE.38:3 - Forces

| Force | Practical tension |
| --- | --- |
| Restoration and explanation | Reducing current harm can be urgent while complete causal understanding takes longer. |
| Evidence and intervention | A useful repair changes the state being investigated; enough prior evidence should survive without prolonging avoidable harm. |
| Local action and shared effects | One task can fail because of a common dependency, and its retry can make other tasks worse. |
| Fast assistance and real authority | An available expert may understand the fix without permission to alter the affected service or information. |

### SYSE.38:4 - Solution

#### SYSE.38:4.1 - Establish the failed task and actual impact

Recover the requested result, what the service agreed to provide, the attempt identifier, the relevant configuration and the time of the observations. Compare the user’s report with the controller’s account and the state of the target. Ask which result would help now. Someone trying to finish an interrupted task may be able to use an alternative. Someone investigating what the first attempt changed needs evidence about that attempt.

Check whether the original request is still in force. A late result can still be useful even though the service missed its promised time. If the user has since cancelled the request, find out what may still run and what the cancellation terms allow you to stop, retain or undo.

Locate the failure sufficiently to choose a next action: entry, admission, waiting, execution, dependency, result validation or result delivery. Determine who and what are affected, what still works, and whether a useful old path or limited fallback remains.

Use the shared operating account when several participants need a common understanding of the current situation. OPS.3 distinguishes operating subjects, cases, queues and resources. OPS.4 helps participants attend to their current state. A platform log can supply observations about its own part of the work.

#### SYSE.38:4.2 - Reduce impact within a known boundary

Select a useful mitigation within the applicable risk limits, granted permission and current state. It may restrict new work, preserve an old serving path, isolate a failed component or use an already qualified alternative. State what remains unavailable or degraded.

Before repeating work, look for a result you can already return. If work is unfinished, identify the last change you can confirm and ask which pending operations could still take effect. For the repair you are considering, what would happen if the earlier operation finished just before it? What if it finished afterwards? Include partial changes and anything another user has done since.

If the permitted repair works in either order and during any possible overlap, proceed and check the result. If the order matters, look for the observation that would let you choose. You may be able to wait for the original job, obtain control of the affected resource or use an operation that checks the current state as it acts. If none is available, hold the conflicting change. Seek help for the specific effect still in doubt and continue any independent mitigation. You can sometimes restore the task while the history of the interruption remains uncertain.

Use SYSE.34 for uncertain data effects and SYSE.41 for partial deployment. Before directing users to a fallback, check that it can handle the work, use the current data and serve those users under the applicable permissions.

#### SYSE.38:4.3 - Discriminate plausible explanations

Form competing explanations for the observed failure and identify what would distinguish them. Use available read-only evidence when it suffices. A bounded, qualified experiment may be worthwhile when it could improve the recovery decision or the grounds for a needed causal claim.

Compare observations at the relevant path boundaries. Long queue waiting and short execution suggest a different problem from immediate admission followed by a dependency timeout. A correlation with a recent change is a lead, not proof that the change caused the failure.

Make one interpretable intervention at a time where practical. When urgent response requires several actions, retain their timing and effects and avoid claiming that the final action alone established causation. Preserve the useful configuration, attempt and failure evidence within its data-handling limits.

If the remaining question needs a specialist, return the observed failure, surviving alternatives, constraints and result needed.

#### SYSE.38:4.4 - Verify the user result and residual effects

After mitigation or repair, exercise the affected supported task or recover the original result. Observe identity, correctness and timing to the degree the task requires. A healthy process, an empty queue or an acknowledged alert is not by itself task recovery.

Check partial resources, in-flight work, retained state and consequences for other users. Preserve a bounded degraded result when full restoration is not yet established. Report what is restored, what remains limited and who is responsible for any remaining action.

Report separately how the original attempt ended and what the user can do now. If the user can continue but the service missed a commitment, preserve that outcome for SYSE.36 and the response under the agreement. Identify any earlier effects still in doubt.

#### SYSE.38:4.5 - Use the major-incident response Method when coordination is needed

Apply [PagerDuty, During an Incident](https://response.pagerduty.com/during/during_an_incident/) for coordinated major-incident response, adapted to the organization’s severity decision, assigned responders and communication facilities. Its operative contribution is coordinated command, expert investigation/repair, a shared working account and internal/customer communication through assigned roles.

Identify the agents assigned to lead and support the response, the technical actions they are permitted to take, who may communicate, and the available contact paths. Apply the source’s role-specific instructions to those assignments. Use sample commands or public-announcement guidance only where the local facilities and authority support them.

The first coordinated result is a managed response with assigned work and shared current information, followed by a bounded recovery or continuation decision. Refer missing assignments or permissions to whoever is authorized to provide them. Security incidents also need the appropriate specialist response.

#### SYSE.38:4.6 - Return the improvement question after restoration

Retain the explanations the evidence supports, any uncertainty and the useful failure history for subsequent learning. Distinguish the immediate mitigation from any further change needed to prevent recurrence.

Use SYSE.25 when the platform's supported path needs a product improvement and SYSE.39 when repeated intervention is the burden to remove. A larger application, provider or operating decision goes to whoever can decide it. Do not keep an urgent response active merely to finish every later improvement.

#### SYSE.38:4.7 - Develop diagnosis from the task path and build recoverable operations

Use the task's causal path to choose observations. An accepted request may wait before dispatch, execute on a worker, call a dependency, commit an effect and return a result. A missing result can arise at any of those boundaries. Find the last boundary at which the particular attempt is known to have progressed and the next boundary for which evidence is missing or adverse.

Build competing explanations at that boundary. If a worker has started but no dependency response arrives, consider a call that was never sent, an unavailable route, refused access, slow execution and lost response. Choose an observation that separates consequential alternatives. A local successful ping cannot establish that the application identity can perform the required database operation. A diagnostic call through the application's actual route can be more informative, but its side effects and added load must be acceptable. Keep suggestive evidence distinguishable from an observation that rules out an explanation.

Use reduction when the path is large. Compare a known working and failing population for one consequential difference, or inspect a boundary dividing the path into two regions. A successful response from the middle can eliminate some upstream explanations only for the work the response establishes for that attempt. A failing response from a substitute environment may expose a defect while leaving the production incident unexplained. Preserve a bounded repeatable case when one exists, so invasive experiments can move to a suitable environment under SYSE.33.

Choose mitigation by what it can restore, not by the elegance of its diagnosis. Restricting a costly optional feature may restore the core task while its cause remains uncertain. Adding workers helps a worker bottleneck only if the dependency can accept the added demand. Restarting can remove transient state and erase the best failure evidence at the same time; obtain the inexpensive decisive observations first when user harm permits that delay. When urgent action must come first, record that limitation and do not manufacture a stronger causal claim afterward.

A repeated failure is also a design input for the operation itself. Give important state-changing operations a stable way to recover their result after a lost response. Where the implementation supports it, a retained operation identity can link the request, effects and result, allowing a caller to resume observation instead of creating another attempt. This mechanism needs a defined retention interval and qualified behavior under duplicate requests and concurrent consumers. Merely attaching a request ID to a log does not supply deduplication or recoverability.

Build recovery procedures from observed states and allowed transitions. For each relevant partial state, determine what can be inspected, which continuation is safe, which prior state remains usable and what evidence completes the user's task. Use applicable exercises of interruption states, including loss of the controller while the target continues, and exercise any consequential state they leave uncovered. Keep access, dependency availability and recovery capacity within the supported operating arrangement. A dormant script with expired credentials cannot provide a return. Use the exercise results to improve the procedure and the observations it needs.

For example, consider how to recover a deployment after a timeout. At ParcelWorks a request still waiting for dispatch can proceed once capacity returns. A request that started h2 with configuration c1 calls for checking what the installer can still do before correcting the configuration. If deployment finished and only the reply was lost, return the existing result. Match the remedy to the effect still needed and to any work still in progress.

For an example from another service, consider which effects remain possible after a payment request times out. The payment service’s transaction and reconciliation rules determine whether a payment has gone through, can still settle or may be retried.

### SYSE.38:5 - Archetypal Grounding

This example illustrates how to choose what to investigate before intervening. At ParcelWorks a developer requests deployment of a verified package with a specified configuration. The platform accepts the request. The developer receives no usable result and still wants the trial. The old application continues to serve parcel operators correctly.

The responder traces the request from acceptance. Could it be waiting for a worker, stalled during execution or already complete with a lost reply? The service calls its deployment dependency only after dispatch. To distinguish these histories, the responder first checks the dispatch record and the actual target state for this attempt.

| Observation or bounded probe | Effect on the explanations |
| --- | --- |
| The attempt remains in the admission queue. All eight eligible workers are occupied by long test jobs, more tests are arriving and there is no deployment start or target allocation for this request. | The current delay occurs before a dependency call in this attempt. |
| A permitted diagnostic probe outside that busy queue reaches the dependency. | A concurrent general outage is less likely. The request itself is still waiting for a worker. |
| When a worker becomes available, it takes this request from the queue and completes it normally. | Lack of a worker delayed dispatch. The result also establishes that this attempt could reach the dependency when it eventually ran. |
| The probe fails despite available execution capacity in an alternate history. | Dependency failure remains live and needs its own investigation. |

To resolve the wait in the first history, the operator checks that the request is still eligible and that the queue still holds the original request for dispatch. Under the capacity policy the operator pauses admission of additional heavy test jobs, lets current jobs finish and reserves the next available worker for delivery. When a current job ends, its worker takes the queued deployment as shown in the table. SYSE.40 supplies the longer-term capacity arrangement.

The operator checks which package and configuration are running and observes the deployment test. The developer receives the result for the original attempt. Compare the time of receipt with the promised deadline. Even if dispatch was prompt once a worker was free, include the earlier wait. To estimate time saved, the team would need grounds for when the request would otherwise have run. The rest of the queue may still be waiting.

A second example illustrates why a current observation can leave the choice of repair open. Another job times out after installation starts. One instance now runs h2 with old configuration c1. Is the installer still about to apply c2? The operator keeps the instance out of ordinary routing. If the installer is applying c2 and can finish within the permitted interval, let it finish. If the installer has stopped and no pending command can alter the target, the operator can apply the permitted correction in SYSE.41. In either case check which configuration took effect and test the instance. If direct readback is unavailable, use a qualified report that covers the instance and time in question. Keep the result open if neither source can establish what is running.

If the second attempt may also have changed persistent data, ask which records it wrote and whether the recovery procedure in SYSE.34 can preserve later edits. Give the specialist the attempt identity and the effect that would make a repeat harmful. Independent investigation of the queue can continue.

If the incident spreads across several services and requires coordinated communication, the assigned incident lead invokes the major-incident arrangement in section 4.5. A small queue failure resolved by the authorized on-call practitioner does not need that expansion.

To choose the remedy, establish what the affected work has done, what it could still change and which result the user can use. To explain the delay, compare the competing accounts with observations from the attempt. These questions can be settled at different times.

### SYSE.38:6 - Bias-Annotation

Recent changes and familiar past incidents are tempting explanations. A dramatic infrastructure metric can distract from the user's failed path stage. Check contrary evidence and preserved functionality; do not infer an application outage simply because its build or deployment platform is unavailable.

### SYSE.38:7 - Conformance Checklist

- The failed attempt, supported result and actual impact are recovered.
- The proposed mitigation fits the supported use, the current permission and what earlier work can still change.
- When the cause needs investigation, available observations or bounded tests distinguish the consequential alternatives or identify what further evidence is needed.
- The responder has resolved any effect that would make a repeat harmful, or has a permitted way to proceed that preserves the result despite the uncertainty.
- A recovery claim identifies what the user can do again and the observations that establish it. The first attempt’s outcome, any missed deadline or other unfulfilled commitment and any remaining uncertainty stay visible.
- Major-incident roles and communications follow the roles and authority assigned for this incident.
- Residual limits and later improvement questions reach their appropriate holders.

### SYSE.38:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Retry after every timeout. | Use a qualified recovery under its current conditions and authority. If a possible earlier effect could make repetition harmful, resolve it before retrying or hold the repeat. |
| Restart everything and name the last restart as the cause. | Preserve observations and distinguish mitigation from causal evidence. |
| Wait for complete root cause before any useful mitigation. | Apply a qualified impact-reducing action while preserving enough evidence. |
| Declare recovery because the controller is green. | Verify the affected user task and retained-state conditions. |

### SYSE.38:9 - Consequences

Task-centered diagnosis can restore useful work sooner and produce a more discriminating follow-up question. It needs accessible state, knowledgeable responders and qualified recovery paths. Some uncertainty can remain after mitigation; that is preferable to either overstated causation or continued avoidable harm.

### SYSE.38:10 - Rationale

A failure is experienced through an interrupted result, while its causes and effects can lie across several components. Recovering the attempt and partial state connects intervention to that result. Competing explanations and bounded tests reduce the chance that successful mitigation becomes a false causal story.

### SYSE.38:11 - SoTA-Echoing

For technical diagnosis, **adopt and adapt** the 2016 [SRE Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) Method: triage, a model of the failing path, competing explanations and discriminating tests. Its troubleshooting advice supports mitigating the impact while the cause remains uncertain. Section 4.7 connects that reasoning to state-changing operations whose effects can outlive a failed request.

For a coordinated major incident, **adopt** the [PagerDuty During an Incident Method](https://response.pagerduty.com/during/during_an_incident/) through section 4.5's local assignments, informed by the 2018 [SRE Incident Response](https://sre.google/workbook/incident-response/) treatment. Its coordination is useful when scope and consequences require it; a bounded failure handled by one authorized practitioner need not acquire the same overhead.

Reopen the recovery procedure when task paths, access, dependency behavior, persistent effects or observation change. OPS.3 and OPS.4 supply the shared operating distinctions and account.

### SYSE.38:12 - Relations

SYSE.26 identifies the supported user result. SYSE.36 and SYSE.37 provide matching observations and alerts. SYSE.34 bounds data recovery, SYSE.40 supplies capacity protection and SYSE.41 can establish the state of a deployment. OPS.3/OPS.4 supply operating distinctions and shared current attention when needed. SYSE.25 and SYSE.39 receive the later platform-improvement question.

### SYSE.38:End
