## MA.5 - Construct and Update an Operating Forecast

**Type:** Architectural

**Status:** Stable

### MA.5:0 - Use this when

Use this pattern when a coming workload, resource need or monetary consequence must be anticipated and a target or historical average cannot answer the question. Start with the quantity, dates and use the recipient has specified. Where the horizon is yours to choose, allow time for the action the forecast is intended to inform.

The pattern governs a conditional operating forecast. It returns the relevant demand, resource and monetary outlook, the assumptions that can change it and the conditions for updating it.

Use an adequate current forecast directly. Seek greater detail when the requested outlook or a decision that relies on it needs that detail.

### MA.5:1 - Problem frame

An operation needs to anticipate demand, material use, capacity and payment timing. Some inputs can be estimated from current orders; others depend on uncertain demand or intended actions. A future resource threshold can matter even when the central workload estimate fits current capacity.

A forecast expresses what is expected under stated conditions. A target expresses an ambition; an authorized resource amount expresses a decision. Their relationship is useful, but one cannot be substituted for another.

### MA.5:2 - Problem

A forecast built by extending last period's totals can conceal a changed mix, resource threshold or collection delay. A forecast negotiated as a target can conceal expected difficulty.

An elaborate model can still be unhelpful if its horizon is too short to act or its assumptions cannot be revised. Forecast the requested quantities under the relevant conditions, including uncertainty that could change their interpretation.

### MA.5:3 - Forces

The user needs a timely answer even when the future is uncertain. A single number is convenient, while a range or scenario can better preserve the condition that matters.

Actions taken in response to a forecast can change the outcome. Later evaluation must therefore retain the original conditions and the response rather than treating every numerical miss as the same forecasting failure.

### MA.5:4 - Solution

#### MA.5:4.1 - Choose the receiving use and horizon

Keep the forecast quantity, information cutoff, horizon and delivery date set by the recipient. For example, an update of the month-end outlook using orders known by Friday keeps that cutoff and month end. Where a choice is delegated, select dates that give the intended recipient time to prepare or act. Supplying the forecast on its agreed basis can complete the commission.

Recover the adequate existing account and forecast. Determine whether the missing answer concerns demand, resource conversion, money, timing or uncertainty. Request the detail needed to support that answer or its intended use.

#### MA.5:4.2 - Construct compatible demand inputs

Fix the output being forecast, the population, period and information cutoff. Orders requested for next month can exceed the quantity delivered and accepted in that month. For delivered units, include the due backlog, work that can be completed in time and the applicable acceptance conditions. Distinguish units, customers and transactions before combining them. MA.8 supplies the time and population account when several customer cohorts or product phases contribute.

Separate work already included from work still to be estimated. For requested deliveries, begin with booked work due in the period that is expected to remain due. Add requests still expected for that period, including additional orders from customers who have already booked. Check amendments and replacements against the bookings they change. If the supplied forecast already covers all requests, adding the booked quantity counts it twice. To forecast completed deliveries, follow both contributions through the feasible service arrangement for the same period.

Construct the missing component from evidence suited to it. Comparable history can supply a simple benchmark, such as the average further orders received after the same cutoff when demand conditions are stable. Compare like populations and horizons; a seasonal series needs a relevant seasonal comparison, and a changed offer or sales channel can defeat an old average. Judgment can incorporate information absent from that history, but name the changed condition and how it affects the quantity. A specialist forecast can be used directly when its population, cutoff, horizon and assumptions fit.

Begin with the simplest supported forecast that answers the receiving question. Compare added complexity against that benchmark on observations not used to fit or choose the model when predictive accuracy is the claimed gain. Obtain a forecasting method or specialist contribution where estimation requires it. A few teaching observations, an attractive fit or three labeled scenarios do not establish predictive calibration.

Keep observed facts, commitments, estimates and proposed actions distinguishable. State whether a precise statistical claim reports a mean, quantile or another defined quantity. A central planning scenario is not automatically an expected value. Where the evidence supports only a conditional scenario, preserve that qualification instead of presenting the scenario as an evidenced expectation.

#### MA.5:4.3 - Carry the outlook through work and monetary accounts

Derive attempts, setups, processing and resource demand from the forecast outputs and mix (MA.1). The mix can change demand at the same total output. Include work already due exactly once, even if the forecast already includes the bookings. Count each shared performance once and add competing loads before testing a common supply threshold (MA.2). At the forecast date, what is already booked, which changes are still open and what would the buyer know in time to make them?

