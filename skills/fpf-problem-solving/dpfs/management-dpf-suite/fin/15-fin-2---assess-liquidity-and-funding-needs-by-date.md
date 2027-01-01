## FIN.2 - Assess Liquidity and Funding Needs by Date

**Type:** Method

**Status:** Stable

### FIN.2:0 - Use this when

Use this method to establish whether the named payer can meet an obligation by its due time, how much funding it needs, or whether a proposed arrangement covers the payments in the commission. Use an adequate dated account or bound directly. If a response is wanted, identify which dated condition it must change.

### FIN.2:1 - Problem frame

The treasurer or analyst is preparing a liquidity account for a named paying entity, currency and horizon. This method recovers usable balances and timed flows. Choosing a capital structure, obtaining a lender’s consent and executing payment are separate tasks.

### FIN.2:2 - Problem

A corporation can have valuable assets and positive projected earnings while missing tomorrow's payment. Totals hide timing; consolidation can hide restrictions between entities; a facility's headline limit can hide a condition that prevents drawing it.

### FIN.2:3 - Forces

Protect payment continuity without keeping unnecessary idle cash. Retain decision-changing detail without forecasting every immaterial transaction. Separate a contractual amount, an expected receipt and an available balance, while using a common timeline to see their combined effect.

### FIN.2:4 - Solution

1. Fix the payer, currency, deadline and any required reserve. From what counts as payment, work back to when instructions, authorization and usable funds can still secure payment. Check whether reaching a cutoff exactly suffices and choose earlier times where it does not (FDM.2 §4.4). Allow for other payments and the required reserve. A supported lower bound on the money then usable for this payment covers it if that bound reaches the amount due. If even an upper bound falls short, the difference is a lower bound on the shortfall against that requirement (§5). To determine the exact shortfall or compare arrangements, recover the material balances and flows at the times where they affect the answer. Use the following timeline where those details matter.
2. Reconcile opening bank and cash balances to the usable amount: remove restricted, pledged, trapped or unsettled amounts as their terms require. Identify an intercompany transfer by its source, permitted route, cost and earliest usable time; common ownership alone supplies none of these.
3. Place material operating payments, collections, taxes, debt service, investments and distributions in the scenarios where they occur. Where a customer order, its invoice and settlement describe the same incoming amount, trace it to a single receipt at the time it becomes usable. Two possible settlement dates for the same amount are alternatives. Two distinct receipts can both enter the account if they can arrive together under the conditions assumed. A right to payment establishes what is due. Evidence of collection or of expected settlement supports its use in the corresponding account.
4. For each facility, establish the remaining commitment, borrower, currency, expiry, draw conditions, notice period, cutoff, collateral and fees. Count a draw as available only on the scenario whose conditions support it. A revocable indicative line contributes a possible funding alternative, not current cash.
5. Calculate each closing balance as opening usable cash plus usable inflows minus payments. For a required reserve, funding need at a date is the positive amount by which the pre-funding balance falls below that reserve. For a draw, work out how much arrives after fees (§4.3) and what must be paid back, including interest. To find an amount that works on every date, use FIN.4 §4.5. If coverage is promised under several conditions, which must the treasurer cover with the same early draw (§4.4)?
6. When a response is requested, recalculate the affected dates under its actual terms. For a series of payments, carry the balances forward through later requirements, fees and repayments. A draw that cures today’s gap can create a maturity gap. Return the amounts, dates and conditions that settle the question. Use FIN.3 for working-capital alternatives, FIN.10 for financing terms or FIN.15 for a selected permitted treasury action.

An uncovered payment can settle a coverage question. For a remedy use §4.5. State the conditions on any proposed funding. If the right to money or the contract's event behavior is unclear, obtain that specific account through [FDM.1 through FDM.3][FDM]. If profit and cash disagree materially, use FIN.4 and the applicable [MA.4][MA] reconciliation.

If you can perform a calculation but cannot explain how it answers this liquidity question, use [FPF B.1.5.EW][EW] to recover the connection. Identify the financial operation being performed through it, the conditions that make it fit the payment plan, and any constituent know-how or contribution still needed. Section 5.1 shows that relation.



#### FIN.2:4.1 - Build the account around the payer and the payment


A liquidity forecast answers whether a particular payer can make particular payments when they become due. Start with the bank and settlement accounts that payer can use. An amount in the accounting cash balance can be pending clearance, pledged, reserved by contract or held by a different company. Record the condition and earliest usable date before treating it as a source. Conversely, an undrawn facility is a possible financing action, not opening cash. Adding its limit to the bank balance and then also adding a draw counts the same support twice.

