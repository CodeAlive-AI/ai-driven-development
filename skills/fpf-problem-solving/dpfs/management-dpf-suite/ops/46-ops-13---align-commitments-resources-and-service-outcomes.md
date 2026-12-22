## OPS.13 - Align Commitments, Resources, and Service Outcomes

> **Status:** Stable


### OPS.13:1 - Problem frame

**Use this when** a recipient needs a credible service promise, an existing commitment has become doubtful, or a resource change could alter what the operation can deliver. The question may concern test evidence by Friday, timely patient service, an incident response or accepted outputs from an assisted workflow.

Begin with the result the recipient needs and the promise being considered. Recover its scope and deadline, then test what work, resources and outside results it requires. For advice, a substantiated offer, revision or refusal can complete the commission. For a commitment, establish the terms agreed by the authorized parties or the particular condition that still prevents agreement. An existing commitment can be confirmed under the conditions already in force.

This pattern concerns service commitments within continuing operations. Capacity analysis supplies one input; the promise also depends on acceptance, protected conditions, dependencies and authority. If an individual job fits an already supported service arrangement, use the ordinary admission method. For a disputed engineering, clinical, staffing or safety result, use an applicable qualified determination or refer the remaining question to the responsible provider.

For example, consider which result a test service can promise. PumpWorks has four ready packages needing eight rig-hours and a six-hour window. Even extra rig access leaves questions about repeats, qualified cover and acceptance. A promise of test completion also has a narrower result than permission to release the controller into the field.

### OPS.13:2 - Problem

A target can become a promise in conversation without the parties deciding what is included or whether the operation can support it. Average capacity can hide a missed time window, an unavailable skill or a downstream acceptance delay.

The reverse failure treats any uncertainty as a reason to avoid a useful commitment. The operation needs a promise whose scope and conditions fit the evidence, together with a clear action if those conditions change.

### OPS.13:3 - Forces

| Force | Practical tension |
| --- | --- |
| recipient need and feasible service | The desired result can exceed the available work, resources or authority. |
| nominal capacity and usable windows | Enough total hours can coexist with an impossible sequence or conflicting assignments. |
| efficiency and recovery | Fully loading normal work can consume the reserve needed for an accepted adverse scenario. |
| stable promises and changing conditions | Resource loss or rework can require timely renegotiation while the existing obligation remains in force. |
| useful commitment and uncertainty | A bounded scenario can support a conditional plan; a probability target can be settled by a qualified bound. |

### OPS.13:4 - Solution

#### OPS.13:4.1 - Recover the service and the parties' current position

Identify the promising party, recipient, result and acceptance criteria, eligible demand, start and end events, period, service target and any agreed exceptions. Use the recipient's service boundary. Waiting that begins before an internal queue is visible can still matter to the promise.

Keep three statements distinguishable:

| Statement | Meaning and required basis |
| --- | --- |
| Forecast | An estimate of what may happen under stated demand, method and conditions, with uncertainty appropriate to the use. |
| Service objective | The level of service the relevant parties want the operation to achieve. |
| Commitment | An undertaking by identified parties, to an identified recipient, for a result under agreed conditions and authority. |

Recover outstanding commitments, including work already admitted and obligations to other recipients that a new plan would displace. A newly requested target does not silently replace them. When an existing promise is wider than the currently supportable result, keep the unresolved part explicit.

If the desired improvement or its comparison is still arbitrary, use [OPS.21](55-ops-21---choose-operating-aims-targets-and-comparisons.md) to construct a meaningful aim. An ambition can exceed the current expectation while exposing a worthwhile improvement question. Establish its actual service promise here only after the work, resources and parties support it.

Ask what acceptance requires. A completed test attempt, a passed test with applicable evidence, the customer's acceptance of that evidence and an authorized product release can occur at different times and under different authorities.

#### OPS.13:4.2 - Obtain the work, resource and dependency basis

Use the existing work account or trace the required work far enough to identify consequential dependencies and timing. Recover the remaining work on already admitted items, upstream readiness, actual resource windows, needed skills and configurations, setup, handover, recovery and downstream acceptance. Use OPS.10 when the capacity comparison needs development.

