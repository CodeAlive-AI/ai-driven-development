## FDM.3 - Derive Events and Conditional Flows from Financial Contract Terms

**Type:** Architectural

**Status:** Stable


### FDM.3:0 - Use this when

Use this pattern when an amount or due-date field leaves unclear what an instrument requires under its terms. A payment date, draw condition, prepayment or guarantee can change the flows that the parties must arrange.

Establish the contractual events and flows relevant to the question. For a loan, check which part of each payment reduces principal and what will earn interest next. For a scenario, add the applicable assumptions. For a question about performance, relate the contractual or conditional account to evidence of what occurred.

Use ordinary financial arithmetic with the operative agreement or a competent interpretation of it. For an unclear term, use FDM.1:4.2 to identify which rule, date or calculation is unresolved. Obtain a supported interpretation if the result needs it, or give the conditional outcomes the available terms allow.

Use an existing schedule directly when its terms, state and assumptions match the question.

### FDM.3:1 - Problem frame

“Loan amount 100” does not say whether 100 is the advance, current principal or payment due. A repayment amount may depend on elapsed time, a reference value, an option or prior events. Its date may depend on a calendar rule rather than a number typed into a report.

What is due and what has been paid are different results. To forecast receipts from a schedule, give the assumptions about payment. To report actual receipts, use evidence of performance.

### FDM.3:2 - Problem

A flat list of amounts and dates can conceal the conditions that produce them. Treating the resulting schedule as an unconditional cash forecast then imports an unsupported performance assumption.

Recover the contractual rules and conditional outcomes that matter to the present use. A model of every contingency can cost more than the information it would supply for that question.

### FDM.3:3 - Forces

Contract terms can be precise while required inputs remain uncertain. An amount linked to a future reference value may be contractually well defined without being numerically known today.

Simplification is useful when it preserves the receiving answer. It becomes misleading when it erases an exercise condition, timing rule or priority of events that changes the amount or obligation.

### FDM.3:4 - Solution

*Who owes what to whom? → Which event could change it? → What sets the dates and order? → Which amount changes hands and what remains? → Which choices or interpretations could still change the answer?*

#### FDM.3:4.1 - Recover the arrangement and intended question

Start from the use of the resulting flow. Work backwards from the payment, receipt or finding in question to the parties and operative provisions that could change it. If a provision takes another agreement’s result as an input, follow it to that agreement (§5.3). Use the version, dates and opening state that its rule needs. A later state certified on the required basis may supply the starting point. Use FDM.1 or FDM.2 for a missing position or boundary.

Specify the requested result, such as the contractual schedule, an adverse funding scenario or the consequence of an option. To find the borrower’s next required payment, establish its obligation and the applicable event conditions. To find what it has already discharged, use evidence of performance. For its ability to pay, establish timely access to funds on a feasible payment route (FDM.2 §4.4). Reuse adequate terms and schedules under their stated assumptions.

#### FDM.3:4.2 - Construct the event rules from the operative terms

Use the operative terms and supported interpretations. FDM.1 can supply them when needed. For an event relevant to the question, identify the actor or payer, any recipient, the quantity and currency where applicable, and the relevant time.

Identify what each material clause establishes for each party. Where its effect depends on an event, find what counts as that event and when the effect follows. Distinguish the creation of an obligation from its due date. Identify choices, the conditions for valid exercise and the effects of exercise or inaction. For a variable amount, identify which observation sets it and when it applies. Recover how the terms allocate each receipt.

For a schedule or scenario, take the events and dates it assumes. For an actual position, compare what the records or other evidence establish with what counts as fulfilment under the terms. Check whether each act took effect in time. Apply the terms to each course still possible, calculate the consequences and carry forward what later clauses will use. For example, after allocating a receipt, keep the balance that earns interest separate from any part that does not (§5.2).

##### FDM.3:4.2.1 - Match or adapt an available model

Assess an available model against the operative rules. Check what sets each payment, including which quantity stays fixed, which changes with the outstanding position and which events are optional. Where several models could fit, look for an allowed event or sequence on which their results would differ in a way that matters. If you find one, use the agreement to decide between those results. If the event rules establish agreement throughout for this use, either model can supply that answer even when their internal balances differ. A schedule for one course of action can leave the others untested.

