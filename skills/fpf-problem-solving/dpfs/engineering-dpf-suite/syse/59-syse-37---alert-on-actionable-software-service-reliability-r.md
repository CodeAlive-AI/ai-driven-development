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

What loss could intervention still prevent? When could the response still protect the user’s task? Work back from those times, checking whether completion exactly at a limit counts. Allow for mitigation and confirmation, any necessary diagnosis and decision, delivery and acknowledgement of the alert, evaluation and collection of the observations. Account for work that can overlap and for competing calls on the same responder. The time left tells you how long the system can wait for evidence of the loss. If the response already takes too long, change the means of protection before tuning the alert. Use the observations and response authorized for this service. For a budget-risk alert, recover the applicable objective and policy.

Choose an interrupting notification, ordinary work item or observation-only signal according to that response need. Identify the agent assigned to respond, how it receives the notification and which action it can take within its authority. Where a device carries out a fixed response, identify the mechanism and the condition that triggers it. If nobody can receive or perform the response, return that missing capability instead of declaring the alert operational.

#### SYSE.37:4.2 - Derive a budget-risk rule on the right basis

For an event-ratio SLO below 100%, let s be the agreed good-event target and e the observed bad-event fraction for the same eligible population. The normalized burn rate is e / (1 - s). Its meaning depends on the quality and coverage of those observations.

Use the agreed fraction p of the period’s error budget that warrants action. To propose one, try losses at the rates and times the service must handle (§4.6). Allow for losses already incurred and those still possible before the response takes effect (§4.1, SYSE.36 §4.6). Compare earlier and later triggers for missed protection and unnecessary calls. If no fraction for this window suffices, change the rule or the response. Take a window with n eligible events within a period with N eligible events, n > 0. For the rate use the unrounded budget (1 − s) × N. The window contributes e × n failures. Dividing gives the fraction consumed in that window: the normalized burn rate times n/N. To detect a fraction p, compare the burn rate with p × N/n. Equivalently, compare the failure count with p × (1 − s) × N. State whether equality triggers action. Before rounding rates for display, take the first whole count at or above the threshold if equality counts, strictly above it otherwise. If that count is impossible, go up to the next attainable count, if any. No count can exceed n. With the budget and threshold fixed, every higher count also triggers this comparison. Check the closest attainable count on each side where one exists and equality where attainable. For a rule using several windows, check their counts together (§4.3). If N is still unknown, distinguish a forecast from a measured share.

To act on the [last whole failure allowed](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy), compare the period count with the integer allowance instead. That allowance can already be exhausted before the rate calculation shows full consumption.

At a constant event rate, a window of duration w within a period of duration T has n/N = w/T, so the threshold is p × T/w. At other rates a fixed time-based threshold can still warn of risk but can call for a different response from a rule based on actual consumption (§5).

Where useful, pair a longer window measuring accumulated loss with a shorter one testing recent loss. A threshold crossed in the shorter window can indicate that losses are continuing. How much could have changed since the events it counts? If the response depends on the present state, allow time to check it or select an action justified by the recent loss alone. Before adding a slower rule, replay losses spread over time (§4.6). Would the present rules miss or delay a needed response, even if a burst would call for the same action? More windows increase the work of evaluation and notification.

A maximum possible burn rate can be below a proposed threshold for a loose objective. Check that the rule can fire for the failures it is intended to detect. For an objective of 100%, s = 1, so e / (1 - s) is undefined; use a different qualified alerting rule.

#### SYSE.37:4.3 - Qualify low-traffic and missing-data behavior

Examine ordinary quiet periods and rare task classes. One failure among a few attempts can produce a large ratio without demonstrating a sustained high-volume incident. Its practical significance still depends on the consequence of that one failure.

Choose a response fitted to that use: a direct failure alert, a longer justified observation, qualified synthetic probes or an agreed objective change may be appropriate. Do not dilute real user failures with successful artificial requests or unrelated services to reduce the reported failure rate.

Distinguish a quiet period with no eligible events, a stale series and missing outcomes. For a known population, use the bounds in SYSE.36:4.6 to test the threshold. If the rule calls for both a long and a short window to cross their thresholds, compare them on the same possible histories as of that evaluation. If the reports admit no history, investigate the inconsistency. Otherwise a known shortfall in either window rules out the alert. Even if each threshold could be met, can both be met together? If no remaining history permits both, rule out the alert. Meeting both thresholds in every remaining history establishes it. Keep the agreed treatment of equality (§4.2). Use the agreed response to a gap when the evidence leaves the answer open. Address loss of observation in its own right even when the service decision is settled. Check that this response can be delivered and exercise it when the outcome is needed or an exercise is due.