Use the currency in which the obligation must be settled. If another currency supplies the money, include the conversion transaction, obtainable rate or rate scenario, settlement date and any margin or transfer requirement. A common reporting currency helps compare positions but does not perform that conversion. For a group, first establish the separate payers' accounts and the actual transfers that connect them. A consolidated surplus can coexist with a subsidiary's inability to pay. FDM.1–FDM.2 supply the positions, entity boundary and available support; FIN.2 turns those results into dated funding consequences.

The starting cash is an observed or reconciled usable balance at a stated instant. Construct receipts from invoices, customer terms, expected performance and asset realizations; construct payments from the operating plan, supplier terms, payroll, tax, investment and existing finance. FIN.4 and MA.4 supply the connection to the forecast and accounting views. A sale is not yet a receipt, a purchase is not necessarily paid on delivery, and depreciation is not a payment. When a forecast already starts from operating cash after tax or interest, do not subtract those same payments again.

Separate obligations, expected performance and selectable actions. The due date of a receivable tells us when payment is owed. To forecast collection, establish when the payer is likely to pay and the money will be usable. A proposed loan becomes cash only after its conditions, notice and settlement are satisfied. FDM.3 develops this event logic when the arrangement is unclear. A supplied schedule with these distinctions already resolved can be used directly.



#### FIN.2:4.2 - Choose dates that reveal the decision


Near a threatened payment, use event times or intervals short enough to expose the lowest balance. Within each period, could a payment fall due before the receipts needed to cover it? Include intraday order when a bank cutoff, settlement or same-day receipt changes whether the payment can occur. A longer forecast can combine events once their order no longer matters to the decision (§§5, 5.3).

Carry the horizon through the proposed remedy's repayments and the operating cycle it finances. Check whether a draw that remedies the first shortfall creates a larger one at maturity. If the decision concerns continuing availability, also inspect the next seasonal low, renewal date and material collateral reset. Stop once the relevant obligation and its material financing consequences are covered, and identify any later dependence.

For a finite schedule, check the opening balance against the reserve required at the start. Include every change in the reserve as an event, even when no money moves. Carry the closing balance into the next period. At each event add the receipts and financing proceeds now available and subtract the payments, financing charges and repayments due. Compare the result with the reserve required then. For fixed flows and required reserves, the largest positive gap below the reserve is the least extra opening cash that would cover the sequence, taking zero if there is no gap. An extra unit at the start raises every later balance and its margin above the reserve by one. At the largest gap any smaller addition would fail. If the amount raised changes the flows or the required reserves, recompute both for the proposed amount (§4.3).

Keep a shortfall against a chosen reserve distinct from inability to make the payment. A negative balance in the projection identifies an unmet need unless the plan provides the funds. To combine periods for a coverage judgement, preserve the lowest margin above the required reserve as well as the closing balance. A close alone can conceal an earlier deficit (§5).



#### FIN.2:4.3 - Derive availability and the gross funding need together


A credit limit is only one constraint on drawing. The available amount may also depend on eligible receivables or inventory, collateral valuations, prior drawings, other uses of the facility and conditions in FIN.12. Apply every limit to the same proposed borrowing. For simultaneous upper limits on the same total, use the smallest (§5.2). Subtract existing drawings and reserved uses from the permitted total to calculate signed headroom. A negative result means there is no room for a further draw. The agreement determines whether the excess of counted use over the effective limit requires repayment, more collateral or another response, and when (§5.3). Check the formula against the agreement that governs the draw.

Project availability in the same adverse state as the cash shortfall. Trace whatever reduces usable cash through the terms of each source of funding. Could it also reduce the amount available or delay access (§5.2)? Reassess prior headroom before relying on it. A breach may also affect renewal or draw permission before it changes a contractual maturity.

Size a financing action from its net usable proceeds. For a positive cash need, add any fixed fee withheld from the draw. If the lender also withholds a fraction of the gross draw, divide that sum by one minus the fraction, provided the fraction is less than one. This solves for the principal when these are the only deductions (§5.1). A restricted deposit or compensating balance can absorb further proceeds. Count any later release at its own date. FIN.10 compares the obtainable instruments and their full costs. Return the selected terms here and recompute the account including interest and repayment. If a charge or repayment creates a new gap, check which terms can change and recompute on those terms (FIN.4 §4.5). Return any shortfall the available terms cannot cover. Establish separately that the lender will supply the funds on those terms.



