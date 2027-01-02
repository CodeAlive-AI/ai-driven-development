## OPS.8 - Coordinate Queues and Buffers

> **Status:** Stable


### OPS.8:0 - Use This When

Use this Method when items wait across service or resource boundaries, a downstream activity is starved despite full boards, or you need to determine whether the release and buffer rules protect the operating result. It is especially useful when teams optimize their own columns while unfinished inputs accumulate elsewhere.

Ask **which work is ready for the service, which work is waiting for something else, and what loss calls for protection**. The first useful result is a bounded queue-and-buffer policy: eligible population, ordering and release rules, protective purpose and amount where justified, replenishment action, exception authority, and a condition for reconsideration. A useful result can establish eligibility and release rules while returning an unresolved sizing question.

Use OPS.5 for one admission decision, OPS.6 for the next permissible Work in an admitted case, and OPS.7 for a local priority or existing-commitment decision when the shared policy remains adequate. Recover confused subjects through OPS.3. A numerical service or protection claim whose uncertainty matters also needs OPS.10.

### OPS.8:1 - Problem frame

An operation may contain several queues and joins. A release needs a tested configuration, a safety result and an authorized decision; a shipment needs product and documents; a case may need more than one specialist contribution. Completing one contribution does not make the whole result ready.

A queue is a selected waiting population eligible for a named service, ordered under a stated policy. A buffer protects or decouples something against a specified disturbance. A board column can describe either, both under separate rules, or neither. Identify which items are eligible for the service and what, if anything, the arrangement protects.

### OPS.8:2 - Problem

Local limits can hide unfinished Work beyond a board boundary. Conversely, removing every visible queue can eliminate the ready supply that protects a costly or time-critical activity. Starting more items may increase incomplete kits while the activity needed for completion still lacks usable inputs.

Coordinate release, readiness, ordering and protection together, while preserving the distinction between a customer's waiting time and the waiting visible at one service station.

### OPS.8:3 - Forces

| Force | Practical tension |
| --- | --- |
| less started Work and reliable replenishment | A small started population can reduce congestion, but too little eligible supply can leave an important resource idle. |
| local autonomy and joins | A team can finish its own contribution while the receiving activity still waits for the rest of its kit. |
| small batches and setup burden | Smaller transfers can expose problems sooner; frequent setups or transactions can consume scarce time. |
| pooling and differentiated service | Sharing eligible demand can reduce idle capacity while changing failure exposure, priority, tail delay or fairness. |
| simple rules and protected conditions | A common dispatch rule is easy to use, but clinical, safety, compatibility and contractual conditions may require distinct treatment. |

### OPS.8:4 - Solution

#### OPS.8:4.1 - Fix the result, service boundary and population

Name the continuing result and its acceptance conditions, the service or resource in question, and the horizon. Reuse the operating focus and current subject account when they fit. Distinguish demand, an admitted matter, a work item, a service visit, a batch and an accepted result. One matter can require several visits; failed or repeated visits are not additional accepted matters.

State the event from which end-to-end waiting is counted. Define ready-queue membership by the inputs, permission, capability and access required for the next service. For each decision, establish which permissions must hold then and how far the evidence you have covers the intended use (§5.1). Keep upstream waiting, blocked matters and work already in progress visible under their own rules; excluding an item from the ready queue does not erase it from the operation's load or commitments.

#### OPS.8:4.2 - Recover incomplete joins and ready supply

At each handoff that affects the result, establish which inputs the receiving service can now use. Match the required inputs to the same configuration, case or result. Record the missing input and its supplier when the kit is incomplete. Inspect arrivals and eligibility changes over time, not just one queue snapshot.