Check the resources' availability for the required time, assignment and use. For provider resources, establish what the offer or existing agreement makes available and which further decision or condition, if any, is required. A person already assigned elsewhere supplies no additional simultaneous capacity merely because their skill is suitable.

Use OPS.12 where the proposed arrangement changes human conditions. Use an applicable professional result for a disputed capability, protection or release claim, or obtain the specific answer still needed. A forecast can state an unresolved condition, while a commitment that depends on it needs either the result or an explicit agreement about that condition.

Reuse evidence that covers the demand, configuration and period in question. Before forecasting from past performance, check whether the records omit stalled items or describe a different mix of work. Use OPS.15 to recover the eligible requests and the events that count as fulfilment.

#### OPS.13:4.3 - Test the proposed promise at the required level

Start with a transparent load and time-window bound. If known work already exceeds usable resources before the deadline, report that bound. If the recipient needs a feasible route, compare a changed plan or resource arrangement. Where order matters, lay out a feasible sequence with the required resources available together.

Check which requests recipients have the right to make and which choices the provider retains. For a guarantee, check that the provider can respond in time to every combination of demand and capacity the terms allow. What will the provider know at the last moment it can still change its choice? For situations it cannot yet tell apart, find one choice that leaves a way to deliver in each. Count on a later adjustment only if the provider can learn which one to make and carry it out in time.

For example, the right to choose a shift can determine whether a provider can guarantee two inspections. If each branch can independently request either shift and the only inspector can perform just one inspection per shift, both branches can claim the same shift. If the provider can assign the shifts and both fit the deadline, booking one branch per shift covers the work.

Test the arrangement against relevant repeats, absences, bursts of arrivals and delays in acceptance. A common bound on the load can settle the capacity question when the provider has a way to handle any permitted load up to that bound. To rule out a guarantee for every request, it can suffice to find one permitted combination that no available arrangement can serve. For a percentage guarantee, check how many requests each arrangement could miss. To rule it out, show where **each** available way of responding can fall below the promised percentage or break another term. The combination that defeats one response may differ from the one that defeats another. Check that the events causing the shortfall can occur together. A high forecast alone leaves that question open.

For a promise to serve at least a given share on time, identify the eligible requests, periods and any groups with separate protection. For each, use OPS.15:4.5 to find the minimum number of timely completions. Subtract that number from the number due to find how many can miss the deadline.

Can the pooled figures settle a promise for each period? Check that the total covers the requests due in those periods and counts each miss by the applicable rule for that period. Compare the total number of misses with the allowance in each period. If all the misses would fit even in the period with the smallest allowance, every period met the target. When each request belongs to just one of those periods, a total above the sum of their allowances means at least one period fell short. Obtain the breakdown where the conclusion still turns on it or someone needs to know which period failed. Check protected groups against their own targets.

For example, suppose the promise covers at least 95% of the requests **each month**, with twenty due in each of two months. Each month can have one late request. With 39 on time out of 40, both months met the target wherever the one late request fell. With 38 on time, each month could have had 19, or one could have had 20 and the other 18. Both distributions give 95% overall. For the monthly promise, find out whether the two late requests fell in the same month.

Check whether an empty report reflects a period without eligible requests or a gap in observation. If there were no requests, use the agreed convention for that period. Without one the fraction is undefined. A duty to remain available can still apply. Check the provision for cover and, for a past shift, evidence of actual availability.

For a promised percentile of turnaround times in each month, use the agreed percentile definition and that month’s eligible times, including late or unfinished work as the terms specify. Pooling the months can change the result. For a probability promise use a bound or forecast for the relevant population under matching conditions. Check its assumptions, data coverage, dependence and consequences of errors. Obtain forecasting or statistical expertise when the available method cannot support the probability claim.

Carry each conclusion back to the proposed terms. A good overall proportion can hide a shortfall for a protected group. One permitted situation in which every available response falls short rules out a guarantee. To offer a guarantee, show how the provider can deliver throughout the promised range using what it will know at each decision. The parties decide which target and consequences to accept.

#### OPS.13:4.4 - Choose and agree a supported response

Consider the supported responses: keep the proposed promise, change its scope or time, change the resource arrangement, refuse the request or obtain a missing result. Compare consequential financial differences with OPS.14 when payment, displaced use or funding changes feasibility or preference.

