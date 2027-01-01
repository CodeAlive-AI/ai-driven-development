## ECO.1 - Recover the Basis for an Economic Calculation

> **Type:** Method pattern
> **Status:** Stable

### ECO.1:1 - Problem frame

Use this Method when the economic meaning of a calculation is unclear. A price or weight may refer to a real offer, a past exchange, a displaced use or an assumption in a model. Start with a quantity that matters to the question. Establish what it represents, under what conditions, and what comparison follows. If a required input remains open, give the result conditionally.

Use a quotation or resource account directly when it covers the specification, time and access relevant to the question.

### ECO.1:2 - Problem

An optimizer can solve a model whose numbers have different economic meanings. An internal transfer price may implement an allocation policy, an old purchase price can record a past exchange, and a reported shadow price concerns the optimal value under a change to a stated constraint. Its meaning for the proposed change depends on the sensitivity conditions in ECO.1:4.2. Substituting one for another can make an unavailable alternative look attainable.

State the exchange conditions and rights under which a monetary consequence follows. Physical feasibility and the effects on different participants can require separate accounts. To compare satisfaction across people, identify grounds for that comparison.

### ECO.1:3 - Forces

Use enough detail to distinguish the alternatives open to the participants. A price can coordinate unlike resources while each party knows only part of the circumstances. A new arrangement may have no established market price. A conditional calculation or a comparison of physical outcomes can still inform the work.

### ECO.1:4 - Solution

*What must the calculation establish, and for whom? → What can the parties use or exchange, and when? → Which alternative would each give up? → How far does the quoted rate apply? → Who gains, who pays and which transfers could they make in time?*

#### ECO.1:4.1 - Identify the economic question and the quantities that matter

Identify what the calculation must establish, whose use or choice it concerns and when the resources matter. If you are choosing the account, start from an action the recipient could take and ask which differences between admissible alternatives could change it. For a question about a total, establish its coverage and date. For a payment decision, keep the total fixed and vary who controls the funds. Could the payer still use them in time? Retain the holdings and transfers that could change the answer ([ECO.Reference §4](04-eco-reference-4---archetypal-grounding---from-a-proposed-ser.md)). For a group obligation, follow the rule that makes one member's funds available for another's use. Reuse an MA, FIN or FDM account when it preserves the distinctions that the question requires.

For each quantity that matters to the calculation, check whether it is given as a premise. Otherwise trace it to what set its value. When the same figure fits an allocation rule and an offer, establish which set the figure or keep both readings. For each quantity, establish whether it denotes an offer, a completed transaction, a budget allocation, an anticipated exchange, a forgone use or a model weight. Identify relevant quantity, quality, location, timing and access. Which supply and terms does the stated price cover (§5.1)?

#### ECO.1:4.2 - Connect the comparison to feasible exchange and use

For an offer, establish who can obtain which supply and under what terms. A nonmatching specification or missed delivery window can exclude the offer for this plan. Use an accepted commitment to establish what the parties have agreed and delivery evidence to establish what reached the recipient.

To find a displaced use, put the proposed job into the schedule. Check which other jobs would lose time and which could be moved or supplied another way. Compare with the best use otherwise available for the stated purpose. Historical acquisition cost and the current forgone result can differ. For a new arrangement, use a comparable offer when its differences can be accounted for. Otherwise give a conditional value or compare physical outcomes against the participants’ purposes. Identify whose payment changes, whose existing authority can be exercised and whether a new opportunity is available during the released interval. For an internal allocation, establish separately what the holder can commit under the applicable budget rule (§5.1).

Keep model weights with the objective and constraints that define them. A shadow price can show the marginal contribution of relaxing a specified constraint. For a solver’s multiplier, check the sign convention, units and what the solver guarantees for this model and direction. Does it give a rate for small changes in that direction or only a bound? If both sides of the constraint are multiplied by the same positive factor, the same physical relaxation now has that many times its former numerical size. Divide the corresponding multiplier by the factor to preserve its contribution. Where several multipliers are valid, a solver need not return that particular one. Even a valid upper bound on the gain leaves open whether any plan earns it. If the bound settles the question, you can stop without computing the exact gain. For example, if the upper bound on the extra return for the entire lot falls short of its price, buying the lot cannot pay for itself on those terms. If the comparison is still open, check what a feasible change in the plan would earn or recompute the optimum at the quantity offered (§5.3). To claim someone can buy the resource at that price, establish the available offer and their right to use it.

