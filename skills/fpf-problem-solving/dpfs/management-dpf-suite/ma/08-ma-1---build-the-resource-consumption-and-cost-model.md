## MA.1 - Build the Resource-Consumption and Cost Model

**Type:** Architectural

**Status:** Stable

### MA.1:0 - Use this when

Use this pattern when a cost report cannot explain what a proposed order, changed method or different workload would require. A quote below reported average cost, a claimed labor saving or a sudden rise in unit cost can expose this difficulty. Start by identifying the resource dependency that the existing account leaves unanswered.

The pattern governs a model relating work outputs to resource consumption and monetary amounts for a stated use. Its useful result is enough of that model to explain the relevant quantities, capacity conditions and money. The operating decision can then use [OPS.14][OPS] to compare options.

If an existing model supplies adequate quantities and conditions, use it.

### MA.1:1 - Problem frame

A service can use a machine, qualified staff, consumables and a supplier's processing service to deliver one accepted result. Each resource has a different relationship to the work. The machine is occupied during setup and processing; staff may supervise only part of that time; consumables may be used on unsuccessful attempts as well as accepted units. A supplier may charge for an attempt, a completed batch or a reserved block.

The money follows further relationships. Stock consumed today may have been paid for last month. Salaried capacity may be available within unchanged pay. Another machine block may require a payment before the customer pays. An internal unit-cost report may also assign a share of the building and management costs. These amounts can all be meaningful while answering different questions.

Management accounting needs an explanation connecting those facts. The relevant boundary follows the work, resource behavior and receiving use; it need not coincide with the chart of accounts or an organizational department.

### MA.1:2 - Problem

A monetary total compresses the relations needed to explain a change. Multiplying average cost by a proposed quantity can miss available capacity, a setup, failed attempts or a supply threshold. It can also turn an allocation into an apparent payment consequence.

A model can cost more to construct and maintain than its additional detail contributes to the receiving use. Its apparent precision can also exceed what the underlying observations support. The working problem is to recover the dependencies that can change this answer and stop at a justified level of detail.

### MA.1:3 - Forces

Consumption, available capability and payment are connected but need different evidence. A credible processing-time estimate may come from a source that cannot establish the supplier’s charging terms or the payment date. Bringing these facts together is useful even when each is already recorded elsewhere.

Grouping resources makes an account usable. It loses value when the group hides a capability requirement, a different response to demand or a payment threshold. More detailed observation can reduce a consequential uncertainty, but detailed tracking itself consumes resources and can encourage people to optimize what is easiest to count.

### MA.1:4 - Solution

*What work would deliver the result? What does it consume, when and in which units? Which demand can we bound, and which would we have to measure? What can we use from existing provision? When would we have to obtain more? Which payments would change, which costs are we assigning and which differences matter to the decision?*

#### MA.1:4.1 - Begin with the missing explanation

State the work being considered, the relevant result and the period over which the model must answer. Use the recipient’s question to examine the existing account. Recover their judgement where the use or an assumption is still open. Identify any dependency the account cannot presently explain: the resources required for another order, the effect of a changed batch size, the cost of unused provision or some other concrete dependency.

Choose the evidence by the conclusion needed. To rule out a proposed order, check whether even the least work needed on a common resource exceeds its usable supply. The obstacle can also differ from one way of serving the order to another. In that case show what excludes each way. A lower bound on use within a required window can exclude a route if it exceeds the usable supply there (§5.1).

To establish feasibility, find an authorized way to serve the order throughout the promised conditions. If the route can be chosen later, establish who can tell which permitted route to use and still finish the work in time. For a resource whose only remaining limit is a quantity within a given window, an upper bound on the chosen plan's demand no greater than the usable quantity settles that constraint. Where timing within the window matters, obtain the schedule as well.

For actual consumption, use an adequate direct observation or establish which route was taken where it affects the amount. For a reusable product-cost account, cover the routes and variation its users need. A ledger category identifies recorded money. The method, units and conditions of the work explain its resource use.

#### MA.1:4.2 - Recover outputs and resource dependencies

