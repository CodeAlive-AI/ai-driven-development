## OPS.10 - Qualify Operating Capacity Under Variability

> **Status:** Stable


### OPS.10:0 - Use This When

Use this Method when demand, a proposed commitment, a queue policy or a resource change requires an answer about what the operation can support. Average utilization may look acceptable even though a deadline, skill requirement or protected service class cannot be met.

The first useful result is a capacity-and-service comparison for the actual demand, resource arrangement and horizon. It states usable resource time, required load, relevant variation, feasible alternatives, supported service consequences and uncertainty. It can establish a feasible option, a bound that settles the question, or a specific missing input.

Use an adequate existing result. When calculation is needed, start with a simple load/time bound and add the analysis the service question requires. Use OPS.9 when the limiting mechanism is itself unresolved. Use OPS.5 for an individual admission decision under an adequate capacity basis. A clinical staffing rule, engineering capability, labor condition or financial authorization is supplied by its own qualified practice.

When the needed calculation is missing, OPS.10.1 - Construct and Compare Operating Capacity Models develops finite, mean or probabilistic service consequences from the operating conditions. OPS.10.2 - Construct and Revise a Feasible Deadline Schedule develops resource sequencing, calendar placement and conditional time reserve for a finite delivery. Reuse an adequate calculation without repeating these constructions.

### OPS.10:1 - Problem frame

Capacity is useful only relative to a service, resource capability, operating conditions and time window. Nominal resource hours, accessible hours, hours usable by the required skill or configuration, completed service visits and accepted operating results are different quantities.

Variability matters even when totals fit. Demand can arrive together, service can take longer, a provider can withdraw access, a qualified person can be absent, or failed work can return. The operation may have enough total hours and still miss a deadline because the needed hours occur at the wrong time or require incompatible resources.

### OPS.10:2 - Problem

Average load divided by nominal capacity can conceal unusable time, setup, recovery, skill restrictions and rework. A favorable mean can also conceal long waits or losses for a protected service class.

The opposite response applies a sophisticated queueing model to every decision. That creates calculation effort and apparent precision without improving a bounded choice that a transparent schedule or stress scenario could already settle.

### OPS.10:3 - Forces

| Force | Practical tension |
| --- | --- |
| utilization and timely service | Keeping a resource busy can consume the slack needed to absorb a burst or recover. |
| simple estimates and changing conditions | A mean estimate is cheap; its validity can disappear when mix, timing or availability changes. |
| pooling and capability | Shared time can help only where the resource can perform the required service under its conditions. |
| capacity and reversibility | Extra capacity can be costly or slow to obtain; scheduling and batch changes can be cheaper but have their own consequences. |
| explicit reserve and apparent waste | Unused capacity can look inefficient while protecting a specified response or recovery scenario. |

### OPS.10:4 - Solution

#### OPS.10:4.1 - State the demand and service question

Name the accepted result, population, demand profile, horizon and service criterion. Distinguish a service-visit queue from the operation's final accepted-result population. State whether the question concerns a hard deadline for known jobs, a mean delay, a probability of completion, a protected response class or a bounded overload scenario.

Recover the initial unfinished work and its remaining service requirements. Preserve the customer's waiting origin when local release times differ. If a target is an existing commitment, keep its parties and authority; any change to the promise depends on its terms and the parties authorized to change it.

#### OPS.10:4.2 - Recover usable time and required load

For each necessary resource, identify capability, access, calendar, location, configuration and skill conditions. Deduct known unusable intervals only where they actually remove the needed service. Keep uncertainty about outages or absence separate from known deductions.