**Which choices can we offer at the same time?** Start with the promises already in force. Suppose two customers can each choose one option independently. Write the first customer's options in rows and the second's in columns. If someone can wait or decline and that affects the work, include those possibilities too. Pick one way of preparing and responding to what you learn in time (C.39:4.3.4). Mark each cell where that plan covers both choices alongside the earlier promises. Two pairs of orders may each be feasible but call for different preparations before you can tell them apart. If the work is divided, check what each performer can know and do at the time (C.32.LCA:4.4).

Keep the rows the first customer can already claim, plus any others you propose to offer. If the first customer must have a choice, make sure enough rows remain to provide it. Read down each column. Which columns have a mark in **every** retained row? You can offer all of those options to the second customer because the same plan covers every intersection. Discard the plan for those rows if no column qualifies for a required choice or if any option already promised to the second customer is missing.

Try other rows and plans. Keep their tables separate. For more customers, check each new option against every combination the others can still choose. Recheck if the offer changes what you can learn or do.

If a combination fails, try changing the provision or the timing of confirmation. Dropping an option from a proposed offer removes an entire row or column. To exclude just one combination while keeping both options on display, say how one selection limits the other and who gets priority. Those terms make the choices dependent. Check that whoever chooses last will learn what is still available in time to choose.

If asked what the parties could agree, state the supported options and the grounds for recommending one. When making a commitment falls within your present assignment or standing duty and the authority is in force, state the selected result in the parties’ ordinary service terms. Include the conditions on which they rely, the relevant uncertainty and the observation that would require another decision. Make any requested recipient action explicit, such as timely provision of an input or acceptance by a specified date.

Apply the terms already in force to any change in an existing promise. If a proposed revision requires a new decision, obtain it from the authorized parties or report where it stands. Until an applicable revision takes effect, report the existing obligation and its current risk. An internal replan alone cannot discharge it.

A short confirmation in the existing service account can be sufficient. Add detail where the commitment's consequences require it, such as several recipients, contractual terms or a consequential uncertainty. Qualified legal or commercial work supplies those terms when needed.

#### OPS.13:4.5 - Observe early enough to act

Choose the observations and review point from how quickly the plan can become infeasible and how long recovery takes. Confirm resource decisions before they are needed. Follow readiness, actual progress, repeats, acceptance and protected conditions where a change would affect the promise.

Work back from when the remedy must take effect. Allow for execution to obtain the latest start, then for detection and communication. If a separate decision is required, include routing to its holder and the decision time. An already authorized response can start when its trigger and execution conditions hold. Use OPS.10.2 when resource windows or other work affect the remedy's timing. For a response intended to preserve the promise, the whole detection-to-remedy sequence must fit the remaining usable window. If no such response fits, use the early information to compare another remedy or a service revision. A percentage of reserve consumed can help direct attention; it supplies neither a delay probability nor the resources needed to respond.

Use this response timing to choose a periodic review, an event signal or both. A report of a consequential change can require action before a dashboard threshold is crossed. Where the current account supports continuation and no shared decision is needed, a status meeting need not interrupt the work. Preserve other purposes for meeting, such as learning or resolving an actual disagreement.

Compare the whole observation-and-response arrangement. For periodic review, count the reviews, the conditions that can be missed between them and the resulting latest response. For an event policy, obtain coverage, delivery and acknowledgement behavior, false or repeated notifications, reset behavior and the capacity needed to triage them. Include setup, maintenance and interruption of other work. In a recurring event service, a qualified multiwindow burn-rate policy can distinguish fast serious loss from slower deterioration; it needs a meaningful eligible-event population and service-specific parameters. A sparse discrete delivery may be better served by a direct readiness check. Retain the cheaper adequate policy, and reopen it when alert load or response availability defeats its timing.

When the basis changes, calculate the affected service consequence and inform the responsible parties in time for any remaining choice. If that window has closed, report the consequence and identify any remedy still available. Preserve what can still be performed under existing authority. Use observed delivery and acceptance to determine which promised results were fulfilled, and retain any remaining obligation. A changed forecast records the new outlook.

