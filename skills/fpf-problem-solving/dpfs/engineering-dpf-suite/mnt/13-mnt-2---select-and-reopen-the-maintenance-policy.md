## MNT.2 - Select and Reopen the Maintenance Policy

> **Type:** Method
> **Status:** Stable

### MNT.2:1 - Problem frame

Use this pattern when a recurring maintenance task, inspection interval or proposed technology needs a reason to be retained or changed. A calendar says “replace every year,” but the planner cannot explain which failure this prevents or why a different task would be worse.

Choose a reusable maintenance policy for the identified functioning and failure situation. Here a policy states which task applies and under what condition it is performed. The first result can be a justified decision to retain the current policy. A one-off response to today's condition belongs in [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md); a fleet-wide support and work decision belongs in MNT.13.

### MNT.2:2 - Problem

Task frequency and technical sophistication are poor substitutes for policy reasoning. An age-based replacement may remove a wear-related failure, do little for a largely age-independent fault or introduce a new installation fault. A sensor may observe degradation without leaving enough time to obtain a part and act.

A policy therefore needs a credible connection between failure behaviour, what the task can change, the consequence of waiting and the practical burden of intervention.

### MNT.2:3 - Forces

Prevention can avoid an expensive failure but consume useful component life and introduce disturbance. Frequent inspection can shorten detection delay while consuming access and interpretation effort. Keeping stock shortens response time but ties up resources and can leave obsolete parts. Hidden protective functions create a different trade-off from failures that operation immediately notices. Compare these consequences within the maintained use; do not reduce every value to downtime alone.

### MNT.2:4 - Solution

Start from the required function and a failure account sufficient to distinguish policy alternatives. Identify the loss of function, credible mechanisms and consequences. When one policy covers several mechanisms, check each mechanism that could justify a different task. Retain uncertainty where it matters rather than inventing a lifetime distribution from sparse events.

If the choice is open, construct plausible alternatives. For an assignment to assess one prescribed policy, check the point at issue. To assess whether it will preserve service, follow its actions through the possible failures (§4.1). Check a plan against the actions the policy prescribes. To establish compliance in operation, compare those prescriptions with what was actually done. Compare other policies when the decision calls for a recommendation, a better choice or a conclusion about which alternatives can work. Use the table to compare when each task family can work and what can defeat it.

| Task family | What can make it useful | What can defeat it |
| --- | --- | --- |
| Corrective or deliberate run-to-failure | Failure is detectable and its consequence, recovery demand and collateral effects are acceptable for the use. | A hidden protection loss, unacceptable exposure or unavailable recovery capability makes waiting untenable. |
| Age- or usage-based action | Failure behaviour and restoration effectiveness support acting before a relevant age or usage condition. | The chosen measure of age or use is a weak predictor, or replacement repeatedly introduces faults. |
| Condition-based action | An observable condition changes early enough to support a useful response. | The relevant failure is not detected, the alarm is unreliable, or response lead time exceeds the usable warning. |
| Failure-finding | A task reveals loss of a function that normal operation does not expose. | The test misses the relevant failure or creates unacceptable exposure without adequate controls. |
| Opportunity-based combination | Shared access or downtime makes coordinated tasks worthwhile. | Bundling consumes useful life, creates interference or overcommits the outage. |

For each credible alternative, explain what performing the task changes. Include imperfect repair, task-induced defects and residual failure modes when material. If no acceptable maintenance action addresses a serious failure, return the specific redesign, redundancy or changed-use question to engineering or operation. Adding inspections that cannot reveal or alter the failure is not a substitute.

For prevention on warning, allow for missed readings, time to an informative observation, interpretation, support, access and intervention. Establish bounds for this duty and detection threshold. A later signal may still help recovery.

Compare alternatives over similar operating horizons. Trace who would experience a loss of service, exposure, disturbance or environmental effects and who would supply labour and material. Establish with those affected, where possible, how they value the differences and the uncertainty. State which trade-offs have been accepted and by whom. Existing evidence may settle the choice. For optional inquiry, weigh the value of resolving a material uncertainty against acquisition, interpretation, delay and displaced work.

