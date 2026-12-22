## SYSE.8 - Develop an Integrated Offering and Provider Concept for Using an Engineered Result

> **Status:** Stable

### SYSE.8:0 - Use This When

Use this pattern when designing an offer. Start with what the recipient wants to accomplish. Suppose the provider delivers exactly what it proposes. What still has to happen before the recipient can use the result? Who could make that happen, and who could restore the service after an interruption? The answers can change both the offer and the systems needed to fulfil it.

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

Many engineered results are usable only through an arrangement that continues beyond transfer of a product.
For example, software needs operating infrastructure and change capability; a machine may need consumables,
calibration, maintenance, logistics, data, trained operators, or financing; and a promised condition such as
temperature, availability or stock level may be maintained by design alone or need observation and intervention. Changing the commercial
or access relation can also change the technical architecture and the allocation of risks—for example,
variability, failure, asset, or update risk.

Product-only engineering leaves those changes to later improvisation. Service-first rhetoric creates the
opposite failure: every object and Work occurrence is bundled under one broad word, and the project assumes that
renaming the offer creates a desired effect—for example, demand, recurring revenue, sustainability, or
provider capability.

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

Develop the offer and the means of fulfilling it together. Follow the recipient's work from the proposed handover to the point where the result helps. If the recipient would still have to do something difficult, try moving that work to the provider. What information, access and authority would the provider then need? If the recipient already has those means and the provider lacks them, try the reverse. Compare the resulting arrangements for the same use through `SYSE.24`. Where another agent controls a decision that could defeat the use, apply `SYSE.18` to that dependency.

Reuse an existing account when it covers those choices, the work on both sides and the evidence needed for the design decision. Develop the missing connections through :4.1. If the use itself is unsettled, the product–service system design methods in :11 can help the parties explore other uses and arrangements. Obtain specialist conclusions from the responsible practices.


#### SYSE.8:4.1 - Perform the Move

1. **Bound the use and decision.** Name the client-side use, intended change, receiving Systems, the actual System or intended System referent selected for engineering, configuration, horizon and decision. When engineering a provider, retain the product uses and obligations that ground its capability and distinguish them from the provider's local acceptance. Use `SYSE.1`, `SYSE.16`, or `SYSE.17` results only
   when they fit that subject, configuration, use, horizon, decision, and evidence window. Otherwise use a
   qualified direct source or record the missing result, then pause only the decision that needs it. These result
   dependencies do not prescribe the order of Work.
2. **Find out what each recipient can count on.** Read the applicable offer and its eligibility, access and acceptance terms. What result does it describe? Has anyone undertaken to provide it to this recipient, on what basis and for how long? Check whether the agreement calls for a result, particular work or both (`A.2.3`, `A.2.8`). One shared result can meet several commitments if each recipient can use it on the agreed terms. Separate performances promised to different recipients call for evidence of each performance. When the result depends on what several recipients do together, establish how their contributions combine. Check permission, delivery, acceptance and payment where the current decision depends on them.
3. **Name the subject.** Identify what is transferred, accessed, changed, used, restored, or kept within a
   stated range or condition: for example, a machine, material lot, software edition, data, access point, temperature range,
   stock state, or performed Work. Keep non-System subjects in their recovered kinds.
4. **Construct alternatives at the point where provision ends.** Try transferring the product, offering access or maintaining the result in use. Suppose the provider does exactly what it offers. What must the recipient do next? For continuing provision, trace what each side has to do throughout the promised period and at any handover when it ends. Can the recipient achieve the intended result on that basis? Add the work, means and support needed on either side. If the proposal changes who can obtain what or for how long, ask the affected parties whether they want that different result before ranking it with the others. Keep useful mixed arrangements and alternatives that new evidence could favour.
5. **Develop the provider structure.** For each candidate, identify the actual provider and partner Systems.
   Represent a provider that does not yet exist only as an intended referent in a possible-future claim. Record the
   relations and assignments that obtain. Then name the capabilities, Methods, recurring and exceptional Work,
   interfaces, resources, data, tools, shared enabling Systems, supply relations, and recovery arrangements that
   can change the decision. State the kind of each relation—for example, parthood, interaction, transfer, access,
   obligation, or contribution—and ground it independently of any intended referent.
