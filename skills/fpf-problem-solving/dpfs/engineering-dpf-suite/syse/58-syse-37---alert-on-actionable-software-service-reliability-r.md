## SYSE.37 - Alert on Actionable Software-Service Reliability Risk

> **Status:** Stable

> **Normativity:** Guidance within the stated software-service alerting use; examples are illustrative.

### SYSE.37:1 - Problem frame

Use this pattern when alerts for a software-service loss arrive too often, too late or without an action someone can take. Start with the loss that matters, the time available to respond and who or what can act within that time.

Return the alert rule, its intended response and what the available evidence establishes about detection and response. Identify any missing observation or response capability. For an order to exercise the rule, give the actual result. For an operational arrangement, check that the assigned responder can act in time with the means available.

For budget-risk alerting, use the same service, task population, configuration and objective defined through SYSE.36. Do not borrow another service's SLO. A directly observed critical failure may need its own alert without waiting for an aggregate budget calculation. A dashboard trend that can wait for ordinary planning does not automatically warrant an interrupting notification.

### SYSE.37:2 - Problem

A threshold can be technically correct yet practically useless. It may repeatedly notify about isolated harmless variation, wait longer than recovery allows, or keep firing after the problem has ended. Several rules can multiply notifications for one event.

The opposite failure is silence caused by lost telemetry, the wrong denominator or a missing recipient. A green alert panel then conceals both service risk and an inability to observe or respond.

### SYSE.37:3 - Forces

| Force | Practical tension |
| --- | --- |
| Early detection and precision | Rapid interruption can protect users while excessive false alarms consume the attention needed for real failures. |
| Significant loss and current activity | A long window detects accumulated harm; a short window helps determine whether that harm is continuing. |
| Shared defaults and service fit | Reuse simplifies maintenance, but traffic and consequences can invalidate an inherited rule. |
| Notification and response | A loss may matter for analysis even when an immediate interruption would come too late to help. |

### SYSE.37:4 - Solution

#### SYSE.37:4.1 - Choose the loss and the needed response

Identify the user task and the condition that merits action. Distinguish budget risk, a direct task or integrity failure, and loss of observation. They can have different urgency, evidence and recipients.

What loss could intervention still prevent? Find the last time at which the response could protect the user’s task. Work back from that time. Allow for mitigation and confirmation, any necessary diagnosis and decision, delivery and acknowledgement of the alert, evaluation and collection of the observations. Account for work that can overlap and for competing calls on the same responder. The time left tells you how long the system can wait for evidence of the loss. If the response already takes too long, change the means of protection before tuning the alert. Use the observations and response authorized for this service. For a budget-risk alert, recover the applicable objective and policy.

Choose an interrupting notification, ordinary work item or observation-only signal according to that response need. Identify the agent assigned to respond, how it receives the notification and which action it can take within its authority. Where a device carries out a fixed response, identify the mechanism and the condition that triggers it. If nobody can receive or perform the response, return that missing capability instead of declaring the alert operational.

#### SYSE.37:4.2 - Derive a budget-risk rule on the right basis

For an event-ratio SLO below 100%, let s be the agreed good-event target and e the observed bad-event fraction for the same eligible population. The normalized burn rate is e / (1 - s). Its meaning depends on the quality and coverage of those observations.

Choose the budget fraction p that warrants action and a decision window w within objective period T. At a constant eligible event rate r, the budget for the period is (1 − s) × r × T bad events. The loss in the window is e × r × w. Dividing that loss by the budget gives the fraction consumed, equal to the normalized burn rate times w/T. The burn rate at fraction p is therefore p × T / w. Specify whether reaching that threshold suffices or the loss must exceed it. If traffic changes materially, relate the actual event counts to the objective's budget rather than treating elapsed time as an exact share of that budget.

Where useful, pair a longer window measuring accumulated loss with a shorter one testing recent loss. A threshold crossed in the shorter window can indicate that losses are continuing. How much could have changed since the events it counts? If the response depends on the present state, allow time to check it or select an action justified by the recent loss alone. Add a slower rule only when the service needs a distinct response. More windows increase the work of evaluation and notification.

