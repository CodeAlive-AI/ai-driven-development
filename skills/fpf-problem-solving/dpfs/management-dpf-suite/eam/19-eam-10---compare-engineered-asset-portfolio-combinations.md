## EAM.10 - Compare Engineered-Asset Portfolio Combinations

> **Type:** Method
> **Status:** Stable

### EAM.10:1 - Problem frame

Use this pattern when choices about assets affect one another, even on a single asset. They may compete for the same funding, service capacity, people, outage window or other resources. One choice can enable, require or preclude another. Combining them can also change what they cost or deliver.

Begin with what was asked about the combination and which constraints apply to it. For one feasible programme, establish a combination that delivers the required service within the available resources. To recommend a preferred programme, compare it with the relevant alternatives. If the request concerns the full set of non-dominated options or the absence of a feasible one, cover the admitted choices. For an independent comparison of policies for one asset, start with EAM.9.

### EAM.10:2 - Problem

Ranking assets by condition or ranking projects by a benefit ratio can miss a better feasible combination. Options can be indivisible, mutually exclusive or dependent. A low-capital alternative at one station can release funding for a valuable option elsewhere, while separate project approval hides that interaction.

Adding standalone costs can also count shared preparation twice or omit a cost caused by the combination. Calling the difference a portfolio saving without identifying its cause leaves the decision dependent on an unsupported discount.

### EAM.10:3 - Forces

When allocating resources, compare what the eligible programmes offer while maintaining the required service. Modelling more dependencies can reveal a better combination but takes time and requires reliable inputs. Deferral can preserve a future choice. Whether the risk is acceptable depends on how the service will be sustained in the meantime and what happens if that plan fails.

### EAM.10:4 - Solution



#### EAM.10:4.1 - Define complete choices and different kinds of coupling


State the portfolio scope, requested result and horizon. Recover the alternatives and their eligibility from [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md)–EAM.9. Identify which choices are mutually exclusive, mandatory, optional or dependent, and why. Include continued use or no new work when it is a qualified alternative. An omitted asset can still matter through a shared service or resource.

Follow the service back to the equipment, connections and support it needs. For each proposed intervention, ask what must be disconnected, opened up, replaced or tested to do it and restore service. Include that work even if it belongs to another asset. Which steps could serve several interventions? Which other work becomes necessary or avoidable? Look back along the same dependencies for a different isolation, sequence or source of service. Have the relevant specialists qualify each changed arrangement.

Keep three effects apart. A prerequisite or an exclusion determines what can go together. A resource limit can rule out jobs that together require more than is available at the place and time of use. A joint consequence changes what the work costs or achieves in combination. One cause can have all three effects. For each effect establish which alternatives it concerns, what causes it, when it applies and what it changes (§5.1). [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md) supplies service and dependency conditions. A saving cannot establish technical eligibility.



#### EAM.10:4.2 - Construct the whole consequence account


Compare complete plans for the same required service, perspective and period. Include preparation, any work needed to make the interventions possible, temporary supply, operation and the cost of ending or continuing service. Use EAM.8 to follow later obligations or bound their consequences. Use the price and conditions for the whole package when they settle the choice. Obtain separate amounts and dates when they could change eligibility, preference or the next action.