If you are about to release or reassign a resource, whose choice might that close? Arrange for the person or system making this decision to encounter the promise while there is still time to check it and change the assignment. Under the agreed terms, does a selection take effect when sent, when received or at some other point? Even if the time for choosing has passed, what requests could still be on their way? Could you honour them after the change? Check that the review and any remedy fit alongside the other work (C.44:4.3–4.4).

Later you may need to establish which options were available then, even if nobody intended to return to the question. Look for evidence of the reservations, rights and alternatives at that time (F.12:4).

### OPS.13:5 - Archetypal Grounding

#### OPS.13:5.1 - PumpWorks states what the rig plan supports

This constructed case concerns four ready packages requiring two consecutive rig-hours each, including normal setup. Rig access currently covers hours 0–6. Hours 6–8 are reserved for another use, and their owner can make a separate access decision that accounts for displacement.

The normal case has no repeat. In the adverse case, exactly one planned package needs one immediately available two-hour repeat and then passes; all other planned packages pass first time. The repeat need is known when its first attempt ends. Test permission and configuration are current. The stated schedules also require qualified coverage and any handover to fit within the available plan.

| Plan | Normal case | One-repeat case | Service consequence |
| --- | --- | --- | --- |
| Six hours; plan two packages and retain two hours for the repeat. | Two completions use four hours. | Two completions plus the repeat use six hours. | Two completions fit both stated cases. |
| Six hours; plan three packages with no reserve. | Three completions use six hours. | Three completions plus the repeat require eight hours. | The three-completion promise is unsupported for the stated adverse case. |
| Eight hours; plan three packages and retain two hours for the repeat. | Three completions use six hours. | Three completions plus the repeat use eight hours. | Three completions fit both cases if extra access and coverage are authorized. |
| Ten hours; plan four packages and retain two hours for the repeat. | Four completions use eight hours. | Four completions plus the repeat use ten hours. | This requires a further resource arrangement; it is not supplied by the two-hour extension. |

Reserve remains available for the repeat whenever it becomes necessary. Since all packages are ready, the repeat can follow its failed attempt without another dependency delay. A longer repeat, more than one repeat, later permission or lost access reopens these schedules.

OPS.12's staffing comparison requires qualified relief for an extension that would otherwise consume the original operator's protected recovery and incident coverage. The responsible parties must also settle the extension's payment and funding. These inputs determine whether the eight-hour alternative is available for commitment.

Suppose the test-service authority and customer accept the two-case basis, the three-package scope and the evidence required for a completed test package. Once the additional access, relief and other prerequisites are confirmed, they can agree the three-completion service under those stated conditions. Before confirmation, that result remains a proposal. If only the six-hour arrangement is available, the supported proposal covers two completions under the same two scenarios.

To quote a probability of delivery, the provider needs a forecast of repeats and the other events that can affect the deadline. The schedule establishes coverage of the two scenarios once access and staffing are confirmed. If the provider already promised four completions, that obligation remains in force until a revision takes effect under the agreed terms.

#### OPS.13:5.2 - A test promise and a field-release promise differ

Field release of candidate R42 requires applicable T9 test evidence, the result of safety question S19 and the authorized release decision. A test-service commitment can establish when the agreed test result should be available. Its acceptance criteria concern that test service.

If S19 is still unresolved or T9 evidence does not apply to the configuration proposed for release, the release practitioner lacks a result needed for the wider promise. The operating response is to state the dependency and seek the particular evidence, safety result or decision still needed. The test work can continue where its laboratory permission and other conditions allow it.

If an earlier commitment promised field release, agreeing a narrower test service does not close it. The recipient needs an explicit revision, refusal or unresolved release position from the parties authorized to make that decision.

#### OPS.13:5.3 - Hospital room capacity and staffing support different counts

In a constructed routine service, two rooms are each available for four hours. One qualified team is available for four hours and each planned visit uses thirty minutes of that team's time, including the required turnover work. The responsible clinical practitioners supply the eligible cases and the planning durations. Two visits are already committed.