6. **Separate expected Work from responsibility and authority.** For planned Work, name the intended performer
   Agent or the conditions for selecting one, together with the sought result. An observation at the receiver can establish that a result arrived while leaving its provider unknown. If the decision depends on performance of particular Work, identify the actual performing Agent and establish the Work itself. Use assignment-bound attribution when the identity of the commissioned provider matters. Separately identify the
   System that holds or owns each asset; the Agent expected to bear or manage variability and failure exposure,
   observe or restore a condition, and receive each decision or evidence result; and any current responsibility,
   commitment, permission, legal duty, or authority relation.
7. **Connect realization and continuing change.** Identify the realization and change Work, its intended or
   actual performer Agents as applicable, and the Systems it uses or changes. Name the subjects changed—for
   example, the product, provider capability, interfaces, data, operating arrangement, or shared enabling
   Systems. State what later evidence or change will reopen the concept—for example, evidence from a new
   configuration, update, migration, maintenance event, partner change, or recovery attempt.
8. **Obtain specialist results.** Use an available, applicable specialist result when it bears on the candidate. Request a required result. Use SYSE.9 to decide whether obtaining further advice could change the decision enough to justify its cost and delay. Sources include
   strategy, marketing, commercial analysis, finance, law, organization change, operations,
   supporting-System engineering, safety, security, or environmental engineering. Preserve its source and
   authority boundary. When finance depends on the engineering result or its acceptance, use :4.4 to develop the connected alternative.
9. **Compare what each arrangement makes possible.** What may the provider change without consulting the recipient? What can each recipient decide? Follow those choices through the resources, interfaces and work on both sides. If a change allowed to one party would defeat another’s use, compare what to settle in advance with what they could still agree in time (`SYSE.6:4.1`, `SYSE.18`). When several uses share a plan, check simultaneous and accumulated demand over the promised period. If provision can vary, what will the provider know in time to act? What can each recipient obtain then? For a fallback, start at the moment someone can recognize the need to switch. Check which choices, resources and permissions are still available then and whether the transition can finish in time. An option available before the first commitment may already have expired.

   Compare technical feasibility, architecture, capability, costs, financing, risks and effects on all the systems involved where these could change the choice. Include what the recipient gains and what it will take to operate and change the arrangement. Keep unlike measures separate unless the comparison rule preserves the distinctions the decision depends on.
10. **Record the bounded concept.** Give each candidate one current disposition: select it, retain it for later
    comparison, branch it by a stated condition, or reject it. Record needed specialist and realization results, responsibilities and conditions for reconsideration, together with
    any unsupported claims or remaining evidence needs. A conditional
    candidate is useful when it makes the next decision visible.

Analysis of use, concept development, architecture, organization change, operations, commercial analysis, trials,
and realization Work can overlap and reopen earlier decisions. Each receiving decision needs the particular
inputs on which it relies; the numbered explanation does not determine when every activity must occur.

#### SYSE.8:4.2 - Record the Result

For a new account, begin with the client-side use and decision, one promise claim, the supplied or accessed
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

**Ask finance for the condition that the engineering proposal must resolve.** Supply the relevant realization and operating account, including the work and means needed to obtain the acceptance evidence. [FIN.2](../../management-dpf-suite/fin/15-fin-2---assess-liquidity-and-funding-needs-by-date.md) returns the payer, amount, usable date and remaining exposure; [FIN.10](../../management-dpf-suite/fin/23-fin-10---design-financing-instruments-and-terms.md) constructs or compares terms with prospective participants. Recover which technical or acceptance premise those results consume. If funds are released after commissioning but commissioning needs those funds, the current proposal has no funded start. ECO.4 supplies the general construction of attainable complementary commitments; the engineer must identify a realizable first result and what its evidence establishes.