Identify the accepted outputs and the intermediate results that materially consume resources. Recover setups, attempts, rework, inspection and handling where their resource demands differ. Which event consumes the resource? Which earns acceptance? Which incurs a charge, and when is payment due? Relate the counts, including unsuccessful attempts. The charge can change while the work stays the same (§5.3).

**What drives consumption?** Start at the output whose cost matters. For completed work, follow its record back to the people, materials and services used. For a first order, trace the proposed operations with the provider, including what would have to be set up, repeated or checked. Then follow one of those resources forward. Which other outputs use it? At what point does another output call for another issue of material, a fresh preparation or another visit? For example, compare two orders with the same output but different numbers of batches, attempts or visits. Compare the operations and supply terms to see which change called for the extra event. Use records and the performers’ accounts where its occurrence or cause remains in doubt. A cost driver is useful here if it explains the change in use we need to predict.

If you need to estimate a quantity per event from records, match the resource issues or occupied intervals to occurrences under comparable conditions. Where preparation is measured, deduct it and divide the recurring use by the positive count of events. What if only totals are known? Suppose each batch takes the same preparation and each attempt the same further amount. Compare two batches with different counts. The difference in use divided by the difference in counts gives use per attempt, since preparation cancels. Deduct the resulting use for all attempts in one batch to find preparation. Try the result on another mix. When the number of preparations stays in fixed proportion to the count of attempts, several explanations can fit. On that same mix, scaling both counts together scales the total just as far, even if you cannot split it. For the proposed batch size, bound the resource use across the explanations that still fit. If they support the same advice and the grounds it needs, give that advice with its limits. Where the difference matters, seek work records, process evidence or a trial that separates them.

For each resource, determine how much one performance uses, how many performances are needed and which preparations they share. When amounts in the same unit add, count each separate use and add each common use once. For a fixed preparation and a constant amount per attempt this gives

> Required quantity = preparation quantity + number of attempts × quantity per attempt.

Establish which changes in output, grouping or conditions would alter those quantities. When actual use overlaps or the next requirement depends on an earlier outcome, reconstruct which uses occur together and which recur. Use a table, interval, threshold or conditional rule where needed. Retain the conditions under which each relation holds (§§5.1, 5.3).

One performance can serve several orders only if its result meets each requirement and can be used by each recipient in time. Retain the work of adapting and delivering it to each. Use [OPS.11.2][OPS] for a disputed sharing decision. Group the demands that the same plan places on the same provision before pricing any thresholds. Check separately what the supplier counts. A common test can save rig time and still incur two certificate fees.

Establish the reason for the relationship. Engineering knowledge, applicable terms and observations of the process can support different parts of it. Mark an estimate as an estimate and retain the assumption that makes it usable. An association can support a prediction while leaving open which operations would change when the order changes. If that difference matters, investigate what consumes the resource or return the missing dependency (§§5.1, 5.3).

If the calculation is familiar but you cannot relate its quantities to the account being constructed, use [FPF B.1.5.EW][EW] to locate the missing modeling operation. Obtain that contribution or learn to perform it before relying on the calculation. Greater arithmetic precision does not recover an omitted resource dependency.

#### MA.1:4.3 - Keep resource quantities and supplied capacity distinct

Recover what each resource must provide. For how long is it occupied, when is attendance required and how much time elapses? Determine each quantity from the work that calls for it (§5.1).

Try exchanging two resources within a proposed group. Would the substitution change the capability, consumption or payment the question turns on? Separate them if that difference would be lost. Use a pool while the grouping preserves those answers, including when several demands occur together (§5.1).

For a pool that supplies work to others, identify what each draws from the pool. Choose an output unit in which equal amounts make comparable demands on the pool for the question at hand (§5.1). Match the inputs to that output over the same period. Separate the cost of keeping the pool available from the inputs consumed by each use. Trace direct purchases straight to the order where possible. If a supporting team serves several pools, trace the service units each receives, value them at the rate for that service and pass on each amount once, keeping any cost of sustaining the team as a whole visible. Reconcile what went to the work and what remains with the original amounts. A pool can be adequate for pricing time even when scheduling still depends on which particular resource can do the work.