Eight room-hours would appear to allow sixteen visits. The qualified-team bound allows eight in total and at most six additional visits under the normal assumptions. A supplied adverse scenario reserves one team-hour for an urgent case, leaving at most six routine visits in total and four additional visits. Suppose the permitted windows admit all six visits and protect a usable hour when the urgent response is due, without double-booking staff or support.

The coordinator can propose four additional routine visits under both stated cases, obtain another qualified arrangement, or offer later appointments with the affected recipients' agreement. A room booking alone cannot support the larger promise. The service decision preserves clinical priority and the team's protected conditions; a changed clinical need can reopen the plan.

#### OPS.13:5.4 - An assisted service promises a review result

An assisted production service can generate sixty drafts per day. Each accepted output requires its own review decision, and staffing supports six such decisions per day. In the recent matching work mix, those reviews yielded four to six accepted outputs. A recipient requests ten accepted outputs tomorrow. In this order all ten must be newly accepted tomorrow. The provider has no previously accepted outputs eligible for it.

Even the normal review bound excludes ten accepted outputs from that staffing arrangement. Increasing generation cannot resolve the deficit. The service provider can propose a later accepted-output target, obtain qualified acceptance capacity, or offer six review decisions if that narrower result is useful to the recipient. The recent four-to-six range describes those observations; it supplies no stated probability for tomorrow. For an order permitting existing stock, include eligible outputs actually available for it. A guaranteed promise requires enough stock and new acceptances to reach the recipient on time throughout the agreed conditions. A realizable favourable outcome can show possibility. An upper bound below the requested quantity can exclude delivery even when tomorrow's exact output is unknown.

If the recipient accepts the review service, the parties specify what a completed review includes and how rejected or revised drafts continue. They preserve the original accepted-output request as refused, revised or unresolved rather than counting review completion as acceptance.

#### OPS.13:5.5 - A review must leave time for the response

An accepted report is due at hour fourteen. Once its validated input is available, analysis needs three uninterrupted hours and release needs one more. Under this service agreement release of the conforming report completes acceptance, and all required checks fit in that hour. These operations and their resources are available in that order until fourteen. The latest usable input is therefore hour ten.

At hour seven, an input failure occurs. A supplied recovery method needs two hours after authorization; its qualified performer and resources are available immediately. Authorization must occur by eight if recovery is to supply the input by ten. The next routine review at nine is too late: even immediate authorization then gives input at eleven, leaving analysis until fourteen and requiring release from fourteen to fifteen, outside its available window.

Instead, suppose detection takes at most fifteen minutes and conveying the result and deciding together take another fifteen. Recovery can start by 7.5, finish by 9.5, and be followed by analysis until 12.5 and release until 13.5. The response preserves half an hour before the deadline under these stated bounds. The signal needs to reach whoever can authorize recovery.

Now change one fact: the recovery resource cannot start before ten. Recovery could supply input at twelve, but the three-hour analysis would already overrun its availability until fourteen; release would require a further hour. Sixteen is only the arithmetic end if those windows were extended, not a supported delivery time. Faster notification alone cannot restore the promise. Obtain a different workable remedy or an agreed service revision. The earlier calculation remains valid only with its earlier availability premise.



#### OPS.13:5.6 - Compare the cost of obtaining a usable warning

Keep :5.5's report, hour-14 deadline, two-hour recovery and four hours after input recovery. Consider ten daily repetitions with the same qualified resource windows. In this bounded planning comparison, an input failure is persistent until repaired and can arise only between 7 and 7.5. One readiness inspection completed at 7.5 finds it; communication and authorization then take at most fifteen minutes. Recovery starts by 7.75 and the report finishes by 13.75. This periodic policy is sufficient for these supplied conditions; detecting every failure as quickly as an event mechanism could is unnecessary for this promise.

Each inspection costs three staff-minutes, or thirty over ten days. A capable alternative uses the service's existing event mechanism, checked to cover these failures and deliver an actionable warning within five minutes, with acknowledgement and escalation. Its adaptation takes 120 staff-minutes once, with qualified preparation time available before the ten-day service window; health/coverage checks take two per day. The supplied comparison trace also contains three nonactionable or repeated notifications per day after the policy's normal grouping/reset handling, at four minutes each to triage. In that trace, the notifications are separated and the true-incident decision maker remains available. Its additional observation burden is therefore 120 + 10 × (2 + 12) = 260 minutes. The same true-incident decision and recovery work is required under both policies and is counted in their resource plans, not treated as a saving. Retain periodic inspection for this sparse service.