Trace the work each kind of demand calls for. Follow an order through its service steps or a standing duty through the intervals when cover is due, even without an order. For each resource count the time each visit would occupy it, allowing for visits several orders could share (OPS.10.1 §4.2). Include normal setup, joint-resource occupancy, expected or scenario-specific rework, recovery and other consequential load. Use unavoidable load to rule out a fit, scenario load for a particular history and expected load for a mean. State which effects are already included in a service-time estimate so they are not counted again as lost capacity. For a change in method or design, start from the [same conditions of use](../../engineering-dpf-suite/syse/02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions). Derive the internal calls for service again. What can now be done locally? Which calls arise together? What [continuing obligations](41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10142---construct-usable-service-and-a-first-load-bound) will each introduction leave?

Which resource can perform this work to the same standard? Allow for transfer time and the rate after transfer. Which results would the recipient accept in place of one another? Common units let us add hours or count results. Use the total as an interchangeable supply only to the extent that these substitutions work.

For a given workload to fit, the time it requires from each resource must fit that resource’s usable time in the window. Passing that bound is not enough when precedence, arrival timing, simultaneous resources or non-interchangeable classes can prevent a schedule.

#### OPS.10:4.3 - Choose the smallest adequate service analysis

| Receiving question | Appropriate first analysis | What it can establish |
| --- | --- | --- |
| Can these known jobs fit the actual windows? | A finite schedule using arrival, readiness, service, calendar and precedence data, or a necessary time/resource bound. | A feasible assignment; impossibility only when a necessary bound or complete valid search excludes the deadline. |
| What is a useful mean steady-state screen? | A queueing approximation whose population, service, routing, stability and dependence assumptions fit. | A qualified mean estimate, not a tail guarantee. |
| What happens under a specified disruption or burst? | A trace replay or explicit stress schedule, with actual policy and resources. | A conditional scenario result, not its probability of occurrence. |
| Does a changing or coupled operation meet a probabilistic service target? | A probability bound, stochastic model or qualified simulation of the relevant inputs and policy, retaining parameter and model uncertainty. | A conditional probability or bound. For actual service establish the input and model basis. |

For a single continuously available compatible server operating first-come, first-served, a finite calculation can be very small. Start with the time the server can take the first job after any earlier work. For simultaneous arrivals use the governing tie rule. If it leaves a choice, vary the order wherever that could change the answer. For each job in the resulting order, start is the later of its arrival and the time the server is free; finish is start plus service time; wait is start minus arrival. This assumes no other setup, interruption, precedence or resource requirement. Add those conditions to the schedule when they apply.

For a finite overload or changing regime, use a model that represents the initial state and the relevant time window. Correlated bursts, feedback, blocking, priorities and skill classes may require a different model. If specialist analysis is needed, supply the operating question and the conditions that analysis must cover.

#### OPS.10:4.4 - Test variability and the proposed change

When deciding whether to change the arrangement, compare the current arrangement with the proposed alternatives where they differ, such as demand/admission changes, timing, usable access, skill coverage, batch/setup changes, pooling or segregation, reserve, recovery and capacity acquisition.

Keep the result and service criterion fixed. Inspect arrival patterns as well as total demand, service and recovery variation as well as average duration, and common-cause losses as well as independent failures. Test plausible adverse conditions that could change the choice or the service claim supporting it.

A batching change may reduce setup time while delaying the first result or defect feedback. A pooled resource may improve a mean while changing a tail or protected class. A reserve must name the disturbance and capability it covers. A proposed schedule must not claim improvement by moving waiting outside the measured start boundary.

Use C.11.CRC for the finite comparison of consequences, resource cost, transition, reversibility and affected options. Keep a recommendation, provision of the resource, authority to use it and the resulting performance separate.

#### OPS.10:4.5 - State exactly what the result supports

Name each result as a hard bound, a feasible schedule under stated inputs, a stress scenario, an estimated mean, a percentile/probability forecast or an unresolved question. Attach the relevant uncertainty, data window and model limitations. Historical coverage of a target is not automatically its future probability.

