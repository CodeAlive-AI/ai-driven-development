## FDM.4 - Establish What a Financial Action Changed

**Type:** Architectural

**Status:** Stable


### FDM.4:0 - Use this when

Use this pattern when a financial action is reported as complete and you need to establish what, if anything, changed. Approval, sending an instruction, posting an entry and settlement can each support a different claim. Use it also when the balance is known but the way it arose needs explaining or could change the next decision.

Establish the effect of the action or event on the relevant financial position. Give the supported change, the supported absence of that change or the particular effect still unresolved. Include the remaining position when the question needs it. Where the evidence leaves several possibilities, establish what holds across them and which difference still matters.

Use an established account of the effect when it supplies the evidence the present question needs.

### FDM.4:1 - Problem frame

A lending decision can authorize a next step without funding a borrower. An agreement can create a duty before funding. A payment instruction can be accepted for processing while the recipient still lacks usable funds. A payment can discharge only part of an obligation.

To establish an actual financial effect, identify the applicable rule and the event it recognizes. Check whether the evidence establishes the rule’s conditions.

### FDM.4:2 - Problem

A local completion label can be used to infer a wider result. That inference can leave a debt overstated, a payment falsely treated as available or a proposed agreement treated as effective.

Waiver, valid modification or another recognized act can change a position before any cash moves. Determine the mechanism from the applicable arrangement and the event that occurred.

### FDM.4:3 - Forces

Operational systems need timely completion signals. Their signals have scopes and can arrive before or after the effect relevant to another participant. Several dates may therefore be useful.

Records can disagree about time, party, meaning or whether an action succeeded. Examine the differences that matter to the requested effect. A routine account can be used directly when it already resolves them.

### FDM.4:4 - Solution

*What change are we being asked to confirm? → Which event would produce it and when? → What do the records establish? → What remains due, and what funds can each party use? → Which answer survives every account still possible?*

#### FDM.4:4.1 - Name the claimed change and prior position

Identify the claimed change, party, arrangement and relevant time. A current position can be established directly at the relevant time. To explain a change, establish its basis and the earlier position to the extent the explanation depends on it. To confirm one particular transaction or how it was carried out, establish the occurrence or actions the request identifies. Use FDM.1 for a missing position and FDM.2 for a party boundary that still matters.

What would count as a change in permission, duty, usable resources, recorded information or business outcome? For a communication, ask which facts about the sender, content, recipient and timing matter. What decision, if any, does the message attest to? What effect does the governing rule give the message or the decision? If the rule or the question concerns a particular actor, establish that actor’s part (§5.1).

#### FDM.4:4.2 - Recover the rule that gives the event its effect

Use the applicable terms or institutional rule to identify the recognized act or event, any required actor or authority, the conditions and the effective time. Some changes require communication. Others depend on performance or another occurrence.

Use [FPF A.2.8][DUTY] for duties, [FPF A.2.8.PER][PER] for permissions and [FPF A.2.9][ACT] for communicative work. For a disputed local term, use a qualified interpretation or obtain the specialist judgement the case still needs. A recording act can create an effect where the applicable rule gives it that force.

#### FDM.4:4.3 - Establish what actually occurred

Inspect the evidence relevant to that rule and effect. For a claim about a particular occurrence, match the evidence to the relevant parties, arrangement, amount and time. If the question concerns only the resulting position, use an adequate statement of that position or the effect common to all admissible histories under §4.4. Distinguish an instruction from its execution and a provider's local result from the recipient's result where those differences matter.

Use the dates that matter to the question. The occurrence, effective date, posting and actual availability can differ. Check which stage the provider reported and whether the result can still change. A submission receipt can establish that the instruction reached the provider while leaving execution open. For a payment from the proceeds, establish when the recipient can use the money. A confirmation received later can establish that the position changed on an earlier day. To explain an action taken on that day, determine what its decision maker could know and what grounds they used then.

**What did the service undertake to do?** Follow the work up to each event the undertaking requires. To count effects, match the records of different stages of the same action and apply the rule for each affected obligation. One action can fulfil several obligations and several records can attest to one fulfilment. An adequate confirmation of the result can settle a question about the balance. For an explanation of how the service produced it, recover the connecting actions as well (§5.1).