For each response under consideration, find the provision ordered, the work delivered and the capacity paid for but left unused. The buyer must make the same booking wherever the buyer cannot yet tell the situations apart. For a guarantee, [keep one plan](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order) covering every possibility left at each decision. For an outlook, use the response supported by the evidence or show the consequences of each open decision. Price what the buyer commits to on each path. Check whether use adds to the reservation charge or reduces the unused balance billed separately.

**What can we still change by revising the order?** Compare the remaining payments if we keep it, change it or cancel it. Include the notice date, credits, fees and any replacement needed. A smaller quantity used can reduce the cost charged to jobs while leaving the whole payment due (MA.2 §4.4). Carry the difference into the forecast on the dates it actually affects.

For a workload or capacity threshold, the quantities can suffice. For a monetary outlook follow purchases, production, delivery, recognition and settlement separately (MA.4). Begin with the opening balances. Add receipts of materials to stock and subtract issues, allowing for losses and returns. Carry eligible unused materials at the applicable value. Add newly recognized obligations to opening payables, then deduct settlements and credits. Keep the due dates of outstanding amounts. Do the corresponding calculation for customer balances. Collection of an opening receivable adds cash without another sale. For a cash forecast, place each receipt and payment on its date under the conditions being considered. To estimate the expected amount collected by a date, count what has come in by then in each case and average those amounts using the probabilities in §4.4. Placing the whole receipt on the average collection date can give a different answer. Producing goods for later delivery can require paying for materials before recognizing a sale.

Carry each closing balance into the next period. Where decisions depend on what remains available, keep prior commitments against those balances visible. Reconcile any MA.3 assignment needed for a report without treating it as another payment.

Where provision falls short, forecast what can actually be delivered, what remains due and what the terms then require. An approved purchase may settle which response to expect if the buyer can still obtain it. When implementing a supply change, obtain the authority it requires. MA.6 separates a possible response, a request for authority and the arrangement in force.

#### MA.5:4.4 - Retain uncertainty that matters to the forecast or the response

Use a range, scenarios or a supported probabilistic model according to the question and available evidence. Keep jointly possible values together when their dependence matters to what you can forecast or do. For an expected block payment, weight the amounts by the probabilities of joint demand, supply and purchase conditions. Crossing a threshold at the mean load can give a different answer. For a payment due before demand becomes known, check the whole amount due then (§5.2 and MA-E4).

Vary uncertain inputs together as the evidence permits. Trace what changes in the requested quantity, the grounds for the forecast or a response still open to the recipient. A forecast need not specify every contingency to reveal a decisive capacity threshold. If a material input cannot be estimated adequately, state the conditional conclusion or identify the question the missing input leaves open.

Represent uncertainty in forecast revenue and receipts at the detail needed for their use. State which conclusions the available evidence supports.

#### MA.5:4.5 - Return the forecast and usable response conditions

Supply the quantities, timing and assumptions in a form the recipient can use. If a decision is at issue, identify the relevant condition, such as workload beyond usable capacity or a payment before available funding.

The forecast does not authorize that response. When a response is commissioned, use the responsible operating or financial decision method. When payment feasibility is the question, connect the selected flows to the payer’s resources at the relevant dates, including other obligations and only transfers that can reach it in time.

#### MA.5:4.6 - Update from changed conditions and learn from outcomes

Revise the affected assumptions when new evidence or an actual decision changes them. Preserve the earlier forecast at the level needed to explain the change or learn from it; do not overwrite its premises and then claim it predicted the result.

When comparing with actual outcomes, distinguish changed external conditions, estimation error, bias and actions taken in response. Action taken in response to a forecast can prevent the adverse outcome it describes and explain a numerical difference. This does not by itself prove the forecasting model was accurate. Compare the prediction with observations made under the forecast conditions. If the response changed them, compare separately any quantities it left unaffected. To assess the original prediction about an outcome the response changed, seek comparable occasions with the assumed response. State any limit that leaves the prediction untested.

Meet the agreed reporting dates. When the timing of later updates is open, use the pace of change and the lead time for the receiving action. A rolling window can help; refreshing unchanged detail on a calendar alone can consume effort without improving the result.

A target gap can initiate design work through MA.10. Preserve the outlook under the existing arrangement while constructing the proposed alternative's outlook from its changed offer, work and provision. The target is not a demand observation. If a design change affects both price and service behavior, revise both dependencies rather than changing only a cost assumption. MA.9 supplies a missing arrangement for participants to use and challenge the resulting expectations before commitments are made.

### MA.5:5 - Archetypal Grounding

#### MA.5:5.1 - Obtain the missing demand input