**Develop the changed offering with the affected specialists.** Work back from that failed condition. A smaller independently useful result may be obtainable with available means. A different bearer, temporary qualified operating method, supplied component or division of responsibility may change the first payment, preparation cost or continuing work. Compare these with retaining the technical arrangement and changing only financing. Preserve the receiving use's necessary performance and protection; a proposed reduction in the promise needs the affected recipient's decision.

For every serious variation, explain what changes in functioning, realization, observation, recovery and provider capability. Obtain the corresponding operating and financial consequences. For example, replacing an automatic observation with a manual one requires an adequate observation method, capable available performers and an interval that fits the required response. Its recurring labour and exception work belong in the new account. A temporary method also needs a supported end or transition; calling it temporary supplies neither the replacement nor the work of switching.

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
replacement in three hours. The authorized operations coordinator accepts the 08:00–12:00 schedule for planning this lot under the same route, season and provider conditions. This decision allows the commercial comparison below. The buyer is willing to risk delay. Would the proposed recovery terms also change the delivery deadline? Check that with both parties. A failure at 11:00 could leave the dispatcher until 15:00 to arrange replacement, with transport still to complete. If the receiver needs assured arrival by noon even after failure, work back from unloading to the latest feasible restart and establish a recovery arrangement that can meet it. That stronger claim remains open.

#### SYSE.8:5.3 - Commercial Comparison and Engineering Return

For schedules the coordinator accepts, the commercial lead applies `CommercialComparisonRule-2`. Add the buyer's quoted payments to the cost of coordinating transport and receipt at EUR 50 per staff-hour. Select the lower total if the advantage exceeds EUR 100. Identify any earlier payment the buyer would take on.

| Candidate | Lot quote and payment | Other buyer payment | Receiving Work | Compared total |
| --- | --- | --- | --- | --- |
| Gate transfer | EUR 40,000, due in 30 days | EUR 1,800 haulage, due within 7 days | Eight staff-hours of pickup and exception coordination: EUR 400 | EUR 42,200 |
| Scheduled delivery | EUR 42,000, due in 30 days | None in the stated comparison | One staff-hour of arrival confirmation and handover: EUR 50 | EUR 42,050 |

The buyer would pay EUR 200 less for the lot and haulage together under gate transfer, but would spend seven more staff-hours coordinating it. At EUR 50 per hour those hours cost EUR 350. Scheduled delivery saves EUR 150 overall, above the selection threshold. The commercial lead selects it. Under gate transfer the buyer would also have to pay for haulage within seven days.

Could the buyer still switch to gate transfer after a breakdown? The team needs to know when the failure would be detected, whether the lot could still be collected at the gate and whether the buyer could change the order and book replacement transport in time. Once the lot is in transit, recovery may have to start elsewhere. Keep gate transfer as an alternative while its conditions hold. For an interruption after departure, check the recovery arrangement in :5.2.

The comparison establishes which offer to take forward. Check that the proposed custody, handover, inspection and exception arrangements can work together. Once the parties agree, use those terms to design the interfaces and plan the work on both sides. For actual delivery, identify who transported the lot and use the handover and inspection records to assess performance and acceptance. An existing procurement and operations account or a product–service comparison that already covers these connections can supply the answer directly.

If the question changes to keeping stock available throughout a season, explore the plant's consumption and
replenishment activities, possible provider partners and the inventory business arrangement. That broader
design work can generate alternatives to the present replenishment proposal. It leaves the named
observation test, financing and restoration commitment to their responsible practices; a promising blueprint
does not supply those results.


#### SYSE.8:5.4 - A replenishment promise needs money before service acceptance

Now change the question. The plant wants accepted stock to stay above the agreed minimum during each operating window on days 10–60. Which provider arrangement can maintain that stock and finance the work before the service is accepted? This is a different use from receiving the specific lot in :5.3. It needs observation, replenishment and exception response under stated limits on consumption and delivery delay.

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