**Could we keep the equipment?** Hold the service to users fixed. For each proposed change, trace the demand back through the altered installation. Use [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md#eam443---vary-drivers-and-form-coherent-scenarios) for loads that can coincide and [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md#eam64---solution) for the duty the remaining equipment can sustain. A reduction in total use may leave the critical peak unchanged. Reconsider continued use, refurbishment, size and replacement at the new duty. If a choice about that equipment changes the load or the support needed elsewhere, check the affected equipment together in the resulting configuration. Bring newly possible combinations into the comparison (§5.1).

**How long would each user lose service?** For each arrangement of the work ([EAM.11 §4](20-eam-11---time-asset-interventions-and-manage-dependencies.md#eam114---solution)), [test the fallback under the combined outage](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md#eam642---derive-the-disturbance-from-actual-dependencies). Through shutdown, switching, testing and return, [compare what can reach each user with what is due](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md#eam643---follow-service-through-recovery). Carry the remaining reserve forward. If a shortfall would breach a limit, try separating the outages or supplying that shortfall where and when it occurs. Include the time and work to put that supply in place.

For the same user and service, count time below the required level once. Use the union of the separate loss intervals only if it covers exactly the times when service falls short under the joint plan. Overlap can exhaust a common reserve or a bypass can prevent loss altogether. Join consecutive intervals of loss until service is restored. Check the duration of each interruption and the total over the applicable period. Apply the agreed charges per event, unit of time or unit of service lost. To find the quantity lost, add the amounts undelivered in the successive intervals. The amount may change even when the duration stays the same.

**What would we save?** Build the separate plan too. Could we do the work on distinct visits, restore service between them and still meet the undertaking? Price the work each plan requires, including any change of dates, temporary supply and effects on later maintenance. Count continuing costs once per plan. For a fixed charge per visit, the saving on visits alone is the charge times the number avoided across the group. Include any extra costs of sharing in the joint plan. For the net saving, subtract its full cost from that of an attainable separate plan. Reallocating an internal charge alone leaves the total payment unchanged.

A job can have a price even if it cannot deliver the service alone. Establish whose costs change, by how much and when. Where the group and each job have meaningful costs against the same baseline, take `ΔC = cost with the work − cost on the same baseline`. The cost interaction is `ΔC(group) − Σ ΔC(job)`. A negative interaction means the group costs less than the baseline plus the sum of the individual changes. The magnitude of that negative interaction gives the saving against separate execution only if that execution is feasible and adds exactly those changes (§5.1). [FIN.9 §4.2](../fin/22-fin-9---compare-capital-investments-and-allocations.md#fin942---compare-value-under-interactions-and-dated-constraints) shows why and how to check the payments as they fall due. Where only the package has a price, compare complete alternatives and leave the saving against separate work open. Keep unpriced service and environmental effects in [EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md). Recheck changed demand through [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) and recovery through [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md).

If a cheaper plan needs money too early, find what the supplier could prepare with the [advance we can afford](../fin/22-fin-9---compare-capital-investments-and-allocations.md#fin942---compare-value-under-interactions-and-dated-constraints). Could the supplier still secure the crew, parts and temporary service in time on those terms? Recheck the outage and later work before relying on the price. Keep a workable alternative available while the terms remain open.



#### EAM.10:4.3 - Test constraints and compare the feasible combinations


Write the constraints for the whole combination. Separate initial capital, initial operating expenditure and recurring operating allowances where they require different decisions. Follow each policy through [EAM.8](17-eam-8---generate-maintenance-renewal-and-retirement-alternat.md). When will it need funds, people and time for service interruptions? Check later commitments when they bind, even if the initial outlay fits (§5.1). Count each unit of an available resource once over the period for which it is committed. Allow for unused resources where permitted.

**Which later work will still be possible?** After each intervention establish the equipment condition and configuration, support still available and service already lost. Try the next duty and recovery with what remains. When would return to service still meet the terms? If completion exactly at a limit would be too late, work back from a feasible earlier return. When must we reserve access, order parts or secure funds? If you must commit to the service before inspection, choose preparations that will support the required response to every finding still possible. After inspection, change course only on information available in time to whoever can change the plan. Include any delay in passing the finding to them. If several parties can call on the same crew, use [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md#eam114---solution) to check which calls can coincide and how to cover them. [Do the same for the money](../fin/22-fin-9---compare-capital-investments-and-allocations.md#fin943---align-service-lives-and-preserve-later-choices). Releasing a crew or a reservation can close a later option even if today's service is unaffected.

For a request to find one feasible programme, return a combination that meets all applicable conditions. For the cheapest programme or the best value under a stated rule, cover the competing choices. A feasible option attaining a valid lower cost bound settles the minimum. To identify every option attaining it, also account for ties. For a single capital limit, see §11 for when a ranking of independent jobs suffices and how to choose that ranking. For enumeration over a finite set, take one option per required choice in every possible combination (§5.2). Identify the permitted no-work, single and combined choices from the service requirements. Exclude a class of options by a supported prerequisite or bound. Establish timing through EAM.11 when it could invalidate an otherwise eligible option.

For a larger problem, select an optimization or scenario method whose objective, choices, constraints and interactions represent the actual question. Specify what is selectable, which selections imply or exclude others, dated resource use and the joint effects. At each decision use only what the decision maker can then know. Require the same action in situations the decision maker still cannot tell apart. If responsibility changes, check what reaches the next decision maker in time. Carry the consequences of each action into later choices. Translate the recommended programme back into orders, reservations and service at each site. To claim it is best among the permitted arrangements, also check for missing alternatives. Show that every permitted competitor was covered by the comparison or could not improve on the recommendation. If a missing option could do better, include it on the same terms and compare again or limit the claim to the options examined. A mathematical optimum alone applies to the choices and assumptions in the model.

When the commission asks for a preference, compare eligible combinations using the applicable value criteria. Minimize total present cost if it captures the material differences or if the authorized rule gives it priority (EAM.9 §4). Keep the other trade-offs visible, including any choice still open among programmes of equal cost. To find all non-dominated programmes, discard one only when another feasible programme is at least as good on every relevant criterion and better on at least one. Account for the whole eligible set. A cheaper programme can leave less capacity for later use. Establish whether that capacity has a further use or is itself an objective.



#### EAM.10:4.4 - Explain the choice and the condition that could change it


For a request to find a workable programme, give one and show how its commitments fit together. If asked only whether one exists, a bound or other proof can suffice. A negative answer must exclude every permitted combination. If the evidence leaves both outcomes possible, identify what remains to be settled. For a preference, also explain which material alternatives it displaces. Which changes in demand, qualification, cost, funding or the work window could reverse the decision? Rebuild affected choices, including any previously ruled out on a premise that changed. Compare them under the same conditions, including changes that can occur together. Keep separate execution in contention where feasible. If sharing is uncertain, compare the plans with and without it. Before crediting completed jobs with a shared operation, establish which jobs actually shared it. If a saving is claimed, establish what work or cost that avoided (§5.1).

**What increase would first admit a better programme?** Suppose a programme is best at the current limit. Suppose also that one upper limit can rise, the full allowance may be used and all other conditions and comparisons stay fixed. Among the finitely many better programmes that meet every other requirement, find the least amount of this resource needed. Below that amount each better programme still fails. At that amount at least one becomes feasible. Subtract the current limit to get the required increase. If none meet the other requirements, no increase alone can help. To find the first increase that admits an additional choice at least as good, include ties and consider only choices excluded by the present limit. Repeat the comparison at the new limit, which may admit further choices (§5.2).

If several limits can move, keep the requirements of each programme together. For independent allowances that can only increase, find each excess over the current limits, using zero for a limit already met. Covering all those excesses admits that programme if it meets every other condition. Conversely, every newly admitted programme needs its own excesses covered. Taking the smallest increase for each resource across different programmes may admit none. If raising an allowance changes the work, its cost or its financing, compare the resulting plans afresh.

Return the requested finding or recommendation, the service and resource consequences it depends on and any uncertainty that can change its use to [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) and EAM.12. [EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) later returns observations to the premise they affect. Establish the facts required about shared work or report what remains unknown. For further inquiry, weigh what you could learn in time for the finding or choice against the full cost of finding out. If deferring a locally useful project improves the programme, explain how. Keep the technical assessment unless its grounds have changed.

### EAM.10:5 - Archetypal Grounding



#### EAM.10:5.1 - A shared operation changes the comparison


In this constructed comparison, the two interventions P and Q together can deliver the required service. Neither suffices alone. A different solution Z supplies the same service over the same horizon. Operating costs after the work, ending conditions and other material consequences are equal for P+Q and Z. All costs that differ are payable now. Either solution can be funded, so choose by initial cost. Amounts are in millions of euros.

Each job would cost 2.0, including 0.2 for mobilization. Z costs 3.9. The operator establishes that P and Q can be done in sequence on one visit, with one mobilization at 0.2. The operator can maintain service during that visit at no additional cost.

| Whole choice | Separate estimate | Joint adjustment | Comparable cost |
| --- | ---: | ---: | ---: |
| P and Q with one mobilization | 4.0 | −0.2 | 3.8 |
| Complete solution Z | 3.9 | 0 | 3.9 |

The whole P+Q estimate is `1.8 + 1.8 + 0.2 = 3.8`. Relative to no new work, the cost interaction is `3.8 − (2.0 + 2.0) = −0.2`. If two visits costing 4.0 in all are feasible, making one visit saves 0.2 against that plan (§4.2). Compared with Z at 3.9, the feasible joint plan saves an estimated 0.1 and can be chosen on that basis. To report the eventual expenditure, recover the work and charges incurred. To report a realized saving, also establish what the relevant alternative would have cost for the same service.

Now suppose that reopening the installation after the first visit requires temporary service costing 0.3. Neither job alone would require it. With the original job estimates unchanged, the interaction against those estimates is still −0.2. Suppose both plans remain feasible. The two visits now cost 4.3, so making one visit saves 0.5. With the original two-visit price but different payment terms, [can we still afford the single visit](../fin/22-fin-9---compare-capital-investments-and-allocations.md#fin95---archetypal-grounding)?

Return to the original prices and payment dates, with no need for temporary supply. Suppose incompatible access windows require two visits and two mobilizations. P+Q returns to 4.0 and Z becomes cheaper at 3.9. If instead the proposed shared visit fails the service condition, remove that arrangement as ineligible and compare any qualified two-visit arrangement with Z. A lower price for the shared visit cannot restore service. [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) establishes which visit arrangements are feasible. [EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md) compares their consequences.

Suppose three estimates each include €0.2 million for mobilization and one visit can serve all three jobs. Removing two charges reduces the sum of the estimates by €0.4 million. Deducting a charge for every pair would remove all three. Price any extra supervision or temporary service and check the alternative of separate visits before claiming a saving (§4.2).

NIST Handbook 135e2025, Table 7-6, compares building envelopes and heating and cooling systems over 25 years. With envelope E1, H3 costs $12,269 less than H2. With E3, H3 costs $1,975 more. Changing the envelope changes the cost of choosing H3 over H2 by $14,244. This comparison establishes a change in preference between H2 and H3. It supplies no price for separate work (§4.2).

A different difficulty arises with policy X in EAM.8 §5.1. At the end of year three the overhaul requires €0.90 million, a crew and an eight-hour window with temporary service. Even if the overhaul is funded, a second project might need the same crew during the only available window. Take both projects back to §4.3 even if their initial expenditure fits.

At CityWater, [taking A or C out alone](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md#eam651---a-sufficient-outage-and-buffer-bound) preserves the required 700 m³/h. Taking both out leaves only 500. Staggering them works with the single team (§5.2). Before reducing either estimate, check which preparations the team could share and which costs that would avoid. Before proposing overlap, find how to deliver another 200 m³/h throughout it and who could do both jobs. At Maupin, a temporary line carried power around the substation so crews could work together while customers still had electricity. If you propose a bypass, include its cost in your plan (§4.2).

Now consider two jobs that each interrupt delivery to the same users for two hours. Suppose service is lost whenever either job is in progress and resumes when neither is in progress. The limit is two hours per interruption and four hours in total. With an hour of overlap, three hours are lost in one stretch. That schedule fails the first limit. Restore service between the jobs and the two interruptions use all four hours permitted. That can work even on one visit. Check the time and cost of restoring service between jobs.



#### EAM.10:5.2 - The sixteen supplied CityWater combinations


The common CityWater application supplies two choices at each of four stations. Taking one per station gives 2 × 2 × 2 × 2 = 16 combinations before applying the limits (§4.3). Initial capital must not exceed €8 million, initial operating expenditure €0.60 million, annual operation €3 million and the available team/outage time twelve days. All amounts and eligibility results are constructed.

FFMK—refurbish A and B, modify C, continue D—uses €7 million capital, €0.50 million initially for operation, €1.85 million annually and eight days. Its present cost is €14.592284 million, the lowest among the declared eligible combinations. EAM.Application:2 shows all sixteen combinations.

Changing D alone to replacement gives FFMR. It needs €10 million capital and lowers present cost to €13.080344 million. It is infeasible at the €8 million allocation. Switching C to leased service permits D replacement within capital, but FFLR costs €15.350138 million overall.

What increase over €8 million would first help (§4.4)? Among the cheaper programmes in EAM.Application:2, FRMK needs the least capital, €8.5 million. An extra €0.5 million admits it. Compared with FFMK, it replaces B instead of refurbishing it. A can take days 1–2, B days 3–5, C days 6–8 and D day 9. Each station is back in service before work starts on the next. FRMK improves on FFMK at that limit, with present cost €14.537386 million. If the window also shrinks to eight days, the nine-day FRMK drops out and FFMK remains cheapest under the €8.5 million limit. Starting at eight days and €8 million, an improvement needs both the extra day and the extra €0.5 million. Every cheaper row needs at least that much of each. With twelve days and €10 million, FFMR becomes preferred. If instead D continuation loses its engineering qualification, remove the combinations that use it. FFLR becomes preferred at the original limits.

### EAM.10:6 - Bias-Annotation

A portfolio objective can conceal which users bear losses and which costs are left outside the model. Document material omissions and the authority for trade-offs. Model size and numerical precision do not establish that the options or consequences are complete.

### EAM.10:7 - Conformance Checklist

What would reach each user during the combined outage and through recovery? Can we still rely on the fallback? Check each interruption and cumulative loss against the applicable limits. Has changed duty opened or ruled out an option? Can we meet the resource commitments when due, including those for later choices?

For a saving from shared work, which separate plan could we carry out for the same service? What changes between plans, and have we counted each shared cost just once in the plan that incurs it? To rule out feasibility, have we excluded every permitted combination? For a preference, reproduce the comparison or bound from the figures and assumptions available to the recipient. Which alternatives does it cover? If asked for all the best options, have we accounted for ties?

### EAM.10:8 - Common Anti-Patterns and How to Avoid Them

Funding the highest-ranked items until money runs out can miss a feasible combination of different options. Evaluate the relevant combinations.

Two projects approved separately may rely on the same reserve. Check which projects can go together, whether they fit the shared limits and what the whole programme will cost and deliver.

A generic synergy percentage hides which work or cash changes. Compare the plans operation by operation where necessary. Fewer work orders may still entail the same visits at the same price.

### EAM.10:9 - Consequences

The portfolio can deliver more useful service or value within the available resources. This may displace some individually preferred projects. The recommendation depends on the eligible options, the model of their consequences and evidence of feasibility. Starting work requires the applicable authorization.

### EAM.10:10 - Architectural Rationale

A combination can change the duty that justified buying an asset or remove the reserve that made an outage possible. Choosing the best policy for each asset first can therefore discard a policy the service needs. Scheduling the selected work would leave that choice closed. Compare the ways of supplying the service while we can still change the equipment and the work together. For a small set, listing the combinations makes the assumptions and any omissions easier to inspect.

### EAM.10:11 - SoTA-Echoing

[NIST Handbook 135e2025](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf#page=134), chapters 4, 7 and 8, supports common-period costing and sensitivity analysis. Section 7.4 and Table 7-6 give the joint comparisons used in §5.1. The example treats any reduction in initial equipment cost from downsizing as negligible. Check that premise before pricing only the original equipment options. Federal rates and programme rules are outside this use. [RMI on the Empire State Building retrofit](https://rmi.org/resources/sparking_an_economic_recovery/) reports how reducing peak cooling load made it possible to refit the chillers in place. [Bonneville Power Administration on Maupin](https://www.bpa.gov/about/newsroom/news-articles/2020/20200514-grid-mod-bpa-minimizes-outages-and-lowers-costs) describes temporary supply during a shared outage. If retaining equipment depends on lowering the peak, establish that reduction at the installation under study. Before relying on a bypass, establish what it could deliver there.

[Olde Keizer, Flapper and Teunter](https://www.sciencedirect.com/science/article/pii/S0377221717301881) distinguish dependencies due to physical access, system performance, resources, deterioration and cost. These can lead to different decisions about the same outage. [Leppinen and colleagues](https://www.sciencedirect.com/science/article/pii/S0305048324001270) model which components must come apart together and optimize repeated maintenance decisions. Use that approach when the future cost of waiting or opening up the system again matters and the condition transitions and costs can be estimated. For a choice between qualified interventions we can often start with their access and service conditions. Obtain a revised maintenance policy if grouping changes remaining life or failure risk enough to affect the choice.

[FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) shows how to estimate the change in cash flows for a whole combination, including later spending to sustain the service. Its B+C example shows that a negative joint cash effect can reverse the allocation even when the combined initial funding remains feasible. For each plan that can be funded, check that the equipment and operators can deliver the required service.

NIST §7.5 ranks independent projects by savings per unit invested or adjusted internal rate of return and retains the constituent choices of a linked group. For a few indivisible projects, include those constituent choices when enumerating combinations that fit the remaining budget. For one capital limit and independent, divisible investments with constant returns to scale, [FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) explains ranking by value per unit of capital. Ranking can also settle a choice of independent, optional indivisible jobs with equal positive cost and additive value under that sole limit. To maximize total value, take the highest positive contributions that fit. Any other set of that size can be changed into this one by replacing contributions with higher or equal ones at the same cost. Leaving room for another positive contribution cannot be optimal. Different costs, minimum scale, interactions or later funding needs can defeat the ranking. Establish why it works before applying an asset score.

When enumeration becomes burdensome, consider an optimizer if the model represents the selection rules, interactions, dates and criteria that matter to the choice. If an uncertain dependency can change the choice, report it or obtain the missing evidence.

### EAM.10:12 - Relations

[EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md)–[EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md) supply supported policies and comparison criteria. [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) supplies applicable demand. [EAM.6](15-eam-6---assess-asset-capacity-resilience-and-interdependence.md) supplies service and dependency conditions. [FIN.9](../fin/22-fin-9---compare-capital-investments-and-allocations.md) supplies the joint financial consequences and tests funding by date. A changed payment condition can require a different work arrangement. [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) establishes timing. [EAM.12](21-eam-12---integrate-specialist-results-for-an-asset-recommend.md) receives the recommendation for decision. [EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) returns changed premises. [FPF C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) supports multi-criterion comparison, and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) supports proportionate additional inquiry.

### EAM.10:End
