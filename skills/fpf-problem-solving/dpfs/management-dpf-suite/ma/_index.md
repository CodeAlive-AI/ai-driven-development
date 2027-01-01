# Management Accounting Principles Framework

**DocID:** `MA` within **FPF Library**.

**Edition:** [MA 1.0](19-ma-sources-1---edition-record.md)

**Author:** Anatoly Levenchuk, with AI-assisted development and review

Management Accounting develops and uses economic knowledge of an organization's activity: what its results require, whom its resource use and commitments affect, and how different arrangements can sustain the intended work. It helps a controller, accountant or manager explain what happened, anticipate consequences, construct economically supportable changes, and arrange the use of information in decisions. A small account can be sufficient. A cost ceiling can express what the activity may cost at a proposed price and margin. A spending limit can come from a funding decision. In either case participants still need a way to do the work within the limit.

# Table of Contents

**Reader entry**

| § | Publication unit | Use |
| --- | --- | --- |
| R | [Management Accounting Readme](_index.md#management-accounting-readme) | Find an entry for an economic explanation, forecast, activity design or use of information. |
| P | [Management Accounting Principles Framework Architectural Reference](_index.md#management-accounting-principles-framework-architectural-reference) | Understand the connected methods, alternatives and limits. |
| MA.Reference:1 | [The working problem](01-ma-reference-1---the-working-problem.md) |  |
| MA.Reference:2 | [How the methods connect](02-ma-reference-2---how-the-methods-connect.md) |  |
| MA.Reference:3 | [A model that changes the next decision](03-ma-reference-3---a-model-that-changes-the-next-decision.md) |  |
| MA.Reference:4 | [Correct use, evidence and effort](04-ma-reference-4---correct-use-evidence-and-effort.md) |  |
| MA.Reference:5 | [Why this organization of methods](05-ma-reference-5---why-this-organization-of-methods.md) |  |
| MA.Reference:6 | [Sources, qualifications and changed conditions](06-ma-reference-6---sources-qualifications-and-changed-conditio.md) |  |
| MA.Sources:1 | [Edition record](19-ma-sources-1---edition-record.md) |  |
| MA.Sources:2 | [Source locators](20-ma-sources-2---source-locators.md) |  |
| MA.Sources | [Management Accounting Principles Framework Sources and Edition Notes](18-management-accounting-principles-framework-sources-and-editi.md) |  |

**Patterns**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| --- | --- | --- | --- | --- |
| 1 | [MA.1 - Build the Resource-Consumption and Cost Model](08-ma-1---build-the-resource-consumption-and-cost-model.md) | Stable | Resource demand; setup; additional order; cost model detail. How do we find the driver and value what a job uses? | OPS.14 uses the model; OPS.15 supplies needed account definitions. |
| 2 | [MA.2 - Explain the Cost and Use of Capacity](09-ma-2---explain-the-cost-and-use-of-capacity.md) | Stable | Paid and usable capacity; reserve; released hours; payment savings. How many blocks must we keep (§4.3)? Which hours should carry the cost (§4.4)? How much more can we promise before we know demand (§4.2)? | MA.1 for missing demand; OPS for the operating capacity decision. |
| 3 | [MA.3 - Assign Shared Costs for the Stated Use](10-ma-3---assign-shared-costs-for-the-stated-use.md) | Stable | Shared cost; allocation; segment closure; tracing. How does the charge affect orders? Who could save by leaving together? | MA.1–MA.2 for resource meaning; OPS.14 for a closure comparison. |
| 4 | [MA.4 - Reconcile Operating, Reporting and Cash Accounts](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md) | Stable | Profit versus cash; opening and closing balances; inventory; reporting bridge | MA.1–MA.3 and OPS.15; applicable reporting rules. |
| 5 | [MA.5 - Construct and Update an Operating Forecast](12-ma-5---construct-and-update-an-operating-forecast.md) | Stable | Booked and residual demand; scenarios; supply threshold; forecast update. What can a late change still save? | MA.1–MA.4 for assumptions; MA.6 for conflicting number uses. |
| 6 | [MA.6 - Separate Forecasts, Targets and Resource Requests](13-ma-6---separate-forecasts-targets-and-resource-requests.md) | Stable | Expected, targeted, requested and authorized; budget bias. How much authority does the buyer need? | MA.5 for the expectation; MA.1–MA.2 for resource conversion. |
| 7 | [MA.7 - Explain a Cost or Margin Difference](14-ma-7---explain-a-cost-or-margin-difference.md) | Stable | Variance; intermediate accounts; mix; volume; usage; price; causal explanation | MA.1–MA.4 for comparable meanings; the relevant response method. |
| 8 | [MA.8 - Account for Customer and Product Economics Over Time](15-ma-8---account-for-customer-and-product-economics-over-time.md) | Stable | Cohort age; calendar time; acquisition; product life; later obligations; future difference | MA.1–MA.5; FDM for missing financial terms; finance for valuation. |
| 9 | [MA.9 - Design and Examine the Use of Management Accounting Information](16-ma-9---design-and-examine-the-use-of-management-accounting-i.md) | Stable | Decision information; shared consequences; reporting timing; transfer price and the right to refuse; unit-cost target; incentive | MA.1–MA.8 for consequences; OCE for a wider organizational change. |
| 10 | [MA.10 - Work Back from Economic Limits and Targets to a Feasible Design](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md) | Stable | Target cost; economic feasibility; offer and process redesign; funded service; work to reduce for a new commitment under changing demand (§4.2.1); whole-life consequence. What can we spend on a redesign or a booking? | Relevant MA accounts; MKT.2; SYSE.2 and SYSE.8; ECO.2–ECO.4; OPS.14 and OPS.19; FIN.2 and FIN.6. |

## Links from earlier editions

### “MA.5:4.4 - Retain the uncertainty that changes action”

[MA.5:4.4 - Retain uncertainty that matters to the forecast or the response](12-ma-5---construct-and-update-an-operating-forecast.md#ma544---retain-uncertainty-that-matters-to-the-forecast-or-the-response).

### “MA.10 - Develop an Activity Design from an Economic Requirement”

In this edition, [work back from a spending limit or target margin to a feasible way of doing the work](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md).

### “MA-E5 — The required economics has no supported design”

In this edition, [look for a way to do the work within budget or at an acceptable margin](_index.md#ma-e5--can-we-afford-to-deliver-what-we-propose).

# Management Accounting Readme

## Practical entries

Begin with the work that needs to become understandable or possible. You may need an explanation of cost, an outlook, an economically supportable product or service arrangement, or information that helps participants coordinate their decisions. These questions lead to different combinations of methods. Management Accounting connects the intended results, work, resource provision, monetary consequences and use of information; the responsible operating, engineering, financial and organizational practices contribute their own constructions and decisions.

**The same work now costs more per job.** Did it consume more, did the supplier change its price, or are fewer jobs carrying the same bill? Reconstruct what drives use in [MA.1 §4.2](08-ma-1---build-the-resource-consumption-and-cost-model.md#ma142---recover-outputs-and-resource-dependencies). Price a unit of capacity and account for the unused part in [MA.2 §4.4](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma244---return-the-capacity-and-monetary-account). If an internal charge makes it cheaper for a department to decline useful work, try another basis in [MA.3 §4.3](10-ma-3---assign-shared-costs-for-the-stated-use.md#ma343---make-a-necessary-convention-explicit) and examine the effect through MA.9.

**Should we buy outside if an internal order would displace other work?** Compare what we could do with the capacity in each plan ([MA.2 §4.3](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma243---connect-a-capacity-change-to-a-supply-action)). Who could turn the order down? [Can we set an internal price](16-ma-9---design-and-examine-the-use-of-management-accounting-i.md#ma940---construct-the-information-use-with-the-decision-arrangement) so each unit has a reason to make the choice that serves the organisation?

These are selected connected examples. Enter where the explanation is missing; reuse an adequate model or account. The [Table of Contents](_index.md#table-of-contents) gives direct access to the methods, and the [Architectural Reference](_index.md#management-accounting-principles-framework-architectural-reference) explains the repertoire. A service with the needed access and capability can reconcile accounts or apply an agreed charging rule. If the question concerns a proposed price or rule, distinguish the contribution of whoever devised it from the decision required to adopt it. Ask for an explanation of the calculation when its grounds are in doubt. In MA.4:5, 4 identifies the pattern and 5 its section.

The calculations below are constructed cases under supplied operating, contractual and accounting premises. When applying them, use the applicable facts, reporting rules and decisions. Where evidence or a decision is missing, obtain it from a source competent to supply it.

### MA-E1 — An order is priced below reported average cost

- **Situation:** A proposed order looks loss-making in the standard report, but its resource demands, capacity conditions and payments may tell a different story.
- **Question:** What does accepting the work change, and can its payments and operating demands be met when required?
- **First useful result or blocker:** A usable resource and monetary model, then an operating comparison and the remaining capacity or funding question.
- **Start with:** [MA.1 - Build the Resource-Consumption and Cost Model](08-ma-1---build-the-resource-consumption-and-cost-model.md) when the dependencies are missing. Use an adequate model directly; enter MA.2 or MA.3 for a disputed capacity or assignment meaning.
- **Stop or return:** Supply the supported quantities and conditions to OPS.14 for the comparison. An unresolved schedule, financial term or funding question returns to the practice that can settle it.

1. **Recover what the order consumes.** [MA.1 §5.1](08-ma-1---build-the-resource-consumption-and-cost-model.md#ma151---a-test-order-below-reported-average-cost) shows why the full setup range puts the test order above the 20 free rig-hours and within one additional block. Better precision would leave that choice unchanged.
2. **Attach payments through the supply arrangement.** [MA.2 - Explain the Cost and Use of Capacity](09-ma-2---explain-the-cost-and-use-of-capacity.md) explains why the block costs 240 even when partly used and why using qualified staff adds no pay here. Including materials and supplier charges gives 540. If the disputed 1,500 is a shared assignment, recover its basis through [MA.3 - Assign Shared Costs for the Stated Use](10-ma-3---assign-shared-costs-for-the-stated-use.md).
3. **Compare alternatives and check funding.** Without displacement or other changes, OPS.14 gives a gain of 1,200 − 540 = 660. The dated cash account shows a gap of 40 on day 7. A receipt of 50 common to both alternatives before then would fund the order while leaving the gain unchanged.
4. **Return to the changed premise.** An eleven-hour setup would put demand above available capacity. Reopen the schedule and resource account. Changed payment dates alone call for a new funding check.

### MA-E2 — Profit and cash movement disagree

- **Situation:** A positive reported result coexists with falling cash, and a lower unit-cost figure may be encouraging additional production.
- **Question:** Which differences belong to the accounts' meanings, and which action or use of the account may need to change?
- **First useful result or blocker:** A reconciled explanation of the accounts; if their use is the problem, a supported change to that use or the unresolved behavioral explanation.
- **Start with:** [MA.4 - Reconcile Operating, Reporting and Cash Accounts](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md). Use [MA.9 - Design and Examine the Use of Management Accounting Information](16-ma-9---design-and-examine-the-use-of-management-accounting-i.md) directly when the monetary meanings are adequate and the unresolved question concerns behavior.
- **Stop or return:** A sufficient reconciliation can finish the request. A funding decision needs the whole timed cash position; changing rewards or authority needs the responsible organizational decision.

1. **Reconcile accounts for the same events.** In [MA.4 §5.1](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md#ma451---one-period-with-zero-opening-balances), full costing puts 120 more into closing inventory than the internal account does. That explains the higher profit.
2. **Explain the cash movement.** Here payables are unchanged. From each profit deduct the increase in inventory valued on the same basis and the 200 increase in receivables. Full costing gives 300 − 200 − 200 = −100. The internal account gives 180 − 80 − 200 = −100. Obtain disputed event facts from OPS.15 and policy judgements from the responsible reporting practice.
3. **Examine the incentive.** With the same 300 resource payment and sales of sixty, producing 120 units in place of 100 lowers unit cost from five to 4.5. At two per unit, the extra material paid for now uses forty more cash. All twenty additional units remain unsold. MA.9 asks whether this incentive, anticipated demand or something else actually drove production.
4. **Change the use when warranted.** A manager can judge output against demand, inventory and resource use while keeping the reporting policy. If the basis of measurement or allocation changed, use MA.4 or MA.3 before [MA.7 - Explain a Cost or Margin Difference](14-ma-7---explain-a-cost-or-margin-difference.md) to obtain comparable amounts.
5. **Carry balances forward.** [MA.4 §5.2](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md#ma452---continue-through-the-next-period) shows why releasing earlier inventory cost can reverse the difference between results.

### MA-E3 — The forecast has become a resource negotiation

- **Situation:** One number is expected to serve as demand outlook, ambition, resource request and authorization, obscuring the meaning of any difference.
- **Question:** What do the numbers establish about demand, ambition and provision, and what decision, if any, follows?
- **First useful result or blocker:** A supported comparison of expectation, ambition, request and authorization. If a decision is needed, identify who can make it and what the comparison supplies.
- **Start with:** [MA.6 - Separate Forecasts, Targets and Resource Requests](13-ma-6---separate-forecasts-targets-and-resource-requests.md) for mixed meanings; [MA.5 - Construct and Update an Operating Forecast](12-ma-5---construct-and-update-an-operating-forecast.md) when the meanings are settled and the outlook needs construction or revision.
- **Stop or return:** Keep an adequate expectation visible. A resource request, its authorization and usable provision remain different results.

1. **Recover the use of each number.** Which provision was requested? Which was approved? In [MA.6 §5](13-ma-6---separate-forecasts-targets-and-resource-requests.md#ma65---archetypal-grounding) the approved provision supports 110, even though the request covers 130.
2. **Locate the unresolved choice.** Use a supported forecast or estimate demand beyond existing bookings (MA.5:5.1). Where needed, MA.1 and MA.2 yield resource requirements and payments. If the comparison lacks a defensible aim, use [OPS.21](../ops/56-ops-21---choose-operating-aims-targets-and-comparisons.md). The responsible manager can now consider changes in provision, scope or ambition. Keep proposed resources in the scenario where they are obtained.
3. **Update the outlook.** When mean demand rises to 115 the difference from authorized capability is five units. For expected unserved demand, first find the shortfall in each situation, then weight those counts (MA.6:4.3). Target, authorization and fixed payment terms stand until changed. What would it cost to cover all 130 before the orders arrive? Follow the request through approval, booking and use in MA.6 §5.
4. **Use later results without rewriting the earlier prediction.** Retain its premises. MA.7:5.2 separates the mix effect from the net usage variance. Allow for action prompted by the forecast itself. If negotiation or reward suppresses unwelcome expectations, examine that use through MA.9. For a performance judgement use [OPS.22](../ops/57-ops-22---interpret-operating-performance-and-decide-the-resp.md) and take any proposed response to whoever can decide. The [repair cooperative case (Engineering.Reference:7)](../../engineering-dpf-suite/suite-reference/09-engineering-reference-7---how-should-we-set-a-target-and-jud.md) shows how to revise the review rule.

### MA-E4 — Two customer cohorts share one paid service team

- **Situation:** A proposed cohort appears to contribute money, but it will share capacity and payment dates with an existing cohort.
- **Question:** What does adding it change after their demands are combined, and can the work and payments be met?
- **First useful result or blocker:** A joint resource account, the new cohort's future monetary difference and the whole dated cash position, with unresolved capacity or later flows kept visible.
- **Start with:** [MA.8 - Account for Customer and Product Economics Over Time](15-ma-8---account-for-customer-and-product-economics-over-time.md) when population or time is unclear. Use adequate supplied cohort quantities directly, then obtain missing resource and supply relationships through MA.1–MA.2.
- **Stop or return:** OPS.14 uses feasible future consequences for the operating comparison. An unknown obligation returns to FDM, a funding question to the relevant financial practice, and a sufficient supported account can finish the accounting request.

1. **Put both populations into the same calendar.** In this teaching case, the supplied active-customer quantities for months 2–4 are 80, 60 and 45 for the existing cohort, and 40, 20 and 10 for the proposed cohort. Treat these quantities as conditional. MA.8 explains how to obtain the calendar quantities from cohort age when they are missing.

2. **Construct the shared resource demand.** Each cohort requires two setup hours per month plus 0.25 qualified service hour per active customer. The cohorts share 26 usable hours for an unchanged monthly payment of 240. The buyer has authority to secure one further nine-hour block in each month for 180, paid at that month's start. The supplier guarantees a block if booked by the agreed cutoff. Scheduling is supplied as feasible whenever the demands fit those quantities.

   | Calendar month | Existing cohort hours | Proposed cohort hours | Joint demand | Additional block needed |
   | --- | ---: | ---: | ---: | --- |
   | 2 | 2 + 80 × 0.25 = 22 | 2 + 40 × 0.25 = 12 | **34** | **One** |
   | 3 | 2 + 60 × 0.25 = 17 | 2 + 20 × 0.25 = 7 | **24** | None |
   | 4 | 2 + 45 × 0.25 = 13.25 | 2 + 10 × 0.25 = 4.5 | **17.75** | None |

   Each cohort would fit the basic capacity alone, but their month-2 total requires the extra block. Both setups remain because the supplied work requires them. A proposed shared setup needs an operating basis before either is removed. The payment of 240 is for the common supply arrangement and appears once in the whole account.

3. **Distinguish the future difference from assigned and historical amounts.** The provider pays 600 to acquire the proposed cohort before month 2. For each active customer, the provider pays 3 for service at month start and receives 15 from the customer at month end. Receipts total 15 × (40 + 20 + 10) = **1,050** and direct service payments total 3 × 70 = **210**. The added capacity payment is 180, so the future difference is **1,050 − 210 − 180 − 600 = 60**, with other flows unchanged.

   The existing cohort's acquisition payment of 2,000 is historical. A report assigns eight of team cost per active customer to the new cohort, totaling 560 over these months. MA.3 can explain that assignment; it is not another payment on top of the actual supply arrangements. The +60 concerns only this three-month alternative under the supplied conditions. Later flows and the responsible decision criteria remain outside that calculation.

4. **Restore the whole cash position at each payment date.** Without the new cohort, 900 would be available at every relevant date after all existing receipts and obligations, including the unchanged team payment. Acquisition reduces that position to 300. Add the new flows cumulatively to this baseline:

   | Date | Additional payment or receipt at this date | Whole cash position |
   | --- | ---: | ---: |
   | Before month 2: acquisition | −600 | **300** |
   | Month 2 start: service and block | −120 − 180 | **0** |
   | Month 2 end: receipts | +600 | **600** |
   | Month 3 start: service | −60 | **540** |
   | Month 3 end: receipts | +300 | **840** |
   | Month 4 start: service | −30 | **810** |
   | Month 4 end: receipts | +150 | **960** |

   The positive difference coexists with zero cash buffer at the month-2 start. No unchanged payment is subtracted again after it has entered the baseline. MA.4 supplies a needed reconciliation to reported results, which can recognize amounts at different times.

5. **Reopen only the changed condition and its consequences.** Suppose evidence now bounds service effort for each active customer between 0.25 and 0.30 hour, without establishing one common rate for all customers. Add these individual bounds while keeping both setups. Joint demand is **34–40**, **24–28** and **17.75–20.5** hours. Month 2 may exceed the maximum supplied 35; month 3 may need the extra block above 26; month 4 fits.

   Find out whether month 2 can be kept within 35 hours. A reliable bound on the total suffices. While that remains open, the receipts are conditional. If 35 hours will not suffice, find another way to do the work before counting on those receipts. Cost any revised plan afresh. If month 2 is feasible on the original terms, must we pay another 180 at the start of month 3? If we can establish in time that the work fits 26 hours and avoid the charge, the difference remains **+60**. With the charge it becomes **−120**.

   Suppose both 24 and 28 hours remain possible when we must book the month-3 block, and we cannot cancel or recover the charge. To guarantee service we must cover 28. Even if the work takes only 24 hours we pay the 180. The balance at the start of month 3 falls from 540 to 360 and the closing balance from 960 to 780. If reliable information arrives **before booking** and establishes that 26 hours suffice, we can avoid that 180. A later report can explain the unused hours. Apply [MA.5 §4.3](12-ma-5---construct-and-update-an-operating-forecast.md#ma543---carry-the-outlook-through-work-and-monetary-accounts) and check both the authority to book (MA.6) and the supplier’s ability to deliver when we act.

### MA-E5 — Can we afford to deliver what we propose?

- **Situation:** We have yet to find a workable way to supply a product at a margin worth pursuing or run a service within its funding. The selling price and likely orders may still be open.
- **Question:** Which changes in the offer, work and provision could produce an economically supportable arrangement?
- **First useful result or blocker:** Joint activity-design alternatives with their whole consequences and remaining conditions, or grounds for concluding that the result is out of reach with the means available.
- **Start with:** [MA.10 - Work Back from Economic Limits and Targets to a Feasible Design](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md). Work out what we can spend under the proposed terms. Trace any excess to the work or terms that cause it and test changes with those who could make them.
- **Stop or return:** If supported alternatives already exist, use the adequate account and receiving comparison directly. For an unresolved premise, seek the evidence from those who can establish technical feasibility, likely orders and prices, available resources or funding. Take any change in funding authority to those entitled to decide.

MA.10:5 contrasts a product and support redesign with a funded service whose access and qualified capacity constrain the possible changes. A specialist’s schedule shows when we can take another order without reducing the total hours needed for the same output. Could shortening later work free an earlier hour? [Try rearranging the work and compare the cost of any help still needed with what the order can cover](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order). See [MA.10 §5.3](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma1053---which-day-needs-the-hour) when a customer can name the day later and [§5.4](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma1054---does-sharing-a-preparation-save-money) when a change in preparation also changes pay.

### MA-E6 — Information needed before a joint commitment

- **Situation:** Participants need to make a joint service commitment, but their existing information does not support the required coordination. The need for this information can arise before any harmful effect of a measure has been observed.
- **Question:** What account and comparison must reach which participants in time for them to choose and carry out the needed action?
- **First useful result or blocker:** An information arrangement connecting the decision, participants, actions and timing, or an unresolved condition preventing its use.
- **Start with:** [MA.9 - Design and Examine the Use of Management Accounting Information](16-ma-9---design-and-examine-the-use-of-management-accounting-i.md). Work back from each participant’s choice to the comparison they need and when they need it (§4.0). If the promise depends on shared specialist time, count work that serves several users once, add separate performances and compare the total with time available.
- **Stop or return:** Retain an adequate arrangement. To assess a new promise, distinguish expected requests from work the service must provide and identify which requests can become due together. Trace what each participant could work out in time from the account. If the same figures leave the proposed promise feasible in one case and infeasible in another, supply what distinguishes those cases in time or find a promise we can honour in both (MA.9 §4.0). For a repair that depends on what participants actually received, understood or did, look first at their work and the records available. Return a missing capacity or authority decision to its responsible participants.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Management Accounting Principles Framework Architectural Reference

- [MA.Reference:1 - The working problem](01-ma-reference-1---the-working-problem.md) (52 lines)
- [MA.Reference:2 - How the methods connect](02-ma-reference-2---how-the-methods-connect.md) (28 lines)
- [MA.Reference:3 - A model that changes the next decision](03-ma-reference-3---a-model-that-changes-the-next-decision.md) (10 lines)
- [MA.Reference:4 - Correct use, evidence and effort](04-ma-reference-4---correct-use-evidence-and-effort.md) (10 lines)
- [MA.Reference:5 - Why this organization of methods](05-ma-reference-5---why-this-organization-of-methods.md) (12 lines)
- [MA.Reference:6 - Sources, qualifications and changed conditions](06-ma-reference-6---sources-qualifications-and-changed-conditio.md) (16 lines)
- [MA.Reference:End](07-ma-reference-end.md) (2 lines)

### Patterns

- [MA.1 - Build the Resource-Consumption and Cost Model](08-ma-1---build-the-resource-consumption-and-cost-model.md) (227 lines)
- [MA.2 - Explain the Cost and Use of Capacity](09-ma-2---explain-the-cost-and-use-of-capacity.md) (158 lines)
- [MA.3 - Assign Shared Costs for the Stated Use](10-ma-3---assign-shared-costs-for-the-stated-use.md) (136 lines)
- [MA.4 - Reconcile Operating, Reporting and Cash Accounts](11-ma-4---reconcile-operating-reporting-and-cash-accounts.md) (178 lines)
- [MA.5 - Construct and Update an Operating Forecast](12-ma-5---construct-and-update-an-operating-forecast.md) (174 lines)
- [MA.6 - Separate Forecasts, Targets and Resource Requests](13-ma-6---separate-forecasts-targets-and-resource-requests.md) (133 lines)
- [MA.7 - Explain a Cost or Margin Difference](14-ma-7---explain-a-cost-or-margin-difference.md) (152 lines)
- [MA.8 - Account for Customer and Product Economics Over Time](15-ma-8---account-for-customer-and-product-economics-over-time.md) (178 lines)
- [MA.9 - Design and Examine the Use of Management Accounting Information](16-ma-9---design-and-examine-the-use-of-management-accounting-i.md) (190 lines)
- [MA.10 - Work Back from Economic Limits and Targets to a Feasible Design](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md) (249 lines)

### Management Accounting Principles Framework Sources and Edition Notes

- [Management Accounting Principles Framework Sources and Edition Notes](18-management-accounting-principles-framework-sources-and-editi.md) (6 lines)
- [MA.Sources:1 - Edition record](19-ma-sources-1---edition-record.md) (9 lines)
- [MA.Sources:2 - Source locators](20-ma-sources-2---source-locators.md) (49 lines)
- [MA.Sources:End](21-ma-sources-end.md) (1 lines)
