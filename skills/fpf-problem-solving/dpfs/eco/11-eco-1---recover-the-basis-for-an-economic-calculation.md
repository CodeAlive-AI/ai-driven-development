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

#### ECO.1:4.1 - Identify the economic question and the quantities that matter

Identify what the calculation must establish, whose use or choice it concerns and when the resources matter. If you are choosing the account, start from an action the recipient could take and ask which differences between admissible alternatives could change it. A consolidated cash balance can answer a question about group cash. Hold that balance fixed and move the funds between members. If the question is whether a particular member can pay a bill today, retain who controls the funds, and which transfers can be authorized and completed by the deadline. For a group obligation, follow the rule that makes one member's funds available for another's use. Reuse an MA, FIN or FDM account when it preserves the distinctions that the question requires.

Trace the quantities whose interpretation matters to the answer. For each, establish whether it denotes an offer, a completed transaction, a budget allocation, an anticipated exchange, a forgone use or a model weight. Identify relevant quantity, quality, location, timing and access. To apply “steel at 500,” determine the unit, terms and supply to which 500 refers.

#### ECO.1:4.2 - Connect the comparison to feasible exchange and use

For an offer, establish who can obtain which supply and under what terms. A nonmatching specification or missed delivery window can exclude the offer for this plan. Use an accepted commitment to establish what the parties have agreed and delivery evidence to establish what reached the recipient.

For a controlled resource, identify what alternative use would be displaced. Historical acquisition cost and the current forgone result can differ. For a new arrangement, use a comparable offer when its differences can be accounted for. Otherwise give a conditional value or compare physical outcomes against the participants’ purposes. Identify whose payment changes, whose existing authority can be exercised and whether a new opportunity is available during the released interval. An internal charge recorded against one department can change its reported cost while leaving the budget it may commit unchanged.

Keep model weights with the objective and constraints that define them. A shadow price can show the marginal contribution of relaxing a specified constraint. If the number comes from a solver, establish the rate per unit for a small change in the proposed direction, using the solver’s sign convention and units. Rescaling the constraint also rescales its multiplier. Establish whether it gives a rate of change or a bound. For a finite purchase, compare the attainable outcomes over the actual change. To claim someone can buy the resource at that price, establish the available offer and their right to use it. [Comparing a change in capacity (FPF C.11.CRC:5.3)](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc53---operations-constraint-intervention)

#### ECO.1:4.3 - Return the comparison that the grounds support

Use the supported quantities and time conditions in the accounting or financial calculation where one is needed. State important consequences outside the monetary account, such as access for an affected community. With several criteria the evidence may leave alternatives incomparable.

When a change helps one participant and harms another, give the effects in their own accounts. Use an agreed group criterion or a comparison the participants' accepted preferences already settle. Suppose a group consists of X and Y, one alternative adds 12 to X’s cash and takes 5 from Y’s compared with the other, and these are the only changes at the same date in the same currency. Group cash rises by 7. A condition that each must at least break even rules out that distribution. To design a distribution, derive the transfer from both participants' conditions. Suppose a fee-free payment from X to Y is allowed, can reach Y on that date, and has no other consequences. After a payment of t, the changes are 12 − t for X and t − 5 for Y. Both break even or gain for any t from 5 through 12. Group cash still rises by 7. If a transfer is restricted or costly, apply those terms before recommending it. If the group has left that trade to its members, give them the distribution and the choice that remains. For an order to report the distribution, show the affected holders, amounts, dates or other consequences at the detail the recipient needs. [Comparing consequences for the decision](../psda/23-psda-6---represent-values-and-trade-offs.md#psda641---recover-whose-concern-changes-the-comparison)

If a missing price matters, identify what can already be established from a range, physical limits or the intended use. A matching offer or a new exchange under ECO.3 may resolve a remaining question. Seek it when the likely gain warrants the work. Stop when the evidence supports the requested finding, comparison or choice, including a conditional answer where appropriate.

### ECO.1:5 - Archetypal Grounding

#### ECO.1:5.1 - A cheap plan priced in internal credits

Suppose the repair depot can buy a compatible part for €90 delivered this week. Its spreadsheet prices an internal job at 40 machine credits plus €30 for material. Credits allocate booked machine time. They do not buy more machine time, and the machine has no slot this week. Treating a credit as one euro therefore leaves the apparent €70 plan unsupported.

A nearby provider offers the machining this week for €65 if the depot supplies material it must replace for €30. If fit and warranty are equivalent, the two available routes cost €95 and €90. If no matching machining offer can be found, the internal job still lacks a machine slot. Recomputing its allocation does not supply one.

The 40 credits can still be used for their scheduling purpose. Use euro terms for the monetary comparison and capacity evidence for this week’s availability.

#### ECO.1:5.2 - A choice without a market quotation

One feasible repair closes access in the morning, the other in the evening. Find out who loses a use in each interval and what alternatives they have. Where preferences conflict, take [that comparison](11-eco-1---recover-the-basis-for-an-economic-calculation.md#eco143---return-the-comparison-that-the-grounds-support) to those entitled to choose.

#### ECO.1:5.3 - A useful marginal value inside a model

A workshop has ten usable machine-hours and demand for up to twelve identical one-hour jobs. Each completed job contributes €30 after the other relevant variable costs; the remaining inputs and commitments permit any of these jobs. The model's best contribution rises from €300 at ten hours to €330 at eleven and €360 at twelve. A thirteenth hour adds nothing under that demand limit.

Each of the next two usable hours adds €30 in this model. If the workshop can buy a matching hour for €20 and staff it, the extra job contributes €10 after the purchase. Recalculate that margin if demand, the job mix or the available inputs change.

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

[Mises, Economic Calculation, §2](https://mises.org/online-book/economic-calculation-socialist-commonwealth/2-nature-economic-calculation) is the historical source for comparing heterogeneous productive means through exchange and for the limits of monetary calculation outside those relations. We adapt that question to the comparison at hand. Physical and purpose-based grounds can still support a choice when market prices are unavailable.

Optimization with assumed weights gives a conditional planning result. To use it for an economic claim about a real participant, check the meaning and applicability of those weights. Reconsider the affected comparison when access, exchange terms, alternatives or the intended use change.

### ECO.1:12 - Relations

Use MA.1 for a resource-and-cost account and FIN.6 for investment comparison with supported cash flows. Use ECO.1 to establish a disputed input or a condition of exchange. Use ECO.2 when prices change and ECO.3 when a new exchange is needed. C.11.DUA helps assess the value and cost of resolving a remaining uncertainty.

### ECO.1:End