A maximum possible burn rate can be below a proposed threshold for a loose objective. Check that the rule can fire for the failures it is intended to detect. For an objective of 100%, s = 1, so e / (1 - s) is undefined; use a different qualified alerting rule.

#### SYSE.37:4.3 - Qualify low-traffic and missing-data behavior

Examine ordinary quiet periods and rare task classes. One failure among a few attempts can produce a large ratio without demonstrating a sustained high-volume incident. Its practical significance still depends on the consequence of that one failure.

Choose a response fitted to that use: a direct failure alert, a longer justified observation, qualified synthetic probes or an agreed objective change may be appropriate. Do not dilute real user failures with successful artificial requests or unrelated services to reduce the reported failure rate.

Distinguish a quiet period with no eligible events, a stale series and missing outcomes. For a known population, use the bounds in SYSE.36:4.6 to test the threshold. If the rule calls for both a long and a short window to cross their thresholds, a rate known to be below either threshold rules out this alert at that evaluation. To trigger it, establish both crossings. Use the agreed response to a gap when the evidence leaves the answer open. Address loss of observation in its own right even when the service decision is settled. Check that this response can be delivered and exercise it when the outcome is needed or an exercise is due.

When the short window ends with the long one, a failure in the short window counts in both. If a summary is missing, check what can be recovered from the same population. With complete counts for the long window and its earlier portion, subtract both the earlier failures and the earlier eligible attempts. The two differences give the recent counts. Check that the recent count of attempts is positive before taking the ratio. Use them only if the intervals partition the same events without gaps or double counting. If you know how many attempts were recent but only have a total for failures, allow at most one failed outcome per earlier attempt. Any excess failures must be recent. Conversely, recent failures cannot exceed the total or the number of recent attempts. Compare these bounds with the short-window threshold.

#### SYSE.37:4.4 - Exercise evaluation, delivery and action

To assess a proposed rule, check its logic against the conditions in which it must trigger or clear. To establish the behavior of a deployed rule, determine how its implementation evaluates actual inputs, subject labels, thresholds and timing. For a ratio, check its numerator and denominator. For a windowed rule, establish how the configured lookback and evaluation times correspond to the intended decision window.

Use representative records or controlled exercises to distinguish failure, recovery, brief variation and missing observations where they change the required response. For a complete response, follow the relevant observations through evaluation, delivery, interpretation and authorized action on a common time basis. When several alerts can call on the same responder, check the work that must finish together or before different deadlines.

Where a person or mechanism must respond, include the subject, affected use, evidence and first qualified response. For a notification, verify delivery through the route in service and any required acknowledgement without falsely declaring a production incident. A successful test message proves delivery, not the service-risk predicate.

**When the delivery schedule changes, which observations will the rule actually combine?** Keep the time each observation describes and when it became usable. Look for an order of arrival the old system excluded. Choose values for which using the latest available reports and waiting for reports about the same interval end would give different decisions. Replay that order through the evaluator, including any later correction. Inspect which notification reached the responder while action was still useful. Replaying a finished chart can hide the very difference that matters (B.1.5.RS §4.3).

#### SYSE.37:4.5 - Improve from actual response

After use, follow a missed or unnecessary intervention from the user’s task through the observations, evaluation, notification and response. Where did events diverge from the design? Repair lost observations at their source. If timely observations led to a late alert, replay the rule against the same events with the actual delays. If the responder acted in time and the loss continued, revisit how the action was expected to protect the task. If no qualified responder was available, arrange another responder or a different intervention. Check for noise, stale firing and missed events after the change.

Return the rule, its intended response, the grounds for reliance and any limits through the existing service configuration and operating account. For a commissioned exercise, include its actual outcome. SYSE.38 supplies diagnosis/restoration when an event is active. For an actual user-task failure, establish recovery from the task result. Acknowledgement or suppression alone does not establish it.

#### SYSE.37:4.6 - Choose rules with useful detection and reset behavior

