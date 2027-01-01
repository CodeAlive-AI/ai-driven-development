## EAM.6 - Assess Asset Capacity, Resilience, and Interdependence

> **Type:** Method
> **Status:** Stable

### EAM.6:1 - Problem frame

Use this pattern when an asset option must meet demand through a particular arrangement, outage or disruption. The total installed rating appears sufficient, but the needed contribution depends on shared assets, access, timing or recovery.

Begin with the service criterion and one applicable capacity bound. Return the supported capacity and consequence account, including the condition that makes a proposed option fail. A simple calculation can be sufficient. Develop the dependencies and recovery intervals when they determine what service remains available.

### EAM.6:2 - Problem

Nominal ratings can be added even when the assets cannot supply the same service together. A fallback can rely on the same failed provider as the asset it is meant to replace. Normal-load adequacy and a successful isolated-outage calculation can then conceal loss of several contributions together.

Recovery also changes the answer over time. Enough stored reserve for one interval may be exhausted before another asset becomes usable. A single final recovery time hides that intermediate service failure.

### EAM.6:3 - Forces

Reserve capability and recovery provisions cost resources while protecting a specified service. Pooling can improve utilization but create common dependencies. More elaborate models can improve a consequential assessment, but unsupported detail cannot establish a probabilistic reliability claim.

### EAM.6:4 - Solution

#### EAM.6:4.1 - Establish the contribution being tested

Recover demand, required service, configuration and horizon. Keep quantities and time units compatible. [EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) can supply scenario demand and its place, period and driver conditions; [EAM.5](14-eam-5---assess-asset-condition-and-performance.md) can supply the applicable condition concern. Use [OPS.10](../ops/40-ops-10---qualify-operating-capacity-under-variability.md) or a specialist result to distinguish nominal capability from usable contribution.

State where the service must be delivered and which population or function it protects. An aggregate spare capacity elsewhere is useful only if the arrangement can deliver it where and when needed. Begin with a supply or load bound that the available inputs support.

#### EAM.6:4.2 - Derive the disturbance from actual dependencies

Work back from each delivery point through the equipment and support needed to keep it supplied. Compare the paths for different units and their backups against the installed connections and operating arrangements. Follow shared power, control, providers, access, storage or another asset's functioning to the service they enable. Explain which contributions cease, degrade or remain usable when a selected dependency is lost. Include a common dependency even when it crosses the portfolio's ownership boundary.

Test a fallback under the same disturbance. Which support does it still need? Count its contribution only while its power, control, connections and other necessary support are available. Independence from this failure is a claim about those dependencies (§5.2). Statistical independence needs separate evidence.

Choose adverse conditions for the decision being made. An assessment of one loss can settle a question confined to that loss. For a service promised across a range of disturbances, establish which calls on the same reserve can coincide and which conditions require different allocations. Follow changes of demand and recovery through the period for which each recipient is owed service.

Compare the alternatives under the disturbance and service criterion they must meet. An alternative may remove a dependency or introduce a new one. If whoever controls the reserve must commit it before knowing which call will arrive, try the allocation against the calls still possible at that time. To guarantee the service, there must be an allocation that works across those calls, or timely information and authority to act differently when needed. Finding a successful allocation after each outcome is known leaves that question open.

#### EAM.6:4.3 - Follow service through recovery

Divide the disturbance into intervals at which demand, usable contribution or restoration changes. Use times to usable service, including the necessary access, work, testing and return conditions. A repair-completion estimate alone may omit the time before the contribution can be used.

For continuous service, cover each interval’s shortfall. Where flows add, a constant shortfall times its duration gives the reserve volume needed. Check the delivery rate and amount available after simultaneous uses. Carry the remaining reserve forward.

Credit replenishment only when its route, rate, timing and operating conditions are supported. If flows or demand vary materially within an interval, refine the intervals or obtain an appropriate time-dependent result. A total-volume comparison alone cannot establish pressure, quality or other delivery conditions.

**When can we afford a break in service?** Establish whose interruptions count together and whether the limit applies to a single outage or to total lost time. Join adjacent intervals of continuous loss. Where an interruption is allowed, choose when and for whom to use the reserve. For each allocation carry forward time already lost in the covered period and the duration of any continuing outage. If the agreement limits the loss in any period of a given length, retain when each break began and ended. As the period moves, count only the part of each break that still falls inside it. Work back from later needs with the remaining allowance. Try placing the permitted breaks at different times. For each such plan count the deficits that must still be covered between breaks, using the rates, storage and replenishment for those intervals. Check that supply can reach each recipient in time. Keep enough in the right places for that continuation and test whether earlier needs can still be met. While calls are uncertain, identify who can commit the reserve. Try one allocation for all the calls that participant cannot yet tell apart (§4.2). Carry the resulting stock and interruption times through each possible outcome. At each later decision, identify who can act and what they can tell by then. Keep each participant’s response the same wherever their information is the same. Check that the responses work together. If a later obligation cannot be met, try a different response or go back to an earlier allocation. For a guarantee, keep a plan only if it works through the entire period on every permitted course. Before ruling out the asset arrangement, show that no permitted allocation can meet the service undertaking.