**What fixes the next instalment?** Read the repayment and interest clauses together. Suppose only principal and accrued interest are due. When all principal is repayable at maturity, carry the unpaid principal to that date, paying interest as specified. For fixed principal instalments, add the period’s payable interest to the principal instalment due. For equal total instalments with interest paid first, subtract the interest from the fixed total to find the scheduled principal reduction. If the total falls short of interest, use the provision for that shortfall. Check any final adjustment. With a fixed principal instalment a rate change can alter the total. With a fixed total it can alter the split. Apply the terms for any recalculation of the instalment.

Derive an optional prepayment separately. What makes exercise effective? Follow the branch with no exercise as well as the branch with a valid election. Establish what the election commits the party to do, what requires a further receipt and whether the right remains available. Apply any change to later instalments or maturity under the provisions for that event.

Check whether the model’s definitions and event rules express the required allocation, calendar and exercise conditions. After a partial payment, compare outstanding principal, unpaid interest and the next accrual when the balance alone can hide a different allocation (§5.2). Use a fit directly, extend a separable missing behavior when the rest remains valid, or report what the model cannot support. A software default can support a conditional scenario if stated. Use the agreement to establish its actual terms. [SIE.3][SIE] helps decide whether the model suffices and SIE.4 helps connect different representations.

For an [ACTUS][ACTUS] implementation, inspect the selected contract type’s schedule, state initialization, payoff and transition rules, together with the dictionary and implementation edition. Supply the operative terms, supported starting state and any external inputs the model needs. Compare its events with the agreement-based derivation in this case. Reuse a calculation for another contract only to the extent the same reasoning covers its terms and state. A successful calculation on a loan with no prepayment can leave the allocation of an early receipt untested.

For a family of contracts, identify the allowed starting states, terms and event combinations at the scope of the claimed result. For agreement on a full payment schedule, establish every required dated flow throughout the family. Relate the internal states to the extent needed for that argument. Establish their transitions as well when the receiving use requires them. For a payment decision, a preserved bound at the relevant date can determine the answer throughout even when exact amounts or intermediate states differ. The correspondence can follow from the event rules and their composition, a preserved relation sufficient for the receiving question, or a complete comparison over a finite family. One permitted mismatch refutes the proposed correspondence at the affected output.

To check a correspondence by following events, first establish that the starting conditions can hold together. For every permitted starting position, identify the corresponding model state and verify the required results at that point. From any position and model state that match, consider every possible next event under the terms, including the expiry of an unexercised right. Can the model represent each event’s effects? Verify the required result at each relevant date. Show that the new position and model state still match on the same grounds. If the match holds initially and survives each step, it holds after any finite sequence. If the user is to rely on all the alternatives the model offers, check the converse too. Trace each offered alternative back to a permitted course under the agreement. For a choice that has to be made before the outcome is known, check when each party learns what it can act on (§4.2.2). For a proposed plan to work, each party must be able to follow it with the same action in every history that party still cannot tell apart at the time (FDM.2 §4.4).

##### FDM.3:4.2.2 - Construct enough state and preserve the different dates

Work back from the next calculation or choice. What must we retain about earlier events? Check whether the opening state supplies the amounts, rights and information needed then. If the proposed opening state might conceal a difference, trace the difference back to an earlier event and vary it as the terms allow, adjusting related events with it. Try to reach the same recorded state by both routes. If the same subsequent conditions could produce different required answers or change a choice we must preserve, recover what the state omitted. For simple interest on unpaid principal, retain the principal, rate and start of the interval still to accrue. Track unpaid interest separately until it is settled, capitalized or otherwise disposed of under the terms. Include outstanding rights of exercise as well as unpaid amounts when they affect the result.