Construct the rule from the response deadline, then test its behavior over time. An instantaneous error threshold notices a brief burst quickly but can interrupt people for effects that have already ended. A long-window average can detect accumulated loss while continuing to fire long after recovery. Requiring one threshold continuously for a long duration can miss a damaging intermittent failure whose gaps repeatedly reset the timer. Compare these alternatives against histories that represent the loss you need to catch, rather than selecting the query shape first.

A longer-window and shorter-window pair can select a particular combination of accumulated and recent loss. Use logical AND within that pair. If both fast and slower damage need different timely responses, construct separate pairs and combine the relevant alerting paths deliberately. A slow response can be an ordinary work item instead of a second page. Explain overlap to the recipient or deduplicate by the affected event so two valid rules do not create competing responses.

For example, consider how shared response capacity changes the choice. In this constructed exercise, the fast rule notifies at minute 0 and a slower rule at minute 1 about the same overload event A. Retain both window observations under A and request one response. From minute 1, the only available duty engineer needs four minutes to shed permitted low-priority work and confirm relief; A needs that response completed by minute 7.

At minute 1, separate evidence also identifies integrity event B, whose qualified containment takes three minutes and must finish by minute 6. Each response needs the engineer throughout and has no qualified safe interruption; its duration includes recognition, the authorized decision, intervention and confirmation. A then B finishes at minutes 5 and 8; B then A finishes at minutes 4 and 8. Neither order protects both deadlines. The engineer holds the delegated incident authority and, under the agreed priority for preventing further corrupt writes, chooses B first; A's timely protection remains unavailable even though its relief can finish at minute 8. Keep B's evidence and response separate from A's grouped notifications. Use SYSE.38 for the active response and SYSE.40 to develop A's overload protection before a recurrence.

If B's next write is instead scheduled for minute 9 and containment before it remains sufficient, A then B fits both limits with the same engineer and actions. Check the shared assignment before relying on the response times of two individually feasible alerts.

For example, under the same constant-rate, 30-day, 99.9% assumptions as section 5, choosing 10% budget consumption in three days yields 0.10 × 720 / 72 = 1: a 0.1% bad-event fraction. A selected six-hour confirmation window tests whether the recent rate is also high. A sustained 0.2% bad fraction has burn rate 2; it may warrant planned reliability work through this rule while remaining below the fast rule's 14.4 threshold. The distinct values express distinct response needs. They are illustrative choices, not a reason to copy a three-day delay into a service whose harm becomes unacceptable within minutes.

Check the time available after detection. A correctly evaluated predicate may still be too late when collection, evaluation, delivery and mitigation together exceed the useful response interval. Shorten those delays, change the detection rule, or redesign the mitigation if it can no longer protect the result. A higher-sensitivity rule cannot compensate for an unavailable responder or a recovery procedure that takes longer than the remaining useful time.

Replay complete histories that can challenge the selected budget-risk rules: for example, a short spike, sustained or intermittent loss, slow degradation, recovery or telemetry outage. Compare the first firing time, clearing time, notifications and required action. Vary task volume where it affects the rule. At rapidly changing volume, p × T / w is no longer an exact statement about the fraction of the objective's event budget consumed; use actual counts under the selected objective-window convention and state any remaining forecast assumption. A time-window burn alert can still be a useful risk heuristic under that limitation.

Check that the implementation can express the selected interval. For example, the linked Cloud Monitoring built-in SLO alerting procedure limits its lookback compliance period to 24 hours. The three-day calculation above cannot be copied directly into that mechanism. Obtain an aggregation or another implementation that supports the intended interval, or select and exercise a different rule that preserves the needed slower-loss coverage. Shortening the window changes the decision rule even if the threshold label stays the same.

Keep direct high-consequence conditions alongside budget reasoning when they answer another question. An observed wrong-bank-account payment can require immediate containment regardless of the aggregate availability budget. A monitoring pipeline failure can require restoration of visibility without asserting that the application is down. Each such rule needs its own observation and response basis. Combining all of them into one undifferentiated service-health page loses the decision the recipient must make.

### SYSE.37:5 - Archetypal Grounding

