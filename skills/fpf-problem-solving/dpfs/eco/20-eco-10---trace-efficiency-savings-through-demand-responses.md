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

#### ECO.10:4.1 - State the comparison

Identify the useful result and the resource, activities and period the decision concerns. Choose the unit by asking what two services counted as equal must both deliver. If the same number can conceal a different mix of jobs, quality or human completion work that changes the conclusion, keep the relevant types separate. To calculate total resource use from unit rates, apply each rate to the volume of its own type under that arrangement. Count a shared setup or run once when it serves several orders. A unit selected for billing can differ from the one needed to compare resource use.

For a cap, compare use over the regulated boundary and period with the allowed amount. An adequate reading or bound can finish the job. For the effect of an improvement, also establish how much service would be provided, with what quality and mix, in the comparable period without it. Account for cost, energy and emissions in their respective units. When the decision uses another unit, establish the conversion for this supply, boundary and period. A range for the emissions per unit of energy can already establish whether a planned change stays below an emissions cap.

For **rebound**, how much would the improved operation use if demand had stayed on its path without the improvement? Use the output, mix and quality expected on that path and the improved rates at that load. If that output is infeasible, justify any hypothetical comparison separately. This gives [the intermediate total](../../sections/09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question) `H`. Compare resource use without improvement `A` and after the response `B`. The fixed-output saving is `A − H`. Demand and other responses add `B − H`, which can be negative. [Revisit the comparison](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference119---did-the-work-change-or-did-different-work-come-to-count) when the mix changes. Include any new fixed burden in `H` and, if it persists, in `B`. Include equipment, infrastructure and transition in the totals they affect (PHY, MMP, OPS, MA, FIN).

#### ECO.10:4.2 - Follow the responses that can change the answer

Establish how the improvement affects feasible action. Users may buy more, producers may increase output, released funds may support other work, or a new activity may become practical. Identify constraints such as price, capacity, time, access rules or a resource cap. Use a demand estimate that fits the mechanism claimed.

Distinguish resource use in the focal activity from consequential use elsewhere. Add effects within the declared boundary, count each once and state which remain uncertain. Consider new modeling, causal inquiry or measurement when it could materially improve the finding, choice or intended use at an acceptable cost.

When both alternatives depend on a common driver, compare them under the same conditions. Suppose outside temperature can be mild or cold and the improvement cannot change it. Allow users of each arrangement to change the volume and mix of services they take. In mild weather, use without and with the improvement is 200 and 170. In cold weather it is 300 and 270. The saving is 30 in either weather condition. Comparing 200 in mild weather with 270 in cold weather would give the wrong sign for the effect at the same temperature. A bound that covers the paired differences can likewise settle whether the change saves enough. Support the pairing and the response from the situation when making a causal claim. With only the stipulated scenarios, report the conditional finding. [Grounds for a causal comparison](../../sections/09-part-c---kernel-extension-specifications/55-c-28---causaluse-cal-causal-use-questions-identification-and.md#c2843---common-causal-validity-screen)

For one unchanged service with resource use e per unit and output q, total use is e × q. Compare the improved total with total use in the counterfactual. Let q0 be counterfactual output and e0 and e1 the old and new unit resource requirements. If e1 > 0 holds constant across the output range and no other terms enter the account, equal total use occurs at q = q0 × e0/e1. This gives a break-even output under the assumptions. Demand at that output is a separate question. With varying rates, fixed costs or whole batches, compare full totals at attainable outputs. An exact break-even output may be unavailable.

#### ECO.10:4.3 - Return the consequence to the actual purpose

For a comparison of total use, state whether use with the response is below, equal to or above use without the improvement. When the fixed-output saving is positive and well defined, divide the response-induced change by that saving if the requested result needs the fraction offset. A fraction above one indicates backfire under this account. If H is known but the saving is zero or negative, report B − H directly. Without H, A and B give the total change B − A. Different values of H leave that change intact while altering the part attributed to the response. Give any supported bounds on that part. Identify the accounting boundary, since including new equipment or transition can change both the saving and the percentage.

For a resource cap, use the boundary in the rule. A single cap on the combined plant can be checked from the plant's total over the regulated period. Separate limits at each site or in each shift require grounds covering each one. A valid upper bound can settle several of them if it applies to all of them. If the decision also concerns reallocating capacity, trace who is entitled to use it. If the goal is useful growth, compare the additional output's value and cost. For a proposed policy, assess feasibility and effects on the parties concerned. A rebound estimate can inform those choices.

To offer the saving to another activity, trace what becomes usable by its recipient. A fixed electricity payment may stay due when metered energy falls. A reduction in machine time may release a shift only after other orders, necessary equipment and the holder's allocation rights are taken into account. For an actual cash saving, compare payments under the relevant terms on the two alternatives. For a feasible new assignment, check the receiving job's needs and deadline.

Return the supported total-use finding, its assumptions and any material unknown. If the task asks for a choice or operating limit, compare the feasible responses and state which conditions matter to that result.

### ECO.10:5 - Archetypal Grounding

#### ECO.10:5.1 - Half the energy per unit

Suppose production without the improvement would be 100 equivalent units at 2 kWh each, using 200 kWh. The improved process uses 1 kWh per unit, so at the same output it would use 100 kWh and save 100 kWh.

At an induced output of 150 units, total use would be 150 kWh, a saving of 50 kWh against the 200 kWh counterfactual. The added demand would offset 50% of the 100 kWh fixed-output saving. At 220 units, total use would be 220 kWh, a net saving of −20 kWh and a 120% offset. That is backfire. At 200 units the old and new totals are equal.

Now suppose that without the improvement output would already have risen to 180 units. The comparison totals for 220 improved units are then 360 kWh without the improvement, 180 kWh with it at fixed output and 220 kWh with the response. The extra 40 kWh offsets about 22.2% of the 180 kWh fixed-output saving. An observed rise from last year’s 100 units to 220 would not by itself identify either the counterfactual or backfire.

Return to the case with 100 units of output without the improvement. Include 150 kWh for new equipment and transition in the same period. These costs arise at any output with the improvement and are absent without it. If output with the improvement reaches 150 units, the three totals are 200, 250 and 300 kWh. Fixed-output saving is 200 − 250 = −50 kWh. The response adds 300 − 250 = 50 kWh and total use rises by 100 kWh. The process still saves operating energy per unit. On the broader account there is no positive fixed-output saving from which to calculate a fraction offset.

#### ECO.10:5.2 - An AI task becomes cheaper

Suppose a firm lowers the cost per accepted analysis and considers additional analyses. Establish which output is comparable, including acceptance and any required human revision or quality. Compare costs and resource use per accepted result, feasible volumes and the value to the work that receives them. Token count alone need not represent an accepted analysis.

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

Use the mechanism and boundary analysis at the level of detail the question requires. A fixed-output engineering calculation can suffice for a fixed-output question. Use a broader economic model when additional responses matter to the resulting finding or decision and the assumptions fit. Reassess the affected result when performance, demand, access, prices or the resource boundary changes.

### ECO.10:12 - Relations

Use ECO.2 for price responses, ECO.3 for newly attainable exchanges and ECO.7 or ECO.9 for a selected shared-resource or rule question. Use PHY or MMP for models, OPS for flow and capacity, and MA or FIN for financial and cost comparisons. Use FPF choice or portfolio Methods if the receiving task requires a choice among alternatives. ECO.10 supplies the demand-response contribution to that comparison.

### ECO.10:End