At the information cutoff, sixty booked units are due next month and are expected to remain due. In three comparable earlier months, customers requested another 35, 40 and 45 units for delivery in the respective month after the same cutoff. These requests came in addition to each month’s booked work. The historical units were delivered. Here the first question concerns the volume customers will request for next month.

Assume unchanged demand conditions and no relevant trend or seasonality for this example. Use the mean of the three earlier residuals, (35 + 40 + 45) / 3 = **40**, as the estimate for requests still to come. Added to the sixty booked units, it gives a **benchmark forecast of 100 units requested for delivery** next month. A forecast already covering all such requests includes the sixty. Three observations supply the mean but leave calibration open.

The account also considers two separate conditions. A channel interruption would remove twenty of the forty residual units, while a proposed campaign could bring twenty additional units beyond the benchmark. Neither changes the sixty booked units under the supplied premises. The interruption branch gives **80 units requested** and the campaign branch **120**. The campaign effect is additional to the normal residual population. These are alternative planning scenarios, not probabilities or effects to add simultaneously. In practice, obtain the channel and campaign evidence that makes their effects plausible. If the stable-demand premise fails and no replacement estimate is supported, retain conditional scenarios or obtain a better forecast.

A reader with adequate scenarios of requested deliveries can use them directly to calculate the resources needed to fulfil them. The next comparison shows how much can be delivered and accepted under each supply arrangement.

#### MA.5:5.2 - Convert and revise the supplied scenarios

For demands of 80, 100 and 120 units, the service calculates how much time it would take to fulfil every request. The scenarios carry no probability weights. One setup takes ten hours and each unit requires 0.25 qualified staff-hours. The base arrangement provides 38 usable hours for 120 currency units. A further five-hour block can be obtained for 80. In the following comparison the resources booked for the period are paid on day 1. Assume the hours fit the service windows, materials can be obtained in time and customers accept each conforming unit delivered by the cutoff.

| Workload scenario | Required staff-hours | Relevant supply condition |
| --- | ---: | --- |
| 80 units | 10 + 80 × 0.25 = **30** | Fits the supplied 38 hours. |
| 100 units | 10 + 100 × 0.25 = **35** | Fits the supplied 38 hours. |
| 120 units | 10 + 120 × 0.25 = **40** | The base hours can cover at most 112 units. Obtaining the five-hour block allows all 120 to be served on the stated terms. |

Materials cost 3 for each unit produced. The service recognizes sales of 10 per unit on customer acceptance. Suppose it knows the delivery quantity on day 1, buys just enough material then and collects on day 30. With requests for 100 units and all 100 accepted, sales and receipts are 1,000. Material and resource payments on day 1 are 300 and 120. If collection moves to next month, the same 1,000 of sales becomes a closing receivable. MA.4 carries it forward to collection. A funding decision uses the payer’s whole dated cash position.

At 120 requests, the base arrangement can deliver **112 units**, since (38 − 10) / 0.25 = 112. If the service uses all those hours and the 112 units are accepted, the stated purchasing and settlement terms give 336 for materials, 120 for base provision and 1,120 in sales and receipts. With the additional block obtained and all 120 units accepted, materials cost 360, resource payments total 200 and accepted sales bring 1,200 on day 30. Buying materials for all 120 while delivering 112 would still cost 360 for materials. If eight units of material remain unused, with no opening stock, losses or other movements and a carrying value of 3 each, the closing material balance is **24**. Establish separately whether the eight unfilled requests carry forward.

If twenty of the 100 units instead require 0.50 hour while eighty still require 0.25, demand becomes 10 + 20 × 0.50 + 80 × 0.25 = **40 hours**. Unchanged total volume therefore crosses the same supply threshold. To forecast the block payment, also establish who decides and when. If a block must be reserved in advance to guarantee service, it costs 80 even when demand is low. When the still-available block is bought after the signal, expected payment is 80 times the probability of purchase. If the rule requires buying one block whenever the qualifying demand crosses the threshold and in no other case, use the probability of that threshold event. These unweighted scenarios leave that probability open.

**When did we learn of the change?** Suppose the 100 ordinary requests fall to 96 before we order, and all 96 are made and accepted. Resource demand becomes **34 hours**, materials **288** and sales **960**. The base payment remains 120. Updating every amount by four percent would wrongly reduce that payment.

Now suppose we had to order materials for 100 in advance, payable on day 1. We can add to this order on day 1 but cannot reduce it. If we also booked the block without refund to cover the high case, the same 96 deliveries would leave day-1 payments of **300 + 120 + 80 = 500**. On the stock assumptions above, four units worth 12 remain in materials. With the 960 collected on day 30, cash grows by 460 from these flows. Under different terms we can cancel the block before day 1 for 20 payable on day 1. If we know in time that only 96 ordinary units are due, cancellation saves 60. Cancelling does nothing to the materials already bought. To rely on that saving, establish who may cancel and when the supplier needs notice.

