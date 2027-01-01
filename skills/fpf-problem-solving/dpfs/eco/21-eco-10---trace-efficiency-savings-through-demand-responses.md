## ECO.10 - Trace Efficiency Savings through Demand Responses (Rebound Effects)

> **Type:** Method pattern
> **Status:** Stable

### ECO.10:1 - Problem frame

Use this Method when a lower resource requirement per useful result raises a question about total use. Identify the useful result, resource, boundary, period and decision. A suitable observation or bound can settle compliance with a cap. For a claim about the effect of the improvement, construct the comparable alternative without it and trace the response it induced.

Return a conditional or supported comparison of total use, or the output threshold relevant to it. For a fixed-output question, an engineering comparison can suffice under the stated output assumption. To apply that result to actual use, establish whether output and other material conditions were fixed.

### ECO.10:2 - Problem

Lower unit consumption can make a service cheaper, encourage more use, release spending for other activity or make a new use feasible. A response can offset part or all of an initial saving. If it more than offsets a positive fixed-output saving, the result is backfire, also called Jevons’s paradox.

Demand might have grown without the improvement. To attribute a later rise in use to the efficiency change, distinguish the induced response from other causes. Judge the consequence against the actual purpose, such as growth, access or keeping use below a cap.

### ECO.10:3 - Forces

Physical efficiency, price, demand and total use can refer to different activities and time scales. A threshold may answer a practical question while future output remains uncertain. Assess the cost and likely value of a broader demand investigation before commissioning it.

### ECO.10:4 - Solution

*How much of the resource would we have used without the improvement? What would it take to provide that same service now? Who can change what they use? Which total matters to the decision?*

#### ECO.10:4.1 - State the comparison

Identify the useful result and the resource, activities and period the decision concerns. Choose the unit by asking what two services counted as equal must both deliver. If the same number can conceal a different mix of jobs, quality or human completion work that changes the conclusion, keep the relevant types separate. To calculate total resource use from unit rates, apply each rate to the volume of its own type under that arrangement. Include consumption on unsuccessful attempts once, in those rates or separately. Even with no useful output, count the resources spent. Count a shared setup or run once when it serves several orders. A unit selected for billing can differ from the one needed to compare resource use ([§5.2](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1052---an-ai-task-becomes-cheaper)).

For a cap, compare use over the regulated boundary and period with the allowed amount. An adequate reading or bound can finish the job. For the effect of an improvement, also establish how much service would be provided, with what quality and mix, in the comparable period without it. Account for cost, energy and emissions in their respective units. When the decision uses another unit, establish the conversion for this supply, boundary and period. If the conversion is uncertain, can you settle the question throughout its supported range?

For **rebound**, how much would the improved operation use to deliver the volume, mix and quality of service we would have supplied without the improvement? Apply the improved rates at that load. If that volume, mix or quality is infeasible with the improved operation, justify any hypothetical comparison separately. This gives [the intermediate total](../../sections/09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question) `H`. Compare resource use without improvement `A` and after the response `B`. The fixed-output saving is `A − H`. Even with the same demand we might now fill orders we would have had to turn down. Demand and other responses add `B − H`, which can be negative. Subtracting the second difference from the first cancels `H` and gives the net saving `A − B` ([§5.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1051---half-the-energy-per-unit)). [Revisit the comparison](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference119---did-the-work-change-or-did-different-work-come-to-count) when the mix changes. Include any new fixed burden in `H` and, if it persists, in `B`. Include equipment, infrastructure and transition in the totals they affect (PHY, MMP, OPS, MA, FIN).

#### ECO.10:4.2 - Follow the responses that can change the answer

Establish how the improvement affects feasible action. Users may buy more, producers may increase output, released funds may support other work, or a new activity may become practical. Identify constraints such as price, capacity, time, access rules or a resource cap. Use a demand estimate that fits the mechanism claimed.

Distinguish resource use in the focal activity from consequential use elsewhere. Add effects within the declared boundary, count each once and state which remain uncertain. Consider new modeling, causal inquiry or measurement when it could materially improve the finding, choice or intended use at an acceptable cost.

**What would have changed under the same outside conditions?** Pair the totals `A` and `B` for each possible set of outside conditions. Let use respond to each arrangement. For an explanation of the response, keep the matching `H` with each pair. For a required saving, subtract `B` from `A` within each pair. A lower bound that meets the requirement settles it. If a bound falls short, find whether a pair that violates the requirement is really possible. Independent extremes can combine conditions that cannot occur together. With only stipulated scenarios, report the conditional result. For a [causal claim](../../sections/09-part-c---kernel-extension-specifications/56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c2843---common-causal-validity-screen), justify the pairing and the response.