For a consistently defined population with stable compatible averages, Little's relation L = λW connects mean in-system count, effective flow rate and mean time. Follow each arrival to the exit that counts for this measure. Keep return visits separate from new orders and include departures without completion where they end the wait. For a finite interval account also for work already present or still waiting at the end (OPS.15.1). The arrival/exit rate of service visits is not necessarily the rate of accepted final results. The relation is useful for consistency; it neither supplies a delay distribution nor makes a protective buffer sufficient.

If the available basis supports only a load bound, return the bound. If the question also requires a service result the bound cannot establish, identify the missing information. A missing distribution does not prevent a known infeasibility result or a useful conditional stress comparison.

#### OPS.10:4.6 - Return the capacity result and when to revisit it

Return demand and result units, horizon, usable capacity and load assumptions, the selected analysis, the consequences of any alternatives compared and the supported option, bound or unresolved question, and reopening conditions. Identify who can provide resources or take the decision, and what demand remains, where the intended use calls for it.

OPS.5 can use this basis for admission. OPS.8 can use it for release and protection. Use OPS.7 when capacity evidence bears on the feasibility or continued support of an existing commitment. Use OPS.13, or an appropriate method from the responsible service practice, to establish a wider credible service offer; the local capacity result alone does not supply it. If the operation cannot supply the result, identify the missing capability under those conditions. To change the system that must provide it, [specify the expected behaviour as tests](../../engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Before promising it, check when the changed arrangement can actually take over.

Reopen when mix, arrivals, access, capability, absence, failure/rework, resource coupling or the service criterion changes. Retain observations of actual performance so the next decision can test, rather than silently inherit, the previous model.

### OPS.10:5 - Archetypal Grounding

#### OPS.10:5.1 - PumpWorks: fit, reserve and a deferred package

In this constructed extension, four eligible test packages each require two consecutive rig-hours, including their normal setup, as a fixed requirement. In the next eight-hour horizon, this operation has access during hours 0–6; hours 6–8 are currently reserved for another use. This gives six continuous usable rig-hours. Permission and required configuration for the tests are current; release authority and SafetyQuestion-S19 remain separate.

The initial load is eight rig-hours, so all four packages cannot fit the six usable hours even before uncertain recovery. More ready packages or a larger buffer cannot remove that deficit.

For comparison, assume one adverse scenario: one of the planned packages needs a single consecutive two-hour repeat, after which it passes. The failed attempt is identified on completion and its repeat can run next under the current test conditions. This is a supplied scenario, not an estimated failure probability. The resource owner can offer hours 6–8 to this operation through a separate access and cost decision that accounts for the displaced use.

| Option | Usable rig-hours | Planned packages | Explicit reserve | Accepted test packages without repeat | Accepted packages in the one-repeat scenario |
| --- | ---: | ---: | ---: | ---: | ---: |
| current access, plan two | 6 | 2 | 2 | 2 | 2 |
| current access, plan three | 6 | 3 | 0 | 3 | 2, with unfinished load returned |
| extra access, plan three | 8 | 3 | 2 | 3 | 3 |
| extra access, plan four | 8 | 4 | 0 | 4 | 3, with unfinished load returned |

In the comparison of rig time, both eight-hour options have room for at least three accepted test packages in either stated scenario. Planning three and reserving two hours completes every admitted package in both. Planning four can deliver four without a repeat and leaves one unfinished if a repeat is needed. With six hours, planning two leaves the two-hour repeat available even for the last package. Planning three uses all six hours before any repeat and can leave one of those three unfinished. Compare the cost of extra access, the displaced commitment and the consequences of admitting work that may return unfinished.

If every admitted package must finish in either scenario, three packages and a repeat fit into eight rig-hours. Admitting three also requires qualified relief, incident coverage, recovery, funding and authority for the extension. If justified and authorized, admit three after securing those conditions and refer the fourth package to OPS.5. In the current case qualified relief is unavailable. Retain two starts and the two-hour reserve, even if extra rig time is offered. Send affected commitments to OPS.7. Any three admitted packages could need eight hours under the stated repeat condition. Return the remaining demand and any existing commitments for authorized disposition.

More than one repeat, a longer repeat, changed configuration or another loss reopens the comparison. A passed test package still does not settle the release decision for R42.

#### OPS.10:5.2 - Equal total load, different waiting

One continuously available server processes four one-hour jobs. There is no setup, failure, other resource or initial backlog.

| Scenario | Arrival times in hours | Start times | Waiting times |
| --- | --- | --- | --- |
| one burst | 0, 0, 0, 0 | 0, 1, 2, 3 | 0, 1, 2, 3 |
| one job per hour | 0, 1, 2, 3 | 0, 1, 2, 3 | 0, 0, 0, 0 |

Both consume four server-hours and finish the last job at hour 4. If the criterion is completion within two hours of arrival, two of four jobs meet it in the burst scenario and all four in the second. The difference follows from the stated arrival scenarios.

Measure arrival-to-completion time from the actual arrival. If a job waits for admission, starting its clock at admission omits that wait.

#### OPS.10:5.3 - Nominal beds and qualified capacity

A hospital's bed count is not the capacity for every care requirement. The receiving question may depend on the supplied clinical class, staffing qualification, equipment, cleaning readiness, access and synchronized availability.

Use the applicable clinical and staffing results to compare arrangements and state the resource-time or scenario result. If a required qualification is missing, identify which service capacity remains unresolved and the evidence or decision needed to establish it.

### OPS.10:6 - Bias-Annotation

| Bias | Consequence | Countermeasure |
| --- | --- | --- |
| nominal-capacity bias | Calendar presence substitutes for usable capability and access. | Recover the relevant service and resource conditions. |
| average sufficiency | Equal totals are treated as equal service. | Inspect arrival timing, variation and the actual service criterion. |
| double-counted loss | A failure is included in service time and again deducted from capacity. | State each estimate's contents and count the effect once. |
| precise-number confidence | A sophisticated model hides poor premises. | Match model scope to the question and qualify the result kind. |
| reserve-as-waste bias | Recovery capacity is removed to increase utilization. | Compare the named disturbance and service consequence. |

### OPS.10:7 - Conformance Checklist

1. Are demand, service visits, accepted results and the waiting origin distinct where they affect the calculation?
2. Does usable capacity include the actual capability, access, calendar and joint-resource conditions?
3. Does required load include relevant setup, recovery and rework without double counting?
4. Does the chosen analysis fit the finite/steady, deterministic/stochastic and dependence conditions?
5. Are the service criterion, uncertainty and adverse scenarios explicit where they affect the capacity claim or the option comparison?
6. Does the result distinguish its supported claim from resource provision, authority and a service promise?
7. Is the result sufficient for the question asked, or is the precise gap clear? Where a further decision depends on it, can its maker use it and tell when to reconsider it?

To make the calculation reproducible, trace the inputs to their sources or stated assumptions. Apply the specified rules and check that they give the reported result or, where a choice remains, show how to obtain the reported alternative. Assurance requires the empirical and professional basis appropriate to the claimed bound, model or forecast.

### OPS.10:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Total demand is below total hours, so the deadline is safe. | Timing, precedence or incompatible capability can prevent a schedule. | Show how the jobs fit together in the available slots (OPS.10.2). If one arrangement fails, try another. To rule out the date, use a bound or another argument that covers all permitted arrangements. |
| Use mean utilization as a service guarantee. | The wait distribution and relevant tail remain unknown. | State the intended service criterion and select a suitable analysis. |
| Treat a scenario as a probability. | Feasibility in one scenario alone does not establish how often the service succeeds. | Give the conditional result. For a target probability check whether a bound already settles it (§4.3). Identify the remaining probability information only where needed. |
| Treat every person or machine-hour as interchangeable. | Capability, configuration and access differ. | Compare usable service capacity by the relevant class. |
| Count repeats as additional delivered results. | Attempts and accepted outputs have different identities. | Keep load and result populations separate. |
| Buy capacity before establishing the limiting mechanism. | The added resource may not change completion. | Use OPS.9 where the treatment basis is unresolved. |

### OPS.10:9 - Consequences

The operation can distinguish known infeasibility, conditional feasibility and supported service uncertainty. Admission and protection decisions can use reserve deliberately rather than treating all unused time as waste.

The cost is maintaining resource and workload premises that can change. A modest schedule can be enough for a small finite decision; a consequential probabilistic promise may need substantial specialist modeling and evidence.

### OPS.10:10 - Rationale

Usable capacity, workload and service are related but different. A load bound can show that a required resource has too little usable time. If total hours fit, their timing and compatibility may still prevent delivery. A schedule answers whether that time can be used as needed. A service forecast adds a claim about uncertain outcomes. Keeping these questions separate prevents a cheap answer to one from being mistaken for an answer to all three.

### OPS.10:11 - SoTA-Echoing

| Practice question and selected line | Serious alternative, trade-off and pattern change | Source roles, limits and reopen condition |
| --- | --- | --- |
| Can average population and flow data establish timely service? **Adopt** compatible population accounting; **reject** using a mean identity as a tail guarantee. | Mean utilization cannot distinguish the two arrival scenarios in 5.2. A mean-flow identity can recover different mean times from compatible population data, but does not establish their two-hour completion fractions. Sections 4.1, 4.3 and 4.5 retain the service criterion and result kind. | [Little (2011)](https://doi.org/10.1287/opre.1110.0940) relates compatible averages of population, flow and time. Individual deadline performance requires additional timing information. The finite example provides the decision-changing contrast at comparable calculation effort. Reopen when the population, boundary, returns or required service claim changes. |
| What model should handle dependent arrivals and feedback? **Adapt** model selection to the actual temporal and network dependence. | A simple independent-input mean approximation is easier but can omit consequential burst structure. Sections 4.3–4.5 call for a suitable specialist model when the omitted dependence could affect the choice or the grounds for the requested performance estimate. | [Whitt and You (2022)](https://doi.org/10.1002/nav.22010) is a bounded model candidate: a single-class open single-server network with Markovian routing, nonrenewal arrivals and feedback, estimating mean steady-state performance through dispersion functions. It does not supply every service tail or transient solution. Reopen for nonmatching routing, classes, regime or service criterion. |
| Should the response be more capacity, pooling, or a different batch policy? **Adapt** finite comparison of setup, waiting, reliability and service effects. | Capacity additions can be lumpy; smaller batches and pooling can have different protected consequences. Sections 4.2–4.4 and 5.1 retain those costs and scenarios when deciding which arrangement supports the required service. | Reinertsen (2009), batch-size trade-offs, supplies a mechanism candidate. [Andradóttir et al. (2017)](https://doi.org/10.1016/j.ejor.2016.05.009) and [Cao et al. (2021)](https://doi.org/10.1287/opre.2019.1976) supply conditional pooling counterexamples. Their studied conditions are not transferable staffing or rig prescriptions. Reopen when capability, failures, batching or the service criterion changes. |

### OPS.10:12 - Relations

OPS.3 and OPS.4 supply the matching subjects, resource relations and qualified current observations. OPS.8 supplies the release/queue/buffer policy whose consequences are analyzed. OPS.9 supplies a supported limiting mechanism when choosing a capacity treatment depends on it. OPS.11 handles consequential cross-structure constraints.

OPS.5 consumes an adequate capacity basis for admission; OPS.6 continues permitted Work without treating the plan as performance; OPS.7 uses changed feasibility for an existing bounded commitment. OPS.13 and OPS.14 use the capacity basis with their own service and financial inputs to address the wider commitment and operating-consequence decisions.

Current FPF C.16, C.27.TA/C.27, C.11.CRC and C.11 govern measurement, temporal interpretation, finite comparison and choice. Field specialists supply the capability, labor, engineering, clinical, safety and financial premises for their respective uses.

### OPS.10:End