State the chosen policy in actionable terms. Name the applicable population or configuration, task, trigger or interval basis, relevant support assumptions, response to an out-of-scope condition and the evidence or changed use that would reopen it. Where an operative requirement fixes a task, preserve its current force. A separate merits appraisal may support a request to the authorized rule holder; it does not authorize unilateral relaxation.

For a guarantee across installations, ask whether the chosen rule can be followed with the observations, authority and support available by each decision time. Which alarms can coincide? For each possible combination, find the work that could serve several installations together and the work that would compete for the same time or provider ([MNT.15 §4](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md#mnt154---solution)). A common operating limit can settle the policy question across a family before any member has failed.

#### MNT.2:4.1 - Turn a task family into a usable policy

Use an adequate existing task and trigger directly. When they are unsettled, follow a possible loss of function back to the last occasion for an effective response. Look for something the team can observe before it must commit, such as a change in condition, accumulated use or an access opportunity. Try a rule on that basis, including histories in which the same indication occurs without the loss. If there is no timely indication, compare prevention without warning and recovery where permitted. Specify what observation, age, usage or opportunity starts the response, when that information becomes available, what action follows and what functioning is expected afterwards. A condition-based candidate includes its observation schedule and response; a scheduled replacement includes what happens if failure occurs first.

Apply each candidate to the same supported failure and operating account. Follow the relevant histories from functioning through degradation, discovery and response to the resulting state. Include a failure before the planned task and the condition after imperfect repair where those branches matter. Use [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md)'s failure account and [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md)'s condition account; obtain an applicable equipment-specific model when projection needs further transition or task-effect evidence. If a consequence needed for the comparison cannot be supported, return that missing contribution rather than assign the desired effect to the task.

Derive the consequences of those histories over a common horizon. Count functioning obtained, losses before detection or restoration, repeated task demand and support constraints. Weight possible histories only where the probability basis supports it; otherwise compare the supported bounds or scenarios. For each policy, check compliance with applicable rules and commitments. When comparing burdens, show which consequences exceed established limits and which those affected judge unacceptable, with the grounds for each. Use [FPF C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) with the resulting alternatives and comparison basis to select a policy, retain several alternatives or return the unsettled choice.

For a condition-based candidate, place detection and response on one time basis. Let `W` be a supported lower bound on the warning from the proposed detectable condition to unacceptable functioning under the intended duty. Let `I` bound the wait to the first informative observation under permitted losses and `L` bound the elapsed time for subsequent interpretation, support, access and intervention, including the selected uncertainty allowance. Timing is assured across those histories if `I + L < W`. Equality also suffices if completion at the boundary still prevents the loss. When the bounds fail this test, compare the wait and subsequent response with the warning on the [same admissible history](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt252---construct-a-condition-response-timing-candidate). One history that finishes late defeats the timing guarantee for this policy. To rule out a timely response even once, exclude it on every admissible history. To rule out a guarantee under the stated terms, show for each permitted policy that a late or missed response is possible or that the policy fails another binding condition. Different histories can defeat different policies. Derive elapsed `L` from the sequence of tasks and the work that can overlap through [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and MNT.7. Establish the measurement and support conditions anew if you change the sampling interval, the detectable trigger or the preparation. For example, with periodic observations spaced by `h`, at most `m` consecutive misses and immediate recognition at any successful observation after onset, the wait is at most `(m+1)h`. For strict completion try `h < (W−L)/(m+1)` when `W > L`, and check that the proposed schedule still supports those bounds. A timing fit still needs adequate detection and an effective response.

For a hidden protective function, follow possible exposure through missed detection to restoration or effective substitute protection. Compare the consequences of a demand during that interval and the exposure the test itself creates. Use the test’s coverage and the relevant failure and demand model. Normal production alone can leave the protective function untested. See the [choice of task in §5](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt25---archetypal-grounding).

##### MNT.2:4.1.1 - Build and improve a predictive maintenance option

Use this branch to develop a maintenance policy whose response depends on a forecast or other conditional estimate. An adequate existing estimate and decision rule can be used directly. A competent practitioner's condition assessment can supply the estimate; fitting a statistical model is one possible means.

Start with the decisions the estimate should improve. Determine the available interventions and windows, what continued operation may lose, and what an earlier intervention consumes or disrupts. Connect observations available at the decision time to an estimate of the relevant failure or functioning, then to an intervention rule. This makes the forecast useful through the action it permits and the functioning that action can obtain.

Apply each candidate rule to the supported histories described above. Compare the resulting functioning and burden, including early interventions, missed failures and delays. Examine which differences between estimates change the chosen response. A smaller prediction error that leaves every consequential action unchanged may add little maintenance value; an error near an action boundary can reverse the choice. Check what service the users would still get against what they need. Check separately whether the response complies with the operating rules and commitments (§4.1).

**How accurate does this estimate have to be?** When the aim is to minimize expected cost, compare responses on the same horizon. Include support, failure before intervention and what happens afterwards. For a short calculation, divide the possible service histories into a finite list of cases. Count each history in just one case. If the chances of those cases change with the response, calculate each expected cost with its own probabilities and compare the totals. With the same chances under both responses, compare costs within each case. For each case of positive probability, subtract the mean cost of keeping the current response from the mean cost of changing it, both for that case. If you group failures by time interval, use the distribution of failure times within each interval under each response to find those means. The chances of failure in the interval can agree while one response delays the failures within it. Include any histories with no failure. Weight each difference by the probability of that case and add. This gives the difference in expected cost because each history counts once. A negative sum favours changing. Keep any duty to respond even to a possibility given zero weight. With more than two cases, bound the sum over all distributions consistent with the joint probability constraints. If a limiting value would be a tie, check whether any allowed distribution attains it. For fixed differences and linear constraints on the probabilities, this is a pair of linear optimization problems. Compare both bounds with zero, including the possibility of a tie.

For two mutually exclusive outcomes covering all possibilities, with fixed cost differences `d₁` and `d₀`, let `p` be the probability of the first. The difference is `d₀ + p(d₁ − d₀)`. If the differences are equal, the ranking is independent of the estimate. Otherwise the responses tie at `p = d₀/(d₀ − d₁)` if that value is possible. Compare the possible estimates with that point, even if the point itself is unattainable. Estimates on opposite sides favour different responses. For a nonempty closed set of estimates, compare the smallest and largest. The difference at any intermediate value lies between those two results. When the weighted cost difference is zero, both responses cost the same in expectation. With more options, check which are actually cheapest. An error matters for this criterion through the extra cost of the action chosen under it. Include the burden of obtaining the estimate itself when comparing policies ([§5.3](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt253---obtain-a-useful-response-from-a-conditional-estimate)).

Construct a better response where an obtainable support change makes it possible. Use [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) to establish how the needed part, provider and preparation can be obtained, and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) to construct a feasible window and service arrangement. Bring the required lead times, commitments and burdens back into the candidate. Advance preparation can shorten the delay between warning and intervention. A different window can make a previously unusable warning actionable. Compare this complete arrangement with the current one, including preparation and recurring support. Recalculate the response rule when those returned conditions change. Recheck when the provider must be committed, even if the intervention can wait ([§5.3](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt253---obtain-a-useful-response-from-a-conditional-estimate)).

When the forecasting or response rule itself needs development, use FPF C.40:4.7. Supply the permitted variations, the observations each variant may use, its feasible interventions and the maintenance consequences by which its use will be judged. Use the consequences to identify estimate errors that change a useful action, then vary the relevant assessment, trigger or response rule. Compare those revisions through the maintenance consequences of their selected actions. Return the forecasting or assessment rule together with its response rule and support conditions. A small comparison of expert assessments or rules can suffice.

If model fitting is useful, one implementation tunes the prognostic model using a loss derived from the interventions selected by a chosen policy. Keep that policy's windows and consequences with the fitted model. Such tuning can improve maintenance decisions while worsening a prediction score; any required probability calibration claim still needs its own support. Use [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) for a supported failure and task-effect account, including lifetimes censored by replacement. Keep consequences estimated through that account distinct from outcomes observed in maintenance.

Select a feasible change when the current observations, applicable model or reasoned expert estimate make its expected benefit worth its complete burden under the relevant uncertainty. Use ranges, scenarios or a qualitative comparison when they are sufficient. Return the assessment or proposed rule at the scope commissioned, with the assumptions whose change could reverse the choice. For an implementation decision, establish the authority, preparation and intervention the selected arrangement requires. A reasonable estimate can justify acting before the improvement is observed. Seek additional evidence for this decision when its attainable contribution warrants the burden. An agreed trial can also be a deliverable in its own right.

#### MNT.2:4.2 - Compare recurring age-replacement costs when that model fits

Suppose replacement restores the component to an as-new state, successive lifetimes `X` are independent with the same distribution, intervention duration is negligible, expected cycle duration is positive and finite, and costs cover the relevant consequences. For replacement at age `a` or earlier failure, derive the two possible endings from the lifetime model, counting a failure at age `a` as corrective:

- the cycle's operating duration is `min(X,a)`;
- corrective cost `Cc` applies when `X <= a`, and planned cost `Cp` otherwise.

Over many cycles divide total cost by total operating time. Dividing both by the number of cycles gives a ratio of cycle averages. Under the assumptions above those averages approach the expected cost and duration per cycle, so the long-run cost per operating-time unit is

`g(a) = [Cc * P(X <= a) + Cp * P(X > a)] / E[min(X,a)]`.

Compare feasible ages, including continued operation to failure where admissible. To find one age that minimizes the rate on a finite list, suppose expected cycle durations are positive and finite, costs are fixed and nonnegative and the model gives a finite list of possible failure ages. Sort the feasible replacement ages into groups according to which failure ages fall at or before them. Within a group the numerator stays fixed and waiting longer never shortens a cycle. Compare the rates at the latest age of each group. If you need all ties, check the other ages in the winning groups too. With continuously adjustable ages, a group may have no last age. A rate approached just before a possible failure need not be attainable, since failure at that very age counts as corrective. This calculation includes how often replacement recurs. Use another model when downtime, imperfect restoration, changing duty or coupled components invalidate these assumptions; a finite service horizon also needs its own end condition. See [Arts and colleagues, §2.2.1](https://orbilu.uni.lu/bitstream/10993/61558/1/1-s2.0-S0377221724005241-main.pdf) for the renewal-reward basis and its limits. [Section 5.1](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt251---construct-an-age-rule-from-a-failure-model) shows how the preferred age can change under the same lifetime model.

### MNT.2:5 - Archetypal Grounding

For PS17, the constructed condition history supports a bearing-related deterioration concern. For this configuration and duty, suppose the existing failure and response evidence also covers the task’s detection, warning and response requirements. The team can retain the condition-informed policy in that range. The reading on PS17 can trigger that policy here. Extending it to other installations requires grounds for the conditions on which it relies there. The present recommendation still depends on whether the needed support and access are available; an alarm alone does not establish that replacement can fit the next outage.

Consider instead a cheap, accessible indicator lamp whose failure is obvious and has no protection role. If its loss and replacement demand are acceptable, deliberate run-to-failure can be a sound policy. Scheduling repeated intrusive replacement needs an additional gain to justify its burden.

The same choice is unsuitable for an otherwise unobserved protective trip function. Normal production can continue while that function has failed. A suitable failure-finding task addresses that detection problem; an operator's observation that “the line still runs” does not. The applicable specialist basis determines the test and interval. Return to the [policy comparison](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt24---solution) when the function or its visibility changes.

In the 48-pump fleet example, the operating exposures differ, and policy selection is not randomized. Four failures versus six do not by themselves justify replacing the policy. Retain the current policy when its existing failure-and-response basis remains adequate; address the known spare-support deficiency on its own existing evidence. Failure to prove a better rival does not establish that the current policy is adequate.

#### MNT.2:5.1 - Construct an age rule from a failure model

In a separate constructed comparison, a replaceable component lasts 6 or 10 operating-time units, each with probability one half. Replacements meet the assumptions in MNT.2:4.2. The three available candidates are replacement at age 4, at age 8, or at failure. All are admissible for this use. Planned replacement costs 2 units and corrective replacement costs 10, including the case's failure consequences.

At age 4 every cycle ends with planned replacement: cost per operating-time unit is `2/4 = 0.5`. At age 8, half the cycles fail at 6 and half reach planned replacement at 8: expected cost is `0.5*10 + 0.5*2 = 6`, expected duration is `0.5*6 + 0.5*8 = 7`, and the rate is `6/7`, approximately 0.857. At failure the rate is `10/[0.5*6 + 0.5*10] = 1.25`. Age 4 is preferred among these three candidates on the declared cost criterion; this comparison has not searched all possible ages.

Now change only corrective cost to 3. The rates become `0.5`, `2.5/7`, approximately 0.357, and `3/8 = 0.375`. Age 8 becomes preferred. The failure model and task family remain unchanged; the consequence change reopens the interval choice. Use [§4.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt242---compare-recurring-age-replacement-costs-when-that-model-fits) only while the cycle assumptions hold.

#### MNT.2:5.2 - Construct a condition-response timing candidate

A maintenance planner must set an observation interval that leaves time to intervene. In this example at least 8 hours elapse between the first detectable condition and unacceptable functioning. Assume the first scheduled reading after onset reveals the condition and starts the response. Once started, the response takes at most 5 hours including its allowance. With observations every 4 hours, suppose one possible history combines a 4-hour wait, a 5-hour response and only 8 hours of warning. The response finishes an hour late. With observations every 2 hours, even the upper bound `2 + 5 = 7` hours falls within the warning throughout the stated range. The planner can compare more frequent observation with shortening the response.

Keeping the four-hour schedule can also be justified under different operating conditions. Suppose the only possible pairs of wait and response are (4, 4) and (3, 5) hours. If completing at eight hours prevents the loss, both pairs meet the requirement, although the separate maxima still sum to 9. Conversely, if the two-hour policy can incur a 6.5-hour response after a full 2-hour wait with only 8 hours of warning, that history defeats its earlier guarantee. A revised upper estimate of 6.5 hours alone leaves that question open. [Reconsider sampling, support or another permitted policy](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt241---turn-a-task-family-into-a-usable-policy) using the histories the equipment and service arrangement admit. The applicable operating permission still governs use.

#### MNT.2:5.3 - Obtain a useful response from a conditional estimate

Consider a constructed ten-day service horizon. The current arrangement replaces a component on day 5; obtaining a compatible spare and an agreed access window permits replacement on day 1. Suppose untreated failure is on day 2 with conditional probability `p`, and otherwise after day 10. For this comparison, replacement prevents that failure for the remaining horizon. Both options meet the other binding requirements. All distinguishing costs are included: day-5 replacement costs 20 if the component survives, while failure before it costs 100 in total. Day-1 replacement costs 20 plus 10 for advance support and early intervention.

The expected cost of the current arrangement is `100p + 20(1-p) = 20 + 80p`. The prepared early response costs 30. The difference for changing is `10 − 80p`, zero at `p = 0.125`. Below that point the extra 10 costs more than the expected saving. Suppose the estimate reaches the planner before the commitment to prepare the spare. A condition estimate `p = 0.20` therefore favours the new arrangement, with expected costs of 36 for the current arrangement and 30 for the early response. Even a supported range `0.15 <= p <= 0.25` leaves the current arrangement at 32–40. Use MNT.5 to establish the spare’s readiness and MNT.7 to obtain the access window. Together those conditions make the day-1 response available. The selected move is to arrange that support and replace on day 1, without requiring another experiment merely because the benefit is still an estimate. An adequate expert condition estimate can supply this input.

To examine improvement of the estimating rule, take two equally common condition groups with probabilities 0.10 and 0.20 in the comparison model. Both forecasting variants use information available before the choice; their development and use costs are equal here. Apply the same decision rule to each forecast. Given that variant’s probability estimate, choose the available response with the lower expected cost.

| Forecasting variant | Estimates for the two groups | Mean absolute probability error | Responses under the common rule | Mean cost under the comparison model |
| --- | --- | --- | --- | --- |
| A | 0.11; 0.12 | 0.045 | Day 5; day 5 | `(28 + 36) / 2 = 32` |
| B | 0.02; 0.18 | 0.050 | Day 5; day 1 | `(28 + 30) / 2 = 29` |

B has the larger prediction error. With B’s estimates, the common rule selects the more useful response in the second group. Comparing the consequences therefore favours B for this use; it does not establish B as the better probability model for other uses. The probabilities supplying this examination are stipulated model inputs, not information assumed available during a real intervention.

If the added cost of the early arrangement rises from 10 to 25, its total becomes 45. At `p = 0.20`, the day-5 arrangement's 36 now wins. [Reopen the response and forecast comparison](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt2411---build-and-improve-a-predictive-maintenance-option) with that changed support cost, or construct another obtainable arrangement. Under the changed costs, the common rule selects day 5 in both groups with either forecast. Both forecasting variants now lead to a mean cost of 32, while replacing on day 1 would cost 45 in either group. These costs are calculated for the stated service conditions.

### MNT.2:6 - Bias-Annotation

Breakdowns are conspicuous; unnecessary preventive work and failures introduced by maintenance can disappear into ordinary cost codes. Include those consequences in a comparison. A vendor's technology categories can also favour its own sensor or software offering over a simpler adequate task.

### MNT.2:7 - Conformance Checklist

Does the policy address a stated functioning loss and credible failure behaviour? Can the selected task detect, prevent, mitigate or restore the relevant failure in time? Are consequence, support and task-induced effects considered where they distinguish the alternatives? Is the chosen applicability and trigger usable by the intended practitioner?

Keeping the current arrangement can settle a choice. Weigh optional trials, modelling and optimization against what their answers could establish. Carry out any separately agreed test.

If the engineer was asked to design a rule, can the recipient see which triggers, actions and limits the engineer selected and why they cover the commissioned use? A correct response to a trigger supplied by someone else can finish an order to apply the rule.

### MNT.2:8 - Common Anti-Patterns and How to Avoid Them

“Predictive is better than preventive” ranks technology without the failure and response conditions. Compare what each arrangement can change. “We have always replaced annually” conceals the interval's basis; recover that basis and reopen only the unsupported choice.

A protective function that has never been demanded can appear failure-free. Examine how its failed state would be detected before choosing run-to-failure.

### MNT.2:9 - Consequences

The chosen task has an explicit maintenance contribution and a useful reopen condition. Some existing work can be retained; some unnecessary work can stop through the applicable decision. Where no task provides an acceptable answer, the Method makes the engineering or operating problem visible instead of disguising it as a maintenance backlog.

### MNT.2:10 - Architectural Rationale

A reusable policy differs from a current intervention choice: one establishes when a task generally applies, while the other resolves a present case. Keeping them related but separate permits a valid policy to coexist with an exceptional current response.

The task alternatives remain plural because failure visibility, mechanism, consequence and support differ. A single escalating technology sequence would discard legitimate corrective and failure-finding policies.

### MNT.2:11 - SoTA-Echoing

For the question “Which task is worth performing for this failure?”, this pattern adapts the applicable/effective task reasoning of NASA's historical 2008 RCM guide and the mechanism-plus-decision-model line discussed by Arts and colleagues in 2025. It rejects a technology ladder as the policy rule: the comparison table and complete-response reasoning preserve corrective, hidden-function and support-limited cases that the ladder obscures. More demanding models remain useful when their decision gain warrants their effort. Neither source supplies a universal interval or permission rule. Reopen when failure behaviour, warning time, restoration effectiveness or the operating consequence changes. See the [RCM task discussion](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf) and [maintenance optimization account](https://orbilu.uni.lu/bitstream/10993/61558/1/1-s2.0-S0377221724005241-main.pdf).

For improving forecasts through the decisions they induce, [Xie, Abdin and Fang (2025), §§2–5](https://arxiv.org/html/2506.19698v1) supply one ML realization: fine-tune a prognostic model against maintenance consequences under a selected policy and given windows. Their numerical results come from NASA C-MAPSS FD001 simulations. Superiority in field use needs evidence from that use. The extension to changing obtainable support in MNT.2:4.1.1 combines MNT.5 and MNT.7 with this pattern's policy construction; it is not a result established by that study. FPF C.40:4.7 supplies the general Method of developing a way by what its use produces.

### MNT.2:12 - Relations

[MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) supplies failure evidence and [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) supplies condition interpretation. [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) qualify response feasibility; [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) selects the present intervention. [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) uses policy consequences across a fleet and [MNT.14](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md) compares Method changes. [FPF C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) supports comparison, and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) governs a disputed evidence demand or requirement appraisal.

### MNT.2:End