If the team instead obtains extra capacity in response to the high scenario, the revised forecast includes that decision under the terms on which the capacity was obtained. Later outcomes are compared with the conditions of each forecast.

### MA.5:6 - Bias-Annotation

People may conceal an adverse outlook when reporting it threatens a target or future resources. Separate the meanings through MA.6 and inspect the incentives through MA.9 when needed.

A modeler can also mistake abundant historical data for stable future behavior. Changed product mix or supply terms can invalidate a precise extrapolation.

### MA.5:7 - Conformance Checklist

Does the forecast answer for the requested quantity, cutoff and horizon? If it informs a decision, will it reach the recipient in time? Check that the demand inputs refer to the right population without duplication, that the relevant resource or cash consequences follow under the assumed decisions, and that any uncertainty which could change the conclusion is visible. Identify what new evidence would warrant an update. If the order changes, use what the reader can establish about the date of notice and the terms then in force. Keep commitments that still bind and recalculate deliveries and the movements in stocks, bills and cash (§4.3).

For a forecast, distinguish the outcome calculated under stated demand from evidence of calibration, actual performance or the effect of a response.

### MA.5:8 - Common Anti-Patterns and How to Avoid Them

**Adding orders to a total-demand forecast.** Establish which population the forecast already includes before adding a residual.

**Scaling every cost with volume.** Preserve the supply thresholds and unchanged payments.

**Treating an adverse forecast as a failed promise.** Recover the outlook that was requested, its assumptions and any action taken in response.

**Improving the forecast by rewriting its history.** Retain the earlier premises needed for a valid comparison.

### MA.5:9 - Consequences

The user can prepare for a consequential range and revise the account when evidence changes. The forecast can expose a capacity or funding question early enough for action.

More uncertainty may remain visible than in a negotiated single number. The work also needs maintained assumptions; their detail should be justified by the receiving use.

### MA.5:10 - Architectural Rationale

The receiving question sets the forecast’s horizon. When the recipient must act on it, lead time also matters. Resource and monetary dependencies preserve consequences that total extrapolation can hide.

A simple forecast can suffice while its assumptions hold and it answers the question. Use scenarios to show how plausible changes affect the outlook or call for different responses. Before adding a more detailed predictive model, establish what it could improve in the forecast, its justification or a decision that relies on it, and whether the evidence and the gain warrant the extra work (§§4.1–4.2).

### MA.5:11 - SoTA-Echoing

The selected line uses Bogsnes's *Implementing Beyond Budgeting*, second edition (2016), printed pp.159–166: forecasts describe expected consequences, should be timely and actionable, and can use scenarios where a point number conceals uncertainty. The current [Beyond Budgeting principles][BB] retain a lean forecasting process distinct from targets and resource allocation.

This changes §§4.1–4.6 by tying horizon and detail to use and preserving responses when learning from outcomes. The pattern qualifies the source's strong external-versus-internal accuracy distinction: intervention changes what comparison is warranted; it does not prohibit evaluating a specified conditional forecast.

Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, third edition, develops the complementary construction: [chapter 6](https://otexts.com/fpp3/judgmental.html) relates judgment to available data and information, [§6.5](https://otexts.com/fpp3/scenarios.html) builds scenarios from drivers and their interactions, and [§5.8](https://otexts.com/fpp3/accuracy.html) separates fitting from accuracy on held-out observations. §§4.2–4.4 apply these distinctions to the accounting population and its resource consequences. The purpose separation in Beyond Budgeting does not itself supply a demand predictor.

Where provision changes in steps, compare the resources needed for the forecast mix with what each available arrangement can supply in time (§4.3). Under which circumstances would the buyer have to commit to more, and what payment would follow? Reopen the affected construction when the response horizon, demand basis, dependencies or relevant uncertainty changes. A forecast of payments also needs evidence of the response. Section 4.3 applies the distinction between early and later choices in MA.10 §4.2.1 to the buyer. A sound estimate of demand can coexist with a wrong payment forecast if it assumes a cancellation the buyer can no longer make.

### MA.5:12 - Relations

MA.1–MA.4 supply resource and account construction. MA.6 separates forecast, target and resource decisions; MA.7 explains differences; MA.8 supplies cohort or product assumptions. Those responsible for operating and financial decisions can use the forecast in their respective work.

### MA.5:End