For a purchase, compare what is feasible with and without it at the quantities on offer. First allow for what we could gain by using the present resources differently. If you use a rate, [find how far the gain can continue at that rate](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction). Look for another limit that might cap the gain. Compare how much of the lot we could use with how much we would have to pay for. To maximize a monetary return, set aside any lot whose best possible return after payment falls short of what you can already obtain. For a lot still in contention, find its best feasible use or bound the return closely enough to decide. What would it add over the best plan without a purchase, before paying for the lot? If the price is fixed for that lot, subtract it once. Compare the resulting net gains, including the option to buy nothing. A quoted price can also change the plans available. Check the payment at the time it falls due. To find the highest price worth paying, compare the best use of the lot before payment with the best plan without it. Their difference is the break-even price only while both sets of plans and their other consequences stay fixed. Otherwise check which plans remain feasible at each price, including the means to pay (§5.3). [How much of the gain requires a purchase? (§5.3)](11-eco-1---recover-the-basis-for-an-economic-calculation.md#eco153---a-useful-marginal-value-inside-a-model). [Compare a change in capacity (FPF C.11.CRC:5.3)](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc53---operations-constraint-intervention).

#### ECO.1:4.3 - Return the comparison that the grounds support

Use the supported quantities and time conditions in any further accounting or financial calculation. Identify whose opportunities or burdens the monetary account omits (§5.2). With several criteria the evidence may leave alternatives incomparable.

When a change helps one participant and harms another, give the effects in their own accounts. Use an agreed group criterion or a comparison the participants' accepted preferences already settle. Where a transfer changes only the two balances, each unit received costs the payer one unit and both require at least their outside return, the transfer must cover the recipient's shortfall and fit within the payer's surplus. Intersect those terms with the amounts they can actually transfer in time. For each such transfer, both parties reach at least their required returns (§5.2). If a transfer is restricted or costly, apply those terms before recommending it. If the group has left that trade to its members, give them the distribution and the choice that remains. For an order to report the distribution, show the affected holders, amounts, dates or other consequences at the detail the recipient needs. [Comparing consequences for the decision](../psda/23-psda-6---represent-values-and-trade-offs.md#psda641---recover-whose-concern-changes-the-comparison)

If a missing price matters, identify what can already be established from a range, physical limits or the intended use. A matching offer or a new exchange under ECO.3 may resolve a remaining question. Seek it when the likely gain warrants the work. Stop when the evidence supports the requested finding, comparison or choice, including a conditional answer where appropriate.

### ECO.1:5 - Archetypal Grounding

#### ECO.1:5.1 - A cheap plan priced in internal credits

The depot manager asks what a quoted figure could buy. Suppose the repair depot can buy a compatible part for €90 delivered this week. Its spreadsheet prices an internal job at 40 machine credits plus €30 for material. Credits allocate booked machine time. They do not buy more machine time, and the machine has no slot this week. Treating a credit as one euro therefore leaves the apparent €70 plan unsupported. A new internal charge could change the job’s reported cost without changing what the manager can spend.

A nearby provider offers the machining this week for €65 if the depot supplies material it must replace for €30. If fit and warranty are equivalent, the two available routes cost €95 and €90. If no matching machining offer can be found, the internal job still lacks a machine slot. Recomputing its allocation does not supply one.

The 40 credits can still be used for their scheduling purpose. Use euro terms for the monetary comparison and capacity evidence for this week’s availability. Return to §4.2 if someone offers to exchange a credit for an hour on the machine.

#### ECO.1:5.2 - A choice without a market quotation

One feasible repair closes access in the morning, the other in the evening. Find out who loses a use in each interval and what alternatives they have. Where preferences conflict, take [that comparison](11-eco-1---recover-the-basis-for-an-economic-calculation.md#eco143---return-the-comparison-that-the-grounds-support) to those entitled to choose.

**Could both sides gain from a transfer?** Suppose a group consists of X and Y, one alternative adds 12 to X’s cash and takes 5 from Y’s compared with the other, and these are the only changes at the same date in the same currency. Group cash rises by 7. A condition that each must at least break even rules out that distribution. To design a distribution, derive the transfer from both participants' conditions. Suppose a fee-free payment from X to Y is allowed, can reach Y on that date, and has no other consequences. After a payment of t, the changes are 12 − t for X and t − 5 for Y. Both break even or gain for any t from 5 through 12. Group cash still rises by 7. The two limits in §4.3 are what the recipient needs and what the payer can spare. A transfer above 5 and below 12 gives both a strict gain if those amounts are available.

#### ECO.1:5.3 - A useful marginal value inside a model

A workshop has ten usable machine-hours and demand for up to twelve identical one-hour jobs. Each completed job contributes €30 after the other relevant variable costs; the remaining inputs and commitments permit any of these jobs. The model's best contribution rises from €300 at ten hours to €330 at eleven and €360 at twelve. A thirteenth hour adds nothing under that demand limit.

Each of the next two usable hours adds €30 in this model. If the workshop can buy a matching hour for €20 and staff it, the extra job contributes €10 after the purchase. Recalculate that margin if demand, the job mix or the available inputs change.

What if the workshop had planned only nine jobs? Doing twelve instead adds €90 before paying for extra hours. It could gain €30 of that without buying anything, by using its tenth hour. After paying €40 for two hours, it gains €50 over its plan and €20 over the best use of the original ten. That comparison assumes it can get and use both hours. If the workshop plans to pay for the second from the first sale, [when will it have the money](../management-dpf-suite/fin/15-fin-2---assess-liquidity-and-funding-needs-by-date.md#fin242---choose-dates-that-reveal-the-decision), and who can commit it?

Suppose instead that the supplier sells only a block of three hours for €60. We can use two and must pay for three. Even the best plan adds just €60 before payment. Buying the block leaves us level with the best plan for ten hours. The additional €30 over the old nine-job plan is available without the purchase. Use §4.2 to recover the comparison that isolates the value of the offer.

Suppose the two hours for €40 are again on offer, but the supplier now requires payment before work begins. The workshop can spend only €30 then. It cannot borrow, get an advance or split this order. A price of €40 is below the €60 the extra work would bring, yet this plan is unavailable. If this two-hour order is the only offer, every lower whole-euro price is negotiable on the same terms and funding is the only additional limit, €30 is the most the workshop can offer. At €30 it would gain €30 over the best use of ten hours. The change in the payment deadline leaves the physical limit in [C.11.CRC §5.3](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc53---operations-constraint-intervention) intact.

### ECO.1:6 - Bias-Annotation

A convenient number can be mistaken for the exchange or constraint it represents. Conversely, a disputed input need not defeat the rest of the calculation. Preserve the supported arithmetic and correct the claim about what the number means.

### ECO.1:7 - Conformance Checklist

What does the recipient need to establish, and do the quantities, holders and dates in the calculation distinguish the alternatives that could change that answer? Where an aggregate supplies the answer, give the grounds for using it. For a resource claim, establish who can obtain what under the terms considered. Keep relevant forgone uses, obligations and unpriced consequences with the resulting comparison. Identify any unresolved exchange or physical constraint that limits it.

### ECO.1:8 - Common Anti-Patterns and How to Avoid Them

- **A computed price is treated as an offer.** Establish what the number means in the model. If supply is claimed, establish what someone can obtain on those terms.
- **An unpriced consequence is set to zero.** Keep it as a separate decision consideration or a stated constraint.
- **No complete price system, therefore no action.** Use the comparison that the available physical, contractual and purpose-based grounds already support.

### ECO.1:9 - Consequences

The comparison may give a supported ranking, a conditional one or a finding that an apparently cheap option is unavailable. Any of these can answer the question within its scope.

### ECO.1:10 - Architectural Rationale

An economic comparison uses both a calculation and a basis for interpreting its inputs. Keep the valid mathematical or accounting result when an exchange condition is missing. A common measure of social value requires grounds beyond an ordinary monetary calculation.

### ECO.1:11 - SoTA-Echoing

**What does a price let us compare?** We **adapt** [Mises, *Economic Calculation*, §2](https://mises.org/online-book/economic-calculation-socialist-commonwealth/2-nature-economic-calculation). Trace a monetary comparison of unlike resources to exchanges on which the participants can rely (§§4.1–4.2). Where those terms are missing, compare physical outcomes with the purposes they serve. The price does not settle how people value effects outside the exchange (§4.3).

**What can we afford to pay?** We **adopt** [ACCA’s *Relevant costs*](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/relevant-costs.html) for the change in cash flows, including returns foregone. For a change in capacity, **adapt** the bound in [C.11.CRC §4.2](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction). A rate per unit can settle a divisible change within its range. We compare whole lots against the best use of the old means and check who can pay in time (§§4.2, 5.3). Replanning takes more work but can reverse the conclusion drawn from comparing with the old schedule. Keep assumed model weights conditional on their meaning for the participant. Reconsider when access, exchange terms, alternatives or the intended use change.

### ECO.1:12 - Relations

Use MA.1 for a resource-and-cost account and FIN.6 for investment comparison with supported cash flows. Use ECO.1 to establish a disputed input or a condition of exchange. Use ECO.2 when prices change and ECO.3 when a new exchange is needed. C.11.DUA helps assess the value and cost of resolving a remaining uncertainty.

### ECO.1:End