#### FIN.2:4.4 - Set protection from a plausible failure and a timely response


Fix the minimum balance, the dates on which cash must be available and the exposures the reserve must cover. For each use of the reserve, work back from settlement to when the treasurer can still act. Check whether action at the cutoff counts. For a credit line, allow time to instruct the lender and receive the funds. If news of a late receipt might come too late to act, test the same early funding decision with and without the receipt. Apply this test to all the circumstances the treasurer could still face on the information available then. Allow a different response once the relevant information and authority arrive, with time for the funds to reach the account. Find how far below the minimum the balance could fall across the covered dates and states. A bound can suffice to size the reserve. For a protection guarantee, establish that one feasible strategy with the reserve covers them all. A probability or confidence claim also requires grounds for the probabilities.

Avoid treating all uncertainties as independent when they arise from the same cause. Follow a loss of a receipt through any changes in collateral eligibility or the financier’s willingness to extend credit. Equally, adding every imaginable worst outcome can immobilize money without improving the present decision. Select material states from the operating and financing exposures, explain the protection sought, and show the remaining exposure when a full guarantee is unattainable. A sufficiently supported probability model can estimate shortfall likelihood and magnitude; an average balance still does not prove payment capacity.

Compare the cost of holding or arranging protection with the consequences it prevents. Cash holdings may earn a return but have opportunity cost; a committed facility may charge for unused capacity and impose conditions on drawing. Selling assets quickly may realize less than their ordinary value. These costs belong to the choice of protection, while the dated account establishes whether it works. FIN.5–FIN.6 supply the value comparison when material.



#### FIN.2:4.5 - Change the attainable plan and keep the return visible


If the commission is to remedy a shortfall, construct an obtainable change in a dated receipt, payment or financing action. For earlier collection, check the applicable terms. An existing agreement may give the corporation a right to call for earlier payment at a stated cost or free of charge. For newly negotiated terms, establish the customer’s agreement and any discount or fee. In either case the funding plan needs grounds for when usable cash will arrive. Extending a supplier term changes an obligation only when the arrangement permits it. Reducing inventory may undermine delivery and hence later receipts. FIN.3 compares these operating terms; FIN.10 constructs or compares finance; FIN.12 identifies restrictions and remedies. When another entity's cash could help but no adequate transfer or support exists, FIN.23 constructs that financial relation and tests both entities' needs. Carry the resulting receipts, payments and availability conditions back to the same account before relying on the repair.

Allow for the time needed to execute each remedy. Can the funding source settle before the payment falls due? Can you meet the lender’s conditions by the draw cutoff? Have you obtained each required consent? If authorized sources cannot cover an obligation at its due date, report the shortfall at the precision the decision requires. An upper bound on obtainable money below the payment due establishes insufficiency. FIN.22 becomes relevant when the commission includes finding a recovery route beyond ordinary adjustments.

Roll the forecast forward using actual receipts and payments. Explain material deviations as timing, amount, scope or failed action, then revise the remaining account and response. Do not erase the original reason for a borrowing need by relabeling an overdue receipt as collected. For a genuine temporary surplus, preserve access before the next required use: compare maturity, settlement, credit risk and redemption conditions of any proposed placement. The gross bank balance is not automatically available for investment or payout.

### FIN.2:5 - Archetypal Grounding

**Can we decide from a bound alone?** A payment of 100 is due. Even with every feasible source of timely funding, at most 80 is available after other obligations and the reserve. The shortfall against that requirement is at least 20. The bound does not show that the payer can obtain 80. Nor would expected Friday collections cover Monday payroll unless the payer could obtain usable funds in time (§4.2).

**Which event forces us to find funding?** The operating account says that this order is worthwhile. Can the company make each payment when it falls due? Follow usable cash through the payment dates, starting with what the rest of the business leaves available. The constructed order brings 1,200 on day 28 and requires payments of 440 on day 0 and 100 on day 7. The otherwise unchanged whole-business baseline has cash of 500 at each relevant date after all other flows. The operating account already establishes a favorable incremental contribution of 660 and feasible capacity.

| Event | Cash without financing |
| --- | ---: |
| Opening, day 0 | 500 |
| After paying 440, day 0 | 60 |
| After paying 100, day 7 | −40 |
| After receiving 1,200, day 28 | 1,160 |