Now the same service undertakes twelve independently checked reports per day with staggered windows. Qualified analysis, recovery and release resources have been supplied for that population; verify that supply before relying on the increased volume. Manual inspection still needs three minutes per report: 36 per day. A qualified shared event arrangement retains the five-minute delivery bound, combined two-minute daily health check and the stated twelve-minute triage burden across that population. Over ten days, 360 observation minutes compare with 260, including the event policy's setup. With thirty observation minutes per day the event policy fits. Check that alerts still leave time for triage, authorization and recovery at this volume. A burn-rate policy is a serious further option only if the promised service and its eligible-event volume support a loss-rate objective. A failed discrete report must not disappear in a favorable aggregate.

Test the changed condition that defeats this choice. Suppose the agreed operating conditions allow these events together in one response to a failure at hour 7.5. Delivery takes the full five minutes, three spurious alerts ahead of the true one consume twelve minutes, and communication and decision take the full fifteen minutes. That attainable response takes 32 minutes. For a failure at 7.5, a 32-minute response reaches authorization at hour 8 plus two minutes, too late for the original remedy. A response taking 3 + 12 + 10 = 25 minutes meets the cutoff. The queued policy therefore loses the guarantee. The operating owner needs an effective priority/triage arrangement, additional cover, a direct check covering failures through hour 7.5 with a decision by eight or another service decision. Verify the actual response queue and affected report, retain unrelated reports whose basis still holds, and use the existing promise-revision authority if no workable response remains.

### OPS.13:6 - Bias-Annotation

Urgency and commercial pressure can make a desired date feel like an established promise. Check what the parties have agreed, using the agreement already in force or confirming the result and conditions with them when needed.

Resource counts also favor what is easy to see: rooms, machines or generated drafts. Follow the binding skill, acceptance and time conditions before describing the service as feasible. Preserve the interests of recipients whose existing work would be displaced.

### OPS.13:7 - Conformance Checklist

| Check | Evidence sufficient for the declared use |
| --- | --- |
| The service has a recoverable meaning. | Parties, recipient, eligible demand, accepted result, time basis, level and conditions are clear. |
| Existing obligations remain visible. | Affected commitments and the authority to revise them can be identified. |
| Capacity is usable for this service. | Resources, capability, windows, sequence, dependencies and protected conditions support the plan. |
| Uncertainty matches the claim. | A guarantee has a workable response for the permitted demand using information and authority available in time. A percentage promise identifies the periods and groups it covers. For past service, check whether the records settle each result or a breakdown is still needed. A probability claim has a suitable bound or forecast. |
| The result answers the commission. | Advice identifies the supported terms or the uncertainty that prevents a recommendation. A decision to accept, refuse or revise a promise identifies the applicable authority and the terms in force. |
| Change can be handled in time. | The observation and response times support the proposed remedy, or the result identifies a missed window and the remaining choices. |

### OPS.13:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Working repair |
| --- | --- |
| Treat past performance or a forecast as a promise. | Identify what the recipient needs, test whether the provider can deliver it and check which terms the authorized parties have accepted. |
| Add nominal hours while the required skill is unavailable. | Use the time in which all required resources and conditions obtain together. |
| Count reserve twice, as both normal work capacity and protection against repeats. | Show the sequence and load for the actual normal and adverse cases. |
| Treat a planning update as release from an existing promise. | Apply the terms of revision, use or obtain any required decision, and retain outstanding obligations. |
| Count a narrower result as the promised outcome. | Keep test, customer acceptance, review decision and field release distinct wherever the service depends on them. |

### OPS.13:9 - Consequences

The responsible parties can make a useful promise with explicit grounds, or offer a concrete alternative that the recipient can decide. Capacity, protected human conditions and acceptance become parts of one service choice.

The supported promise may be narrower, later or more expensive than the requested target. Some uncertainty can remain even after a sound decision. Timely observation and agreed responses make that uncertainty manageable without presenting the forecast as certainty.

### OPS.13:10 - Rationale