**When can we interrupt service again?** Suppose the agreement sets a maximum total time without service for a user in any period of a fixed length, with equality allowed. The service has met that limit so far. Slide the period forward. During a break, each minute lost adds a minute and at most one minute of earlier loss drops out. Between breaks the total can only fall or stay the same. So for finitely many breaks, check the period ending at each return to service and at the end of the assessment if service is still interrupted. Count each user's lost time once even when several assets fail together.

Suppose we plan one break of fixed length and service will continue until it starts. If it began now, when would service return? Take the period ending then. How much time does this break occupy within it? If that alone exceeds the limit, no start will do. Otherwise subtract it from the allowance. The earlier loss still in the period must fit in the remainder. If the earlier loss is too large, find how much of it must drop out. Count that much lost time from the oldest end of the period, skipping time in service. Move the left end to the instant the required amount has dropped out. The right end now tells us when service must return at the earliest. Count back the length of the break to find the first start that meets this limit. Later starts also meet this limit while service continues until the break. Check access, recovery deadlines and limits on individual outages separately ([EAM.11 §4](20-eam-11---time-asset-interventions-and-manage-dependencies.md#eam114---solution)). If another break intervenes, calculate again.

#### EAM.6:4.4 - Compare remedies and return the conditions

Compare additional capability, demand changes, sequencing, reserve, another fallback or changed recovery. Preserve burden and lost service moved to other users. An option that meets this scenario becomes a qualified candidate for the asset comparison, with its costs and remaining conditions.

Obtain a hydraulic, electrical, structural or stochastic result when that relationship determines the answer. Specify the arrangement, disturbance, required service and intervals it must address. A supported specialist result can replace an inadequate simple bound without restarting unrelated parts of the assessment.

Return the service envelope, failed scenario or precise missing result to [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md)–[EAM.10](19-eam-10---compare-engineered-asset-portfolio-combinations.md), and the relevant outage and recovery conditions to EAM.11. Stop when the receiving question is answered. Reopen on changed demand, dependencies, recovery support or operating conditions. Passing the selected scenarios supports only their stated scope.

### EAM.6:5 - Archetypal Grounding

#### EAM.6:5.1 - A sufficient outage and buffer bound

CityWater's North area has 1,000 m³/h usable capability before C is modified and needs 700 during the dry work window. Removing A's 200 leaves 800; removing C's 300 leaves 700. Each isolated outage passes the quantity bound. Removing both leaves 500, a 200 m³/h shortfall. Their individual feasibility therefore does not justify simultaneous work.

In an additional constructed variant, an independently qualified usable buffer contains 400 m³ and can cover that deficit at the required delivery conditions. The arithmetic gives 400 ÷ 200 = two hours. It cannot support a three-hour combined outage without another qualified contribution. The two-hour limit uses the qualified volume and delivery rate. Tank size alone cannot establish either, and water quality requires its own evidence.

After the selected 200 m³/h addition, normal North capability is 1,200 against the wet minimum of 1,100. To assess a loss of station, power or control, use a scenario or model that includes that loss.

#### EAM.6:5.2 - Shared failure and different recovery intervals

A separate constructed water system must continuously deliver 400 m³/h. Two units each supply a qualified 250 m³/h but share one feeder. An independent third source supplies 100 m³/h. Usable stored reserve is 300 m³, with delivery qualified for the deficits considered here.

A feeder loss removes both 250 contributions. One returns after one hour and the other after two. During the first hour, only 100 m³/h remains, so preserving service requires (400 − 100) × 1 = 300 m³. The reserve is exhausted at one hour. During the next hour, 250 + 100 = 350 m³/h leaves another 50 m³/h deficit. The arrangement fails the continuous-service requirement despite normal capability of 600 m³/h.

Adding another pump on the failed feeder would give no replacement flow until power returned (§4.2). Now consider a qualified additional 250 m³/h supply that can operate independently of this feeder loss and is usable after half an hour. The example assumes that its support and connection remain available.

| Interval after loss | Available contribution, m³/h | Required reserve rate, m³/h | Required reserve volume, m³ |
| --- | ---: | ---: | ---: |
| 0–0.5 h | 100 | 300 | 150 |
| 0.5–1 h | 350 | 50 | 25 |
| 1–2 h | 600 | 0 | 0 |

Before the first feeder-dependent unit returns, required reserve is 150 + 25 = 175 m³. The initial 300 therefore covers the stated intervals, leaving 125 m³; no replenishment is assumed. From one hour, the available contributions meet the 400 requirement. The added supply is a feasible response to this constructed scenario, to be compared with other supported remedies and their burden.

If the same feeder loss disables the added supply, establish when it can return. Return alongside the first unit at one hour preserves service. A later return leaves a gap once storage runs out. If it is independent but becomes usable only after 1.5 hours, the first hour exhausts storage and the next half-hour has a 50 m³/h deficit. Independence alone therefore does not establish timely service. Earlier availability, a further usable 25 m³ of reserve, a different restoration arrangement or another supported alternative could change that latter result.

Before relying on this calculation, establish the dependencies and the time to usable service for the system in question. The case establishes neither the probability of feeder loss nor the hydraulic feasibility of an unexamined network. [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md) and EAM.8 compare the supported remedy; [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) must retain its half-hour availability and restoration conditions in the time arrangement.

### EAM.6:6 - Bias-Annotation

Average service can hide a severe local loss. Inspect the protected population or location used by the decision. Dependency data can also overrepresent documented technical links while omitting access, providers or decisions that affect real recovery.

### EAM.6:7 - Conformance Checklist

Are demand and usable capability compared under the same conditions? Have the lost contributions and the reserve’s rate, amount and competing uses been accounted for while the disturbance lasts? Does the service conclusion combine these intervals for the recipients and period named in the undertaking? Is the assumed time to usable service supported well enough for that decision? Can whoever allocates the reserve make that choice with the information and authority available in time? If one allocation fails, could another use the permitted interruption differently?

### EAM.6:8 - Common Anti-Patterns and How to Avoid Them

Adding nameplate ratings can overstate joint capacity. Determine what service the assets can deliver together.

Calling unused capacity “resilience” leaves the protected disturbance unknown. State the loss or demand scenario and test what remains deliverable.

Using final restored capacity to cover an earlier deficit hides interrupted service. Follow the contributions and remaining reserve through the intervening intervals.

### EAM.6:9 - Consequences

A failed allocation can call for a different use of the reserve. An unavoidable shortfall calls for a change to the provision or the undertaking. The account shows which dependency or restoration premise changes the result, so the affected alternative or timing can be reconsidered. It remains conditional on the modeled service, dependencies and evidence.

### EAM.6:10 - Architectural Rationale

The same arrangement supplies normal service and responses to disturbance. Recovering its dependencies constructs the scenario; interval comparisons establish its service consequences. [OPS.10](../ops/40-ops-10---qualify-operating-capacity-under-variability.md) and specialist models supply applicable capacity reasoning, while EAM relates that result to asset choices and recovery conditions. A necessary bound and a sufficient supported scenario have different reach.

### EAM.6:11 - SoTA-Echoing

For a named outage, first use the qualified capacity/service reasoning in [OPS.10](../ops/40-ops-10---qualify-operating-capacity-under-variability.md) and an applicable supply or duration bound. If an upper bound on how long the available supply could cover the deficit falls short of the required duration, rule out that proposal under the stated supply conditions (§5.1).

[IAM Anatomy v4, §7.5.6, pp. 66–67](https://theiam.org/media/5615/iam-anatomy-version-4-final.pdf#page=66), relates disturbance to the extent and duration of service loss and recovery objectives. [GFMAM Landscape v3, §3.9](https://gfmam.org/sites/default/files/2024-06/GFMAM_AM_Landscape_v3.0_English_2024.pdf#page=45), distinguishes asset and organizational resilience. The dependency and recovery construction above adapts those concerns to an asset choice: trace which contributions a single failure could interrupt together and when each replacement could actually supply the service.

For consequential water-network relationships, extended-period hydraulic analysis is a stronger alternative. The US EPA's [EPANET capabilities and hydraulic modeling description](https://www.epa.gov/water-research/epanet) covers pressure, flow, tank levels and controls. Obtain such a result when deliverability or changing network behavior remains unqualified. Reuse an applicable existing result where available.

Use a bound when it settles the service question. When the answer depends on which contributions can fail together or return at different times, trace those dependencies and compare the service available in each interval. Neither substitutes for an unresolved hydraulic relationship or failure-probability estimate. Reopen the choice of method when controls, demand, reserve delivery or restoration conditions change the answer beyond the current model's reach.

### EAM.6:12 - Relations

[EAM.4](13-eam-4---assess-demand-and-service-need-for-asset-decisions.md) supplies demand and [EAM.5](14-eam-5---assess-asset-condition-and-performance.md) the condition concern. [EAM.7](16-eam-7---generate-ways-to-supply-an-asset-dependent-service.md) and EAM.8 use a required contribution or recovery alternative; [EAM.9](18-eam-9---compare-asset-alternatives-and-reconcile-decisions-w.md) and EAM.10 use the resulting service and dependency constraints. [EAM.11](20-eam-11---time-asset-interventions-and-manage-dependencies.md) consumes the interval-specific outage and recovery conditions. [OPS.10](../ops/40-ops-10---qualify-operating-capacity-under-variability.md) supplies qualified capacity reasoning, and [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) supports compatible quantities and uncertainty.

### EAM.6:End