This example illustrates how to decide whether to interrupt the duty engineer. A high-volume service has an agreed objective of 99.9% good events over 30 days. Under the response policy, call when the last hour has consumed at least 2% of the period’s budget and the average rate of loss in the last five minutes also reaches the chosen threshold. The team uses recent loss as a reason to inspect the current state. Accumulated loss remains in the budget account when the alert clears.

For one evaluation, a batch that depends on the service is due to start twelve minutes after the observation window closes. The service has to be restored and checked by then to protect that batch. Allow two minutes to collect and evaluate the records, one to deliver and acknowledge the alert and seven for the assigned engineer to check the current state, apply the authorized mitigation if needed and confirm its effect. These upper estimates leave two minutes to spare. Waiting five additional minutes for another report would put the batch at risk. For a loss that becomes intolerable a fixed time after onset, include the delay to the first qualifying window as well (§4.6).

For this illustration assume a constant 15,000 eligible events per hour, evenly distributed. Over 720 hours the budget is 10,800 bad events. Two percent of that budget is 216 failures. The one-hour burn-rate threshold is 0.02 × 720 / 1 = 14.4. Multiplying by the allowed bad fraction 0.001 gives 0.0144, or 1.44%. That rate means 216 failures in the hour and 18 among the 1,250 events in the last five minutes. At equality the eighteen are part of the 216. The agreed “at least” rule calls the engineer. Strict exceedance would give a different answer at equality.

| Constructed observation | Rule result and meaning |
| --- | --- |
| Both windows have a 2% bad-event fraction. | Burn rate is 20 in each window; this urgent condition fires. |
| The hour has 2% failures and the last five minutes have none, with complete observation. | The pair no longer calls for interruption. Retain the accumulated loss in the budget account. |
| The five-minute summary is missing. | Apply the telemetry-loss policy. Below 216 failures in the hour this pair stays silent. With 13,768 or more, it fires even without the summary. Only 13,750 attempts were earlier, so at least 18 failed in the last five minutes. Between these limits check what else is known about timing. |
| The metric accidentally includes another service's successful requests. | The rule no longer measures the agreed subject and must be repaired. |

For example, suppose the hour has exactly 216 failures. If 198 occurred in the first 55 minutes, 18 occurred in the last five and the rule calls the engineer. With 199 earlier, only 17 occurred recently and the rule does not call. With only the hourly total of 216, either outcome fits. An independent count for the earlier interval can therefore settle a decision that the hourly percentage alone leaves open. It must be available in time to help the responder.

**Example of a faster report causing a missed call.** Keep this service and the batch deadline. The windows we need both end at ten. Under the old schedule both counts were ready at 10:02. The five-minute count was always available when the hourly count arrived. Now only the hourly count comes earlier, at 10:01. It shows 216 failures. The latest five-minute report then available ends at 09:59 and shows 17. These are the only counts available at 10:01.

Can we use 17? Place all 17 failures in the four minutes the two short windows share. One more failure in the last minute brings the current count to 18. Move that one failure to the start of the hour and the current count stays at 17. Both histories give the same two reports at 10:01. Only the first calls for an interruption under this rule.

Try the first history. An evaluator that decides once on arrival of the hourly count using the latest short report misses the call. Suppose another evaluator waits for the matching count and finishes evaluating the rule by 10:02. It calls the engineer. Both could have given the same answers on every old delivery. With one minute for delivery and acknowledgement and seven for the response, the team can finish by 10:10. If the matching count were first available at 10:05, waiting would lose the guarantee. Work back from 10:12. Can the team obtain the matching count or reconstruct it from the first 55 minutes and finish evaluating the rule by 10:04? If the team cannot decide in time and both histories still fit, use the agreed response to missing observations (§4.3).

The table tests the rule. To rely on a timely response, check delivery and action under §4.4. The first authorized action is to inspect the affected task and current state. Even with eighteen recent failures, service might already have recovered. Use the mitigation if the problem is active and verify the result for the user. Account separately for slower loss and direct integrity failures.