A resource calculation answers what work can fit under its assumptions. A commitment also establishes who undertakes what for whom. Connecting these claims preserves both the practical scheduling evidence and the parties' decision.

Starting with a simple bound prevents needless forecasting when the plan is already impossible. Adding scenario or statistical depth only for the required claim preserves an affordable first result while allowing stronger assurance where the consequence needs it.

### OPS.13:11 - SoTA-Echoing

The practice question is how to make service commitments under uncertain demand and constrained resources. A workable comparison combines explicit work and time boundaries, a forecast appropriate to the claim, and a service decision by the responsible parties. Compared with a plan based on average utilization or an unqualified target, it exposes the answer-changing deficits shown by PumpWorks and the hospital case.

[The Kanban Guide 2025.5](https://kanbanguides.org/the-kanban-guide/2025.5/) describes a service-level expectation through elapsed time and probability, informed by the relevant cycle-time history. Section 4.3 adopts that explicit forecast shape when a probabilistic claim is needed. It also asks whether the observed population and operating conditions fit the new promise. The guide's workflow forecast does not itself provide resource authority or customer agreement.

The [SRE Workbook's service-objective guidance](https://sre.google/workbook/implementing-slos/) (2018) starts from user-relevant service behavior and distinguishes the intended indicator from how it is measured. Sections 4.1 and 4.2 adapt that distinction to the promised result, eligibility and acceptance evidence. This is a useful alternative to a resource-only account, while a software-service indicator remains insufficient for a clinical or engineering acceptance decision.

Steve Tendon, *The Book of TameFlow* (2022), printed pp. 215-220 and 259-269, connects reserve consumption, progress and management attention. Adopt its use of changing conditions to focus intervention, including information that arrives before a formal alarm. Section 4.5 adds the time and resource construction that tests whether a response can preserve the promise and exposes the need for another remedy or a revised agreement. The book's heuristic conversion from a duration fraction to a delivery probability (p. 212), and its use of mean flow time as the 50th-percentile cutoff (p. 220), do not establish those probabilities. A probabilistic promise needs grounds covering the promised probability, which can include a sufficient bound. An alarm needs a workable response. Retain periodic meetings where they perform another needed function. Reconsider the observation policy when detection, authority, remedy duration or resource availability changes.

The [SRE Workbook's alerting comparison](https://sre.google/workbook/alerting-on-slos/), chapter 5, supplies a capable alternative: choose for detection, precision, recall and reset behavior, using several windows/burn rates when the service signal supports them. It also exposes low-traffic and response-time limits. Sections 4.5 and 5.6 adapt that whole-choice reasoning to a discrete promise and count the work of handling notifications and the capacity available for response. They retain cheaper periodic inspection when it is adequate.

[Visser, Agatz and Spliet, *Managing Concurrent Interactions in Online Time Slot Booking Systems for Attended Home Delivery* (2024)](https://doi.org/10.1287/trsc.2022.0445) study conflicts between simultaneous offers and ways to update and validate delivery slots. In §4.4, ask when a slot becomes binding. A provider who can still decline a booking at confirmation has a different task from one who has already promised each customer a free choice among displayed slots.

For a small known job set, a feasible sequence and explicit adverse case can answer the commitment question at lower effort than a stochastic model. PumpWorks uses that branch. A changed demand distribution, recurring service-level claim or consequential tail risk can justify the stronger forecasting work. Reopen the basis when work mix, windows, resources, acceptance or the promised result changes.

### OPS.13:12 - Relations

OPS.5 guides admission under an existing service arrangement, and OPS.7 guides decisions about aging work and commitments that need attention. Use OPS.10 to qualify capacity, OPS.12 to compare human consequences and OPS.14 to compare operating and financial alternatives relevant to the promise.

OPS.15 helps construct an account whose event population and time basis support the service claim. OPS.18 guides the operating response to quality and reliability evidence. OPS.17 helps select or refresh the operating method when its assumptions no longer support the service.

FPF A.10 governs the fit between evidence and the claim relied on. C.16 supports the exact measure and uncertainty where those matter, while A.11.OP limits additional analysis to what can change the decision or supply required assurance or recovery.

### OPS.13:End