Compare demand with the supplied capacity for the required time window. Retain commitments to other work, unavailable time and protected reserve. At what point would extra demand change what has to be supplied? Keep those thresholds visible. Obtain an operating answer when feasibility, the constraint or the schedule is unresolved. [MA.2](09-ma-2---explain-the-cost-and-use-of-capacity.md) deepens the account when the meaning or cost of capacity itself needs explanation.

#### MA.1:4.4 - Attach the relevant monetary meanings

Connect resource quantities to money through the applicable relationship. For each amount that could be misread, make clear whether it is:

- consumption valued for the account,
- the payment required to supply or obtain a resource,
- a payment at a particular time, or
- an assigned share under an allocation convention.

**How should we value consumption?** For material issued from stock, apply the stores valuation rule to the quantity issued. Where the question concerns only the payment or use, that valuation may be unnecessary. For a decision to replace what we use, obtain the quantity and price of the replacement actually triggered. For a scarce item that cannot be replaced in time, identify the best available use forgone. State the alternative against which the loss was calculated. Counting a forgone receipt again after comparing the two complete plans would double the loss.

For the cost of making a resource available, choose the capacity basis in MA.2 §4.4. For an input consumed in proportion to the work, use the quantity per unit of output and the value per unit of input. Add the results only for distinct contributions on compatible bases. Keep the purchase terms alongside this calculation. A price per unit of use can be a useful internal standard even when a supplier sells whole packs.