A committed facility can provide up to 80 before the day-7 payment. Its fee of 3 is withheld on drawing, and interest of 2 is paid with principal on day 28. A gross draw of 43 supplies the missing 40, leaving day-7 cash at zero. With the invoice proceeds available before repayment, paying 45 on day 28 leaves cash of 1,155. If repayment comes before collection that same day, the borrower needs 45 available by the earlier cutoff even though the closing balance is unchanged. With a required reserve of 10, draw 53 for day 7. Assume the same stated fee and interest for these illustrative amounts.

If collection moves to day 40 while repayment stays on day 28, the first financing path leaves a gap of 45 on day 28. To cover that gap, the corporation needs an agreed extension or replacement funding available by day 28. Neither the unused limit nor the order's positive contribution establishes that extension. The same order of events matters even before the collection date changes. With no required reserve, an extra 40 of unrestricted opening cash at no cost would just cover the lowest balance without financing (§4.2). The fee and repayment change that calculation for the draw (§4.3).

#### FIN.2:5.1 - The calculation within the liquidity work

While preparing this case's payment plan, an analyst solves d − 3 = 40, where d is the gross draw and 3 is the withheld fee. Solving that equation determines the gross amount that supplies the missing usable cash. Through this sizing, the analyst performs part of constructing the dated liquidity account. The connection depends on the facility being available to this payer before the day-7 payment, the stated fee treatment, and the plan's reserve and repayment conditions.

Raise the required reserve from zero to 10: the same funding operation now requires d − 3 = 50, giving 53. Correctly repeating the old equation would no longer perform the needed sizing. Conversely, someone who can subtract amounts but cannot translate a withheld fee into net proceeds lacks a constituent operation needed for this plan. They can obtain an explanation and practise that operation, or obtain a qualified calculation whose conditions they can use. More repetitions of an unexplained spreadsheet formula do not supply the missing connection.

In preparing this liquidity plan, the analyst performed the sizing calculation as part of that work. Its time counts once in the preparation cost. The plan relies on the lender being able to transfer the funds. A dated promise to pay can support that planning premise. The bank’s record of the completed transfer, identifying this payment, can establish that it occurred. Delivery of the account gives the decision maker access to the figures. To establish that they informed the financing choice, examine what the decision maker relied on.



#### FIN.2:5.2 - A delayed receipt also reduces available finance


In a separate constructed weekly account, one corporation has usable opening cash 20, a chosen minimum reserve 10, and no existing drawings. All amounts are in one currency, taxes and ordinary costs are already in the stated payments, and interest on a new line draw is paid with principal at the end of week 3, after that week’s operating flows. The supplied payment schedule has no earlier low point within each week.

| Week | Customer receipts | Operating payments | Cash without a new draw |
| --- | ---: | ---: | ---: |
| 1 | 30 | 50 | 0 |
| 2 | 80 | 30 | 50 |
| 3 | 20 | 30 | 40 |

A drawable line of 50 is additionally limited to 80% of eligible receivables. For this case, eligibility is tested on drawing; no later borrowing-base test or mandatory paydown occurs before the stated week-3 maturity. Eligible receivables are 40 at the week-1 draw date, so the maximum total draw is 32. There are no fees. Drawing 10 just before week-1 payments preserves the reserve; the weekly operating flows leave 10, 60 and 50 before repayment. At the end of week 3, repayment with stipulated interest of 1 leaves cash of 39. The remedy covers the full stated horizon.

Now a customer's dispute moves 25 of week-1 receipts to week 3 and makes 15 of the 40 receivables ineligible at the draw date. Unfinanced cash is −25, 25 and 40. The amount needed to preserve the reserve in week 1 is 35, but the line permits only 0.80 × 25 = 20. Drawing 20 leaves cash −5; neither the commitment of 50 nor the eventual receipt removes the week-1 failure.

Suppose the supplier agrees to move 15 of week-1 payment to week 2 without charge. With that change and the draw of 20, balances become 10, 45 and 60. After week-3 repayment of 20 and stipulated interest 2, cash is 38. Thus the operating concession and the available finance jointly restore the selected reserve. They are separate attainable actions, and the deferred 15 is paid rather than lost from the model. Without the supplier's agreement this combined route remains conditional. If payments precede the assumed draw within week 1, refine the account before claiming it works.



#### FIN.2:5.3 - A later borrowing-base test changes the repayment date