**What increase could the saving absorb?** If at least `S` units of the resource must be saved, the change in use due to the response, `B − H`, can be at most `A − H − S`. If the limit is negative, the fixed-output saving `A − H` falls short of `S`. Here `H` includes any new fixed burden. To reach the target, total resource use `B` must be below `H` by at least the size of that shortfall. To turn the limit into an offer, find the output and mix attainable within `A − S` in each set of outside conditions. Try the same offer under each set of conditions. At each commitment use the same action wherever the party committing has the same information. Where different parties decide, try their rules together (ECO.4 §4.3). Check that they can continue after each possible report, including no news, without breaking the limit ([§5.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1051---half-the-energy-per-unit)).

For one unchanged service with resource use e per unit and output q, total use is e × q. Compare the improved total with total use in the counterfactual. Let q0 be counterfactual output and e0 and e1 the old and new unit resource requirements. If `e1` is positive and constant across the output range and no other terms enter the account, divide the available amount `q0 × e0` by `e1`. Total use is no greater than before exactly for `q ≤ q0 × e0/e1`, with equality at the upper limit. This gives a break-even output under the assumptions. Demand at that output is a separate question. With varying rates, fixed costs or whole batches, compare full totals at attainable outputs. An exact break-even output may be unavailable.

#### ECO.10:4.3 - Return the consequence to the actual purpose

For a comparison of total use, state whether use with the response is below, equal to or above use without the improvement. When the fixed-output saving is positive and well defined, divide the response-induced change by that saving if the requested result needs the fraction offset. A fraction above one indicates backfire under this account. If H is known but the saving is zero or negative, report B − H directly ([§5.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1051---half-the-energy-per-unit)). Without H, A and B give the total change B − A. Different values of H leave that change intact while altering the part attributed to the response. Give any supported bounds on that part. Identify the accounting boundary, since including new equipment or transition can change both the saving and the percentage.