A supplied resource can be consumed without another payment in the period. Conversely, obtaining a block may require paying for more capacity than the work consumes. Apply the charging rule to the provision in each alternative, including minima, credits and fees for changing the order. When only a tariff changes, reprice the same work and provision first. [Can we still finance it on time](../fin/15-fin-2---assess-liquidity-and-funding-needs-by-date.md#fin242---choose-dates-that-reveal-the-decision)? Would we now choose another way to obtain the capacity? Recalculate demand for any changed plan.

Preserve the horizon. Which payments are already settled? Which capabilities would otherwise serve other work? Could present consumption make replenishment or a later increase in provision necessary? Find out what triggers the next supply decision, when it takes effect and who can make it (§§5.1–5.2).

When a shared assignment is the unresolved issue, use [MA.3](10-ma-3---assign-shared-costs-for-the-stated-use.md). When management, reporting and cash amounts appear inconsistent, use [MA.4](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md). These are separate questions that can also be answered from adequate existing accounts.

#### MA.1:4.5 - Choose the detail that can change the answer

Ask which plausible differences could change feasibility, a payment threshold, the comparison or the assurance needed for this use. Split a resource group or obtain another observation when such a difference is concealed. Preserve a justified range when all values in it support the same relevant conclusion.

**Would refining the estimate change the decision?** Take a single pool of interchangeable units, a fixed quantity already secured and a limited number of identical extra blocks. Suppose only the total matters within the window. Find the [number of blocks needed](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma243---connect-a-capacity-change-to-a-supply-action) and compare it with the number available.

Try both ends of the supported demand range. The required number cannot fall as demand rises. If both ends require the same attainable number, that settles the quantity for the whole range (§5.1). If even the lower end exceeds supply including available additions, that rules out this provision. If the answers differ, check which values could actually occur. To guarantee cover in advance, [find a booking that covers every demand still possible](12-ma-5---construct-and-update-an-operating-forecast.md#ma543---carry-the-outlook-through-work-and-monetary-accounts). Would a more precise estimate reach the buyer in time to change that booking? To determine what a particular order needs, seek the missing distinction, change the arrangement or report the remaining alternatives. A change in timing, qualification, price or the cost of errors can still call for finer evidence.

This stopping rule applies to the stated use. A model sufficient for one order can be inadequate for a pricing policy, capital decision or assurance claim with a longer horizon. Reuse the established relations, then deepen only the part the new use needs. [FPF C.11.DUA][DUA] supplies the broader inquiry decision when the value of further information is itself disputed.

#### MA.1:4.6 - Return a model someone can use

Return the quantities and dependencies together with the conditions needed to interpret them. A short table can be enough. Make an unresolved premise visible at the point where it changes the result: required qualification, available block, rework rate, supplier terms or another specific issue.

For an operating option, supply the resource and monetary consequences to OPS.14. That method compares options, considers displacement and tests timing and funding. A favorable difference is a result of the comparison under its premises; building the model does not authorize the work or supply missing capacity.

Retain the observations worth reusing and the conditions that would reopen the account. Actual use of a different process, changed terms or a new demand range can require a revision.

When the design itself is unresolved, the model also identifies relationships that participants could change: accepted work to attempts, components to assembly, demand to provision blocks, or service conditions to later support. Distinguish the currently supported relationship from a proposed one. Return these design questions to MA.10 rather than substituting a desired cost for a resource quantity. Once an alternative changes the work or terms, reconstruct the affected relationships here; a model of the previous arrangement does not establish the new one.

### MA.1:5 - Archetypal Grounding

#### MA.1:5.1 - A test order below reported average cost

A test service considers an order for 100 accepted units at 12 currency units each. Its standard report assigns an average cost of 15 per unit. The manager first needs the resource model; the comparison follows from it. The following is a constructed case with supplied operating and contractual facts.

First suppose the only available window has five rig-hours. Every authorised route needs at least six for setup. That excludes the order in that window even before counting processing (§4.1). Now consider a different window.

The resource owner supplies an adequate schedule, qualification and reserve account. There are 20 uncommitted usable rig-hours in the required window. Exactly one additional contiguous ten-hour block can be obtained for 240, subject to booking. Setup requires six to nine rig-hours, followed by 0.2 rig-hours per processed unit. One successful attempt per accepted unit is assumed.

The work requires 14 qualified staff-hours; 16 usable hours are available and pay is unchanged. Materials for this order must be bought now at 2 per unit. A supplier charges 1 per processed unit. Only this rig is qualified. We cannot pool it with an idle rig that lacks the test capability. Nor must a technician attend throughout processing (§4.3). The sales value alone would tell us neither the rig time nor the attendance. Use §4.2 to calculate rig-hours as setup hours plus attempts times hours per attempt.

**Where did 0.2 come from?** Suppose two earlier runs of the same test occupied the rig for 16 and 18 hours. The log shows six hours of preparation in each and 50 and 60 attempts respectively. That leaves 10 and 12 hours of processing. Each gives 0.2 hour per attempt. The test cycle takes twelve minutes, and the rig is free after the last cycle. Dividing 16 by 50 would also spread a preparation over the attempts. Using that rate for 100 attempts predicts 32 hours. With one six-hour preparation we need only 26. With two such batches of 50 we really would need 32 (§4.2).

| Recovered dependency | Quantity or amount | What the receiving comparison can use |
| --- | --- | --- |
| Setup plus processing occupies the rig. | 6–9 + 100 × 0.2 = **26–29 rig-hours**. | The supplied 20 hours are insufficient; one extra ten-hour block makes the supplied arrangement adequate. |
| Qualified staff support the work. | **14 staff-hours** within the supplied 16. | The option uses capability, with no additional wage payment under these terms. |
| Materials are consumed and purchased for the order. | 100 × 2 = **200**. | A payment of 200 now. |
| The supplier charges per processing attempt. | 100 × 1 = **100**. | A payment of 100 under the one-attempt premise. |
| Extra rig capacity is sold as one block. | **240** for the ten-hour block. | A payment of 240, although the extra occupation is only six to nine hours. |
| The existing report assigns average cost. | 100 × 15 = **1,500**. | A reported amount whose assignment basis remains available for its own use. |

The model supplies **540** in additional payments. OPS.14 compares the 1,200 receipt with those payments: the difference is **660**, over a horizon that includes both, with all other flows unchanged and no displaced contribution. The reported 1,500 does not establish this incremental amount.

Payment time changes what is feasible. Without the order, unrestricted cash available for these payments would remain **500 through day 28 after all other receipts and obligations**. Materials and the block require 440 now, leaving 60. The supplier's 100 is due on day 7; the customer pays on day 28. There is therefore a **40 funding gap on day 7**. The operating or finance decision must resolve that gap before treating the option as funded.

If an additional receipt of 50, unchanged between accepting and declining the order, instead arrives before day 7, cash after both payments is **10**. The order's incremental difference remains 660. The unchanged receipt cancels from that difference but changes the whole cash position used to establish payment feasibility.

After using the 20 existing hours, the shortfall ranges from six to nine. Dividing either end by ten and rounding up gives one. Measuring setup to the minute cannot change that booking (§4.5). At eleven hours of setup, demand would be **31 hours**. A second block would cover the additional quantity but only one is available. If setup could take anywhere from nine to eleven hours, ask whether it can be kept to ten or less before relying on the booking. Failed attempts, changed staff qualifications or different supplier terms can reopen other parts of the account.

#### MA.1:5.2 - A faster method with unchanged wages

A repair method reduces salaried technician attendance from six hours to four for one job. The two released hours become usable capability if the schedule and qualification allow their use. Pay this week remains unchanged. The saved hours could also affect the next staffing decision (§4.4).

The model returns the two-hour reduction and the unchanged payment. If another valuable job can use the released time, OPS.14 can compare the resulting options. If no work is displaced and no payment changes, the model provides no current cash saving. For a later staffing question, construct the relevant demand and supply relationship over that later horizon. Similarly, material taken from stock may have been paid for last month. The storekeeper checks what else needs it and whether using it now triggers a replacement order. The old invoice still records the same payment.

Suppose instead that the repair draws two clips from stock carried at 3 each. This account records 6 of material used. Only one clip would remain, below the reorder point of two. If that triggers the only purchase in the period, one pack of ten at 40, the buyer now needs 40 on the due date. The next order that draws a clip may require no payment at all. For a longer comparison find when we would have bought the pack anyway and account for the stock left on each path.

#### MA.1:5.3 - Correct arithmetic in an incomplete resource account

Return to the test order with a nine-hour setup. Suppose obtaining 100 accepted units now requires 20 additional unsuccessful attempts. Each of the 120 attempts occupies the rig for 0.2 hours, and there is no extra setup. Counting only accepted units gives 9 + 100 × 0.2 = 29 hours; retaining every attempt gives **9 + 120 × 0.2 = 33 hours**. The supplied 30 hours are insufficient. For that work the supplier would charge 120 at one per attempt or 100 at one per accepted unit (§4.2). Under the actual per-attempt rule, include all 120 in the proposed payment comparison. Neither price supplies the missing three hours.

While doing that multiplication, the accountant is deriving rig demand and constructing the order's resource account. Start with the number of accepted units the order calls for. Count every attempt that uses the rig to produce them, including the failures. A colleague may supply the process relationship when the accountant cannot establish it; the accountant still needs to understand how that contribution affects the model. Repeating multiplication exercises would not supply the missing relationship.

Return the changed demand to the operating comparison. If costing the accounting work too, count the shared calculation only once. [OPS.11.1][OPS] can recover the routing, shared-resource and completion conditions when a different operating arrangement is needed. Recalculating existing assignments or changing an authorized allocation is an operating question. [OCE][OCE] becomes relevant if the proposed repair changes who may commit resources or other organizational arrangements.

### MA.1:6 - Bias-Annotation

An accountant may favor categories already present in the ledger; an operator may favor the resource easiest to observe. Both can miss the relation that changes the answer. Compare their accounts around the actual work and keep different units explicit.

The order example concerns a commercial service and a short horizon. For a longer-term choice, include the resource and payment conditions over that horizon. Public and internal services can use the same construction to explain required resources while obtaining their objectives and decision criteria from the responsible practice.

### MA.1:7 - Conformance Checklist

For the model's stated use, examine whether:

1. The work, output and horizon are clear enough to choose the relevant dependencies.
2. Attempts, setups, resource units and capability boundaries are retained wherever they can change the answer.
3. The relationships have adequate support, with material estimates and unresolved assumptions identifiable.
4. Capacity conclusions use an adequate supplied operating account, including commitments, reserve and relevant thresholds.
5. Reconstruct any requested consumption value with the quantities, rates and bases available to the recipient. Do amounts traced through a pool, its unused provision and any residual reconcile without duplicating direct purchases? Where payments, dates or allocations matter, trace each to its own event and rule (§4.4).
6. The chosen detail preserves the consequential variation, and the returned result names any premise still needed by its recipient.

A plausible entry cue establishes a reason to inspect the account. These questions assess the model and its warranted use; observing consumption, obtaining a resource and achieving the business result require their own evidence.

### MA.1:8 - Common Anti-Patterns and How to Avoid Them

**Rejecting an order from the average-cost multiplication alone.** Recover what changes when the order is undertaken, including the capacity and payment conditions. Keep the original report's meaning available.

**Valuing every released hour as an avoided wage payment.** State the released capability and the action, if any, that changes payment or displaced work. An unchanged salary cannot be saved merely by assigning it fewer hours.

**Refining a harmless decimal while concealing a threshold.** Preserve the supply block or qualification boundary first. Meet any separate measurement duty. For further detail, consider what the uncertainty could change in the conclusion or its grounds (§4.5).

**Using paid capacity as proof of timely availability.** Obtain the actual usable and committed capacity for the required window. Payment for a resource does not establish the schedule.

### MA.1:9 - Consequences

The user can explain why a proposed workload consumes particular resources and why its monetary consequences differ from a report. The result supports a small first decision and can be extended when another use needs more detail.

The model also exposes missing operational or contractual facts that accounting categories previously concealed. Recovering those facts has a cost. Keeping only consequential detail reduces maintenance, while explicit conditions make later reuse more demanding than copying a single unit-cost number.

### MA.1:10 - Architectural Rationale

The construction begins with work and quantitative dependencies because a money total cannot recover a lost capability requirement or setup. Monetary interpretation follows the relevant resource relation. This order also lets an existing operating account supply a sufficient quantity directly.

A report based on a stable average can be adequate for the question it was designed to answer. Replacing it is justified when its aggregation conceals an answer-changing relation. A comprehensive activity model can support repeated heterogeneous decisions, but its collection and maintenance burden is unnecessary for a small case whose decisive relations are already known.

Keeping the model separate from the option comparison makes both usable independently. The same model can support a forecast or variance explanation; the same comparison method can use an already adequate model. A longer horizon or different decision can require other resource and payment relationships.

### MA.1:11 - SoTA-Echoing

The practical question is how much resource and monetary structure an internal account needs to support its use. The selected line combines causal management-cost modeling with the constraint-accounting distinction between consumed capability and payments. It adapts IMA's [Developing an Effective Managerial Costing Model][IMA2019]: model resources and their quantitative dependencies, distinguish their monetary treatment, and choose sophistication for the decision. Here those contributions change the construction and detail decision in §§4.2–4.5.

A transaction count can suffice where the use per transaction is stable. Where orders use different amounts of time, [Kaplan and Anderson’s time-driven activity-based costing][TDABC] estimates the time from features of the transaction and prices it against practical capacity. Sections 4.2–4.4 retain that construction where time explains use. A range of use can settle a purchase if the whole range calls for the same obtainable provision (§4.5). When grouping work differently could change how often you prepare it, estimate preparation separately from recurring use (§4.2). For repeated decisions, weigh the gain against gathering and maintaining the data. Price the service by what the supplier actually charges for.

Bragg's *Throughput Accounting* (2007), printed pp.44–47 and 84–86, supplies historical examples and assumptions behind short-run comparisons. The pattern retains their attention to changed payments and capacity, while including supplier charges, setup supply and other changed flows when actual terms require them. Caspari and Caspari's *Management Dynamics* (2004), printed pp.1–11, supplies the counterexample in which local time reduction need not improve the constrained system or reduce wages. These sources inform the returned quantities and the faster-method case.

Reconsider the model when observed work, relevant terms or the receiving use defeats its dependency, capacity or detail assumptions.

### MA.1:12 - Relations

[OPS.14][OPS] consumes adequate resource quantities, monetary consequences and conditions for its incremental comparison. The relevant OPS capacity and scheduling methods supply an unresolved operating result. [OPS.15][OPS] supplies operating-account definitions and source events where those are missing.

MA.2 explains capacity use and its cost; MA.3 resolves shared assignment; MA.4 reconciles differing accounts. MA.5 can reuse the dependencies in a forecast, MA.7 in a variance explanation and MA.8 in a cohort or product account. Each is entered for its own unresolved question.

[FPF C.16][MEAS] supplies measurement discipline when a quantity's meaning or evidence is disputed. Use [C.11.DUA §4.2](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value) to decide how to meet an inquiry requirement or whether more information would be worth obtaining for the decision or its justification.

### MA.1:End