Identify each provider or receiving System from its own basis and name the Agent performing each Work
occurrence. Keep neighboring claims separate—for example, claims about ownership, legal duty, capability,
authority, assignment, or a later provider-development decision—even when one System participates in several of
them.

### SYSE.8:7 - Conformance Checklist

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE8-1` | names the client-side use, intended change, receiving Systems, actual System or intended System referent selected for engineering, configuration, horizon and decision; provider engineering retains product-use grounds and its own bounded acceptance. |
| `CC-SYSE8-2` | separates promise content, commitments, permissions, supplied or accessed subjects, Systems, Methods, Work, fulfilment, acceptance, payment, and evidence. |
| `CC-SYSE8-3` | follows each offer through the work left to the recipient. The alternatives reach the same intended use, or the parties can see what different result is proposed. When several commitments interact, the comparison establishes how they can be fulfilled together or identifies what prevents that. |
| `CC-SYSE8-4` | identifies provider and partner Systems, relations, assignments when current, capabilities, interfaces, Work, resources, shared enabling Systems, and recovery. |
| `CC-SYSE8-5` | separates expected Work, result restoration, custody or ownership, and risk exposure from any independently supported responsibility, duty, permission, or authority claim. |
| `CC-SYSE8-6` | connects the selected concept to realization, provider-capability change, configuration, continuing operation, and reopen evidence. |
| `CC-SYSE8-7` | preserves specialist decisions and authority rather than absorbing, for example, strategy, finance, law, organization change, operations, or Platform Engineering. |
| `CC-SYSE8-8` | returns a bounded conditional or selected concept with the receiving decisions, conditions for reconsideration, and any unsupported claims or remaining evidence needs. |
| `CC-SYSE8-9` | when finance depends on technical acceptance, connects the same configuration, evidence, payment conditions and usable dates, identifies what a delay would prevent and returns changed work and exposure to both the engineering and financial comparisons. |

### SYSE.8:8 - Common Failures and Repairs


| Failure | Symptom | Repair |
| --- | --- | --- |
| Rename and declare victory | A product is called a service or solution with no changed engineering claim. | Recover the promise, subjects, provider arrangement, and decision; stop if none changes. |
| Service-object collapse | Provider, API, promise, Method, Work, ticket, access, product, and result share one referent. | Apply `A.6.P:4.11a`; name each referent and direct relation. |
| Product-only architecture | Technical transfer is designed while continuing provision and recovery are assumed. | Develop provider Systems, capability, Work, interfaces, resources, evidence, and change with the product concept. |
| Provider as organization label | A company or department label is used as if it had identified the actual Agent for every provider Work occurrence. | Recognize the actual Systems and Agents; separate local SystemRole kinds, assignments, capabilities, and Work attribution. |
| Universal PSS recipe | One canvas, maturity ladder, or servitization sequence is made mandatory. | Generate context-relevant alternatives and compare them under the named use and evidence. |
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

The local synthesis connects these design contributions to scoped evidence, separate specialist authority and
the next engineering decision. In :5, a PSS comparison reproduces the choice of delivery given the same
schedules, acceptance, authority, charges, hourly rate and selection rule. Both give EUR 42,050 against EUR 42,200. There is no missing
connection for this Method to repair. For the fixed lot and known options, further analogy or business-model
development has no demonstrated decision benefit. For the changed question of continuing stock availability,
that exploration can reveal different allocations and provider arrangements.

The trade-off is to maintain the grounds and allocations needed for the bounded choice while
deferring broader opportunity search. Each claim used in the decision needs applicable support.
Bounding the use too narrowly can hide an alternative; use the richer PSS treatment to reconsider the range
of arrangements. No comparative time saving or industrial performance advantage is established by the worked
arithmetic. Reopen the depth choice when a changed use, overlooked actor or continuing task, or evidence of a
better feasible arrangement defeats the existing account. Reconsider only the affected provider or engineering
claims when a local capability, allocation or evidence condition changes.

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