Which distinctions must the model preserve for this use? For a single determinate answer, histories that give that answer may be grouped. To reproduce the full choice and its consequences from the state alone, keep histories together only if the permitted continuations and the requested effects under each continuation agree. Include who can choose and what each can observe in time for later choices. Two schedules may list the same alternatives although only one permits the holder to wait for a rate fixing before electing. When the conditions agree, any history in the group gives those same choices and effects. If they differ, one state alone cannot tell the user which apply. To find just one action, different options may remain if one works throughout the histories the user cannot distinguish ([FDM.2 §4.4](10-fdm-2---choose-party-and-group-boundaries-for-financial-mode.md#fdm244---build-the-warranted-aggregate), [§5.1](10-fdm-2---choose-party-and-group-boundaries-for-financial-mode.md#fdm251---a-founder-group-and-one-debtor)). To explain an actual payment decision, recover which facts and funds the holder could use at that time ([FDM.4 §4.4](12-fdm-4---establish-what-a-financial-action-changed.md#fdm444---derive-the-effect-and-remaining-position), [§5.2](12-fdm-4---establish-what-a-financial-action-changed.md#fdm452---deriving-the-position-through-an-interpreted-calculation)).

Initialize the state at the requested starting time from supported history or an adequate opening account. Follow intervening changes to their effective dates. Applying a later value to an earlier interval can alter the result (§5.2). If the history and the opening account together still fall short, identify the later quantities that remain conditional.

Generate recurring dates from the specified anchor, interval and end condition. Preserve a short final period or end-of-month rule where the agreement requires it. Then determine which dates the business-day convention changes. The date used to calculate interest, the date on which payment is due and the date on which a transfer actually settles can differ. Notice and observation dates can add further relevant boundaries.

When a rate or principal changes within an accrual interval, split it at the effective boundary and apply each value during its interval. If events coincide, use the order supported by the terms or a qualified interpretation. Calculate each event from the state its rule requires. A spreadsheet row order needs a financial basis before it can determine the result.

**Does the order matter?** From the same starting state apply the events in each permitted order. At every step check whether the next action is still possible and what happens if it fails. Compare the requested effects and everything a later calculation or choice can use. Equal final balances may conceal a missed deadline. When the orders agree on all that matters, retain the common answer. Otherwise follow the remaining branches to the question at hand (§5.1).

#### FDM.3:4.3 - Derive and inspect contractual behavior

Work through the relevant events in their applicable order. Keep the operative terms, supplied input values and derived amounts distinguishable enough to inspect.

For simple interest on constant principal **P** at annual rate **r**, multiply **P × r** by the fraction of a year defined by the applicable convention. For actual/365 fixed, count the actual days **d** under the agreed endpoint rules. The interest for that interval is **P × r × d / 365** (§5.2). Calculate separately for each interval on which the inputs remain constant. Combine the amounts and apply rounding at the stages the terms require. Keep the rule that selects the dates beside the arithmetic.

At an event, bring any required accrual to the applicable boundary. Determine the amount payable or noncash consequence, then apply the rule for the next state. When the terms apply a nonnegative receipt **C** first to nonnegative payable interest **I**, calculate **I** at the specified boundary, apply the smaller of **C** and **I** to it and reduce principal by the eligible remainder up to the outstanding principal. If **C < I**, account separately for the unpaid interest under the terms. Use the arrangement’s rules for rounding, excess receipts and other allocations. Where capitalization is specified, add the eligible interest to principal without a cash payment.

At the due date, derive what is payable. A forecast may assume that the borrower pays it. To report an actual discharge, use FDM.4 with evidence of the event the terms recognize. Keep outstanding principal and interest until discharge or another effective change is established. A forecasting engine that clears its balance at scheduled maturity establishes only the state of that forecast.

**For a payment under a guarantee**, derive the guarantor’s obligation from its own terms. Work back from the covered loss or unpaid amount through the underlying position, any waiting period, demand requirements and exceptions. Distinguish conditions that must hold together from alternative ways the obligation can arise. For a funding question, check whether any route could put the funds at the relevant party’s disposal in time (§5.3). Establish which claims compete for remaining cover (FDM.2:4.4). Apply the actual receipt once under the rules for the original debt. Then determine whether a claim passes to the payer, a separate claim for reimbursement arises or the payer bears the cost. Check when the payer can seek recovery and what has priority (FDM.1:4.2).

Give the user the basis for reconstructing the amounts, dates and remaining position. A dated position and the operative clause may suffice. For a fixed advance and repayment, two rows can give both parties’ flows (§5.1). For interacting events, show how each event changes the position carried into the next (§§5.2–3). A table or an executable calculation can make that sequence clear.

A calculation can establish the amount due for one payment. For a family of contracts, show why the model gives the required answer throughout the permitted terms, starting states and event sequences. Derive the common transition rule or a sufficient bound. Otherwise cover the remaining alternatives if feasible and state the range established. Check the party, amount and starting state. Test both sides of a boundary where the answer can change.

#### FDM.3:4.4 - Add scenarios and performance without replacing the contract

For a scenario, state the assumptions that affect the result, such as market values, option exercise, default or recovery. Derive the conditional flows. A probability or expectation needs a basis appropriate to the claim, including explicitly supplied weights for a conditional calculation.

For a forecast by a cutoff, derive the amount received in each outcome and, for a funding question, how much the recipient can use by then. Include late or absent payments. Where choices affect receipts or coverage, use one plan the parties can carry out with what each knows when choosing (FDM.2 §4.4). Use the outcomes and probabilities for that plan. For finitely many mutually exclusive outcomes covering all possibilities, multiply the amount received in each outcome by the probability of that outcome and sum the products to obtain the expected receipt. For the chance of covering a need, sum the probabilities of the outcomes in which usable funds meet it. When the need or other funds vary, test them together in each outcome (§4.5). A mean receipt can exceed the need even when some receipts fall short.

To estimate probabilities from past performance, select comparable exposures using information available at the start of each forecast period. Follow them over the same horizon. For a complete group of equally weighted cases, the share reaching an outcome estimates its probability if the group represents the cases being forecast. Account for missing observations and changes in terms, payers or conditions. Check the estimates against frequencies in further comparable cases. If the basis supports scenarios alone, report the conditional amounts or bounds.

Preserve contractual flows alongside scenarios or expectations when the receiving use needs those different amounts. Expected receipts combine possible outcomes under a model. Actual receipts require evidence of performance. Use FDM.4 to establish their effect on the remaining position.

For a financing choice, valuation or funding question, supply the qualified flows to the method that needs them. Use [FIN.10][FIN10] to compare financing terms and [FIN.2][FIN2] to relate dated amounts to usable funds. Discounting, risk treatment and rules for choosing an alternative require their respective grounds.

#### FDM.3:4.5 - Return and adapt the model for its receiving use

Return the contractual or conditional flows with the parties, timing rules and assumptions the question needs. An unknown future market value can leave a usable formula. Competing readings of a term may give different formulas or dates. If the permitted values differ, return any conclusion they already establish for the intended use. Give the range, branches or remaining uncertainty when the requested result depends on them.

**Can we settle a funding question without the exact amount?** Check that at least one history fits the terms and evidence together (FDM.4 §4.3). If none does, identify the conflict before drawing a funding conclusion. Otherwise pair the usable funds with the amount needed at the same step in each history still allowed. What comes due under the terms then? If funds cover it in every history, that step is funded. If they fall short throughout, the shortage is established. Otherwise identify the difference that changes the answer (§5.2). A lower bound on available funds covering an upper bound on the amount needed at that step suffices. If those bounds overlap, their adverse values may never coincide. Compare the difference within each history. Check the whole route and the information needed to choose it under FDM.2 §4.4.

**Why did the amount change?** Apply a new rate fixing through the existing reset rule. For exercise of a right, apply the rule then in force. Check the holder, deadline and whether notice alone suffices or another act must follow. An effective amendment can change the rule itself. A late confirmation can establish earlier performance. For a correction, identify what the record misstated. Establish the relevant date in each case. If only the forecast changed, revise the scenario (§4.4). A change in expectations alone leaves the obligation and payments made untouched.

For a valid prospective amendment, preserve established history and apply the revised rule from its effective boundary. Recompute dependent later events. If effectivity or treatment of prior accrual is unresolved, qualify the affected amount and obtain an interpretation when it is needed. Use [ADM.3 and ADM.10][ADM] for the temporal or performance question. For corrected information, reconstruct the position from the first affected event, including the consequences for linked instruments. Retain what the parties knew earlier when judging a choice they made then.

Revisit the affected calculation when the relevant state, scenario premise or intended use changes. Use FDM.4 for the established effects needed to update actual state. Use FDM.5 for a question about how the model contributed to a service result. Preserve the basis of an opening value or changed rule when a later user needs it.

### FDM.3:5 - Archetypal Grounding

#### FDM.3:5.1 - A fixed payment, expected receipt and actual payment

Suppose a lender advances 100 and the borrower owes one payment of 105 on day 30. The case stipulates valid formation, currency and fixed payment terms. The two parties’ cash flows under the schedule are shown below.

| Event | Lender's cash flow under the stated schedule | Borrower's cash flow under the same schedule |
| --- | ---: | ---: |
| Successful advance | −100 | +100 |
| Contractual payment on day 30 | +105 | −105 |

The signs follow each party’s viewpoint. The second row states what is due under the contract. An actual receipt requires a payment under the applicable conditions.

Suppose a performance model assigns an 80% probability to receipt of 105 and a 20% probability to receipt of 60 on day 30. Its conditional expected receipt is **0.8 × 105 + 0.2 × 60 = 96**. The probabilities are stipulated. Interpreting an unexplained score as a probability would require a separate basis. The contractual amount is 105, and no discounting enters this calculation.

Suppose the lender needs 90 immediately after the day-30 receipt and can use the full receipt then. It has no other funds or payments. Only the 105 outcome covers the need, so the chance of covering it is 80% under this model. In a revised forecast the probabilities are 60% and 40% respectively. The expected receipt falls to 87 and the chance of covering 90 to 60%. The lender still has a right to 105. No transaction was needed to revise the forecast. For assured funding across these two outcomes, the lender would still need access to another 30 in the low case.

If the actual payment is 60, report that receipt separately. Under the example’s allocation rule, all 60 applies to the obligation. With no additional fees or interest, 45 remains due. The original contractual payment remains 105. Use FDM.4 to establish the actual effect.

**Could the order change the answer (§4.2.2)?** Two fixed credits in one currency with no other effects add the same amount in either order. Now take an account holding 20, a credit of 50 and an instruction to pay a debt of 60. The bank executes a funded instruction immediately. The creditor receives the full amount and that receipt settles the debt. The bank declines an unfunded instruction without retry. With no other changes, credit first leaves 10 and a settled debt. Instruction first leaves 70 and the creditor still owed 60. Both orders leave at least 10. A question about that threshold has an answer even before we learn the order.

Suppose an arrangement specifies support of 80 for X’s debt after a stated failure and valid demand. Identify the beneficiary and payment date from the provisions governing them. If the creditor receives the payment after default, it supplies no cash to X for the original day-7 payment. If the terms leave the recipient or timing open, report the resulting limit.

#### FDM.3:5.2 - Constructing a partial payment and a shifted due date

What must B arrange to pay on the next due date after lender L receives an early payment of 1,000? Both parties use USD. The example stipulates an effective agreement, identified parties and the following terms governing these events. The model must distinguish principal repayable at maturity, fixed principal instalments and equal total instalments. Here the balance is due at maturity, with an option to pay early. The unallocated entry “payment = 1,000” would leave the next principal open (§4.2).

| Supplied term | Modeling consequence to derive |
| --- | --- |
| L advances 3,650 to B on 2 April 2026. | The advance creates principal of 3,650 when it occurs; it is a cash inflow for B and outflow for L. |
| Ordinary interest is simple, 10% annually on unpaid principal, actual days divided by 365. An interval includes its first date and excludes its last. Interest itself bears no interest. | Split an interval when principal changes. Carry accrued interest separately until paid; no capitalization. |
| Remaining principal and ordinary interest are payable on 2 May. A nonbusiness payment date moves to the following business day without extending ordinary interest accrual. In this example Monday–Friday are business days and there are no holidays. | Accrual ends on 2 May. Payment is due on 4 May under the stipulated calendar. |
| B may make an early payment on a business day after valid notice received at least one business day earlier. An effective receipt first pays all interest accrued to that date, rounded to cents, then principal. There is no early-payment fee. | A notice enables the action but changes no amount by itself. Accrue first, allocate the receipt, then use the reduced principal. |
| Payment takes effect on irrevocable credit to L’s designated account. All effective dates here are treated as the beginning of that date. | A submitted instruction establishes submission. Principal changes on the recognized effective receipt under the allocation terms. |
| No other payment, fee, rate change or capitalization affects this calculation. Round interest to the nearest cent, halves upward, when it is paid; final interest is rounded once at maturity payment. | The example's arithmetic needs no guessed charges or daily rounding. Questions about later default charges require their separate terms. |

The history establishes the 2 April advance, valid notice on 16 April and irrevocable credit of 1,000 on 17 April. For these confirmed transfers, both parties' corresponding cash movements occurred on the stated dates. The account is prepared just after the 17 April receipt. The future path assumes full payment on 4 May, with B's debit and L's irrevocable credit both on that date.

The 1,000 receipt includes interest and principal. Fifteen days of interest on 3,650 at 10% per year using actual/365 give 15.00. Apply 15.00 to interest and the remaining 985.00 to principal. Principal becomes 2,665.00 and unpaid accrued interest becomes zero.

| Event or boundary | Cash for B | Derived state or required payment |
| --- | --- | --- |
| Confirmed advance, 2 April | +3,650.00 | Principal 3,650.00; interest starts accruing. |
| Accrual to 17 April, before receipt allocation | 0 | Interest 3,650 × 0.10 × 15 / 365 = 15.00. |
| Confirmed receipt, 17 April | −1,000.00 | Pay interest 15.00 and principal 985.00; principal 2,665.00, unpaid interest zero. |
| Ordinary accrual endpoint, 2 May | 0 | Another 15 days produce unrounded interest 10.95205479… . |
| Payment due, 4 May | −2,675.95 if fully performed | Principal 2,665.00 plus rounded interest 10.95. Actual discharge still depends on the receipt condition. |

The amount due comprises the principal and interest being demanded. Adding it to those balances would count them twice. The transfer signs reverse for L. Use the terms to identify how the corresponding bank movements affected the obligation.

Use 3,650 for the first interval. The balance of 2,665 arose only at the end of that interval. Payment moves to Monday but ordinary accrual stops on Saturday. **Would the same total after the early payment suffice (§4.2.1)?** Suppose we enter the entire 1,000 as a single principal prepayment under the historical ACTUS PAM rule (§11). With no other event that day, this leaves 2,650 principal and 15 interest. Both allocations leave 2,665 outstanding, yet the next 15 days earn 10.89 on 2,650 instead of 10.95 on 2,665. With 2,675.90 set aside we would expect to cover 2,675.89 but fall 0.05 short of the agreed 2,675.95. To model this agreement apply 15 to interest and only 985 to principal. Count one cash receipt.

Suppose instead that ordinary interest runs to the adjusted payment date. Keep the established first receipt and its allocation. The later interval increases from 15 to 17 days. Its interest is about 12.41232877 and 2,677.41 falls due. B’s provision of 2,676 covers the original amount and falls short by 1.41 under the changed term. If the operative text leaves the end date open, report both conditional amounts and the unresolved interpretation. If the two dates exhaust the uncertainty and the early receipt is confirmed, 2,678 covers both 2,675.95 and 2,677.41. A provision of 2,675 falls short in both cases. Only the decision about 2,676 depends on the end date (§4.5).

Return to the original terms, with ordinary accrual ending on 2 May. Now suppose the 17 April record establishes only a submitted instruction and its effect is unknown. Keep the confirmed advance. To determine actual principal, use qualified evidence of whether and when that attempt produced irrevocable credit, or seek the provider’s result if needed. Principal of 2,665 is conditional on credit on 17 April. If the attempt failed and no other receipt occurred, principal is 3,650. Ordinary interest through 2 May is 30.00 and 3,680.00 is due on 4 May. Even 2,678 would then fall short. If the accrual endpoint is also disputed, apply each supported date to each remaining payment history. If credit changes principal before the applicable endpoint, split the accrual interval at that credit. A receipt after the endpoint can reduce the debt without changing that ordinary interest. If its outcome remains unknown, return the affected possibilities.

If the confirmed 1,000 instead belongs to a refundable collateral arrangement, use FDM.4 to establish its effect. The same transfer amount and date can create a collateral position and leave the loan principal unchanged. FDM.4:5.2 develops that distinction.

For a funding question, use [FIN.2][FIN2] with the qualified amount, due date and B’s usable funds. Use [FIN.10][FIN10] to compare financing arrangements when needed. Use FDM.5 to establish whether a treasury service used the model, arranged the required payment and produced a claimed contribution. The calculation itself can answer the question about how much is due.

#### FDM.3:5.3 - Constructing the payment conditions of a guarantee

Suppose G separately guarantees L up to 2,000 of B’s unpaid principal on the loan in §5.2. Payment requires the principal due date to have passed, two following business days to have elapsed without cure, and G to have received a valid demand. A demand is valid only if G receives it after the cure period. Payment falls due on the second business day after receipt of a valid demand. Use the same weekday-only calendar. Can this guarantee give B funds for the payment on 4 May?

B cannot use this guarantee to fund the 4 May payment. Its beneficiary is L and its payment conditions require events after that due date. This answers B's question for every permitted default amount and demand date under these terms. If L instead needs to know what it could demand from G and when payment would fall due, construct the following event model.

Construct the condition as a conjunction. A principal shortfall alone supplies only one part. Keep the outstanding covered principal from the loan, the end of the cure interval and the demand's validity and receipt as distinct inputs. When all activation conditions hold, the amount is the lesser of covered unpaid principal and 2,000; the recipient is L. A scenario assumption about default cannot substitute for an actual valid demand.

Take the confirmed 17 April repayment in §5.2. Suppose B makes no maturity payment and no intervening event reduces principal. The two following business days are 5 and 6 May. A valid demand received on 7 May makes payment due on 11 May, with 8 and 11 May the two following business days. Covered principal is 2,665, so 2,000 of the guarantee is due to L on this branch.

The guarantee may protect L against part of a later loss or affect a separate offer of financing. For an actual guarantee payment, use FDM.4 to establish its effect on L’s claim and any claim G acquires against B. A payment of 2,000 to L can change the holder of a claim without reducing B’s total obligations by the same amount.

Suppose L receives the 2,000 and under the applicable terms credits all of it against principal. L retains a principal claim of 665. Account for interest separately. If G acquires the paid portion of the claim, B owes 665 of principal to L and 2,000 to G. If instead that portion is extinguished and G has no recourse, B owes only 665 of principal. Both cases give L the same cash. Only the first leaves G with a claim against B, and its collection date still needs to be established.

For L’s payment schedule, derive the trigger, qualifying action, beneficiary and due date together. Entering the guarantee limit as a loan payment omits the conditions that produce the event. If demand validity is unresolved, give the conditional event. Use a qualified determination of validity if the question needs a definite outcome. Other established loan amounts remain available.

### FDM.3:6 - Bias-Annotation

A precise formula can attract more confidence than its inputs deserve. Keep the source and uncertainty of performance assumptions visible, especially when a score has been converted into a probability.

A familiar simple loan can also bias the interpretation of another instrument. Use its actual terms; a repeated software field name does not establish the same event behavior.

### FDM.3:7 - Conformance Checklist

Check the following at the scope of the result requested. A conclusion that follows from the beneficiary and the trigger, as in §5.3, can be inspected directly in the operative terms.

1. The relevant arrangements, parties and terms are identified, with an adequate starting state where the answer depends on it.
2. Event conditions, amounts, currencies, timing and state updates follow the applicable terms or explicit assumptions.
3. The representation retains the branches and ordering that can change the answer. For a claim about a whole family, show why the required results hold for all admitted starting positions and continuations. If users can choose among the alternatives offered by the model, check that the terms permit them and that users can make those choices in time (§§4.2.1–4.2.2).
4. Contractual, scenario, expected and actual flows remain distinguishable.
5. Missing terms and uncertain inputs are exposed where they affect the result.
6. A valuation or decision claim uses the further method and evidence it requires.

### FDM.3:8 - Common Anti-Patterns and How to Avoid Them

**Using principal as the maturity payment.** Recover the amount's contractual meaning and derive the payment from the terms.

**Treating a schedule as a receipt forecast.** State the performance assumptions and retain the contractual obligation separately.

**Applying an undocumented default.** Establish whether the chosen convention belongs to the actual arrangement. If it is only a scenario assumption, say so where it changes the flow.

### FDM.3:9 - Consequences

The user can explain where an amount or date comes from and can compare contractual requirements with conditional and actual outcomes. The result can feed funding, risk, reporting or service work.

An amount that previously appeared definite may depend on an unresolved term or unknown input. A conditional amount or formula can still be usable. More complex instruments usually require more work to construct and maintain the model.

### FDM.3:10 - Architectural Rationale

An instrument’s behavior follows from how terms and events change its state over time. An amount-and-date record can suffice for a fixed obligation. Extend it when the question depends on conditions that change the result.

Separating contractual behavior from performance keeps both interpretable. A single blended “forecast cash flow” can be useful to its intended decision, but its construction must retain the contractual and scenario meanings needed to explain or revise it.

### FDM.3:11 - SoTA-Echoing

ACTUS supplies event schedules, state initialization, payoff calculations and state transitions. Its [technical specification v1.1][ACTUS-SPEC] (2020) gives a historical example in the PAM prepayment rule, which accrues interest up to the event and reduces principal by the amount supplied as PP. See §5.2 for the effect of treating an entire receipt as PP. The specification’s revision history names dictionary v1.2. In the later [terms dictionary][ACTUS-TERMS] v1.4 (8 December 2023), SCF shifts to the following business day before calculation and CSF calculates before shifting. These conventions give different accrual intervals in §5.2 if applied at maturity. To use an ACTUS implementation for the loan above, check how its date and event rules map to that loan’s agreed treatment, including the maturity date.

The [ACTUS analytics account][ACTUS-ANALYTICS] relates contract inputs and external risk factors to analytical uses. Its [Quick Start][ACTUS-QUICKSTART] gives an implementation entry. A spreadsheet can suffice for an inspectable small calculation. Repeated or interacting events may justify an event engine and its mapping and maintenance costs. Use the selected edition’s specification and dictionary to map the operative terms and check the resulting behavior.

In FINOS CDM’s [Event Model, version 7.0.0][CDM-EVENT], use the distinction between amended terms and a reset under existing terms for §4.5. A transfer may carry a status from instruction through settlement or rejection. The field is optional. Establish the effect on this obligation through FDM.4. To use a trade history in a calculation, match the trade and parties on each side of a change. One observed transfer can pay several components of a debt. Map it to the necessary calculations and state changes (§4.2.1) and reconcile their cash effects to that one transfer.

For an alternative to §5.3, the [Sustainable Oils guaranty][GUARANTY] §2.1(a) provides for written demand and an exception in bankruptcy. Section 2.2 subordinates the guarantor’s specified rights of recovery while the stated conditions hold. Applying a single percentage to unpaid principal would miss both the route to payment and the restriction on subsequent recovery. Read these provisions with the cap and reinstatement rules in FDM.2:11.

When assessing an ACTUS or CDM implementation, derive the events from the agreements it must represent. Compare its conventions and outputs with that derivation (§§4.2–4.3). For a family, check the range of terms and event sequences the comparison covers (§4.2.1). See §5 for worked contrasts. Use [SIE.3 through SIE.4][SIE] for reuse and correspondence, and FDM.4 for actual effects. Revisit a mapping if changes in terms, state, event behavior or implementation edition affect its use.

### FDM.3:12 - Relations

FDM.1–2 supply adequate positions and party boundaries. FDM.4 establishes actual events and their effects; FDM.5 uses the flows relevant to a participant's service result.

Use SIE.3–6 to construct and connect models. Use [Management Accounting (MA.4)][MA4] to reconcile operating, reporting and cash accounts and [MA.5][MA5] for a forecast using the applicable conditional flows. Use [FIN.10][FIN10] to design or compare financing terms and [FIN.2][FIN2] to compare dated requirements with usable funds. For a valuation or choice, use the method and evidence appropriate to that financial task.

### FDM.3:End