If sources disagree, compare their subjects, dates and meanings. Carry out any required check or explain what prevents it. For an optional inquiry, weigh what it could establish about a remaining discrepancy against the cost and delay. Report the supported result and its limits. Use a source for the claim it can establish.

When relying on a missing entry, identify every route to the effect in question and what it would have left in the records by the cutoff. If the effect would necessarily have left a detectable entry, its absence rules out that effect. Establish the scope and completeness of the search. When registration is required for the effect, establish whether registration itself took place. Its confirmed absence rules out the effect under that rule even if the parties completed every other step. Other grounds can rule out a route directly, including a date outside the period in which the relevant provision could have had effect (§5.1).

**Which histories remain possible?** Start from a supported earlier position or the range it could occupy. Use the operative rules to work forward to the cutoff. At each point where the effect could differ, consider performance through each available channel, partial or failed performance and any other way the position could change. Include the possibility that nothing changed. Follow reversals and changes to linked claims. Carry unsettled instructions forward to the next decision.

For each possibility ask what the sources would have recorded by the cutoff and what would have reached the participant by the time of the decision. Allow for the delays, omissions and corrections those sources permit. Match each report to the party, obligation and stage it can attest to. Test the matches together. If two reports could concern one payment or two, follow both readings as far as their consequences differ. Include acts in breach of the agreement. Apply the rule for their consequences. Discard an account when it contradicts established facts or attributes an effect the applicable rules exclude. Use [SIE.13 §4.2.1](../engineering-dpf-suite/sie/33-sie-13---construct-a-semantic-integration-for-a-named-receiv.md#sie13421---who-can-act-if-the-answer-is-clear-but-the-match-is-uncertain) when selection or conversion changes what a participant can tell.

Check that at least one whole history fits. To rely on a result drawn from it, look for a possible sequence the same reasoning leaves out. Establish the result there too or exhibit the difference. Justify coverage by the rules and the reach of the evidence. For a threshold, a bound on the result throughout a wider range can settle the question. To use only the endpoints of an input interval, show why no interior value gives a more adverse result. To show that the answer can differ, give two histories that fit the evidence and rules but yield different answers, or establish that both exist.

#### FDM.4:4.4 - Derive the effect and remaining position

Apply the rule to the established occurrence and identify any change and its effective time. For a partial payment, use the applicable allocation rule to calculate which amounts were discharged and what remains. Include other interest, fees or conditions only where the arrangement makes them relevant. The same cash movement can have different effects under different terms (§5.2).

Follow the event into each affected party’s position and any agreement that depends on it. For a set-off, identify both obligations, establish what permits one to be applied against the other and what makes that application effective. Reduce each by the amount so discharged. For a payment, trace what became usable to the recipient and check which obligations remain on each side. Before relying on the money, allow for any amount that must go out again by the time it is needed.

A forecast can clear its modeled balance at maturity. To establish actual discharge, use evidence of the receipt or other event recognized by the terms, or grounds that establish the same discharge under every remaining history. The evidence and terms must admit at least one history. If they conflict, resolve the conflict or qualify the calculation. FDM.3:5.2 shows how a confirmed receipt updates principal and interest.

Relate the calculation to its financial meaning. When the arithmetic is possible but the position it would establish is unclear, use [FPF B.1.5.EW][EW] to locate the missing operation. A contractual interpretation may be supplied by a qualified colleague or another adequate source. An incorrect computation calls for a computational correction.

If evidence establishes that the recognized event did not occur, report that the claimed change did not arise through that event. A different waiver, payment or recognized act can still matter. If the route remains uncertain, return any position or bound common to the permitted histories. Identify the missing premise for a conclusion that still depends on the route.

**What if we know the balance but need to know about the money?** Group the histories still possible by what the recipient can establish in time. In each group compare the remaining duty and, separately, the funds the holder can actually use at the relevant time. If the duty is the same throughout but available funds differ, a more precise account of that duty alone cannot settle the cash amount. If the amount matters, seek evidence of what moved, who received it and when it became usable. For a payment decision, work out what the holder needs and can use in each history. Even if the cash amount is still unknown, a common payment instruction can settle the choice ([FDM.2 §4.4](10-fdm-2---choose-party-and-group-boundaries-for-financial-mode.md#fdm244---build-the-warranted-aggregate), §5.2).

If no single instruction works, take each available instruction and find a history that rules it out. Look for timely evidence of a difference among those histories, such as confirmation of which account received the funds and when they became usable (FDM.Reference §3). Try each possible reply, including no reply in time. Which instructions would work in every history still possible on that evidence? Compare the choices with those already available, allowing for the cost and delay of inquiry. Information cannot repair a shortfall that persists even with the history known. Seek funding or a change of terms for that case.

To establish a lower bound on a remaining obligation, justify it for every permitted history. To call it the minimum, also give grounds that some permitted history attains it. To establish the greatest lower bound without attainment, show that permitted values come arbitrarily close to it from above. Reverse the inequalities for an upper bound. A threshold decision may already follow from an outer bound. At equality check whether the threshold allows equality and whether any permitted history reaches it (§5.2).

Relate the records to the supported position. If an account must be corrected, use its responsible process and preserve the relevant history. For a comparison of participants’ accounts, use [ADM.4][ADM].

#### FDM.4:4.5 - Return the result needed by the next user

Return the supported effect, time, remaining position and material limits the user needs. If a missing rule, occurrence or necessary account correction blocks further use, identify the question and who can resolve it when that is known. If different histories give the same answer to that user, return it and identify any distinct question about the event or the cash that remains open.

For the next calculation return the resulting state to [FDM.3 §4.2.2](11-fdm-3---derive-events-and-conditional-flows-from-financial-c.md#fdm3422---construct-enough-state-and-preserve-the-different-dates). FDM.5 follows the change into the participant’s work. Its longer-term benefit can remain open even when the immediate effect is clear.

**Before sending more money**, [check for unreported or pending credits](../management-dpf-suite/adm/20-adm-10---reconcile-administrative-obligations-performance-an.md#adm1044---select-the-correction-that-matches-the-discrepancy). Establish how much each possible combination of earlier transfers would discharge by the deadline and how much could still arrive later. Allow for allocations to fees, other debts or collateral. Suppose an exact amount is due, no excess is allowed and credits add without reversal. If one further payment can arrive in full by the deadline without affecting earlier transfers, use ADM.10 §4.4 to compare the amount needed in time with the most that can be sent without overpaying. If a new instruction can change the earlier outcome, derive the combined effects afresh under each proposed action. Use [FIN.15 §4.6](../management-dpf-suite/fin/31-fin-15---execute-treasury-and-liquidity-decisions.md#fin1546---recover-an-exception-without-creating-another-obligation-by-accident) to pursue a trace, amendment or another authorized remedy. Check its effect before relying on it.

### FDM.4:5 - Archetypal Grounding

#### FDM.4:5.1 - A payment, an instruction and a modification

Suppose 105 is due on day 30 and the borrower pays 60 to the lender. Evidence establishes the payment. Under the supplied rule all 60 applies to this obligation and no additional fees or interest arise. The remaining amount is **45**.

A servicing report showing all 105 unpaid disagrees with the established position. Report the remaining 45 and the discrepancy. Retain the original contractual payment of 105 and the actual payment of 60 in their respective accounts.

Suppose the evidence instead shows only that the borrower sent an instruction for 60. That establishes submission. It leaves the payment event and reduction to 45 unresolved. If receipt is the only way the debt could have changed here, evidence of receipt or its absence can settle the residual. An adequate statement of the residual may already answer a balance inquiry while leaving the route open.

Suppose exactly 105 must arrive by noon, with no excess even later. The earlier 60 could still arrive or fail. We can send one additional payment that will arrive by noon without affecting the first. If we send 45 and the first fails, 60 is missing. To cover that failure we must send at least 105, which would overpay if the first succeeds. Even learning that the first 60 will arrive after noon leaves no suitable addition. The parties would need to change what happens to the first payment or what counts as acceptable performance (§4.5).

In a separate case, suppose the competent parties validly modify a lender’s conditional advance obligation before funding. The supplied terms give that modification its effect. Report the changed undertaking from the effective event even though no money has yet moved.

The results depend on the stipulated formation, modification and payment-allocation terms. Use the terms governing the particular instrument to establish its effects.

**What did the record establish (§§4.1–3)?** A dispatch record can show that a named sender sent “approved” to a specified recipient by noon. For a board decision, look for the authenticated decision. If a named officer also had to sign, check that signature separately. In a payment run, an acknowledgement of submission in the agreed form can establish that the sender fulfilled a promise to submit the batch. A promise to settle each invoice requires the effect specified for it. The payer’s instruction and the recipient’s credit can describe stages of one transfer. One receipt by an authorised collection agent can settle two invoices if the amount, allocation and terms of each allow it. For the balance alone a reliable confirmation identifying both invoices, amounts and timely discharge can suffice.

Even a complete bank log ruling out an instruction there leaves open a waiver or set-off through other channels. A term first effective on Monday with no retroactive effect cannot supply a discharge the preceding Friday. Return to §4.3 to decide which possibilities remain.

#### FDM.4:5.2 - Deriving the position through an interpreted calculation

The borrower owes 105. On day 30 the lender’s bank account is credited with 60. What balance should the lender report on the loan that evening? Under the repayment terms in §5.1 the receipt reduces the debt to 45. Now keep the same receipt and change the agreement. The lender must hold the 60 as refundable collateral and may first apply it to the loan after day 35. At the close of day 30, the lender therefore reports 105 outstanding on the loan and 60 held as collateral. The cash receipt is the same in both accounts of what happened. Its effect on the obligation follows from the terms in force on that date.

If the modeller can calculate but lacks the required interpretation, use an adequate existing interpretation or obtain one from a qualified source. Develop the modeller’s own interpretive capability if the work also requires that ability. With the terms established, use the existing evidence of receipt. If collateral can later be applied to the debt, establish the relevant event and its effect before updating the obligation.

**A known discharge with an unknown receipt (§4.4).** Suppose the opening debt was 105. Reliable evidence establishes that by Friday either the creditor received 60 in part payment or a set-off for 60 took effect. The terms count both in full. These are the only possibilities and there were no other changes. The debt is 45 either way. Did cash reach the creditor? The balance cannot tell us. If the alternative to part payment were instead the refundable deposit above, the possible balances would be 45 and 105. At least 45 remains outstanding. Both endpoints are attainable under the revised assumptions.

Return to the alternatives of payment and set-off. Suppose the creditor can use only one account. It holds 20 plus the 60 if received, all immediately available. The set-off neither releases nor consumes any of the 20. The next payment must come from this same account. Suppose the officer can issue one immediate instruction for the amount due, with no other charge or outflow. If 15 is due, the officer can pay either way. If 50 is due instead, only the cash receipt would leave enough. If the officer has only the updated debt balance of 45, obtain evidence of usable cash before relying on that payment. A state that suffices to report the debt can omit what this officer needs ([FDM.3 §4.2.2](11-fdm-3---derive-events-and-conditional-flows-from-financial-c.md#fdm3422---construct-enough-state-and-preserve-the-different-dates)).

**Now include the other obligation.** A owed B 105 and B owed A 60 in the same currency. Both obligations were due. Under the stipulated terms, either A paid B 60 or an effective notice set off 60 against each obligation. A still owes B 45. If A paid, B still owes A 60. If the obligations were set off, B owes A nothing.

Suppose B started with 20 in the account and has no overdraft. Under a standing instruction B’s bank pays A whatever B still owes before B’s next bill falls due. Assume no further set-off, charges or other movements in that interval. On the payment branch B then has 20 + 60 − 60 = 20. After set-off B keeps 20. We can rule out payment of a bill of 50 from that account without finding out which history occurred. Move the bill ahead of the outgoing payment and let B use the entire balance then. Now B could have 80 or 20 at the time of the bill. With no new funds, spending 50 out of 80 would leave B short for the later payment to A.

**Can we reach the bound?** Suppose all permissible rates are below 5% and some are arbitrarily close to 5%. Then 5% is the least upper bound and no contract pays that rate. A requirement to stay strictly below 5% is met. A requirement to offer the highest permissible rate cannot be met.

### FDM.4:6 - Bias-Annotation

A service team may judge success from its own processing, while a financial report emphasizes the latest posting. Check what each observation establishes under the rule giving the event its effect.

When the available sources cannot establish whether the event occurred, retain that uncertainty.

### FDM.4:7 - Conformance Checklist

Check these criteria for the particular effect claimed.

1. The affected party, the requested occurrence, effect or residual position and its relevant time are clear. The account establishes the prior position where the conclusion needs it.
2. The applicable rule and its action, authority or occurrence conditions are established where required.
3. Evidence and operative terms support the reported position, the event claimed or an effect established across the admissible histories. An inference from a missing entry accounts for the recognized routes and cutoff. When the conclusion depends on comparing possibilities, at least one history fits the evidence and applicable rules.
4. The derived effect and any residual obligation follow the applicable terms.
5. Records, effective relations and resource availability remain distinct where their differences matter.
6. The result distinguishes supported change, supported non-change and unresolved effect.

### FDM.4:8 - Common Anti-Patterns and How to Avoid Them

**Closing the obligation from a sent instruction.** Establish the event the applicable arrangement recognizes as performance.

**Treating all postings as either constitutive or merely descriptive.** Recover the actual rule and the role of the recording act in that arrangement.

**Using one date for every consequence.** Retain distinct occurrence, effect or availability dates when they change the receiving answer.

### FDM.4:9 - Consequences

A practitioner can explain what the financial action changed, what remains and which part the local completion signal establishes.

The account may establish that a required event did not occur, or that the available evidence leaves its occurrence unknown. An unresolved rule or a record requiring correction can also limit further work. Use a qualified source or the responsible participant when that work is needed.

### FDM.4:10 - Architectural Rationale

A financial effect depends on an operative rule and the occurrence satisfying its conditions. A term can establish what would happen. Evidence of an occurrence can establish which branch applies and when.

A transaction log is sufficient when it already supplies adequate evidence for a settled effect rule. A broad business-outcome inquiry is unnecessary for a narrow residual-balance question. The wider inquiry becomes useful when someone claims the financial change itself established the participant's benefit.

### FDM.4:11 - SoTA-Echoing

For an actual financial change, apply FPF’s distinctions among duties, permissions and communicative acts. Use ADM.3 and ADM.9–10 when the case turns on effectivity, usable provision or fulfillment. These distinctions help determine what a decision, message or record can establish.

Apply §§4.2–4.4 to the effect the user needs. Stripe distinguishes [funds available for payout from receipt at the bank](https://docs.stripe.com/payouts). Its [payout status](https://docs.stripe.com/api/payouts/object) can change from `paid` to `failed`. Use the provider’s actual rules and timing. When all remaining histories give the same balance, report it and preserve any uncertainty about the route. Complete any required investigation. For further work at your discretion, weigh what it could add to the finding or its use against its cost.

Under the [UNIDROIT Principles 2016][UPICC], Arts. 8.1 and 8.3–8.5, check eligibility for set-off, the notice and the obligations it covers. Where these rules apply, set-off takes effect at notice and discharges both obligations up to the smaller amount. An agreement providing for automatic netting can change the event to look for. In §5.2 a search confined to bank receipts could therefore miss a discharge.

Actual local rules and event evidence govern an actual result. Reopen the account when either changes or when a later use requires a broader effect claim.

### FDM.4:12 - Relations

Use FDM.1–2 for missing positions or identities. Use FDM.3 to derive contractual event conditions and update its actual state with the effect established here. Use FDM.5 when that effect contributes to a claim about service use.

ADM.3, ADM.7–10 and the relevant financial practice supply effectivity, evidence, permission, usable provision and fulfillment questions at their own scope. A.2.8, A.2.8.PER and A.2.9 govern the underlying institutional distinctions.

### FDM.4:End
