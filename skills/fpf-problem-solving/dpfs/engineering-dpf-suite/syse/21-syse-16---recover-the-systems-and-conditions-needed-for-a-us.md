## SYSE.16 - Recover the Systems and Conditions Needed for a Use Decision

> **Status:** Stable

### SYSE.16:0 - Use This When

Use this when “the environment”, “the platform” or “the business” hides a condition that could change your design. What have you left inside one box on the context diagram? Which whole must work with this system in place? What else could supply, divert or interrupt the result? Where would a change show up?

Start with the [test of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Return the **bounded engineering-use account**: the systems, relations and conditions the answer depends on, why they matter, what supports it and what could reopen it. Show how the actual or proposed arrangement would meet the test or where the answer is still open.

Use a sufficient existing account or a single established relation directly. For a disputed product choice use [SYSE.1](20-syse-1---choose-and-reopen-the-project-system-of-interest.md#syse14---solution). A creator has its own use to investigate.

#### SYSE.16:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| engineering subject and product SoI | The actual System or intended referent examined here can be the product, a component or a creator. For a creator, retain the products and intended uses that ground its required capability. Engineering subject, product role, identity and existence are separate claims. |
| use situation | A bounded actual situation in which the System participates, or a described possible-future situation in which the intended referent would participate. A scenario or diagram is a description of that situation. |
| containing whole | An actual System of which the selected System is a proper part under a stated relation, or a possible-future whole in a proposed proper-part claim. One System can belong to several relevant wholes under different relations. |
| suprasystem | Optional source wording for a containing whole. Use it only when the proper-part claim is stated. |
| other System in the use situation | A System or intended referent connected by a relation other than parthood that matters here. Name the participants and the interaction, transfer, observation, permission, provision, commitment or consequence that connects them. |
| operating condition | A fact or assumption about the use situation that could change the answer. For example, state the load on a feeder, the temperature in a room or the available hours of a service. Identify any Systems involved separately. Check which price, rule or agreement applies when the decision depends on it. |
| functional organization | Selected transformation flows, interactions, and contributions, with the Systems that contribute or are proposed to do so. |
| constructive organization | Selected actual or proposed parts, bearers, modules, interfaces, and connections. Establish its parthood and connection relations independently of functional contribution. |
| engineering-use account | The episteme returned here: selected Systems, relations, structures, conditions, evidence, unsupported assumptions, and reopen conditions for one use decision. |

### SYSE.16:1 - Problem Frame

The team may know every part of the design and still be unable to say where to test what it delivers. A local result can disappear on the way to the operation that needs it. Equally, that operation can succeed because another system made up a shortfall.

### SYSE.16:2 - Problem

Which outside contribution can the engineer count on, under what conditions and on what evidence? A building can house a device whose output goes elsewhere. Its owner, the agent controlling it and the party accepting the result can all be different. A service can be part of the offer even when the provider is outside the product. Which difference would change the design, the offer or the decision to rely on it?

### SYSE.16:3 - Forces

Recurring tensions include:

- An account must be broad enough for the decision while affordable to obtain and maintain.
- Project boundaries simplify Work, while outside Systems and conditions can still change the engineering choice.
- One System can participate in several wholes and selected structures at once.
- Functional transformation and constructive structure must correspond without being collapsed.
- Design choices concern possible futures; claims about actual participation or observed conditions concern what has happened or currently holds.
- The systems that receive the result and those that supply it can change independently or in response to one another.
- Existing vocabulary helps communication but can import ownership, lifecycle, or stakeholder assumptions that do
  not match the current relation.

### SYSE.16:4 - Solution

**Try to change the verdict while keeping the description true.** Keep the local result fixed. What else could happen before the receiving operation uses it? Now keep the reported result of the whole fixed. What could vary at a part or at one recipient? Two possible situations with the same description and different verdicts show where the description falls short. Trace the difference to a connection or condition that the engineer can establish, reproduce or change.

Use the [systems mantra](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm41---establish-the-project-system-of-interest-its-use-and-the-participants-agreement) to follow the work and [A.22](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md#a2241---base-ustructure-identity-and-selection) to select the structure that matters. If the parties still have to establish which situations to support, [develop the tests with them](23-syse-2---develop-linked-use-and-system-concepts.md#syse241---start-with-one-decision-changing-use-situation), including disrupted operation and recovery. Obtain any needed specialist judgement. Reuse what already settles the choice.

#### SYSE.16:4.1 - Perform the Move

1. **Where must the result appear?** Name the actual or intended system, the decision, use, configuration, place and period. Follow the work to the point at which each recipient uses the result. Trace what would fail if supply started late or stopped there. Allow for any reserves or substitutes. Use the operating arrangements and agreements to identify who controls the supply and who can accept it. For a [creator](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm411---develop-a-creator-from-the-use-its-products-must-support), trace the intended uses of the product back to what the creator must supply for each to work. Check separately what would establish local acceptance of that contribution.
2. **Which whole, which recipient?** For each result find what receives it and what it then enables. Separately establish each relevant whole of which the system is a part. Include every recipient when the decision calls for complete coverage. Mark what exists and what is proposed.
3. **Follow the transformation.** Trace the work from each necessary input to the result. Where can another contribution join it or take its place? Where could some of the result go instead? What controls the exchange? Which state can carry the effect of earlier work into this use? Use A.6.F for functions and E.18.NET for a network of flows. [Establish the actual connections](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/60-e-18-net---network-of-transformation-flow-structures.md#e18net45---preserve-the-direct-cross-flow-relations) before relying on a reported transfer.
4. **Locate the means.** What could perform each operation, through which interface, at which location? Trace each material dependency to the parts, connections and access it would need. Establish parthood separately. Use A.6.M for modules and interfaces. For each selected structure check the constituents, relations and constraints that apply to this use.
5. **Who can supply what?** Identify the actual or proposed performers and methods. What is available already? Can you get access in time? Are you allowed to use it? If you rely on another party, check separately what they can supply, what they may do and what they owe to whom and when. Where it matters, establish who produced, transmitted, received and used what and when. For a future contribution, what evidence supports the prediction? Which other work could deprive it of the means?
6. **What exactly must arrive?** Work back from completion through the operations still to perform. What does each need, in what form, how much, where and by when? Compare this with what is available there. Where the work depends on continued supply or a commitment covers it, vary the onset and length of a gap. Trace consumption, replenishment and recovery over the period in question. Include later demands for as long as the interruption could affect them. Identify any gaps that would prevent the recipient from completing the work. Check separately for an explicit ban on interruptions. For an agreed service, [could the parties keep their promises and still leave the recipient unable to finish?](20-syse-1---choose-and-reopen-the-project-system-of-interest.md#syse1441---establish-enough-common-focus-for-the-current-coordination) Consider changing the offer, the division of work (SYSE.8) or the design.
7. **Which uses can coincide?** Distinguish uses that can be tested separately from those that change one another. Test the full permitted combinations in one configuration where required. Satisfying each smaller group can leave too little capacity for the whole. When different modes are allowed, find when a switch would still work. Does completion at the limit count? Allow for authorisation and the change itself. At each proposed decision time, group the situations by what the deciding agent could tell then. Within each group, can the agent choose one move, such as switching or waiting, that keeps all required uses possible together? Check later choices with the information then available. If no such plan works, what could tell the deciding agent more in time? Check any reliance on actual recognition against evidence of the agent’s work. Check what must continue through the change. Where an action affects the next input, [allow the surroundings to respond](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression).
8. **What could reverse the decision?** Compare observed uses and trial results with what the design and its surroundings allow. Which situation could reverse the verdict but has occurred in neither? Try jointly possible changes to the connections, demands and terms of use. Vary what the system does as well as what it encounters. Recalculate the consequences of each change. Which observation would tell us to revise the concept, architecture, service, evidence or configuration? Take effects beyond the intended use to [SYSE.17](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse174---solution). Return an answer or the missing grounds to the decision that needed them.

Start wherever the uncertainty lies. Keep the source and grounds for each answer. Follow [a request for a reduction in load and the work of inspecting the installation](21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse165---worked-case-upgrading-an-occupied-buildings-heat-pump-plant).

##### SYSE.16:4.1.1 - Where would an outside contribution change the verdict?

**Which test could the reading settle?** Take the situations compatible with the readings, their accuracy and the operating conditions. Check first that at least one fits. A reading settles a pass or fail question when every such situation gives the same verdict. If two differ, find what separates them. Could you observe it in time, hold it fixed in the test or change the design so the difference ceases to matter? Holding it fixed supports only that restricted conclusion unless you can establish why it carries over.

**How much of a change reaches the recipient?** Compare the same quantity over the same interval with a stated reference. If flows add, [balance the flows](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm41---establish-the-project-system-of-interest-its-use-and-the-participants-agreement) at the boundary where the change is owed. Count each contribution once, with its sign. Include any change in losses or withdrawal from storage. Take the difference between the two balances, choosing the sign so that improvement is positive.

Call the improvement at the selected part *x* and the net offset elsewhere *b*, positive when it erodes that gain. The improvement at the receiving boundary is *x − b*. To deliver at least *d* we can afford at most **x − d** of offset. Trace where a larger offset could arise. A bound on the combined offset can suffice without measuring every contribution. Before specifying an extra instrument, ask whether two courses on opposite sides of the limit could still give the same readings with it. If so, the instrument cannot guarantee an answer. For each possible reading keep the courses it still permits. Which readings would settle the choice in time? Could you still resolve the others before having to act?

For a known *x*, if every possible *b* is at most *x − d*, the test passes. If every *b* exceeds it, the test fails. Otherwise seek a reading that separates the two verdicts, or measure at the receiving boundary itself. If the two changes depend on one another, compare *x − b* on each feasible course. The smallest *x* and largest *b* may never occur together. Do the comparison for every interval covered by the promise. For a peak or a response that does not add, apply the actual test to each possible joint history.

**Can we reason back from the total?** The same subtraction works in reverse. From a total *T* deduct the signed contributions of all the others. If the total is uncertain, do this on each course consistent with the evidence. A selected contribution must reach *d* if the others together can account for at most *T − d*. Check each recipient separately if each is owed a minimum.

For a mean *M* over a period divided into *n* equal intervals, the interval means sum to *nM*. If none exceeds *U*, each must be at least **nM − (n − 1)U**. The bound is attained exactly when all the other intervals reach *U* on the same course with mean *M*. To test it, set the other intervals to *U*, assign the remainder to this one and check whether the equipment, controls and starting reserves permit that history. A constraint on their joint behaviour can improve it. An interval mean still leaves fluctuations within it open. If a quantity must stay at or above a minimum throughout, subtract the actual value from that minimum. Could this difference [rise above zero between readings](../../../sections/09-part-c---kernel-extension-specifications/53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings)? To use a bound on the rate of change, justify it for the difference you are testing.

**What caused the result?** To [attribute the change](../../../sections/09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm41---fix-the-contrast-and-the-time-that-matter), establish what would have happened without the intervention. An agreed reference used to settle a service obligation can answer a different question ([§5](21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse165---worked-case-upgrading-an-occupied-buildings-heat-pump-plant)).

#### SYSE.16:4.2 - Record the Result

| Field | What the decision depends on |
| --- | --- |
| focus and decision | Actual System or intended referent being engineered, its use, receiving decision, configuration, relevant place and horizon; for a creator, the product uses and contribution that ground its capability and local acceptance. |
| containing and receiving Systems | Each larger or receiving System and the proper-part, transfer, interaction, or other direct relation that matters. |
| functional organization | What each participant supplies or changes, which flows and interactions connect them, and how one configuration could support the uses due together or during a change of mode. |
| constructive organization | Selected parts, bearers, interfaces, modules, and connections needed by the use. |
| other Systems and conditions | What supplies, constrains, diverts or replaces a contribution. Which relations obtain? Which are proposed? |
| decisions and terms | What is proposed or already chosen, what each party has undertaken or authorized, and where those terms apply. |
| grounds for reliance | What the use calls for, what the proposed arrangement would provide and any shortfall. Give the observations and other evidence for each claim, the predictions they support and any unsupported assumptions. |
| co-change and return | Outside changes that reopen the decision, evidence that would reveal them, and the supported result, mismatch, alternative, or missing result supplied to receiving Work. |

One containing or neighbouring System can suffice for a first decision. Identify the relation or condition that matters, what supports the claim about it and what the engineer can decide on that basis. If an unknown could change the answer, say which choice remains open. Use several representations when needed, keeping them distinct from the use situation and System whole they describe.

#### SYSE.16:4.3 - What Changes in Practice

Engineers can now identify the outside contribution on which a choice depends, who can provide it and what could interrupt it. They can check whether one arrangement would support the uses that have to continue together. If it would not, they know which interaction, design choice or proposed service to reconsider.

### SYSE.16:5 - Worked Case: Upgrading an Occupied Building's Heat-Pump Plant

Should the grid company rely on the heat-pump meter or the building meter? The operator of an existing plant, `HeatPumpPlant-HP1`, is considering `ControllerConfig-C2` for the next heating season. What reduction in electrical load could the plant sustain on request while keeping occupied rooms within the selected temperature range? Compare demand with its reference at the selected boundary. At the plant measure its draw. At the building measure the net exchange with the grid. The parties still have to agree which requests to accept and where the reduction is due.

- **Actual System and containing whole.** The plant is part of the building heating System, `BuildingHeatingSystem-BH1`. The team is considering a new controller for the plant. Its design calls for a response to grid signals. To predict the effect on the rooms, follow how the heating System works in the occupied building.
- **Functional transformation and transfers.** An electricity-distribution System transfers electrical energy
  through the feeder. A signal channel transmits demand-response information. The plant transfers thermal energy
  to the hydronic loop, and the loop and radiators transfer it to room air. Envelope heat transfer and occupant
  control actions also change room temperature.
- **Constructive organization.** The feeder, sensors and controller cabinet are physical bearers. The account
  also identifies the hydronic connections, proposed controller interface and signal channel. The cabinet position determines how much space remains for maintenance. Establish the part and connection relations independently of the functional-flow description.
- **Inspection before the decision.** Under `MaintenanceCommitment-14`, maintenance company `HeatCare-7` has promised the building operator `BuildingOperator-1` an inspection result, `ControllerInspectionResult-14`, before the operator decides on the upgrade. The operator has granted plant-room access during specified windows. Technician `T-4` is to inspect the existing installation in `ControllerInspectionWork-14`. The inspection is still pending. Can the technician gain access and finish in time? Establish when the provider sends the result, when the operator receives it and what it tells the operator about the proposed change.
- **Systems that may bear consequences.** Residents in a nearby building may experience increased low-frequency
  noise during night cycling. A model supports this possible consequence; no night measurement has established
  an observed effect.
- **What remains uncertain.** The team still needs to establish the sensor delay and how occupants might override the controls during a proposed load reduction. After the planned insulation work the rooms may cool more slowly. Revisit the thermal model if that could change the offer. A drawing gives an estimate of cabinet clearance. The team has yet to check it in the plant room.

**Which offer can the meters support?** Suppose the operator can sustain a reduction of 6 kW at the plant over a half-hour, compared with its reference. The grid company wants 4 kW less net import at the building, averaged over that half-hour against a consistent reference. At most 2 kW of the gain may disappear elsewhere ([§4.1.1](21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse16411---where-would-an-outside-contribution-change-the-verdict)).

Measure battery power at the connection to the building. Keep other loads, generation and network losses fixed. A battery with enough charge supplies the same power as in the reference case. The building imports 6 kW less. Now suppose it was discharging at 5 kW and its controller reduces that to 2 kW in response to the lower plant demand. The same plant reading goes with a reduction of only 3 kW at the building. Replaying the original discharge would hide the shortfall. Find out how the installed controller responds and who can change the schedule. For the half-hour test alone, a reading of net import and a justified reference can suffice if their combined uncertainty leaves the verdict clear. Conversely, a 4 kW reduction there could come entirely from extra battery discharge. It would not show that the plant responded.

**For how long?** Take the case with no change elsewhere. After 25 minutes at a reduction of 6 kW the operator restores full heating. Five minutes at the reference load bring the average reduction down to 5 kW. A steady reduction of 5 kW gives the same average. Divide the half-hour into six five-minute periods. If the average reduction in each is at most 6 kW, the lower bound for any one period is 6 × 5 − 5 × 6 = 0 kW. The first run reaches it. Both runs pass the half-hour test. Of the two, only the steady response meets a 4 kW minimum throughout the interval. [SYSE.2 §5.3](23-syse-2---develop-linked-use-and-system-concepts.md#syse253---occupied-building-heat-pump-control) uses this form of test.

**Can both services continue?** Reducing compressor power can reduce heat input. During a cold period, when would the first occupied room need heat again? Would an override restore the electrical load before the promised interval ended? Check the rooms and import through the same request and recovery. If more discharge now would leave too little charge for a later request, [check the balance](../../../sections/09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) before offering both. Could we [supply heat earlier and retain it](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse5411---construct-the-joint-functioning)? Compare [alternative heat paths](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse55---worked-case-heat-pump-plant-control-and-protection) with restricting the offer. Retain uncertainty about thermal response and intervention time. [Test the proposed control](23-syse-2---develop-linked-use-and-system-concepts.md#syse253---occupied-building-heat-pump-control) and [trace the effects of restoring heat](22-syse-17---find-systems-that-may-bear-engineering-consequence.md#syse1751---quiet-consequence-bearers-of-a-heat-pump-upgrade).

For the cabinet location, work out the space needed to install the equipment, open the cabinet and reach the service points. Compare it with the space available at that position. A current drawing can settle the question if it represents the actual obstacles with adequate accuracy. If a discrepancy could reverse the choice, find out which measurement on site would settle it and who could interpret the result. A large clearance could settle the choice even allowing for measurement error. Near the limit, could the technician take a more precise measurement during the same visit?

Suppose the operator will decide on the upgrade, including the cabinet position, at 14:00. The promised inspection result includes the measurement. To use it in that decision, the operator needs a specialist’s assessment. The specialist needs 20 minutes to assess the measurement and report back. Even after a second measurement the specialist must have the evidence and be free to start by 13:40 if the operator can act immediately on receipt of the assessment. Allow earlier time for interpreting it, forwarding the measurement and securing the specialist’s availability. Receipt by the operator at 13:50 would meet the promise to deliver before the decision but leave only ten minutes. Can the technician gain access, measure and send the result early enough? If the timing is uncertain, compare arranging earlier delivery, asking the provider to supply the assessment as well and postponing the choice.

In this example the time needed to use the inspection result changes the service the operator may need to arrange (`SYSE.8`). The team can investigate who could experience nighttime noise or lose maintenance access (`SYSE.17`) and compare quieter operation or a different cabinet location (`SYSE.2`). Where occupant actions or grid requests remain unclear, develop the operating scenarios before relying on the proposed response. Remote monitoring would add a separate service. Establish who could supply it, what authority they would need and what they would undertake.

**When the full pattern is unnecessary.** If the current question is only whether one already identified sensor
is a proper part of one known controller under an admitted relation, use the direct System and parthood patterns.
A broader engineering-use account adds no value.

### SYSE.16:6 - Bias Annotation

A source or representation—such as an official context diagram, stakeholder list, standard, or organization
chart—does not by itself establish that a relation obtains or a Method is effective. Any capable and authorized
Agent may develop the account. Capability and authority require grounds appropriate to that Work; a professional
title, substrate or organization label is not sufficient on its own.
Specialist Methods and evidence remain with their domains—for example, electrical, building, safety, legal,
environmental, or financial practice. Agents with the relevant authority make the corresponding decisions.

### SYSE.16:7 - Conformance Checklist

- [ ] The account covers the System or intended referent, configuration, receiving decision, horizon and the separate or connected uses on which that decision depends. A creator retains its product-use grounds and bounded acceptance.
- [ ] Actual Systems and intended referents remain distinct from accounts, models, scenarios, and diagrams.
- [ ] *Suprasystem* is used only with a stated actual or possible-future proper-part relation.
- [ ] Functional transformation remains separate from constructive parts, bearers, and interfaces.
- [ ] Other Systems and conditions appear when a named relation supports or could change the decision or its grounds.
- [ ] When the decision depends on several uses, the account explains whether one arrangement supports them together or what separates them, including any change of mode. Could the boundary reading stay the same while the answer changes for a part or for one recipient? Explain any unresolved conflict and its effect on the decision.
- [ ] The engineer distinguishes proposed and adopted designs, identifies what supports each forecast or claim about current practice, and names unsupported assumptions.
- [ ] Where the decision relies on a provider’s contribution, the account identifies any commitments and permissions and their basis. Does the proposed or agreed contribution leave the recipient enough information, resources and time to finish? Can the participants do their work in time? The account gives the grounds for each answer or identifies the missing evidence.
- [ ] Outside changes and evidence that reopen the decision are stated.
- [ ] The account supplies the relations and conditions sufficient for the receiving decision, or identifies
      a material mismatch, alternative, evidence need or unresolved assumption.

### SYSE.16:8 - Common Failures and Repairs

These recurring abstractions hide a relation that changes the engineering decision:

| Failure | Repair |
| --- | --- |
| Everything outside becomes one environment box | Follow the required result to each recipient and back to the Systems supplying it. Check separately which wholes include the System in question as a part. Retain only the wholes, other Systems, direct relations and conditions the decision depends on (§4.1). |
| Stakeholders stand for operational structure | Identify actual Systems and relations; use `SYSE.17` for consequence-bearing Systems. |
| Every larger or influential object is called suprasystem | Require a proper-part claim or use the actual relation. |
| Function is treated as a component | Keep transformation flows and constructive structures separate and state their correspondence. |
| Diagram is treated as reality | Trace a connection on the diagram to the relation between systems the use depends on. Check which systems, configuration, units and date it refers to. For an existing arrangement, use inspection or applicable evidence of work and subsequent changes. For a proposed arrangement, identify what supports the prediction and what remains assumed. |
| Outside Systems are held constant | Record co-change and reopen evidence for the relevant horizon. |
| Environment analysis becomes an early phase | Revisit the account when concepts, architecture, evidence, configuration, or outside Systems change. |
| The team models surroundings that cannot change the decision | Stop when the bounded account sufficiently supports the receiving decision or identifies the missing result. |

### SYSE.16:9 - Consequences

Engineering alternatives become comparable in the use that gives them meaning. Interface choices expose their
bearers and receiving Systems, outside changes gain reopen conditions, and System or offering concepts no longer
rely on an unexplained environment label.

The cost is maintaining the selected structures, conditions and their correspondence. A bounded account
accepts incomplete coverage of other uses; broaden the work when an omitted situation can change the decision.

### SYSE.16:10 - Rationale

Systems matter through part, interaction, transformation, interface, transfer, and consequence
relations under conditions. FPF supplies the general ontology for those claims. The engineering specialization is
the repeatable move from one use decision to the outside relations and conditions that can change concept,
architecture, offering, assurance, configuration, or continuing development.

### SYSE.16:11 - SoTA and Source Use

**What must we reproduce outside the system under test?** Use a known relation directly if it answers the question. **Adopt** [A.22 §4.1](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md#a2241---base-ustructure-identity-and-selection) to identify the constituents, relations, constraints and use for each structure. In §4.1 we connect those selections through the operation the engineer must support. A drawing may settle cabinet clearance. It cannot settle how a resident will intervene.

**How do we find an omitted condition?** **Adapt** the comparison of disrupted as well as ordinary operation, including support, from [NASA §4.1.1.2.4](https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/). Where use is still in dispute develop those situations with the parties as [acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). **Adapt** Waymo’s [Collision Avoidance Testing](https://waymo.com/research/collision-avoidance-testing-of-the-waymo-automated/) and [scene variation](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/) in §4.1, steps 7–8. Seek decisive situations absent from observations and previous trials. A recorded input can serve where it stays independent of the tested action. For interactions follow [the response to that action](https://waymo.com/blog/2026/08/10ailessons/) (lesson 5). These examples show how to construct trials. The engineer still has to justify which responses the simulation represents.

**Can we test the part instead of the whole?** **Adopt** the separate measurements in the Centre for Net Zero and Nesta [HeatFlex trial, findings 1–4](https://www.centrefornetzero.org/papers/heatflex-the-untapped-potential-of-automated-heat-pump-flexibility). The trial used [half-hourly readings of grid imports and separate heat-pump monitors](https://www.nesta.org.uk/documents/3135/HeatFlex_-_the_untapped_potential_of_heat_pump_flexibility.pdf#page=12). The estimated changes differed. The small trial establishes neither the cause of the difference for a given house nor temperatures in every occupied room. [Octopus Energy](https://octopus.energy/intelligent-flux-faqs/) describes separate control of battery charging and discharge. **Adapt** that possibility in §5. The response to the load change there is hypothetical.

Our test in §4.1.1 asks how much of the local gain could be lost on the way to the receiving boundary. It can spare a measurement where a bound suffices. If an omitted response would change the answer, extend the trial or limit the conclusion. Reopen the choice when the arrangement, the conditions of use or the cost of establishing them changes. Keep independently supported results.

### SYSE.16:12 - Relations

- `SYSE.1` can supply the engineering subject and its product-use grounds, decision, boundary question, alternatives and reopening evidence. A creator is usable as the engineering subject without another SoI designation. These result dependencies do not prescribe when to do the work.
- `A.1.SCR` distinguishes an actual acting or changed System from a designation, role word, description, process,
  or organization label.
- `A.22` governs each selected structure. `A.6.F` restores function, bearer, capability, Work, and
  MethodDescription distinctions; `A.6.M` applies only to an obtaining module or interface claim.
- `E.18.NET` applies when the use needs a network of transformation-flow structures. It identifies the
  selected structure; use `E.18.2` for its graph or other mathematical description. Neither the network nor
  its description is the containing whole or a lifecycle.
- Agents applying `SYSE.17`, `SYSE.8`, or `SYSE.2` can use the account's consequence, provider, or concept
  results. Each Agent rechecks subject, configuration, horizon, evidence, and compatibility for the receiving use.
- Application profiles retain domain Methods and evidence—for example, Methods and results for operating physics,
  safety, legal compliance, medical use, finance, software, electrical systems, buildings, or ships.

### SYSE.16:End