Vary the delayed-receipt case above by adding a later contractual test. At the test in week 2, eligible receivables are only 10 while the drawn principal is still 20. The permitted amount is 0.80 × 10 = 8, leaving an overadvance of 12. The stipulated agreement requires repayment of that excess, or acceptance of additional eligible security, by a stated deadline. Merely recording zero room for another draw leaves this obligation unpaid.

First suppose the test and cure deadline fall after the week-2 receipt of 80 and before its operating payment of 45. Opening cash for that week is 10. Repaying 12 leaves 10 + 80 − 12 − 45 = 33 after the operating payment, with principal 8 outstanding. Week 3 adds net operating cash of 15, giving 48; repayment of 8 plus the stipulated interest 2 leaves 38. For this variant, the contract keeps the total interest payment at 2 despite the earlier partial repayment. There are no other charges. The final balance matches the preceding case, but the repayment consumes liquidity earlier.

Alternatively, the company can supply previously unpledged eligible receivables of 15 if they are available and the agreement admits them. Their completed acceptance raises the base to 25 and permitted debt back to 20. This cures the overadvance without a cash repayment: week-2 cash remains 45, and the original week-3 repayment of 22 leaves 38. These claims are security, not another cash receipt. Check any effect of pledging them on other financing; the illustration assumes no competing pledge or cost.

Now move the test and cash cure deadline before the receipt of 80, with eligible receivables still 10. With only 10 on hand, repayment of 12 is unavailable; keeping the reserve of 10 would require 12 of new usable cash before that deadline. The later receipt cannot satisfy the earlier requirement. The company must obtain timely funding, complete an eligible collateral cure, obtain an effective amendment or return the unresolved failure. A request still awaiting acceptance does not change the account. Use FIN.12 to establish the cure rule under the agreement and FIN.10 the terms of any replacement funding.

### FIN.2:6 - Bias-Annotation

The forecast follows the selected corporation's ability to pay. A group total can conceal a subsidiary's shortage, and a base-case collection date can understate customer risk. Choose adverse cases because their consequences matter, without representing unspecified probabilities as measured likelihoods.

### FIN.2:7 - Conformance Checklist

For the stated payer, date, currency and reserve, does the evidence settle the requested funding question? After other obligations and any required reserve, is the lower bound enough to pay, is even the upper bound too low, or is the answer still open (§4)? To rely on a dated funding plan, trace the material flows, access conditions and gross-to-net proceeds through later repayments. Check that the payer can use the funds the plan relies on in time, including any held elsewhere. Where the plan calls for different draws or repayments, can those responsible tell which to make by the time they must give instructions (§4.4)?

### FIN.2:8 - Common Anti-Patterns and How to Avoid Them

Using profit as payment capacity hides noncash items and timing; recover the cash account. Using the portal limit as draw evidence ignores the contract; inspect the remaining conditions. Adding the same customer receipt to both baseline and incremental forecast double-counts money; reconcile the two before calculating need.

### FIN.2:9 - Consequences

The result can establish coverage, a bound on the shortfall or the amounts and dates a funding response must cover. Use the precision the conclusion requires. A series of payments can depend on an early draw and its later repayment.

### FIN.2:10 - Architectural Rationale

A dated cash account shows when a constraint binds. An aggregate ratio for a reporting period may hide a shortfall on the payment date. A certified lower bound on this payer's available funds at the cutoff, after other obligations and the reserve, can establish coverage. An upper bound below the amount due can establish a shortfall.

### FIN.2:11 - SoTA-Echoing

The public [CFA working-capital introduction][CFA-WC] frames the cash-conversion and liquidity problem. [OpenStax's cash-management discussion][OS-CASH] distinguishes transactional needs, precaution and accessible placements. FIN.2 develops the dated cash account for the payer, conditional availability and response timing rather than inferring payment capacity from a balance-sheet ratio. FDM.1–FDM.3 identify the parties’ positions, terms of support and events specified by the terms. Use FDM.4 to establish which events took effect. When one event affects both the cash need and access to funds, assess them together under that event (§§4.3–4.4). The borrowing-base case in §5.2 shows how collection and draw limits can move together. A changed payment, restriction or financing condition reopens the account.

### FIN.2:12 - Relations

FIN.1 supplies a missing decision boundary; FIN.4 supplies a missing cash projection. FIN.3 and FIN.10 compare responses, FIN.12 examines covenant access, and treasury can use FIN.15 to carry out the permitted action. [FDM][FDM] resolves financial positions when needed; it does not replace the liquidity calculation.

### FIN.2:End