When the short window ends with the long one, a failure in the short window counts in both. If a summary is missing, check what can be recovered from the same population. With complete counts for the long window and its earlier portion, subtract both the earlier failures and the earlier eligible attempts. The two differences give the recent counts. Check that the recent count of attempts is positive before taking the ratio. Use them only if the intervals partition the same events without gaps or double counting. If you know how many attempts were recent but only have a total for failures, allow at most one failed outcome per earlier attempt. Any excess failures must be recent. Conversely, recent failures cannot exceed the total or the number of recent attempts. Compare these bounds with the short-window threshold.

#### SYSE.37:4.4 - Exercise evaluation, delivery and action

To assess a proposed rule, check its logic against the conditions in which it must trigger or clear. To establish the behavior of a deployed rule, determine how its implementation evaluates actual inputs, subject labels, thresholds and timing. For a ratio, check its numerator and denominator. For a windowed rule, establish how the configured lookback and evaluation times correspond to the intended decision window.

Use representative records or controlled exercises to distinguish failure, recovery, brief variation and missing observations where they change the required response. For a complete response, follow the relevant observations through evaluation, delivery, interpretation and authorized action on a common time basis. When several alerts can call on the same responder, check the work that must finish together or before different deadlines.

For the agent or mechanism assigned to respond (§4.1), include the subject, affected use, evidence and first qualified response. Derive which observations call for action and which do not, including the boundary cases in §4.2. To establish operational performance, trace detection, delivery and action from the available evidence. Exercise what remains uncertain where the result can settle it, and carry out any required exercise. In a notification trial, verify delivery through the route in service and any required acknowledgement without falsely declaring a production incident. Receiving a test message confirms that delivery. In a detection trial compare the implementation’s responses with those derived for the rule.

**When the delivery schedule changes, which observations will the rule actually combine?** Keep the time each observation describes and when it became usable. Look for an order of arrival the old system excluded. Try values that would change the decision between those arrival orders. For a count, start just short of the trigger. Move a loss into the part covered only by the later window, keeping the other reports consistent. Compare the decision from the latest available reports with the one from reports about the same interval end. Try the reverse change too. Replay that order through the evaluator, including any later correction. Inspect which notification reached the responder while action was still useful. Replaying a finished chart can hide the very difference that matters (B.1.5.RS §4.3).

#### SYSE.37:4.5 - Improve from actual response

After use, follow a missed or unnecessary intervention from the user’s task through the observations, evaluation, notification and response. Where did events diverge from the design? Repair lost observations at their source. If timely observations led to a late alert, replay the rule against the same events with the actual delays. If the responder acted in time and the loss continued, revisit how the action was expected to protect the task. If no qualified responder was available, arrange another responder or a different intervention. Check for noise, stale firing and missed events after the change.

Return the rule, its intended response, the grounds for reliance and any limits through the existing service configuration and operating account. For a commissioned exercise, include its actual outcome. SYSE.38 supplies diagnosis/restoration when an event is active. For an actual user-task failure, establish recovery from the task result. Acknowledgement or suppression alone does not establish it.

#### SYSE.37:4.6 - Choose rules with useful detection and reset behavior

Construct the rule from the response deadline, then test its behavior over time. An instantaneous error threshold notices a brief burst quickly but can interrupt people for effects that have already ended. A long-window average can detect accumulated loss while continuing to fire long after recovery. Requiring one threshold continuously for a long duration can miss a damaging intermittent failure whose gaps repeatedly reset the timer. Compare these alternatives against histories that represent the loss you need to catch, rather than selecting the query shape first.

A longer-window and shorter-window pair can select a particular combination of accumulated and recent loss. Use logical AND within that pair. If one pair cannot cover both rapid and slower losses in time, try separate pairs. Check whether either should trigger the same response or each needs a different one. Arrange delivery accordingly. A slow response can be an ordinary work item instead of a second page.

When two rules fire, determine whether the same intervention would resolve both conditions. Combine the calls only if that intervention covers both. Keep the evidence for each. For distinct interventions check [whether they can be completed together](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) before relying on either response time.

