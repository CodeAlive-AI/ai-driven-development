# Corporate Finance Principles Framework

**DocID:** `FIN` within **FPF Library**.

**Edition:** [FIN 1.0](38-fin-sources-1---edition-record.md)\
**Author:** Anatoly Levenchuk, with AI-assisted development and review

The financial relations of corporate activity and methods for valuing investments, constructing financing, preserving liquidity, managing exposure and changing financial arrangements.

# Table of Contents

**Reader entry**

| § | Publication unit | Use |
| --- | --- | --- |
| — | [Corporate Finance Readme](_index.md#corporate-finance-readme) | Follow connected financial decisions and a direct value calculation. |
| — | [Corporate Finance Principles Framework Architectural Reference](_index.md#corporate-finance-principles-framework-architectural-reference) | Understand the financial subject, its knowledge and constructions, and how the methods connect. |
| FIN.Reference:1 | [Problem frame](01-fin-reference-1---problem-frame.md) |  |
| FIN.Reference:2 | [Problem](02-fin-reference-2---problem.md) |  |
| FIN.Reference:3 | [Forces](03-fin-reference-3---forces.md) |  |
| FIN.Reference:4 | [Solution](04-fin-reference-4---solution.md) |  |
| FIN.Reference:5 | [Archetypal Grounding](05-fin-reference-5---archetypal-grounding.md) |  |
| FIN.Reference:6 | [Bias-Annotation](06-fin-reference-6---bias-annotation.md) |  |
| FIN.Reference:7 | [Conformance Checklist](07-fin-reference-7---conformance-checklist.md) |  |
| FIN.Reference:8 | [Common Anti-Patterns and How to Avoid Them](08-fin-reference-8---common-anti-patterns-and-how-to-avoid-them.md) |  |
| FIN.Reference:9 | [Consequences](09-fin-reference-9---consequences.md) |  |
| FIN.Reference:10 | [Architectural Rationale](10-fin-reference-10---architectural-rationale.md) |  |
| FIN.Reference:11 | [SoTA-Echoing](11-fin-reference-11---sota-echoing.md) |  |
| FIN.Reference:12 | [Relations](12-fin-reference-12---relations.md) |  |
| FIN.Sources:1 | [Edition record](38-fin-sources-1---edition-record.md) |  |
| FIN.Sources:2 | [Source guidance](39-fin-sources-2---source-guidance.md) |  |
| — | [Sources and Edition Notes](37-corporate-finance-principles-framework-sources-and-edition-n.md) | Find supplying editions, source guidance and citation information. |

**Part A - Cash and decision accounts**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [FIN.1 - Frame the Corporate Finance Decision, Corporation, Jurisdiction, and Time](14-fin-1---frame-the-corporate-finance-decision-corporation-jur.md) | Stable | financial question; corporation; jurisdiction; horizon | FDM and C.11.DUA when needed |
| 2 | [FIN.2 - Assess Liquidity and Funding Needs by Date](15-fin-2---assess-liquidity-and-funding-needs-by-date.md) | Stable | cash gap; liquidity; cash forecast; drawable facility | FIN.4; FDM when needed |
| 3 | [FIN.3 - Manage Working Capital and Cash Conversion](16-fin-3---manage-working-capital-and-cash-conversion.md) | Stable | working capital; inventory; customer advance; cash conversion | FIN.2; MA and OPS when needed |
| 4 | [FIN.4 - Prepare Accounts and Forecasts for the Finance Decision](17-fin-4---prepare-accounts-and-forecasts-for-the-finance-decis.md) | Stable | profit to cash; finance projection; pro forma; forecast | MA and FDM when needed |

**Part B - Investment and value**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 5 | [FIN.5 - Estimate Cost of Capital and Financing Constraints](18-fin-5---estimate-cost-of-capital-and-financing-constraints.md) | Stable | discount rate; WACC; equity return; financing constraints | FIN.4; FIN.10 when needed |
| 6 | [FIN.6 - Value Capital Projects](19-fin-6---value-capital-projects.md) | Stable | capital project; NPV; opportunity cost; payback | FIN.4–FIN.5; FIN.7 for continuing value; FIN.8 when needed |
| 7 | [FIN.7 - Value Assets and the Corporation](20-fin-7---value-assets-and-the-corporation.md) | Stable | enterprise value; equity value; DCF; comparables | FIN.4–FIN.5; FIN.8 when needed |
| 8 | [FIN.8 - Value Financial and Real Options](21-fin-8---value-financial-and-real-options.md) | Stable | real option; defer; expand; abandon; binomial | FIN.5; FDM when needed |
| 9 | [FIN.9 - Compare Capital Investments and Allocations](22-fin-9---compare-capital-investments-and-allocations.md) | Stable | capital rationing, shared funds, joint cash flows, acquisition, divestment, synergy, price | FIN.2, FIN.6–FIN.8, FIN.10–FIN.12, FIN.19 and FIN.21 as needed |

**Part C - Financing, distributions and recovery**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 10 | [FIN.10 - Design Financing Instruments and Terms](23-fin-10---design-financing-instruments-and-terms.md) | Stable | financing construction; participant terms; loan; issue fee; maturity | FIN.2; FDM and ECO when needed |
| 11 | [FIN.11 - Select Capital Structure](24-fin-11---select-capital-structure.md) | Stable | debt equity mix; debt capacity; capital structure | FIN.5; FIN.10–FIN.12 when needed |
| 12 | [FIN.12 - Preserve Covenant Headroom and Financing Flexibility](25-fin-12---preserve-covenant-headroom-and-financing-flexibilit.md) | Stable | covenant; headroom; waiver; refinancing | FIN.2; FIN.10 when needed |
| 13 | [FIN.21 - Decide How Much Capital to Retain or Return](26-fin-21---decide-how-much-capital-to-retain-or-return.md) | Stable | dividend; buyback; retain capital; payout | FIN.2; FIN.7, FIN.9 and FIN.11–FIN.12 when needed |
| 14 | [FIN.22 - Compare Financial Restructuring and Recovery Routes](27-fin-22---compare-financial-restructuring-and-recovery-routes.md) | Stable | financial distress; restructuring; recovery; interim finance | FIN.2; FIN.7 and FIN.10–FIN.12 when needed |
| 15 | [FIN.23 - Construct Financing Arrangements Across Group Entities](28-fin-23---construct-financing-arrangements-across-group-entit.md) | Stable | group financing; intercompany loan; parent borrowing; cash pool; guarantee | FIN.2, FIN.10, FIN.11; FDM.2 and ECO when needed |

**Part D - Exposure and treasury action**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 16 | [FIN.13 - Identify and Measure Financial Exposures](29-fin-13---identify-and-measure-financial-exposures.md) | Stable | currency; rates; credit; counterparty; financial exposure | FIN.4; FDM when needed |
| 17 | [FIN.14 - Decide Whether and How to Hedge or Transfer Financial Risk](30-fin-14---decide-whether-and-how-to-hedge-or-transfer-financi.md) | Stable | hedge; forward; swap; partial receipt; residual risk | FIN.13; FIN.2 and FIN.8 when needed |
| 18 | [FIN.15 - Execute Treasury and Liquidity Decisions](31-fin-15---execute-treasury-and-liquidity-decisions.md) | Stable | treasury execution; payment; short-term investment; settlement | Selected financial decision; FDM when needed |

**Part E - Advice, renewal and continuing practice**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 19 | [FIN.16 - Prepare a Finance Recommendation and Return It for a Decision](32-fin-16---prepare-a-finance-recommendation-and-return-it-for.md) | Stable | recommendation; conditional advice; evidence demand | Selected FIN results; C.11.DUA when needed |
| 20 | [FIN.17 - Refresh Financial Models and Data](33-fin-17---refresh-financial-models-and-data.md) | Stable | model refresh; changed data; revised forecast | The affected FIN result |
| 21 | [FIN.18 - Choose Whether and How to Change Corporate-Finance Methods](34-fin-18---choose-whether-and-how-to-change-corporate-finance.md) | Stable | method choice; forecast comparison; trial; model improvement | The direct financial method; C.11.DUA when needed |
| 22 | [FIN.19 - Reconcile Simultaneous Corporate-Finance Work Across Claims and Horizons](35-fin-19---reconcile-simultaneous-corporate-finance-work-acros.md) | Stable | concurrent finance work; shared cash; multiple horizons | C.32.MWA; direct FIN methods when needed |
| 23 | [FIN.20 - Deliberately Continue and Change Corporate-Finance Culture](36-fin-20---deliberately-continue-and-change-corporate-finance.md) | Stable | finance culture; forecast use; practice retention | C.36; MA.9 and C.11.DUA when needed |

## Links from earlier editions

### “FIN.1:4.1 - Turn the request into an answerable choice”

[FIN.1:4.1 - Identify the financial finding or choice](14-fin-1---frame-the-corporate-finance-decision-corporation-jur.md#fin141---identify-the-financial-finding-or-choice).

### “FIN.13:4.1 - ‘Start with the consequence that can change a decision’?”

[FIN.13:4.1 - Which consequence are you measuring, and against what baseline?](29-fin-13---identify-and-measure-financial-exposures.md#fin1341---which-consequence-are-you-measuring-and-against-what-baseline).

# Corporate Finance Readme

## Practical entries

Start with the result you need. The entries below follow a cash shortage through funding and payment, a purchase price through the buyer's decision, competing proposals through a common fund and a changed receipt through a treasury response. Reuse adequate accounts. The short project example at the end shows where a direct calculation can finish.

The numerical cases are constructed examples. Use the Table of Contents for a known PatternID or another financial question. When entrusting work to a colleague or service, describe the financial matter and specify the calculation, judgement, decision or action you need. An authorized service may calculate a draw or carry out a payment. A valuation engagement may require the appointed valuer’s own judgement. Use the terms and actual capabilities to decide which work can be supplied by someone else.

### FIN-E1 - A profitable order leaves a day-7 cash gap

- **Situation:** An operating account establishes that an order is feasible and brings 1,200 on day 28 against incremental payments of 440 on day 0 and 100 on day 7. The whole-business baseline, after all other flows, has cash of 500 at each relevant date.
- **Question:** Which available arrangement funds the order while preserving the required cash?
- **First useful result or blocker:** Compare what the payer can use at each cutoff with the payments and reserve due then. Here that reveals a day-7 gap of 40 before any positive reserve. A response is usable only if its money arrives in time and its later payments remain fundable.
- **Start with:** [FIN.2](15-fin-2---assess-liquidity-and-funding-needs-by-date.md) for the dated cash account, then [FIN.3](16-fin-3---manage-working-capital-and-cash-conversion.md) for the customer-advance alternative or [FIN.10](23-fin-10---design-financing-instruments-and-terms.md) for financing terms. Use [FIN.15](31-fin-15---execute-treasury-and-liquidity-decisions.md) for the selected permitted action.
- **Stop or return:** Complete the comparison with a supported choice of an arrangement whose receipts are available in time and whose repayments are fundable, or explain which missing condition affects the choice. An upper bound on available funds below the amount due can settle infeasibility for the stated terms. If other arrangements are within the commission, assess what they can provide. Return when collection, reserve, fees, draw access or repayment changes.

The order requires 26–29 rig-hours. The supplied operating plan has 20 usable hours plus an available ten-hour block costing 240. Materials cost 200 and supplier service costs 100. Materials and the block require 440 on day 0; the supplier's 100 is due on day 7. Those adequate operating and accounting results give the 540 of incremental payments and a favorable contribution of 660. Finance can use them directly.

After paying 440, cash is 60. The day-7 payment of 100 creates the gap of 40. A committed facility can supply up to 80 before that payment; it withholds a fee of 3 and requires principal plus interest of 2 on day 28, after the invoice receipt has cleared under the conditions compared here. A gross draw of 43 supplies net cash 40. Alternatively, the customer has agreed to pay 96 on day 6 against 100 of the invoice, leaving 1,100 on day 28.

| Available arrangement | Cash after day-7 payment | Cash after day-28 flows | Incremental gain over the 500 baseline |
| --- | ---: | ---: | ---: |
| Draw 43, then repay 45 | 0 | 1,155 | 655 |
| Receive the agreed advance of 96 | 56 | 1,156 | 656 |

With both counterparties paying on the dates in the table, the advance provides one more unit of gain and a larger buffer. A commitment to pay 96 establishes the claim. If a delay is among the conditions the funding plan must cover, establish a way to have cash ready by the day-7 cutoff. The borrower may have to fund in advance while either outcome is still possible. A draw triggered by late notice works only if it can still settle in time. Without the customer's agreement, the proposed advance is not available to pay the day-7 obligation. If a positive reserve is required, the zero-cash facility row must change. If collection moves to day 40 but the loan remains due on day 28, its 45 repayment becomes a new gap. A positive total contribution does not establish an extension.

[FIN.16](32-fin-16---prepare-a-finance-recommendation-and-return-it-for.md) supports the advance on the stated terms. Qualify it if agreement or timely receipt is uncertain. Check draw access for the loan or any fallback that relies on it. Treasury then uses [FIN.15](31-fin-15---execute-treasury-and-liquidity-decisions.md) under the existing authority to perform the selected action and reconcile what settled. Under the loan alternative, if collection slips to day 40, [FIN.17](33-fin-17---refresh-financial-models-and-data.md) updates the liquidity projection and returns the unfunded day-28 repayment to [FIN.10](23-fin-10---design-financing-instruments-and-terms.md). The operating contribution can remain 660 on unchanged operating grounds, but the earlier net gain of 655 must be recalculated with a feasible repayment arrangement and its cost.

### FIN-TRANSACTION - Compare an acquisition price with value and available funding

- **Situation:** An operating business is valued at 100, and the buyer is considering paying 100 for its equity.
- **Question:** What value would the buyer obtain at the proposed price, and can the purchase be funded on that basis?
- **First useful result or blocker:** A transaction comparison that includes the acquired claims and buyer's incremental effects, with any funding condition needed before the buyer can act.
- **Start with:** [FIN.7](20-fin-7---value-assets-and-the-corporation.md) if the value of the acquired interest is unresolved; [FIN.9](22-fin-9---compare-capital-investments-and-allocations.md) if that value is already supplied.
- **Stop or return:** A supported conditional recommendation can finish the advice. Return to the affected value or funding calculation when price, included claims, benefits or payment conditions change.

In FIN.7's constructed case, operating enterprise value is 100. Debt with market value 30 remains in the acquired company, and included excess cash of 10 is freely transferable after closing. With no other claim adjustment, standalone equity value is 100 − 30 + 10 = 80. That is the interest value FIN.9 uses to compare with the equity price.

The buyer-specific benefits have present value 30, while integration and other incremental costs have present value 15, on the same date, currency and after-tax basis. At price 100, buyer value is 80 + 30 − 15 − 100 = −5. At price 90, it is +5.
The +5 is a conditional financial result. [FIN.2](15-fin-2---assess-liquidity-and-funding-needs-by-date.md) uses the purchase payments and their dates in the buyer's cash account. The acquired cash of 10 becomes available after closing and cannot fund a payment due before then. If the buyer needs external funds, [FIN.10](23-fin-10---design-financing-instruments-and-terms.md) compares obtainable terms by net proceeds, availability and later payments. A material change to debt and equity mix calls for [FIN.11](24-fin-11---select-capital-structure.md); a relied-on borrowing restriction calls for [FIN.12](25-fin-12---preserve-covenant-headroom-and-financing-flexibilit.md). These results can change whether the purchase is available and what financing effects enter the valuation. Count any such effect once on a matching basis.

[FIN.16](32-fin-16---prepare-a-finance-recommendation-and-return-it-for.md) combines the value comparison with those funding results for the buyer's decision. It can return a price-conditioned recommendation or the funding condition preventing action. If the estimate of buyer benefits relies on another deal, [check what produced the earlier result and whether those conditions hold here](22-fin-9---compare-capital-investments-and-allocations.md#fin944---build-the-buyers-acquisition-comparison). If the expected benefits change, [FIN.17](33-fin-17---refresh-financial-models-and-data.md) returns their consequences to FIN.9. If the debt or cash included in the deal differs from what the valuation assumed, return to FIN.7 before retaining the +5 conclusion. Using the recommendation for action still depends on the assumed consents and ability to realize benefits. When the buyer needs to compare the acquisition with a capital project and a paid expansion right, use the [connected capital-use example in FIN.9](22-fin-9---compare-capital-investments-and-allocations.md#fin951---a-project-an-acquisition-and-an-expansion-choice). It compares values at one date and funding when payments fall due.

### FIN-PORTFOLIO - Can we fund both proposals?

Compare [what we can fund together](22-fin-9---compare-capital-investments-and-allocations.md#fin942---compare-value-under-interactions-and-dated-constraints). Start with what would be paid and received under the combination. Check what each payer can commit and pay at each date, including the first payment and the obligations left after it. If an advance would leave a shortfall, find how much the payer could advance on the proposed terms and check that the supplier can still do the work. If each team may commit without asking again, [test the choices they can make together](22-fin-9---compare-capital-investments-and-allocations.md#fin943---align-service-lives-and-preserve-later-choices). A common fund that lets management pick either proposal may be too small to leave that decision with both teams.

### FIN-E3 - A currency hedge meets a partial customer payment

- **Situation:** A customer owes 100 foreign units on day 30. A physical forward requires delivery of 100 foreign units for 90 home units that day, but the customer pays only 60.
- **Question:** What does the hedge protect, and what must treasury now fund?
- **First useful result or blocker:** Compare what must be delivered with what has arrived by settlement. Price any shortfall and check that treasury can fund the purchase in time. Here, at spot 0.95 home per foreign unit, buying the missing 40 costs 38 home units. If funded and settled, current net home cash is 52 and the unpaid customer claim of 40 foreign units remains.
- **Start with:** [FIN.14](30-fin-14---decide-whether-and-how-to-hedge-or-transfer-financi.md) for the combined receipt and hedge; [FIN.13](29-fin-13---identify-and-measure-financial-exposures.md) if the underlying exposure or remaining claim is unclear.
- **Stop or return:** Settle through [FIN.15](31-fin-15---execute-treasury-and-liquidity-decisions.md) only with the required funding and authority. Reassess the remaining claim and future protection after the customer payment and forward settlement.

With the full customer receipt, the forward exchanges the 100 foreign units for 90 home units. FIN.14's partial-receipt case keeps the customer's outstanding claim separate from the forward's unchanged delivery obligation. The receipt supplies 60, so treasury must obtain the other 40. Buying them at 0.95 requires 38 home units; purchase and forward settlement together give 90 − 38 = 52 of net home cash.

That net amount does not supply the money needed before the currency purchase. [FIN.2](15-fin-2---assess-liquidity-and-funding-needs-by-date.md) checks usable funds at that time. In FIN.15's continuation, only 20 home units are usable, leaving a funding need of 18. Treasury needs a funded purchase or must return the execution problem through the provider's supported recovery and the relevant decision authority. Entering a purchase instruction does not establish delivery.

After the purchase and forward settlement, use FIN.15 to reconcile the amounts and dates. The unpaid customer claim of 40 remains unless a separate event changes it. [FIN.17](33-fin-17---refresh-financial-models-and-data.md) carries the partial payment into the cash and exposure accounts; FIN.13 and FIN.14 use the remaining claim, its expected collection and existing protection to decide whether future protection needs changing.

FIN.15's [funded continuation](31-fin-15---execute-treasury-and-liquidity-decisions.md#fin1552---complete-the-partial-receipt-hedge-with-actual-interim-finance) makes the remaining steps explicit. With the stated zero reserve, no other flows, 20 opening cash and an attainable draw of 18 before purchase, the currency purchase leaves home cash zero. The forward then supplies 90; repayment of 18.50 leaves 71.50. The net increase of 51.50 is the original contribution 52 less finance cost 0.50, and the customer still owes 40.

Before entering a new hedge, FIN.14's [comparison of fixed and optional protection](30-fin-14---decide-whether-and-how-to-hedge-or-transfer-financi.md#fin1451---compare-a-fixed-amount-a-smaller-amount-and-optional-protection) shows how another collection amount can change the preferred design. That comparison does not cancel the already contracted forward in this entry. When the exposure changes, check the rights and available modification terms of the existing contract.

### FIN-FUNDING - Develop financing that is not yet an offer

- **Situation:** A worthwhile activity needs money before it generates receipts, and the currently offered finance does not fit its amount, dates or risk.
- **Question:** Can a different combination of contributions and financial terms make the activity worth financing for the required participants?
- **First useful result:** A connected financing proposal with each participant's contribution, financial consequence and unresolved commitment; or a reason to change the activity or stop.
- **Start with:** [FIN.10:4.1.1](23-fin-10---design-financing-instruments-and-terms.md#fin10411---recover-the-participants-from-what-the-financing-must-accomplish). Find the payment or risk still uncovered. Who could cover it, on what dates and for what benefit compared with their other options? Look for terms that could work for all the necessary parties. In §5.4 the gap after the largest bank loan is exactly the most the customer can advance. The customer sets a minimum discount for advancing that amount. The cash the manufacturer insists on keeping after repayment limits the discount it can give. Together those two limits give a range of prices to negotiate. Section 5.5 separates the equity for a trial from two prospects for deployment. An investor might only consider funding it later or might commit now to fund it on stated terms.
- **Stop or return:** A sufficiently explained negotiating proposal can finish the analysis. Return when a participant's alternative, available amount, risk condition or closing time changes. Count funds as available only when their amount, timing and access conditions support that use.

### FIN-GROUP - Build the financial connections between companies

- **Situation:** One subsidiary has surplus money and another needs capital, or a new funding arrangement would move claims between the parent, subsidiaries and external providers.
- **Question:** Which arrangement supplies the needed funds while preserving the participants' own obligations and an acceptable distribution of benefit and risk?
- **First useful result:** A financing design with entity cash paths, internal and external terms, loss consequences and a feasible transition.
- **Start with:** [FIN.23](28-fin-23---construct-financing-arrangements-across-group-entit.md). Trace each entity’s payments and available funds by date. Compare where borrowing or support could sit, who would bear a loss and what transfers the terms permit. Its internal-loan case constructs the transaction and then revises it when the lender's own cash horizon changes.
- **Stop or return:** Use an adequate existing transfer directly. Return when ownership, service capacity, restrictions or support changes; use FIN.19 for any resulting change to the organization of finance work.

### FIN-E2 - Value a project before arranging its funding

- **Situation:** A project pays 1,000 now and returns 600 at the end of each of two years. These are complete incremental after-tax operating cash flows, with no terminal value.
- **Question:** Does the project add financial value at a matching annual required return of 10%?
- **First useful result or blocker:** Discount the incremental cash flows to one date at the matching rate and sum the signed amounts. Here FIN.6 gives NPV 41.32 on these grounds. This completes the stated value calculation; it does not provide the initial 1,000.
- **Start with:** FIN.6. Use FIN.5 if the required return is unresolved and FIN.2 if the next question is payment capacity.
- **Stop or return:** Return when cash, timing, risk basis or a competing capital use changes the answer.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Corporate Finance Principles Framework Architectural Reference

- [FIN.Reference:1 - Problem frame](01-fin-reference-1---problem-frame.md) (56 lines)
- [FIN.Reference:2 - Problem](02-fin-reference-2---problem.md) (6 lines)
- [FIN.Reference:3 - Forces](03-fin-reference-3---forces.md) (4 lines)
- [FIN.Reference:4 - Solution](04-fin-reference-4---solution.md) (29 lines)
- [FIN.Reference:5 - Archetypal Grounding](05-fin-reference-5---archetypal-grounding.md) (10 lines)
- [FIN.Reference:6 - Bias-Annotation](06-fin-reference-6---bias-annotation.md) (6 lines)
- [FIN.Reference:7 - Conformance Checklist](07-fin-reference-7---conformance-checklist.md) (8 lines)
- [FIN.Reference:8 - Common Anti-Patterns and How to Avoid Them](08-fin-reference-8---common-anti-patterns-and-how-to-avoid-them.md) (6 lines)
- [FIN.Reference:9 - Consequences](09-fin-reference-9---consequences.md) (6 lines)
- [FIN.Reference:10 - Architectural Rationale](10-fin-reference-10---architectural-rationale.md) (6 lines)
- [FIN.Reference:11 - SoTA-Echoing](11-fin-reference-11---sota-echoing.md) (12 lines)
- [FIN.Reference:12 - Relations](12-fin-reference-12---relations.md) (18 lines)
- [FIN.Reference:End](13-fin-reference-end.md) (2 lines)

### Part A - Cash and decision accounts

- [FIN.1 - Frame the Corporate Finance Decision, Corporation, Jurisdiction, and Time](14-fin-1---frame-the-corporate-finance-decision-corporation-jur.md) (131 lines)
- [FIN.2 - Assess Liquidity and Funding Needs by Date](15-fin-2---assess-liquidity-and-funding-needs-by-date.md) (181 lines)
- [FIN.3 - Manage Working Capital and Cash Conversion](16-fin-3---manage-working-capital-and-cash-conversion.md) (203 lines)
- [FIN.4 - Prepare Accounts and Forecasts for the Finance Decision](17-fin-4---prepare-accounts-and-forecasts-for-the-finance-decis.md) (161 lines)

### Part B - Investment and value

- [FIN.5 - Estimate Cost of Capital and Financing Constraints](18-fin-5---estimate-cost-of-capital-and-financing-constraints.md) (170 lines)
- [FIN.6 - Value Capital Projects](19-fin-6---value-capital-projects.md) (167 lines)
- [FIN.7 - Value Assets and the Corporation](20-fin-7---value-assets-and-the-corporation.md) (173 lines)
- [FIN.8 - Value Financial and Real Options](21-fin-8---value-financial-and-real-options.md) (204 lines)
- [FIN.9 - Compare Capital Investments and Allocations](22-fin-9---compare-capital-investments-and-allocations.md) (266 lines)

### Part C - Financing, distributions and recovery

- [FIN.10 - Design Financing Instruments and Terms](23-fin-10---design-financing-instruments-and-terms.md) (225 lines)
- [FIN.11 - Select Capital Structure](24-fin-11---select-capital-structure.md) (168 lines)
- [FIN.12 - Preserve Covenant Headroom and Financing Flexibility](25-fin-12---preserve-covenant-headroom-and-financing-flexibilit.md) (160 lines)
- [FIN.21 - Decide How Much Capital to Retain or Return](26-fin-21---decide-how-much-capital-to-retain-or-return.md) (164 lines)
- [FIN.22 - Compare Financial Restructuring and Recovery Routes](27-fin-22---compare-financial-restructuring-and-recovery-routes.md) (197 lines)
- [FIN.23 - Construct Financing Arrangements Across Group Entities](28-fin-23---construct-financing-arrangements-across-group-entit.md) (142 lines)

### Part D - Exposure and treasury action

- [FIN.13 - Identify and Measure Financial Exposures](29-fin-13---identify-and-measure-financial-exposures.md) (222 lines)
- [FIN.14 - Decide Whether and How to Hedge or Transfer Financial Risk](30-fin-14---decide-whether-and-how-to-hedge-or-transfer-financi.md) (230 lines)
- [FIN.15 - Execute Treasury and Liquidity Decisions](31-fin-15---execute-treasury-and-liquidity-decisions.md) (223 lines)

### Part E - Advice, renewal and continuing practice

- [FIN.16 - Prepare a Finance Recommendation and Return It for a Decision](32-fin-16---prepare-a-finance-recommendation-and-return-it-for.md) (204 lines)
- [FIN.17 - Refresh Financial Models and Data](33-fin-17---refresh-financial-models-and-data.md) (191 lines)
- [FIN.18 - Choose Whether and How to Change Corporate-Finance Methods](34-fin-18---choose-whether-and-how-to-change-corporate-finance.md) (216 lines)
- [FIN.19 - Reconcile Simultaneous Corporate-Finance Work Across Claims and Horizons](35-fin-19---reconcile-simultaneous-corporate-finance-work-acros.md) (223 lines)
- [FIN.20 - Deliberately Continue and Change Corporate-Finance Culture](36-fin-20---deliberately-continue-and-change-corporate-finance.md) (202 lines)

### Corporate Finance Principles Framework Sources and Edition Notes

- [Corporate Finance Principles Framework Sources and Edition Notes](37-corporate-finance-principles-framework-sources-and-edition-n.md) (6 lines)
- [FIN.Sources:1 - Edition record](38-fin-sources-1---edition-record.md) (11 lines)
- [FIN.Sources:2 - Source guidance](39-fin-sources-2---source-guidance.md) (115 lines)
- [FIN.Sources:End](40-fin-sources-end.md) (1 lines)