**Could a supplier earn a fee for savings without reducing use?** Suppose the contract pays for each unit by which measured use falls below an agreed baseline. Keep the resource, boundary and period fixed. For the effect of the change, how much would we have used without it under the same outside conditions (§4.2)? For payment, subtract measured use from the agreed baseline and count only a positive difference. To estimate the saving achieved, subtract actual use from what we would have used without the change. How closely does the reading establish that actual use? When payment is due, how much more or less do we credit than we saved? Start with the agreed baseline minus use without the change. Add any use the measurement missed or subtract any overstatement. An accurate reading leaves only the difference between the two starting figures. Use can fall below the baseline and still exceed what we would have used. Check the service promised too. Which requests went unserved? If the fee can change which work the supplier takes, [compare the supplier’s returns](15-eco-5---choose-exchange-terms-for-private-information-and-ef.md#eco542---construct-terms-from-the-choices-they-must-change) and follow the resulting choices back into both service and resource use.

**How much do we need to know about the fixed-output comparison?** Suppose the decision turns on whether the response offsets at most a fraction `r` of a fixed-output saving that is positive in every comparison. We need

`B − H ≤ r(A − H)`, or equivalently `B ≤ rA + (1 − r)H`.

At `r = 1`, compare the end totals alone. To rule out backfire in this sense we still need grounds for a positive fixed-output saving. To establish simply that total use did not rise, we need only `B ≤ A`.

For a tighter limit, `r < 1`, each extra unit in `H` raises the allowed total by `1 − r`. With `A` and `B` fixed, a lower bound on `H` therefore gives a sufficient test. For `r > 1`, a larger `H` makes the test harder, so use an upper bound instead. If the test fails, can the response actually exceed the limit for any admissible `H`? If the end totals also vary, apply the inequality to each combination still possible. When some pass and others fail, find which difference we could establish in time, or return the conditional answers. [Section 5.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1051---half-the-energy-per-unit) shows how an estimate can settle the comparison.

Check a combined cap on the corresponding total. Where separate limits apply to each place or period, establish compliance with each. A common upper bound can suffice if valid throughout and low enough for every limit. To reallocate capacity, trace who is entitled to use it. For useful growth, compare the value and cost of the additional output. For a proposed policy, assess feasibility and effects on the parties concerned. A rebound estimate can inform those choices.

To offer the saving to another activity, trace what becomes usable by its recipient. For a cash saving, apply the terms that determine payments to the use under each alternative. Which payments actually fall? For a new assignment, find when enough of the resource could become free. Allow for other orders, the equipment needed and the rights to allocate it. Could the receiving job use it by its deadline ([§5.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1051---half-the-energy-per-unit))?

**What could we promise now?** To find the change in [how much capacity we could commit in advance](../management-dpf-suite/ma/09-ma-2---explain-the-cost-and-use-of-capacity.md#ma242---explain-the-supplied-used-and-unused-portions), determine what each arrangement can cover throughout the possible changes in use. Different circumstances may constrain the two offers. A saving over what we **would** have spent can leave the set of attainable commitments unchanged. To show that [an order has become possible](../management-dpf-suite/ma/17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order), include what we **could** have done by rearranging the old work. If the offer itself affects use, return to §4.2.

**Where could the saving go?** Trace a cheaper operation to work we could now repeat, improve or undertake for the first time. Consider developing a better way to do the work, even if nobody has placed another order. For [each proposed combination](../management-dpf-suite/str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str1642---distinguish-result-dependencies-from-shared-demand), return to §4.2. A new offer can change the orders themselves. If we have already counted the work they lead to in the total after the response, count only what else we would need. Total hours can stay the same because we have already put the time released to another use.

Return the supported total-use finding, its assumptions and any material unknown. If the task asks for a choice or operating limit, compare the feasible responses and state which conditions matter to that result.

### ECO.10:5 - Archetypal Grounding

#### ECO.10:5.1 - Half the energy per unit

Apply [§4.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1041---state-the-comparison). Suppose production without the improvement would be 100 equivalent units at 2 kWh each, using 200 kWh. The improved process uses 1 kWh per unit, so at the same output it would use 100 kWh and save 100 kWh. The first total is `A`, the second `H`.

At an induced output of 150 units, total use would be 150 kWh, a saving of 50 kWh against the 200 kWh counterfactual. The added demand would offset 50% of the 100 kWh fixed-output saving. At 220 units, total use would be 220 kWh, a net saving of −20 kWh and a 120% offset. That is backfire. At 200 units the old and new totals are equal. If the plant must save at least 50 kWh, the response may add at most 100 − 50 = 50 kWh ([§4.2](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1042---follow-the-responses-that-can-change-the-answer)). With no other load that allows up to 150 units. To promise the saving we need grounds that demand will stay within that limit or that the plant can and will limit output accordingly while honouring its other commitments.

Now suppose that without the improvement output would already have risen to 180 units. The comparison totals for 220 improved units are then 360 kWh without the improvement, 180 kWh with it at fixed output and 220 kWh with the response. The extra 40 kWh offsets about 22.2% of the 180 kWh fixed-output saving. An observed rise from last year’s 100 units to 220 would not by itself identify either the counterfactual or backfire.

Return to the case with 100 units of output without the improvement. Include 150 kWh for new equipment and transition in the same period. These costs arise at any output with the improvement and are absent without it. If output with the improvement reaches 150 units, the three totals are 200, 250 and 300 kWh. Fixed-output saving is 200 − 250 = −50 kWh. The response adds 300 − 250 = 50 kWh and total use rises by 100 kWh. The process still saves operating energy per unit. On the broader account there is no positive fixed-output saving from which to calculate a fraction offset. See [§4.3](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1043---return-the-consequence-to-the-actual-purpose).

**Which changes can we compare?** Apply [§4.2](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1042---follow-the-responses-that-can-change-the-answer). Suppose outside temperature can be mild or cold and the improvement cannot change it. Allow users of each arrangement to change the volume and mix of services they take. In mild weather, use without and with the improvement is 200 and 170 kWh. In cold weather it is 300 and 270. The saving is 30 in either weather condition. Comparing 200 in mild weather with 270 in cold weather would give the wrong sign for the effect at the same temperature. To save at least 20 kWh the plant can use at most 180 kWh in mild weather and 280 in cold weather. It meets the saving in either. If a new job would add the same load in either weather and leave other uses unchanged, the saving requirement alone leaves room for at most another 10 kWh before the weather is known. Who could commit that amount?

**What did the saving release?** Back at 150 units and counting only operating energy, a fixed electricity payment could stay due despite a saving of 50 kWh against the expected use without the change. A plant-wide cap on emissions is met if a justified upper bound for emissions per kWh times 150 kWh fits the cap and this is the plant’s only source. A cap per shift needs the corresponding shift totals or bounds. To offer a machine shift to someone else, check the machine time actually freed, other orders, availability of the equipment needed and who can reassign the shift ([§4.3](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1043---return-the-consequence-to-the-actual-purpose)).

**How well must we know the intermediate total?** Hold the estimates of 200 kWh without the improvement and 150 with the response, but drop the assumption of a constant unit rate. Suppose the saving at the original volume is positive. Has the response used up at most half of it? By [§4.3](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1043---return-the-consequence-to-the-actual-purpose) we need `150 ≤ 100 + H/2`. A lower bound of 100 kWh on `H` suffices. If instead the evidence also allows 80 kWh at the original output, the response could have used 70 of a 120 kWh saving. That exceeds half. The net saving stays at 50 kWh either way.

#### ECO.10:5.2 - An AI task becomes cheaper

Suppose a firm lowers the cost per accepted analysis and considers additional analyses. Establish which output is comparable, including acceptance and any required human revision or quality. Compare costs and resource use per accepted result, feasible volumes and the value to the work that receives them. Take one accepted analysis back through all the drafts, retries and human corrections it took. Include the effort spent on attempts that produced no accepted result when calculating the cost of the full service. Token count alone need not represent an accepted analysis. Use [§4.1](21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1041---state-the-comparison) to choose the unit.

If unit cost falls, the same expenditure may buy more useful analyses. Spending the full budget, using more electricity and using more hardware are separate consequences. Establish each from the corresponding resource account.

### ECO.10:6 - Bias-Annotation

A dramatic paradox can replace a causal account. Engineering optimism can assume fixed demand without saying so; pessimism can assume unlimited expansion. Preserve both the technical gain and the conditions of its economic response.

### ECO.10:7 - Conformance Checklist

Which result is needed: compliance with a cap, the change attributable to an improvement, the share of technical saving offset, or a resource someone can now use? For a cap compare measured or bounded use with the limit. For attribution use a supported comparison without the change. For the share offset, check the fixed-output saving and the response on the same resource account. For reassignment, establish what the recipient can command in time. Keep any conclusion that holds throughout the remaining uncertainty.

### ECO.10:8 - Common Anti-Patterns and How to Avoid Them

- **A unit saving is reported as a total saving.** Carry it through the relevant volume and other induced uses.
- **Every subsequent increase is called rebound.** Compare with what would have happened without the change.
- **Backfire is assumed for every efficiency gain.** Find the attainable response and its constraints.
- **A carbon, energy or cost figure changes meaning mid-calculation.** Keep each total and its conversion grounds separate.

### ECO.10:9 - Consequences

A comparison can preserve the engineering gain while showing the demand response and total resource consequence. A break-even threshold may settle a question about a bounded trial or operating limit. Report broader effects conditionally when the evidence does not support a precise rate.

### ECO.10:10 - Architectural Rationale

Physical input per useful result supplies one term in the economic account. The improvement can change feasible uses and actual demand, while other causes can change demand independently. Distinguish those effects to interpret total use for the receiving purpose.

### ECO.10:11 - SoTA-Echoing

[Brockway and colleagues (2021)](https://eprints.whiterose.ac.uk/id/eprint/171952/) compare evidence and models for economy-wide energy rebound. Their estimates depend on the scope and assumptions of the studies. The [FAccT 2025 analysis of AI rebound](https://facctconference.org/static/docs/facct2025-206archivalpdfs/facct2025-final37-acmpaginated.pdf) identifies possible AI demand responses and limits on attributing changes to efficiency.

Use the mechanism and boundary analysis at the level of detail the question requires. A fixed-output engineering calculation can suffice for a fixed-output question. Use a broader economic model when additional responses matter to the resulting finding or decision and the assumptions fit. Reassess the affected result when performance, demand, access, prices or the resource boundary changes. The comparison with a limit on the share offset in §4.3 follows from using the same intermediate total in both differences. It needs grounds for that total or adequate bounds on it where it affects the decision.

### ECO.10:12 - Relations

Use ECO.2 for price responses, ECO.3 for newly attainable exchanges and ECO.7 or ECO.9 for a selected shared-resource or rule question. Use PHY or MMP for models, OPS for flow and capacity, and MA or FIN for financial and cost comparisons. Use FPF choice or portfolio Methods if the receiving task requires a choice among alternatives. ECO.10 supplies the demand-response contribution to that comparison.

### ECO.10:End