Apply [§4.1](59-syse-37---alert-on-actionable-software-service-reliability-r.md#syse3741---choose-the-loss-and-the-needed-response) to the complete rule. When the deadline runs from the onset of harm, include the wait for the first qualifying window. Which [correction can take effect in time](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43415---control-between-plan-updates-multirate-layers-and-internal-feedback)?

Replay histories that vary the duration and spacing of failures, task volume, recovery and loss of observations. Compare when the rule fires and clears, which calls are delivered and when the response takes effect. Does a change in traffic separate the warning about the rate from the decision about the budget (§4.2)?

Check whether the implementation supports the intended intervals. If it does not, supply the missing aggregation or design and exercise another rule for the same loss. Shortening the window changes which histories trigger a response.

Keep a separate rule when a single event calls for protection regardless of the error budget. Loss of observation may call for restoring visibility while the application state is still unknown. For each distinct intervention, determine what would warrant it and who or what can perform it.

### SYSE.37:5 - Archetypal Grounding

This example illustrates how to decide whether to interrupt the duty engineer. A high-volume service has an agreed objective of 99.9% good events over 30 days. Under the response policy, call when the last hour has consumed at least 2% of the period’s budget and the average rate of loss in the last five minutes also reaches the chosen threshold. The team uses recent loss as a reason to inspect the current state. Accumulated loss remains in the budget account when the alert clears.

For one evaluation, a batch that depends on the service is due to start twelve minutes after the observation window closes. The service has to be restored and checked by then to protect that batch. Allow two minutes to collect and evaluate the records, one to deliver and acknowledge the alert and seven for the assigned engineer to check the current state, apply the authorized mitigation if needed and confirm its effect. These upper estimates leave two minutes to spare. Waiting five additional minutes for another report would put the batch at risk. For a loss that becomes intolerable a fixed time after onset, include the delay to the first qualifying window as well (§4.6).

For this illustration assume a constant 15,000 eligible events per hour, evenly distributed. Over 720 hours the budget is 10,800 bad events. Two percent of that budget is 216 failures. The one-hour burn-rate threshold is 0.02 × 720 / 1 = 14.4. Multiplying by the allowed bad fraction 0.001 gives 0.0144, or 1.44%. Apply 1.44% separately to the 15,000 events in the hour and the 1,250 events in the last five minutes. The thresholds are 216 and 18 failures respectively. Suppose both counts are exactly at threshold. The eighteen are part of the 216. The agreed “at least” rule calls the engineer. Strict exceedance would give a different answer at equality.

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

Keep the 10,800-failure budget but move traffic from other hours into this one. With 30,000 attempts, the same 216 failures still consume 2% of the budget. The failure fraction is now 0.72% and the burn rate is 7.2. A fixed threshold of 14.4 misses that consumption.

Back at the original constant rate, choosing 10% budget consumption in three days yields 0.10 × 720 / 72 = 1: a 0.1% bad-event fraction. A selected six-hour confirmation window tests whether the recent rate is also high. A sustained 0.2% bad fraction has burn rate 2; it may warrant planned reliability work through this rule while remaining below the fast rule's 14.4 threshold. The distinct values express distinct response needs. They are illustrative choices, not a reason to copy a three-day delay into a service whose harm becomes unacceptable within minutes. The Cloud Monitoring built-in SLO alerting procedure limits its lookback compliance period to 24 hours. The three-day calculation above cannot be copied directly into that mechanism.

**Can the engineer act on both calls?** In a separate exercise, the fast rule notifies at minute 0 and a slower rule at minute 1 about the same overload event A. Both rules call for the same relief by minute 7. Keep both window observations and request that action once. The duty engineer first becomes available at minute 1 and needs four minutes to shed permitted low-priority work and confirm relief; A needs that response completed by minute 7.

At minute 1, a payment to the wrong account reveals integrity event B, whose qualified containment takes three minutes and must finish by minute 6. Each response needs the engineer throughout and has no qualified safe interruption; its duration includes recognition, the authorized decision, intervention and confirmation. A then B finishes at minutes 5 and 8; B then A finishes at minutes 4 and 8. Neither order protects both deadlines. The engineer holds the delegated incident authority and, under the agreed priority for preventing further corrupt writes, chooses B first. With no second responder, A's timely protection remains unavailable even though its relief can finish at minute 8. Keep B's evidence and response separate from A's grouped notifications. Use SYSE.38 for the active response and SYSE.40 to develop A's overload protection before a recurrence.

If B's next write is instead scheduled for minute 9 and containment before it remains sufficient, A then B fits both limits with the same engineer and actions. Check the shared assignment before relying on the response times of two individually feasible alerts.

Now consider a low-volume class with ten eligible attempts in an hour and one failure. Its observed bad fraction is 10%; against a 99.9% objective, the normalized burn rate is 100. This arithmetic does not show that the same high-volume paging strategy fits the case. A single high-consequence failed task may merit direct action; an ephemeral retriable failure may warrant a different, explicitly agreed response.

For a period with 150 attempts and a 99% objective the unrounded budget is 1.5. A single failure consumes two thirds of it but leaves no room for another failure. A rule that waits for full consumption would act only after the service had missed its objective.

Synthetic probes can reveal some unavailable paths before a real user arrives, but their successful requests must not erase the real task's failed observation. If the rare task cannot be represented by the probe, that blind spot remains.

A deployment-path alert uses deployment-task observations; an address-application alert uses address-task observations. For a budget-risk rule, use the matching service objective. Ten successful deployments do not cancel an observed application defect, and unavailable build workers do not automatically spend the running application's error budget.

A notification can identify which loss needs what response, while absence of usable data and absence of an available responder remain visible failures of the arrangement.

### SYSE.37:6 - Bias-Annotation

Teams can tune thresholds to reduce page count while losing important failures, or insist that every fluctuation deserves interruption. Investigate the response value of alerts, not only their number. For a budget alert, derive the trigger from the loss the service can afford and the response time available. Establish that the window’s share of eligible events equals its share of the period before using a time ratio to infer consumption (§4.2).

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
| Treat no samples as no failures. | Check for eligible work independently of the missing samples. Distinguish no eligible work from loss of observation and apply the agreed response to any gap. |
| Reduce noise by adding unrelated successful traffic. | Keep the task population fixed. Replay the losses. Which need an interruption, which can wait and which can one action cover together (§§4.1, 4.6)? |
| Declare a rule operational after a test email arrives. | Which losses call for action, and what should trigger each response? When could it still help? Allow time for the responder to recognise the need and act. When must the system detect the loss and send the alert or trigger the device (§4.1)? Check the record of detection, delivery and action. Run required exercises. Exercise uncertain steps where the result could settle the question (§4.4). |

### SYSE.37:9 - Consequences

Actionable alerting protects response time and practitioner attention. It requires maintained measurement, rule semantics and the capacity and authority to respond. A good arrangement can produce fewer interruptions while revealing more important blind spots; notification count alone cannot establish either improvement.

### SYSE.37:10 - Rationale

An alert connects evidence of a consequential condition to an available intervention. Burn-rate arithmetic is one way to establish urgency, not the whole connection. Subject fidelity, missing-data behavior and response availability determine whether that arithmetic can protect the user's task.

### SYSE.37:11 - SoTA-Echoing

For actionable reliability alerts, **adopt and adapt** the 2018 [SRE Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) comparison of detection, precision and reset behavior. Multiwindow rules, slower-loss coverage and low-traffic adaptations belong to this professional Method. Sections 4.2–4.6 derive selected rules and exercise their interaction with telemetry and response delays.

**Compare** the intended rule with [Cloud Monitoring burn-rate semantics](https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring/alerting-on-budget-burn-rate) when using that provider. Implementation names and default durations do not choose the service's loss tolerance. Additional rules cost maintenance and recipient attention. Replay the same losses without each optional rule (§4.6). Keep distinctions needed to detect the loss, choose the response or act in time. Preserve the evidence required for each condition.

Reopen the arrangement when volume, objective, metric meaning, evaluation behavior or response capability changes. A correct burn calculation, a delivered notification and an effective mitigation are three separate results. Historical example thresholds do not establish any of them for a new service.

### SYSE.37:12 - Relations

Use SYSE.36 for the matching task measurement and, when the rule concerns budget risk, the agreed objective. SYSE.38 supplies diagnosis/restoration; SYSE.40 supplies capacity protection where overload is the problem. SYSE.35 uses its own exposure evidence and stop conditions. SYSE.25 can use recurring platform-alert evidence to select improvement, without relying on alert volume alone to establish user value.

### SYSE.37:End
