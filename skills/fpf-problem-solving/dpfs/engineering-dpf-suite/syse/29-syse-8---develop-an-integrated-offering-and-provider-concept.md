## SYSE.8 - Develop an Integrated Offering and Provider Concept for Using an Engineered Result

> **Status:** Stable

### SYSE.8:0 - Use This When

What does the recipient want to accomplish? To develop a new offer around a product that works, find what the recipient still has to check, adjust or repeat. Could the provider take that on? [Who else waits for this result, checks it again or recreates it](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state)? Now suppose the provider delivers exactly what it offers. What still has to happen before the recipient can use the result? Who could make that happen, and who could restore the service after an interruption? The answers can change both the offer and the systems needed to fulfil it.

The result is an **account that connects a bounded offering to the provider arrangement, responsibility claims,
and evidence needed for it**. It becomes an input to engineering and neighboring decisions. The account
describes an engineering proposal; commercial viability, actual provider Systems, performed Work, duties, and
authority claims require their own support.

Apply the pattern when a choice among forms of provision—for example, transfer, access, continuing provision,
or responsibility for a result—changes the engineered System, interfaces, provider Systems, capabilities,
risks, or realization network. A mere change from *product* to *service* wording is outside its boundary. Use `A.2.3` for promise content alone; use `SYSE.1`,
`SYSE.16`, and `SYSE.2` when the engineering subject, its use or its relation to the product SoI is unclear. For questions of demand, positioning, price, finance, legal duty, organization change, continuing operations or shared enabling Systems, obtain the contribution from the relevant practice. Follow the undertaking’s allocation of decision rights.

#### SYSE.8:0.1 - Terms and Distinctions

The everyday words in this field are overloaded. Recover the object or relation before relying on them:

| Name in this pattern | What it denotes |
| --- | --- |
| client-side use | A bounded actual or possible-future situation in which a receiving System obtains or attempts to obtain a result. A scenario or journey is a description of that use. |
| promise content | A consumer-facing `U.PromiseContent` episteme stating the promised outcome, applicability, access terms when access is promised, and acceptance claims. Ground the provider, Method, Work occurrence, and any commitment through their own relations. |
| supplied or accessed subject | The product, asset, material portion, data, episteme, capability access, or other subject transferred, changed, accessed, or made available. It need not be a System. |
| provider System | An actual System that participates in a named provider relation, is classified under a local provider SystemRole kind, or holds an assignment under that kind. A department or company name is only a clue until the underlying System and relation are identified. |
| provider arrangement | The Systems and relations through which provision is expected to happen. Its account distinguishes actual providers and partners from possible-future provider referents. |
| integrated offering concept | The engineering proposal connecting a bounded offering to the provider arrangement needed for the receiving use. |
| fulfilment or acceptance claim | An assertion of whether specified promise content was fulfilled or a named acceptance occurred, under stated conditions and within a declared window. An evaluator assesses evidence and reaches the judgement. The assertion and the underlying fulfilment or acceptance remain distinct. |

Bare *service* is a recognition cue. At a consequential use, apply the FPF service-word recovery in
`A.6.P:4.11a` and name the recovered referent or relation. A local `ProviderSystemRole` kind, an assignment
occurrence, an actual provider System, its capability, its Method, and its dated Work remain different objects.

### SYSE.8:1 - Problem Frame

Start from what each recipient needs to do or have maintained throughout use. Trace what the product could sustain by design and where that result would depend on further supplies, observation or intervention. Include the infrastructure and consumables it needs and any calibration, training, maintenance and updates on which the result depends. Check who can keep providing each contribution and who, if anyone, has undertaken to do so.

A change in who owns, operates or has access to the equipment can change the interfaces, the financing needed and who bears the consequences of variable demand, failure or a late update. Establish each effect separately. Describing the offer as a service establishes neither the capability to provide it nor demand, recurring revenue or sustainability.

### SYSE.8:2 - Problem

A plausible technical product concept can coexist with an impossible provider concept. Recurring mismatches
include promising availability without the observations needed to maintain or confirm it, retaining ownership without financing or
maintenance capability, automating access while transferring exception Work to users, and depending on partner
Systems whose responsibilities and interfaces are not engineered.

Four failures recur in engineering descriptions: a business model omits bearer and interface constraints; a
technical architecture description omits obligations and continuing Work; an SLA omits the actual provider
arrangement; and a service blueprint is treated as evidence that provision will work. Use the descriptions needed
for the bounded decision, with their claims and omissions explicit.

### SYSE.8:3 - Forces

Balance these demands when choosing the provider arrangement.

- A first concept must support its receiving decision with proportionate effort, while the provider arrangement crosses several kinds of boundary—for
  example, technical, operational, organizational, financial, legal, or commercial.
- Arrangements such as product transfer, access provision, continuing activity, availability responsibility,
  or result responsibility allocate assets, variability, evidence, and risk differently.
- Provider Agents need freedom to choose Methods, yet promise content and acceptance claims must be explicit.
- A technically feasible arrangement can be commercially unattractive; a commercially attractive promise can
  be physically unrealizable.