Now consider a low-volume class with ten eligible attempts in an hour and one failure. Its observed bad fraction is 10%; against a 99.9% objective, the normalized burn rate is 100. This arithmetic does not show that the same high-volume paging strategy fits the case. A single high-consequence failed task may merit direct action; an ephemeral retriable failure may warrant a different, explicitly agreed response.

Synthetic probes can reveal some unavailable paths before a real user arrives, but their successful requests must not erase the real task's failed observation. If the rare task cannot be represented by the probe, that blind spot remains.

A deployment-path alert uses deployment-task observations; an address-application alert uses address-task observations. For a budget-risk rule, use the matching service objective. Ten successful deployments do not cancel an observed application defect, and unavailable build workers do not automatically spend the running application's error budget.

A notification can identify which loss needs what response, while absence of usable data and absence of an available responder remain visible failures of the arrangement.

### SYSE.37:6 - Bias-Annotation

Teams can tune thresholds to reduce page count while losing important failures, or insist that every fluctuation deserves interruption. Investigate the response value of alerts, not only their number. Recompute numerical examples using the service’s denominator and time basis.

### SYSE.37:7 - Conformance Checklist

- An operational rule identifies the relevant service-task loss or observation gap and a usable response. If that response is unavailable, identify the missing capability.
- Budget-risk logic uses the matching measured objective and eligible population.
- Any thresholds or windows used follow the selected loss and response basis.
- For missing or delayed observations, establish which decisions can still be made in time and what response the gap itself calls for. Check low traffic and unreachable thresholds.
- For operational use, check detection, notification and authorized action against the time when the response can still protect the user. Include concurrent calls on shared capacity. Supply the actual result of any commissioned exercise.
- Recovery and suppression do not hide remaining user harm or exhausted budget.
- Platform and application alerts do not exchange subjects or denominators.

### SYSE.37:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Copy 14.4 into every alert. | For a budget-risk rule, derive its threshold from the matching objective, window and response need. For other losses, choose a trigger that fits the loss and available response. |
| Treat no samples as no failures. | Detect the observation gap and apply its own response. |
| Reduce noise by adding unrelated successful traffic. | Preserve the task population and repair the response fit instead. |
| Declare a rule operational after a test email arrives. | Exercise the risk predicate, delivery and the action the recipient can take. |

### SYSE.37:9 - Consequences

Actionable alerting protects response time and practitioner attention. It requires maintained measurement, rule semantics and the capacity and authority to respond. A good arrangement can produce fewer interruptions while revealing more important blind spots; notification count alone cannot establish either improvement.

### SYSE.37:10 - Rationale

An alert connects evidence of a consequential condition to an available intervention. Burn-rate arithmetic is one way to establish urgency, not the whole connection. Subject fidelity, missing-data behavior and response availability determine whether that arithmetic can protect the user's task.

### SYSE.37:11 - SoTA-Echoing

For actionable reliability alerts, **adopt and adapt** the 2018 [SRE Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) comparison of detection, precision and reset behavior. Multiwindow rules, slower-loss coverage and low-traffic adaptations belong to this professional Method. Sections 4.2–4.6 derive selected rules and exercise their interaction with telemetry and response delays.

**Compare** the intended rule with [Cloud Monitoring burn-rate semantics](https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring/alerting-on-budget-burn-rate) when using that provider. Implementation names and default durations do not choose the service's loss tolerance. Additional rules cost maintenance and recipient attention; retain only distinctions that support a different needed action.

Reopen the arrangement when volume, objective, metric meaning, evaluation behavior or response capability changes. A correct burn calculation, a delivered notification and an effective mitigation are three separate results. Historical example thresholds do not establish any of them for a new service.

### SYSE.37:12 - Relations

Use SYSE.36 for the matching task measurement and, when the rule concerns budget risk, the agreed objective. SYSE.38 supplies diagnosis/restoration; SYSE.40 supplies capacity protection where overload is the problem. SYSE.35 uses its own exposure evidence and stop conditions. SYSE.25 can use recurring platform-alert evidence to select improvement, without relying on alert volume alone to establish user value.

### SYSE.37:End