Ask what the next operation needs to start and what only that operation can produce. Requiring its output in advance would prevent the work. A finding can make several jobs ready at once. When it changes, [check which uses still hold](02-ops-reference-1---start-from-a-difficulty-in-continuing-oper.md#opsreference16---use-changed-conditions-to-choose-and-revise-the-parts), who can tell in time and which work is still needed. For each affected job, is it the input, the operation or the basis for accepting the result that has changed? [Follow the decision at the test rig](36-ops-8---coordinate-queues-and-buffers.md#ops851---pumpworks-twelve-matters-four-ready-test-packages).

Where several actual structures interact, use OPS.11 to recover the relevant coupling. A local “Done” label is insufficient evidence that a receiving service has its inputs.

#### OPS.8:4.3 - State what each buffer protects

Consider a late delivery, a burst of orders or loss of a resource. Follow the work to where a shortage or too many simultaneous starts could put the result at risk. If protection is needed, identify what would let the work continue. Measure a reserve by what can be used there or a limit by what it must keep from building up.

| Arrangement | What its policy controls or protects | Useful quantity |
| --- | --- | --- |
| ready-work buffer before a selected service | service continuity during replenishment delay | eligible service load, related to the resource's operating calendar |
| inventory reserve | availability of specified material under replenishment and consumption uncertainty | usable quantity by material, location and condition |
| capacity reserve | response or recovery when load or availability changes | usable resource time with the necessary capability and access |
| limit on started items | congestion and exposure from concurrent unfinished matters | items under an explicit start/finish boundary, with load differences retained |

For the selected arrangement, state the shortage or disturbance, the consequence of failure, who replenishes it, what consumes it, and which signal calls for replenishment or another response. A customer's commitment has its own parties and conditions; it does not automatically put the item in a protective buffer. Distinguish the time for which ready work will keep the operation busy from [how late the work can finish without delaying delivery](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10244---derive-time-reserve-and-conditional-criticality). Increasing one can reduce the other.

Work backward from the next shortage: when must replenishment become eligible, how long do recognition, request, authorization, supply and receiving checks take, and what other work needs the same performers or resources? Choose a trigger that leaves that whole response available. For continuing service, also recover the quantity supplied per request, the earliest permitted next request, any overlap limit and the supplier’s capacity. Follow successive consumption and replenishment events: the available eligible load must cover consumption until the next replenishment is eligible for use, and replenishment must sustain the required pace. More initial stock can cover a finite gap but cannot correct a continuing supply deficit. Distinguish material ordered, delivered and actually ready. A late-response signal needs a permitted alternative, such as different supply, protected capacity or an explicit service revision.

#### OPS.8:4.4 - Compare policies by their operating mechanism

Use an existing policy when its eligibility, release and protection rules suffice. Where a choice remains, compare it with a feasible alternative before examining more elaborate policies.

- If incomplete kits create downstream starvation, coordinate the missing inputs and release into the receiving service only when its kit is ready.
- If excess starts congest the relevant operation, compare a whole-boundary release limit with the existing local limits. Count unfinished matters that crossed local board boundaries.
- If a supported constraint needs protection, relate release and replenishment to its usable pace. Use OPS.9 when the constraint itself is uncertain.
- If pooling is proposed, test service compatibility, routing, resource failures, priority and the service criterion that matters. Also ask whether ownership, visibility of waiting work or interruption changes the performer's processing and checking behavior. Use the same acceptance criteria and protected classes. For a comparison at a specified achieved quality, compare work that meets that condition. For the effects of pooling on the service, include changes in achieved quality and count requests whose results failed acceptance. Fixed service-time analysis remains useful when that premise is supported; otherwise weigh the cost of checking how dispatch affects service against the value of that answer before rollout.
- If batch size is the lever, compare setup or transaction burden with waiting, holding, feedback and rework consequences. Transfer batch and processing batch may differ.

Keep the result sought and the origin of end-to-end waiting fixed. To compare effects on the service, start with comparable external demand. Include what each policy leaves outside the service, delays or fails to deliver (§5.4). Reducing a downstream queue by holding demand just outside its measured boundary is not an end-to-end improvement.

**Which start does a vacancy allow?** If you control both individual items and the packages that supply them, identify the event that removes each from its own queue. When the limiting operation takes an item, compare the eligible load left with what will be needed until more arrives. That can call for releasing another item into preparation. When the team takes the last item it needs from a package into its process, a place can open for a new package in the queue **before the team**. The earlier package may still occupy the team and count against a limit on unfinished work. Before admitting the next, check both limits and the remaining load. Use this rule only where packages leave that queue when that team takes its last item. If the place is held until acceptance, wait for acceptance ([§5.2](36-ops-8---coordinate-queues-and-buffers.md#ops852---a-small-protection-calculation)).

**Is the place still free?** Count departures at the boundary that the rule governs. A departure can free a place once. A report can be duplicated, arrive late or never come. Who can admit work before this report is used? At admission, account for places already occupied or promised. If [several agents may commit the same place](28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan), give one the right, divide the available places in advance or make the check and reservation one joint decision. If a missed release could interrupt supply, arrange an independent check while there is still time to replenish. For [repeated calls to a platform](../../engineering-dpf-suite/syse/47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable), check the effect of the original call.

When earlier work can revisit a resource after the release signal, [OPS.8.1 - Choose Work-Release Rules When Earlier Work Can Return](37-ops-8-1---choose-work-release-rules-when-earlier-work-can-re.md) constructs the release decision with that remaining or contingent demand. When auxiliary work could occupy an idle reserve, [OPS.8.2 - Use Protective Capacity While Keeping It Available](38-ops-8-2---use-protective-capacity-while-keeping-it-available.md) constructs its interruption or completion and the return to protected service. Reuse an adequate existing arrangement when the proposed use changes none of its relevant conditions.

#### OPS.8:4.5 - Size protection only to the supported use

Translate the supported replenishment delay into the amount consumed during it, using the protected activity’s calendar and rate. [Calculate coverage](36-ops-8---coordinate-queues-and-buffers.md#ops852---a-small-protection-calculation) from the work still usable when it is needed. For a fixed finite sequence of calls on one stock of interchangeable units that stay usable until consumed, and fixed replenishments, tally the units to be consumed up to and including each call and subtract the replenishments already usable then. Decide which event counts first at a tie. The largest positive shortfall is the opening stock you need, or zero if there is none. Any smaller stock fails at a call and that much covers every call, provided you can store it and the deliveries fit. If the opening stock changes the calls or deliveries, work those out again under the rule. For a repeating policy (§4.3), what must be true when you next ask for supplies? Include permission to ask again and any earlier request still open. If you start with those conditions, cover the whole interval and recover those conditions by the next request whatever happens within the promised range, the same argument applies again. For a service probability, first check what the possible scenarios already decide. A policy that meets the criterion in every admitted scenario meets any probability floor up to one on that domain. If some scenarios fail, sufficient probability bounds or a qualified model of the operating conditions can settle the threshold.

Compare the carrying, delay and attention costs of more protection with the consequences of shortage. Include unusable or expired stock, changing case mix, correlated demand, failures, recovery and competing service classes where they change the choice. Use OPS.10 for a capacity or service comparison or a model-qualified distributional claim. For jobs of one slot whose due times differ, [find the capacity needed in the most demanding block of slots](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10243---place-the-work-and-distinguish-the-resulting-conclusions).

A relation among average population, arrival rate and time can check consistent units and accounting. It cannot determine a protective percentile or establish that a buffer never empties. If replenishment behavior or shortage consequences are unknown, keep the part of the policy that is supported and return the exact missing sizing input.

#### OPS.8:4.6 - Return and operate the bounded policy

State the eligible population, ordering rule, release condition, any protective amount selected or still unresolved, replenishment signal and action, exception authority, affected commitments, and review condition. Use the operation's existing account when it can carry that information.

For a trial, state its horizon, monitored consequences and withdrawal condition. Observe whether the policy changes accepted results, total waiting, starvation, rework, burden and protected service classes. Keep the population and waiting origin visible when using a column count. A demand, eligibility, replenishment, access or acceptance change can reopen the policy before the scheduled review.

### OPS.8:5 - Archetypal Grounding

#### OPS.8:5.1 - PumpWorks: twelve matters, four ready test packages

In this constructed case, PumpWorks coordinates weekly evidenced controller releases and incident response. Across five eight-hour rig-access windows, its history shows 20 hours of test execution, 4 of setup, 4 of unavailability and 12 with no eligible job. The final board snapshot contains twelve matters. Four test packages are ready and require eight rig-hours under their current estimates.

The snapshot puts four packages in the ready queue with an estimated eight rig-hours of work. The log records twelve open hours without an eligible job. To tell whether work was waiting then, match requests to those hours. The twelve matters on the board belong to different kinds of work. To decide what limits accepted releases, follow the packages through acceptance (OPS.9).

The immediate policy is to book and dispatch only packages whose next-test inputs, permission and access are current; track the remaining matters by their missing inputs; and retain their waiting in the end-to-end account. The existing authorized priority rule orders the eligible packages. No new buffer quantity is claimed until replenishment and shortage consequences are known.

ReleaseCandidate-R42 lacks test evidence T9. If the inputs and lab-test permission for T9 are current, that missing output is not a reason to mark the test itself ineligible. SafetyQuestion-S19 and release authority remain separate conditions for the later release decision.

If the service missed a release, use OPS.9 to distinguish late readiness from insufficient usable rig time for that release. The return to OPS.10 is the eligible-load and access-window comparison, including recovery and rework. OPS.11 handles ProviderChange-P8 when its access decision changes those windows. The first policy can be used while those wider questions remain bounded and explicit.

#### OPS.8:5.2 - A small protection calculation

A service has one qualified resource, consuming one unit of ready service load per open hour. Its coordinator has a supported planning scenario in which replenishment can be interrupted for two open hours, and no other resource can serve that class. A two-unit ready buffer covers that interruption if service demand and eligibility remain as stated.

Keeping only one unit leaves one open hour exposed in that scenario. Keeping four units adds no coverage needed for the specified two-hour interruption, although another supported disturbance might justify it. If that interruption can instead last four hours, the two-unit conclusion reopens. For continuing service, check how many eligible units each request supplies and when another request can be made.

In a two-hour planning scenario, each ready unit is a one-hour job. At hour 0, A and B are eligible; replenishment is authorized and requested before A starts. The rule requests the next two jobs when two unstarted jobs remain immediately before dispatch and no earlier request is outstanding. For each such request, the supplier can make the next pair eligible within two open hours. Setup, receiving checks and access are included in that bound; they use separately available support, not the protected resource. Assume that eligibility also closes the request and that, at a tie, both take effect before the dispatch check. Then each pair is ready and the next request can go out by the time the two current jobs finish. The same argument applies at each two-hour boundary.

In the supplied sequence, A runs 0–1, B runs 1–2; C and D arrive and pass their receiving checks at 1.5. Although no unstarted job remains from 1 to 1.5, B is still running: there is no service starvation. At 2, C and D are ready, the earlier request is closed, and the next pair is requested before C starts. It becomes ready at 3.5; C and D run 2–3 and 3–4. This return demonstrates two cycles under the supplied trace. The observation burden is one request/acknowledgement and one eligibility confirmation per pair; an existing dispatch record can carry both.

Now, at 1.25 the supplier reports that C and D cannot be ready before 2.5. The coordinator has no approved substitute. A and B still finish by 2; service then waits at least half an hour, and C cannot finish before 3.5. A promise of three completions by 3 cannot be met under these conditions and needs the OPS.13 service decision.

Suppose each pair can take 2.5 hours. Even with three initial jobs and permission to request the first pair at 0, that pair can arrive at 2.5. At the next dispatch (hour 3) both remain unstarted. The next pair requested then can arrive at 5.5, leaving a half-hour gap. Try requesting three jobs before dispatch when three remain unstarted and no request is outstanding. With three initially, a reliable 2.5-hour supply of three leaves the next group ready before each three-hour cycle ends. The two-job promise does not cover this. Check the supplier’s commitment, receiving capacity, stock and coordination costs. If unresolved, retain the finite coverage and report the risk to whoever can act on the continuing service commitment (OPS.7).

**Which queue has room?** Change the rule. A team prepares and runs tests. Of the three tests in package P, two are ready. The rig takes the first. To keep the rig supplied, the team now takes the last unprepared test from package P into preparation. This opens a place for another package before the team, although P still needs preparation, a run and a verdict. Suppose the overall limit counts a package from admission to that queue through acceptance. With only one package allowed, P still blocks the next admission. With a second package permitted, check capacity including [possible repeats](37-ops-8-1---choose-work-release-rules-when-earlier-work-can-re.md#ops8142---recover-known-work-and-possible-returns). The rig can need more tests while the team cannot yet take a new package ([§4.4](36-ops-8---coordinate-queues-and-buffers.md#ops844---compare-policies-by-their-operating-mechanism)).

Let the waiting queue hold one package and let the overall limit be two. On learning that the last test of P went into preparation, the dispatcher commits the free place to Q. Another dispatcher receives the same news. The place is spoken for even if Q has not arrived. Acceptance of P can release capacity under the overall limit. It does not free Q’s place in the waiting queue. To admit R, check both limits again.

#### OPS.8:5.3 - Patient waiting is not one interchangeable queue

A hospital coordinator receives qualified clinical eligibility and priority for a particular resource class. The operating queue includes only cases that can use that service under those conditions. Patients awaiting a different clinical decision or capability remain visible in the wider waiting account.

Coordinate the resource queue using the applicable clinical eligibility and priority. Establish any required consent or treatment decision through its qualified holder. Pooling unlike service classes is not justified merely because the combined list is shorter.

#### OPS.8:5.4 - Pooling can change how people serve the queue

Consider two qualified diagnostic practitioners serving interchangeable routine requests for two hours. A separate protected urgent-service arrangement and the same diagnostic acceptance criteria remain unchanged. With two assigned requests each, the supplied dedicated-queue trace takes 60 minutes per request and completes four accepted results by hour 2. A fixed-rate pooling calculation predicts the same four, with potential benefit when the assignment becomes unbalanced.

The proposed common queue removes each practitioner's visible pending count and makes assignment negotiation part of every pickup. In a constructed matched replay, each request now consumes 60 minutes of diagnosis plus 12 minutes of that coordination; checking is unchanged. Only two results finish by hour 2. If both practitioners can continue uninterrupted, all four finish at 2.4. The change has not provided four timely accepted results, even though the jobs remain compatible and total demand is unchanged. Do not roll out that policy for the four-result commitment. Retain the current arrangement, or test a pooled policy with explicit pickup ownership and visible pending load before claiming that it preserves the earlier rate.

The comparison itself needs time: here 30 minutes to agree the comparable requests and quality check, and 10 minutes of independent observation per arrangement, in addition to the observed service work. Those supplied costs belong to the choice, as do transition and training if a revised pool is tried. For speed on the same work, use comparable cases, staffing and quality. For the whole service, keep the external demand and required service comparable and include any change in which requests enter, wait, return or finish under each arrangement. Account for learning and other conditions that could explain the change. The stipulated times establish the consequence of the specified coordination work. Evidence from operating use is needed to attribute an actual service change to the queue arrangement. When automated service has a stable rate and dispatch changes none of these behaviors, the fixed-rate model can be sufficient for the planned comparison.

### OPS.8:6 - Bias-Annotation

| Bias | Consequence | Countermeasure |
| --- | --- | --- |
| board-boundary bias | Waiting disappears when an item leaves a local column. | Retain the operation's population and waiting origin. |
| zero-buffer ideal | Protection is removed together with avoidable congestion. | State the disturbance and shortage consequence before changing the amount. |
| complete-kit absolutism | Every future result is demanded before any useful action can start. | Define readiness for the next service, not for the whole case's eventual completion. |
| local-utilization pressure | More starts create incomplete kits and downstream waiting. | Inspect the accepted result and receiver-ready inputs. |
| pooling optimism | Mean efficiency hides class-specific or failure-related loss. | Compare the actual service criterion and resource assumptions. |

### OPS.8:7 - Conformance Checklist

1. From the result due and the entry and exit rules for this service, identify the items eligible and waiting for it now. Account separately for the other unfinished work (§§4.1–4.2).
2. Does readiness describe inputs for the next service without requiring that service's future output?
3. Does every selected buffer have a protective purpose, units, replenishment action and shortage consequence?
4. For a proposed change, does the comparison with the current arrangement use total waiting and accepted results?
5. For any protection that needs sizing, is the amount justified for the stated scenario or distributional claim, or is the missing sizing condition clear?
6. Follow a disturbance from its first available signal through the authorised response. Can the participants protect the commitments affected or reopen the policy in time (§§4.3–4.6)?

These questions help identify whether the policy specifies usable actions. Assurance additionally requires the case evidence, capability, permission, load and uncertainty basis needed for the particular protection or service claim.

### OPS.8:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair |
| --- | --- | --- |
| Count every board item as ready supply. | Some items lack prerequisites or use another service. | Match each job to the next service. Count jobs with usable inputs and permission separately from those still waiting for them (§4.2). |
| Treat commitment as buffer membership. | A promise does not establish eligibility or physical protection. | Check what the customer is owed. Then check what the arrangement actually protects against and which ready jobs, materials or capacity are available for that purpose (§4.3). |
| Size a “never empty” buffer from averages. | A mean relation does not establish the shortage tail. | Qualify replenishment scenarios and consequences through OPS.10. |
| Improve the metric by moving its start boundary. | The customer can wait just as long outside the reported queue. | Preserve the end-to-end origin and show local waiting separately. |
| Use one pooling or batch rule everywhere. | Compatibility, failure, setup and service objectives differ. | Compare the concrete alternative under the receiving operation's conditions. |

### OPS.8:9 - Consequences

The operation can reduce avoidable congestion while retaining justified protection. Participants can see whether the next useful action is to replenish a kit, dispatch eligible work, restrict starts, obtain capacity evidence or coordinate another structure.

The cost is maintaining consequential eligibility and replenishment information. A more precise ready queue can initially look smaller without any improvement in the wider operation. Use operating evidence to establish whether the revised policy improved the receiving result.

### OPS.8:10 - Rationale

Queue coordination works at the receiver's service boundary and at the wider result boundary together. The first prevents dispatch of unusable inputs; the second prevents hidden waiting and local improvement from replacing the actual purpose.

Choose protection for the disturbance it must absorb and a concurrency limit for the risk of starting more work. A cheap eligibility rule can be useful before a numerical buffer study, while a numerical guarantee cannot borrow that rule's adequacy.

### OPS.8:11 - SoTA-Echoing

| Practice question and selected line | Serious alternative, trade-off and pattern change | Source roles, limits and reopen condition |
| --- | --- | --- |
| How should local completion and downstream readiness be coordinated? **Adapt** whole-operation ready-supply and complete-kit reasoning. | Local column limits are cheaper but can miss joins; a complete-kit rule applied to the whole case can block useful investigation. Sections 4.1–4.4 and 5.1 instead bind readiness to the next service while retaining total waiting. The added input matching is justified when it establishes which jobs can be dispatched or helps prevent starvation. | Tendon, *The Book of TameFlow* (2022), complete-kit example and time-buffer discussion, printed pp. 135–137 and 141–143, is a mechanism candidate. [The Kanban Guide 2025.5](https://kanbanguides.org/the-kanban-guide/2025.5/) is the serious workflow-policy comparator. Neither establishes one policy for every operation. Reopen when the join, eligibility or receiving result changes. |
| How much protection or batching is useful? **Adapt** disturbance-specific protection and the setup-versus-delay comparison. | Minimizing every queue or batch ignores the cost of shortage or repeated setup. Sections 4.3–4.5 and 5.2 require a purpose and supported scenario instead of a universal optimum. This costs an explicit consumption/replenishment account, not necessarily a full optimizer. | Tendon's time-buffer account and Reinertsen, *The Principles of Product Development Flow* (2009), E6–E9 and Figure 5-4, supply competing mechanism candidates. Their models do not establish a protection tail or transferable batch optimum. Reopen when setup, replenishment, feedback or shortage consequences change. |
| Should eligible demand be pooled? **Adapt** model- and service-criterion-specific comparison. | Pooling can improve one mean measure while worsening a protected tail or class. Section 4.4 keeps the service criterion and failure assumptions explicit. | [Andradóttir, Ayhan and Down (2017)](https://doi.org/10.1016/j.ejor.2016.05.009) and [Cao et al. (2021)](https://doi.org/10.1287/opre.2019.1976) supply counterexamples under different modeled conditions. Their results do not prescribe a rig or clinical queue. Reopen for the actual routing, failure, abandonment or service-class change. |

**When can the next package start?** Adapt the two signals in [Anna Lubenchenko's *Applied Operations Management Handbook*, OM.G09:two-level-release, “When can the next item or the next package enter?”](https://operationsmanagement.tools/unit/OM.G09?publication=AOM.Library&snapshot=54aee18cb7056d1503a77170b4d2c92b7abb3ac8d7473925d58a5155f7c71a1d), which traces them to [Tendon, *Standing on Bits*, pp. 34–35, via OM.G08:bits-release](https://operationsmanagement.tools/unit/OM.G08:bits-release?publication=AOM.Library&snapshot=54aee18cb7056d1503a77170b4d2c92b7abb3ac8d7473925d58a5155f7c71a1d). Tendon’s *The Book of TameFlow* (2022), p. 190, links replenishment to taking the last item of a project into the team’s process. On p. 138 the team signals after handing over its part. The subsequent pull opens the place in the buffer. In §§4.4 and 5.2 use the actual departure to reconsider admission. A repeat report cannot free a second place. One signal can suffice where the two decisions coincide. Elsewhere it can admit work too soon or leave the limiting operation idle. Check the actual departure events again if the team changes how it takes work. Neither event proves delivery.

[Song, Armony and Roels (2024)](https://doi.org/10.1287/msom.2023.0202) report two online experiments in a healthcare-delivery context in which queue configuration, ownership and awareness of queue length interact with processing behavior. Their abstract supports questioning a fixed-service-time premise, not importing an effect size, clinical conclusion or dedicated-queue rule. Sections 4.4 and 5.4 adapt that question to two questions. How does dispatch affect processing at a given quality? What happens to all comparable incoming demand, including any losses in quality or coverage? Count the cost of observation. Keep a capable pooling model when its behavioral assumptions fit; reopen when the arrangement changes attention, quality, ownership or the protected population.

### OPS.8:12 - Relations

OPS.3 and OPS.4 supply matching subject and current-state accounts. OPS.5 consumes the applicable admission or release limit; OPS.6 uses the policy for permissible case continuation; OPS.7 supplies local priority under its authority without redesigning the queue.

OPS.9 supplies a supported constraint account when protection depends on that diagnosis. OPS.10 qualifies load, capacity and protection/service uncertainty. OPS.11 coordinates couplings that a local queue rule cannot resolve.

Current FPF C.16 and C.27.TA govern measurement and time use. A.22 and E.18 govern relevant structures; E.18.NET applies only to independently identified flow structures with obtaining cross-flow relations. Clinical, safety, legal and other specialist permission remains with the practice that supplies it.

### OPS.8:End