- Partner Systems and internal shared enabling Systems can supply capability through relations that make them
  neither parts of the provider System nor subjects of the same project.
- Continuing provision needs a dependable arrangement, while changed conditions or evidence can require
  reconsideration of both the offering and provider choices.
- Current PSS and servitization literature supplies many representations and Methods. Selecting one for the
  current use and claiming a performance gain require project evidence.

### SYSE.8:4 - Solution

Develop the offer and the means of fulfilling it together. Follow an existing or proposed handover through to use. [Move it in either direction and compare whole arrangements for the same result](../../../sections/09-part-c---kernel-extension-specifications/104-c-38---construct-comparable-ways-to-obtain-one-result.md#c3841---follow-the-seven-step-same-result-sequence). What would the provider now have to observe, change or restore? With what equipment, information, access and authority? What can the recipient do better locally? When the choice turns on [how to obtain an engineering contribution](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2442---construct-alternatives-by-changing-what-is-supplied), bring the consequences back to that comparison. If another agent’s decision could defeat the use, [test that dependency](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse184---solution).

Stop if the available account covers the choice, the work on both sides and the grounds for the decision. Otherwise develop the missing connections in §4.1.

**Where could another offer come from?** What else could the recipient achieve with what the system already does? Look for another product–service system where the recipient does similar work, faces a similar difficulty, seeks the same effect or interacts with the provider in a similar way. Trace the other recipient’s work before and after the handover. Look for a check, decision or recovery the provider took over. Try that change here as a hypothesis. What would have to be true of access, incentives, equipment and timing? Check what the recipient could do with the new service before assuming it would help ([§5.3](29-syse-8---develop-an-integrated-offering-and-provider-concept.md#syse853---commercial-comparison-and-engineering-return)). If the use itself is open, [work back from what the design makes possible](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). Trace the proposed handover against the access and time each party would have (§4.1). Where the choice depends on what people want or actually do, use existing evidence first. Consult them or try the arrangement together if that could settle what remains open (§11).


#### SYSE.8:4.1 - Perform the Move

1. **Bound the use and decision.** Name the client-side use, intended change, receiving Systems, the actual System or intended System referent selected for engineering, configuration, horizon and decision. When engineering a provider, retain the product uses and obligations that ground its capability and distinguish them from the provider's local acceptance. Use `SYSE.1`, `SYSE.16`, or `SYSE.17` results only
   when they fit that subject, configuration, use, horizon, decision, and evidence window. Otherwise use a
   qualified direct source or record the missing result, then pause only the decision that needs it. These result
   dependencies do not prescribe the order of Work.
2. **Find out what each recipient can count on.** Read or draft the offer, including eligibility, access and acceptance terms. What result does it describe? Has anyone undertaken to provide it to this recipient, on what basis and for how long? Check whether the agreement calls for a result, particular work or both (`A.2.3`, `A.2.8`). One shared result can meet several commitments if each recipient can use it on the agreed terms. Separate performances promised to different recipients call for evidence of each performance. When the result depends on what several recipients do together, establish how their contributions combine. Check permission, delivery, acceptance and payment where the current decision depends on them.
3. **Name the subject.** Identify what is transferred, accessed, changed, used, restored, or kept within a
   stated range or condition: for example, a machine, material lot, software edition, data, access point, temperature range,
   stock state, or performed Work. Keep non-System subjects in their recovered kinds.
4. **Construct alternatives at the point where provision ends.** For more possibilities, see §4. Try transferring the product, offering access or maintaining the result in use. Suppose the provider does exactly what it offers. What must the recipient do next? For continuing provision, trace what each side has to do throughout the promised period and at any handover when it ends. Can the recipient achieve the intended result on that basis? Add the work, means and support needed on either side. If the proposal changes who can obtain what or for how long, ask the affected parties whether they want that different result before ranking it with the others. Keep useful mixed arrangements and alternatives that new evidence could favour.
5. **Design the means of provision.** For each offer, what must reach the recipient, where and by when? [Work back to the operations and interactions that could provide it](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse5411---construct-the-joint-functioning). What must the product, provider or partner [be able to distinguish in time to act](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together)? If the means are open, try changing what each can sense or do, or how they interact. Can they deliver and recover as promised? Identify the systems, capabilities, methods, interfaces, supplies, data, tools and shared resources needed in ordinary use and in exceptions. Which systems are parts of the provider system? Which interact with it from outside? Distinguish proposed systems, relations and assignments from those you can establish today.
6. **Separate expected Work from responsibility and authority.** For planned Work, name the intended performer
   Agent or the conditions for selecting one, together with the sought result. An observation at the receiver can establish that a result arrived while leaving its provider unknown. If the decision depends on performance of particular Work, identify the actual performing Agent and establish the Work itself. Use assignment-bound attribution when the identity of the commissioned provider matters. Separately identify the
   System that holds or owns each asset; the Agent expected to bear or manage variability and failure exposure,
   observe or restore a condition, and receive each decision or evidence result; and any current responsibility,
   commitment, permission, legal duty, or authority relation.
7. **How will provision start and change?** What must be built or adapted, with what means and by whom? For a configuration in use, establish who actually did the work when it matters. [Test the means of provision](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production) with the demands that can coincide. If continuity matters, try a credible interruption. [How long could the recipient still carry on](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use)? If someone must act, work back from when the remedy must take effect. Would the first reliable warning leave time to act? Can the service resume within any interruption allowed? [Test the receiving operation](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) with what actually arrives, when it arrives. Which new observation or change of configuration, method or partner would [put either result in doubt](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1941---perform-the-move)?
8. **Which specialist findings matter?** Use applicable results within their scope and authority. Obtain required findings. For additional advice compare what it could change with the cost and delay ([SYSE.9](30-syse-9---use-or-request-specialist-engineering-results.md)). When financing depends on an engineering result or its acceptance, develop the terms and means together (§4.4).
9. **Compare what each arrangement makes possible.** What may the provider change without consulting the recipient? What can each recipient decide? If the parties can update digital components independently, [which versions could meet during use or recovery](51-syse-53---resolve-a-usable-composition-of-independently-rele.md#syse5345---obtain-a-witness-or-a-justified-search-return)? Follow those choices through the resources, interfaces and work on both sides. If a change allowed to one party would defeat another’s use, compare what to settle in advance with what they could still agree in time (`SYSE.6:4.1`, `SYSE.18`). When several uses share a plan, check simultaneous and accumulated demand over the promised period. If provision can vary, what will the provider know in time to act? What can each recipient obtain then? For a fallback, start at the moment someone can recognize the need to switch. Check which choices, resources and permissions are still available then and whether the transition can finish in time. An option available before the first commitment may already have expired.

   Compare technical feasibility, architecture, capability, costs, financing, risks and effects on all the systems involved where these could change the choice. Include what the recipient gains and what it will take to operate and change the arrangement. Keep unlike measures separate unless the comparison rule preserves the distinctions the decision depends on.
10. **Record the bounded concept.** Give each candidate one current disposition: select it, retain it for later
    comparison, branch it by a stated condition, or reject it. Record needed specialist and realization results, responsibilities and conditions for reconsideration, together with
    any unsupported claims or remaining evidence needs. A conditional
    candidate is useful when it makes the next decision visible.

Analysis of use, concept development, architecture, organization change, operations, commercial analysis, trials,
and realization Work can overlap and reopen earlier decisions. Each receiving decision needs the particular
inputs on which it relies; the numbered explanation does not determine when every activity must occur.

#### SYSE.8:4.2 - Record the Result

For a new account, begin with the client-side use and decision, one existing or proposed promise, the supplied or accessed
subject, one actual provider System or named possible-future provider referent, one critical Work or direct
relation, and one evidence gap or receiving decision. An adequate existing result can be referenced and used
directly; adopting this Method does not require recopying it.

Expand the account through :4.1 where the choice, its justification or a required contribution remains open.
Details that cannot yet change it may remain *not yet needed*. Mark a needed but unavailable answer as
*unknown* and name the claim or decision it blocks. The account can use several representations; use those
descriptions as sources and ground the provider arrangement in its actual Systems and relations.


#### SYSE.8:4.3 - What Changes in Practice

The practitioner follows the receiving use beyond product transfer, exposes the provider's continuing Work and
the burden passed to the client, and returns their consequences to the engineering decision.


#### SYSE.8:4.4 - Connect the offering to conditional finance

Use this continuation when obtaining money depends on a technical result or its acceptance, or when financing terms change the result the provider can supply. An adequate funded arrangement can be used directly. The question here is how to develop a coherent offering when the engineering and financial conditions still change one another.

**Connect the promised result to the event that permits payment.** For each live candidate, recover the required functioning and operating conditions, the configuration to which the evidence applies, and what must be observed or demonstrated. Find the event the proposed terms would make sufficient for payment. Receipt of the result may suffice. When a separate acceptance decision is specified, identify who makes it and on what grounds. Obtain the applicable terms and event interpretation through [FDM.1](../../fdm/09-fdm-1---recover-the-financial-position-behind-a-record.md) and [FDM.3](../../fdm/11-fdm-3---derive-events-and-conditional-flows-from-financial-c.md) when those relations are unresolved. Keep the technical result, its acceptance, the payment obligation and the money's usable date distinguishable. A satisfactory trial can support the technical claim while the agreed payment still arrives too late for the next construction action.

**From the financing terms, establish which funds the team can use for which costs, in what amounts and when. For each stage, can the team cover the payments due on those terms? Take any remaining question to whoever can confirm or change the terms.** Supply the relevant realization and operating account, including the work and means needed to obtain the acceptance evidence. [FIN.2](../../management-dpf-suite/fin/15-fin-2---assess-liquidity-and-funding-needs-by-date.md) returns the payer, amount, usable date and remaining exposure; [FIN.10](../../management-dpf-suite/fin/23-fin-10---design-financing-instruments-and-terms.md) constructs or compares terms with prospective participants. Recover which technical or acceptance premise those results consume. If funds are released after commissioning but commissioning needs those funds, the current proposal has no funded start. ECO.4 supplies the general construction of attainable complementary commitments; the engineer must identify a realizable first result and what its evidence establishes.

**Develop the changed offering with the affected specialists.** Where money would arrive too late, work back from the first payment the team could not make. If access to funds depends on a test, find what the team could establish in time. A smaller independently useful result may be obtainable with available means. A different bearer, temporary qualified operating method, supplied component or division of responsibility may change the first payment, preparation cost or continuing work. Compare these with retaining the technical arrangement and changing only financing. Preserve the receiving use's necessary performance and protection; seek agreement to any reduction in the promise from the parties entitled to change it, including the affected recipient where its consent is due.

Try each variation through ordinary operation and an interruption (§4.1, steps 5–7). Identify what must be built or adapted. Work back from the actions and acceptance decisions to what must be observed, when and how often. Check who can obtain those observations. If service must be restored, find when the recipient needs it back and check any agreed limit. Does recovery exactly at the limit count? Where recovery depends on a warning, allow for noticing it, deciding and restoring service. Derive when it could still help. Try an interruption just after an observation and at other onsets that could leave less time. Allow for detection and reporting delays. Who can act on the observations? Which warnings can each participant count on in time? If none arrives, what could they still tell or do? For a required verdict, [do the observations and other available facts settle it](21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse16411---where-would-an-outside-contribution-change-the-verdict)? For a guarantee of restoration, try a time when the performer can still act. Which situations could still look alike then? Is there one first step for all of them and a way to finish in time using only what each participant can tell at each later choice ([SYSE.2 §4.3](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together))? Include the capability and cost of routine work and exceptions. For a temporary arrangement establish how it will end, what could replace it and what the changeover would take.

An earlier milestone can become a financing condition if a participant accepts the result it establishes and the exposure that remains. A readiness test might justify an advance while leaving performance in use to later acceptance. State that allocation in the proposal. Use the earlier test for the decision it supports. If a payment moves to that milestone, the later service performance needs evidence from the applicable configuration and period.

**Return one compatible alternative to both decisions.** Send the changed configuration, evidence needed for acceptance, preparation and operating work to the financial contributor. Return the resulting cash dates, conditions and restrictions to the engineering and provider decisions. Replace the affected premises together: apply the agreed credit for any advance to the amount due, while a new operating method can change the cost and meaning of acceptance. Use FIN.10 for participation, financing claims and closing, and ECO.3–ECO.4 when the missing contribution is a different exchange or combination of commitments. The participating decision-makers retain their respective authority.

**What would a delay prevent?** Follow an ordinary completion and a consequential interruption through the proposed arrangement. Distinguish when the provider can do the work, when the parties permit it to start and when money becomes available. Which of these depends on the delayed result? If only payment has to wait, other funds could keep the start date. If the provider still lacks the means or permission to start, work out how to obtain them by that date or reconsider the offer. If evidence arrives late, a test fails or a result applies to another configuration, determine which payments, draws or actions can still proceed and what remains due. Reconsider the dependent construction or service commitment while it can still be changed. If the contract compensates the recipient for a loss, check separately who could restore the service, by what means and how soon.

Return the supported concept, a conditional proposal for the participants, a justified wait for a specified result, or rejection of an unsupported arrangement. A wait is useful only while it can meet the receiving need or leads to an agreed changed need. Technical approval, acceptance of commercial terms and provision of money remain decisions or events of their respective participants. The engineering account explains how those decisions and events depend on one another and what that means for the design.


### SYSE.8:5 - Worked Case: Cast-Iron Transfer, Delivery, or Replenishment

This example illustrates how to compare different offers by following the work all the way to the same use. A machining company needs one identified lot of grey cast iron at the plant's unloading point. It wants to plan for arrival between 08:00 and 12:00 on the agreed day. For this order it accepts a risk of delay after a breakdown. The lot is a portion of material. The foundry, carrier and receiving plant are systems that produce, move and receive it.

The commercial lead can decide price and credit and select an arrangement once the operations coordinator has accepted its schedule. In this example the parties have given each agent that authority separately from assigning the work.

#### SYSE.8:5.1 - The Three Alternatives

| Candidate | Offered result | Allocation proposed |
| --- | --- | --- |
| **Gate transfer** | The accepted lot is available at the foundry gate. | The foundry performs production Work; the machining company arranges transport from the gate. |
| **Scheduled delivery** | The accepted lot reaches the plant's unloading point between 08:00 and 12:00 on the agreed day. | `ForgeHaul-A` is the proposed logistics-provider System, with transport and exception recovery described below. |
| **Stock replenishment** | Accepted stock at the plant stays above a stated minimum during operating windows. | A stock sensor exists; the replenishment controller is only an intended System referent. |

Compare the first two proposals for this order. At the gate the foundry can complete its part while the plant still lacks the lot. The buyer therefore obtains a haulage offer for the same destination and day. In this example the coordinator checks the lot and gate records, the carrier's pickup and travel plan and the plant's unloading calendar. The coordinator accepts the pickup and arrival windows for planning, subject to the buyer booking the haulage in time.

The third proposal concerns stock throughout a period. The plant could have adequate stock from other lots and still lack this particular lot. Consider replenishment separately in :5.4. For that proposal the team still needs a test of observation reliability, a financing decision and an undertaking to restore depleted stock. Identify who can observe the stock, who has access to replenish it and who has custody and ownership.

#### SYSE.8:5.2 - Scheduled Delivery and Its Grounds

`Truck-12` is the intended transport bearer. A driver selected under the qualified-driver condition is the
intended Agent for the planned transport Work. The proposed `PlantHandover-and-Acceptance-Lot-27` relation keeps
custody with the foundry until handover at the unloading point. It lets the machining receiver accept only the
identified lot, seal, mass, and visible condition against `LotAcceptanceRule-7`. Under proposed
`DeliveryExceptionRecovery-Lot-27`, the provider’s dispatcher would undertake to arrange a replacement truck within four hours of a failure before handover.

Operations coordinator `OC-4` has performed delivery-assessment Work using the plant's delivery-planning Method.
The resulting `DeliveryScheduleAssessment-Lot-27` uses the current carrier roster, unloading calendar, and ten
recent runs on the same route: nine arrived inside a four-hour window; one truck failure was recovered with a
replacement in three hours. The authorized operations coordinator accepts the 08:00–12:00 schedule for planning this lot under the same route, season and provider conditions. This decision allows the commercial comparison below. The buyer is willing to risk delay. The recovery term alone says when to arrange a replacement. Look for an agreed change to the delivery deadline. If it is unclear, settle that point with both parties. A failure at 11:00 could leave the dispatcher until 15:00 to arrange replacement, with transport still to complete. If arrival by noon must be assured even after failure, work back from the lot reaching the unloading point. Allow for loading and travel. For every failure covered, could the dispatcher learn enough to get that lot there in time? What would have to be ready before any notice? What if none came? That stronger claim remains open.

#### SYSE.8:5.3 - Commercial Comparison and Engineering Return

For schedules the coordinator accepts, the commercial lead applies `CommercialComparisonRule-2`. Add the buyer's quoted payments to the cost of coordinating transport and receipt at EUR 50 per staff-hour. Select the lower total if the advantage exceeds EUR 100. Identify any earlier payment the buyer would take on.

| Candidate | Lot quote and payment | Other buyer payment | Receiving Work | Compared total |
| --- | --- | --- | --- | --- |
| Gate transfer | EUR 40,000, due in 30 days | EUR 1,800 haulage, due within 7 days | Eight staff-hours of pickup and exception coordination: EUR 400 | EUR 42,200 |
| Scheduled delivery | EUR 42,000, due in 30 days | None in the stated comparison | One staff-hour of arrival confirmation and handover: EUR 50 | EUR 42,050 |

The buyer would pay EUR 200 less for the lot and haulage together under gate transfer, but would spend seven more staff-hours coordinating it. At EUR 50 per hour those hours cost EUR 350. Scheduled delivery saves EUR 150 overall, above the selection threshold. The commercial lead selects it. Under gate transfer the buyer would also have to pay for haulage within seven days.

Could the buyer still switch to gate transfer after a breakdown? The team needs to know when the failure would be detected, whether the lot could still be collected at the gate and whether the buyer could change the order and book replacement transport in time. Once the lot is in transit, recovery may have to start elsewhere. Keep gate transfer as an alternative while its conditions hold. For an interruption after departure, check the recovery arrangement in :5.2.

The comparison establishes which offer to take forward. Check that the proposed custody, handover, inspection and exception arrangements can work together. Once the parties agree, use those terms to design the interfaces and plan the work on both sides. For actual delivery, identify who transported the lot and use the handover and inspection records to assess performance and acceptance. An existing procurement and operations account or a product–service comparison that already covers these connections can supply the answer directly.

Where did the third offer come from? After each successful delivery the plant still checks usable stock and decides when to reorder. A fuel supplier might monitor a tank and replenish it without waiting for orders. Could the foundry do that where any accepted lot of the grade will serve?

The bin scale weighs accepted and uninspected iron together. Use the scale reading and inspection records to bound the accepted stock. Try waiting one more reading. At each point in a promised window through that wait, dispatch, delivery and inspection, start from the lower bound on accepted stock, subtract the most that could have been used by then and include additions guaranteed usable by then. If the bound touches or falls below the minimum, check whether that shortage can occur with a single possible history of stock, use and deliveries. If so, try signalling now and check whether one feasible plan covers all remaining splits and rates (§4.1, step 9). If one plan works, the exact split need not guide the order. If uncertainty about the split rules out such a plan, try weighing accepted stock separately or obtaining inspection results in time to dispatch. To check the service, ask: [could accepted stock have fallen to or below the promised minimum between readings](21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse16411---where-would-an-outside-contribution-change-the-verdict) during an operating window?


#### SYSE.8:5.4 - A replenishment promise needs money before service acceptance

Suppose the plant asks the foundry to handle replenishment. The plant wants accepted stock to stay above the agreed minimum during each operating window on days 10–60. Which provider arrangement can maintain that stock and finance the work before the service is accepted? This is a different use from receiving the specific lot in :5.3. It needs observation, replenishment and exception response under stated limits on consumption and delivery delay.

For this example, assume the following operating arrangements and proposed terms. Amounts are thousands of euros. The provider has 5 of usable cash after other commitments and must retain 1. The compatible operating account covers routine purchases and replacements; the table shows the additional preparation, opening inventory and observation work that distinguish these proposals. At day 60 the plant resumes its established stock arrangement; the supplied account includes the needed handover and support. Assume there is time on day 10 to obtain the opening stock and complete any commissioning before the first operating window. The initial schedule assumes timely successful performance and payment, with no other incremental cash flows, taxes or financing charges.

The automatic candidate costs 4 on day 0 to prepare the observation and control system, 6 for inventory on day 10, and 2 for operation on day 45. Its stipulated commissioning method requires the installed stock and plant configuration. The customer offers total payment 12 on day 30, after acceptance of the initial service period. No presently offered finance is drawable before that acceptance. A successful component test would not satisfy the commissioning condition for the installed configuration or the customer’s criterion for accepting the service.

A qualified operating comparison also supplies a manual candidate for the same bounded stock promise. Preparation and a readiness demonstration cost 3 on day 0, inventory still costs 6 on day 10, and manual observation and response cost 5 on day 45. The specified consumption and delivery limits permit this method; the staffing, observation interval and exception response are included in that account. Its readiness can be demonstrated with existing means before buying the opening inventory. A satisfactory demonstration would support readiness for the bounded manual operation under those conditions; acceptance of the actual service period remains later.

The customer is willing to consider paying 6 on day 7 after that readiness judgement and the remaining 6 on day 30 after acceptance of the initial service period, with service continuing through day 60. This advance transfers exposure to the customer. Its stated negotiating position accepts that exposure only for the demonstrated manual arrangement and the proposed correction or refund terms. The cash forecast assumes that the parties agree to these terms and that the customer pays on the proposed dates. Before making an offer on that basis, use FIN.10 to examine what the provider would have to pay under each proposed correction or refund condition. The successful-performance schedule below leaves that exposure unresolved. There is no corresponding early-payment offer for the automatic candidate.

| Event | Automatic candidate: projected cash | Manual candidate with the proposed advance: projected cash |
| --- | ---: | ---: |
| Opening usable cash | 5 | 5 |
| Day 0: preparation | 5 − 4 = 1 | 5 − 3 = 2 |
| Day 7: conditional advance | 1 | 2 + 6 = 8 |
| Day 10: opening inventory | 1 − 6 = −5 | 8 − 6 = 2 |
| Day 30: remaining customer payment | Not a feasible continuation from the unfunded day-10 action | 2 + 6 = 8 |
| Day 45: operation | Not reached on the supplied funding grounds | 8 − 5 = 3 |

FIN.2 exposes a day-10 need for 6 of additional usable money in the automatic candidate: paying 6 from cash 1 while retaining reserve 1 requires that amount. The later payment of 12 cannot cover that date. For the manual candidate, the forecast retains the reserve at every displayed event, provided readiness, terms and settlement occur as proposed. Its 6 advance is part of the total 12, so the day-30 receipt is only 6.

The engineers can propose manual observation and replenishment within the stated limits, subject to staffing, readiness and later service acceptance. Which staffing and observation arrangements would the readiness demonstration cover? Would the customer agree to the advance on that basis? Could the provider cover any correction or refund? The forecast supports the start date if the payments arrive as proposed and the remaining exposure is covered. The customer can also keep buying individual lots and arrange its own stock protection if it prefers that exposure.

The manual method has higher continuing work cost, while its different readiness conditions make an earlier payment proposal possible. The parties compare that complete arrangement with obtainable finance for automation, another complete provider offer, a changed service start or refusal. A financial value comparison uses FIN.6 or FIN.9 if the decision needs it; the displayed balances establish only dated payment capacity under the supplied terms.

**What if the customer’s review is late?** Suppose the provider can prepare and demonstrate the manual operation as planned. The customer cannot review the demonstration until day 14. Under the proposed terms the advance depends on a favourable judgement. The provider can start without that judgement if it has the funds and the operating arrangements are in place. Paying 6 on day 10 from cash of 2 would leave −4. To keep the reserve of 1, the provider needs another 5 available before that payment. Ask when the customer could actually pay after the review and check coverage until then. The parties could arrange other finance, agree a later start, choose another provider arrangement or decline the start.

Now suppose the customer also has to authorize the start after that review. Even with the extra 5, the provider would have to bring the review and authorization forward, agree different terms or defer the start. If instead the observation team itself cannot be ready until day 14, identify who could observe and replenish the stock during the first windows. The operating method may remain suitable once the team is ready.

**Change financing while retaining the automatic design.** Suppose a lender offers 6 net before the day-10 inventory payment, independently of service acceptance, for repayment of 7 on day 30. Assume that the buyer’s payment of 12 is usable before the loan repayment falls due. Available cash is 1 after preparation, 1 after funding and inventory purchase, 6 after collection and repayment, and 4 after operation. On that sequence the original technical design meets the reserve. If the lender must receive 7 before the buyer pays, the supplier needs 7 of other usable funding at that earlier cutoff to preserve the reserve of 1. FIN.10 compares terms the supplier can actually obtain. The engineering decision can retain the automatic design when that funding and the service arrangements together support it.

If consumption or the permitted response interval changes, obtain the affected operating qualification and return its cost, capability and evidence consequences to the same comparison. A cash forecast for the earlier manual arrangement remains evidence about that earlier arrangement. The decision needs the version that can fulfil the changed stock promise.


### SYSE.8:6 - Bias Annotation

Select candidate distinctions and Methods for the named engineering decision rather than importing a branded
framework as a whole. Sources such as PSS, servitization, service design, SaaS, outcome contracting, or
engineering of shared enabling Systems can contribute bounded alternatives. Reported economic and
environmental gains are configuration-dependent. Academic popularity or official adoption is evidence of
visibility or declared use, not of enacted prevalence or success.

Establish which systems supply and receive the result as far as the decision requires. When you rely on work having been performed, establish who did it (§4.1, step 6). Keep neighboring claims separate—for example, claims about ownership, legal duty, capability,
authority, assignment, or a later provider-development decision—even when one System participates in several of
them.

### SYSE.8:7 - Conformance Checklist

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE8-1` | names the client-side use, intended change, receiving Systems, actual System or intended System referent selected for engineering, configuration, horizon and decision; provider engineering retains product-use grounds and its own bounded acceptance. |
| `CC-SYSE8-2` | separates promise content, commitments, permissions, supplied or accessed subjects, Systems, Methods, Work, fulfilment, acceptance, payment, and evidence. |
| `CC-SYSE8-3` | follows each offer through the work left to the recipient. The alternatives reach the same intended use, or the parties can see what different result is proposed. When several commitments interact, the comparison establishes how they can be fulfilled together or identifies what prevents that. |
| `CC-SYSE8-4` | explains how the proposed systems would deliver the result and recover where needed, including the interfaces, work and resources they need, and distinguishes the proposed systems and relations from those already established. |
| `CC-SYSE8-5` | separates expected Work, result restoration, custody or ownership, and risk exposure from any independently supported responsibility, duty, permission, or authority claim. |
| `CC-SYSE8-6` | connects the selected concept to realization, provider-capability change, configuration, continuing operation, and reopen evidence. |
| `CC-SYSE8-7` | preserves specialist decisions and authority rather than absorbing, for example, strategy, finance, law, organization change, operations, or Platform Engineering. |
| `CC-SYSE8-8` | returns the selected or conditional concept, or the grounds for waiting or rejecting an arrangement. In each case, identify the decisions this informs, conditions for reconsideration, and any unsupported claims or remaining evidence needs. |
| `CC-SYSE8-9` | when funding depends on an engineering result or its acceptance, or financing terms affect what can be supplied, connects the same configuration, evidence, payment conditions and usable dates, identifies what a delay would prevent and returns changed work and exposure to both the engineering and financial comparisons. |

### SYSE.8:8 - Common Failures and Repairs


| Failure | Symptom | Repair |
| --- | --- | --- |
| Rename and declare victory | A product is called a service or solution with no changed engineering claim. | Recover the promise, subjects, provider arrangement, and decision; stop if none changes. |
| Service-object collapse | Provider, API, promise, Method, Work, ticket, access, product, and result share one referent. | Apply `A.6.P:4.11a`; name each referent and direct relation. |
| Product-only architecture | Technical transfer is designed while continuing provision and recovery are assumed. | Develop provider Systems, capability, Work, interfaces, resources, evidence, and change with the product concept. |
| Provider as organization label | A company or department label is used as if it had identified the actual Agent for every provider Work occurrence. | Recognize the actual Systems and Agents; separate local SystemRole kinds, assignments, capabilities, and Work attribution. |
| Universal PSS recipe | One canvas, maturity ladder, or servitization sequence is made mandatory. | If you need another offer, try shifting work between recipient and provider or adapting the handover from a service that meets a similar need (§4). Compare the complete arrangements for the same use on the available evidence. |
| Guaranteed gain | Recurring revenue, sustainability, loyalty, or market growth is inferred from the arrangement form. | Return the commercial, financial, environmental, and use claims to evidence and specialist decisions. |
| Hidden burden transfer | Automation or self-service reduces provider effort while increasing user Work or excluding cases. | Trace Work, exception handling, affected Systems, and burden under each candidate. |
| Specialist absorption | Systems Engineering invents a neighboring result—for example, a price, legal duty, organization design, operating policy, or Platform Engineering result. | Obtain the specialist result and use it as an input with its authority boundary. |
| Frozen provider | Launch architecture is treated as sufficient for continuing provision. | Record configuration, update, maintenance, partner, migration, recovery, and reopen evidence. |
| Unfunded acceptance | The plan needs money before the technical or acceptance event that permits its release. | Use :4.4 to compare a realizable earlier result, changed terms or another provider arrangement, and retain the exposure of each party. |

### SYSE.8:9 - Consequences

The project can compare arrangements that change the engineered System and provider capability. Promises are
matched to feasible provider arrangements and evidence plans. Technical architecture exposes operational and
organizational dependencies, and specialist results reach the decisions that need them.

The cost is coordination across several practices and maintenance of corresponding descriptions. Viability and
success retain their own evidence and decisions. Record unsupported promise, capability, responsibility, and
evidence claims in the offering-and-provider account so that concept comparison and realization decisions can
branch or stop the candidate before commitment.

### SYSE.8:10 - Rationale

A choice among transfer, access, continuing provision, or responsibility for a result can change both the
engineered subject and the provider arrangement that sustains its use. Consider both designs together when choosing the form of provision.




### SYSE.8:11 - SoTA-Echoing

**How much offering and provider design is needed before choosing an arrangement for a bounded use?** The
selected answer is to reuse a sufficient account, repair a consequential missing connection, or expand the
design inquiry when the use or candidate range is unsettled. The :4 entry rule, :4.1 move 4 and :4.2 make that
choice part of the Method.

A serious alternative is richer PSS comparison and design. **Adopt** [Kim (2020), §§2.5.2 and 6.1–6.3](https://www.cambridge.org/core/journals/design-science/article/representation-framework-of-productservice-systems/1DFF0672BB42549F65F07B9247985787)'s
connection between customer activities, actors, value, business models and detailed provision activities.
**Adapt** its selective, iterative use of representation spaces and case analogies: use the parts that can
expose an overlooked arrangement or develop an unfamiliar one. Its comparison of cases helps generate design
choices but does not qualify this project's provider capability or future performance.

**Adopt** [Brambila-Macias, Sakao and Kowalkowski (2018), §4.3](https://doi.org/10.1017/dsj.2018.3)'s attention to
customer networks, hidden coordination costs and organizational flexibility. Moves 5, 6 and 9 apply that
contribution by recovering the work and constraints behind a price or promise. **Reject** quote-only selection
when those consequences can change the receiving decision.

Use a fuller product–service comparison when it might expose a different use, a missing participant or an overlooked way of supplying the result. In §5.3 the known offers and costs suffice for the lot decision. Following the plant’s next ordering decision suggests another offer. The analogy helps design it. Revisit the affected assumptions when a capability, allocation or source of evidence changes. The comparison gives no measured advantage in time or performance for either design method.

[Ben Johnson, Fastenal, “10 Common Questions About FASTBin”, questions 1, 2 and 7 (2026)](https://blueprint.fastenal.com/10-common-questions-about-fastbin.html) describes both a worker initiating replenishment and equipment signalling a low level. The measurement, the signal and the work it initiates can change together. A restock alert is not evidence that usable stock stayed above a promised minimum. In §5.3 the inspection delay and the distinction between received and accepted stock belong to the constructed case.

The [PPP Reference Guide 3.0, Performance Requirements](https://ppp.worldbank.org/performance-requirements) connects the required service with observation and consequences of failure. Its [Payment Mechanism](https://ppp.worldbank.org/payment-mechanism) treatment connects payment conditions, timing and risk allocation, including financial consequences of underperformance. **Adapt** that connection in :4.4: an engineering result and its evidence can determine which financial event is supportable, while financing can require a changed provider arrangement. The guide's public-project setting supplies neither this private customer's willingness to advance money nor a general preference for outcome payment. The stock case supplies its own constructed terms. Use current applicable professional and institutional grounds for the actual arrangement.


### SYSE.8:12 - Relations

- `A.15.6` supplies the general project-focus and system-of-interest distinctions. `SYSE.1` specializes those distinctions for engineering projects. `SYSE.16` explains how to identify
  the operational use context; `SYSE.17`
  explains how to identify affected Systems, the consequences supported by available grounds and any consequential uncertainty. Compatible current results can be supplied
  directly; the relations do not impose a lifecycle order.
- A `SYSE.8` account supplies only its supported provider-arrangement claims and design constraints to the
  Agents performing linked-concept, realization, or architecture-decision Work. Those Agents apply `SYSE.2` to
  compare linked use and System concepts, `SYSE.3` to develop the recursive realization network, or `SYSE.6` to
  decide the engineered architecture.
- `A.2.3` defines promise content and its acceptance-facing structure. `A.6.P:4.11a` recovers the referent
  or relation hidden by *service* or *access* wording. Neither pattern selects a provider arrangement.
- Organization Change Engineering changes provider organization and capability; Operations Management
  coordinates continuing provision; and Platform Engineering changes shared enabling Systems and the Methods
  used to provide or evolve them. Neighboring practices—for example, strategy, commercial analysis, finance,
  law, safety, security, environmental engineering, or governance—retain their own decisions and authority.
- Application profiles retain specialized offering and provider Methods—for example, software, electrical,
  mechanical, building, ship, transport, medical, industrial, or public-sector Methods—when their subjects,
  risks, evidence, or working moves differ.

For conditional finance, FIN.2 supplies dated funding needs and FIN.10 constructs financing terms; FDM.1 and FDM.3 supply unresolved positions and contractual events. ECO.3 and ECO.4 supply exchange construction and complementary commitments. Use those results in SYSE.8:4.4 to develop the offering, the technical evidence needed to support it and its provider arrangement.

### SYSE.8:End
