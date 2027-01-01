## ADM.10 - Reconcile Administrative Obligations, Performance and Records

**Type:** Architectural

**Status:** Stable

### ADM.10:0 - Use this when

Use this pattern when participants need to determine whether an administrative obligation was fulfilled, yet the obligation, actual performance and records do not line up clearly. A payment record may be closed while part of the credit remains unconfirmed; an access obligation may be recorded as fulfilled while the recipient could not use the permitted resource.

Start with the particular obligation and its applicable fulfillment rule, then compare the performance evidence and records for that same subject and time. The first useful result is a supported reconciliation, or the remaining discrepancy and competent next action.

Use a sufficient existing reconciliation directly. An isolated spelling correction with no effect on meaning does not require this inquiry. Use the rule governing the obligation. For a missing statutory accounting, tax, valuation, treasury or legal determination, obtain the relevant qualified result.

### ADM.10:1 - Problem frame

The handler is comparing what one participant owed another, what actually happened and what the participants recorded. Those may be three different claims about related subjects. A record may describe an instruction, debit, credit, allocation or case closure; each can have a different effective or recording time.

A conclusion about fulfillment needs the applicable fulfillment condition. If that condition is unknown, identify the part of the account that remains unresolved. Issuing an instruction, crediting a recipient, accepting a deliverable and making a resource usable can be different conditions. The handler cannot infer which condition discharges an obligation from the most convenient system status.

Participant-relative descriptions remain legitimate. A payer's outgoing payment and a recipient's incoming receipt can concern the same transfer. ADM.4 supplies their correspondence when needed; this pattern then determines what that event establishes about the particular obligation.

### ADM.10:2 - Problem

A handler compares two totals or status fields without establishing their meaning, scope or time. Apparent equality is then reported as settlement, or a harmless difference in recording time is treated as failed performance.

A handler may treat missing evidence as a reason to repeat a payment. The record says 400 remains, so someone instructs 400 again, although the earlier instruction may already have credited the recipient. Establish what happened to the earlier attempt before instructing a potentially duplicate payment. Until then, an authorized correction can record the uncertainty.

### ADM.10:3 - Forces

| Force | Tension |
| --- | --- |
| Comparable claims | Common amounts and labels can conceal different events, quantities, purposes or periods. |
| Institutional effect | Actual performance matters under a supplied fulfillment rule; the handler cannot invent that rule. |
| Uncertain effect | Unconfirmed effect differs from known nonperformance and may prevent a safe repeat action. |
| Participant accounts | Several correct records can coexist while their correspondence needs to remain recoverable. |
| Corrective authority | A record correction, additional provision and change to an obligation can require different authority. |

### ADM.10:4 - Solution

*What was owed, to whom and by when? → Which records concern the same act? → What does that act count for under the agreed terms? → What might already have happened without our knowing? → What could still happen, even after the deadline? → Which correction or further provision is warranted, and who can authorize it? → What would show what the recipient received?*

#### ADM.10:4.1 - Fix the obligation and the question being answered

Identify who owes what to whom, for which subject, quantity or usable condition, purpose and relevant time. Recover the operative agreement, decision or rule and its actual fulfillment condition. Include a change, suspension, allocation or permitted offset only when it matters to this obligation.

State the receiving question: whether the obligation was fulfilled by a particular date, what is still established as outstanding, why two accounts differ, or which corrective action is now needed. A historical statement and a present payment decision may require different evidence.

If the fulfillment rule is unavailable or disputed, use a sufficient existing determination or obtain the missing qualified interpretation. Preserve the gap if the governing terms remain undetermined. A ledger label cannot supply the missing rule. Use ADM.3 for a material effective-time question.

#### ADM.10:4.2 - Align the claims before comparing them

Recover what each record asserts and what evidence supports actual performance. Establish event identity and participant correspondence through ADM.4 when needed. Use [SIE.2](../../engineering-dpf-suite/sie/22-sie-2---recover-and-qualify-source-semantics-and-authority.md) for an unresolved meaning within a source and [SIE.4](../../engineering-dpf-suite/sie/24-sie-4---judge-cross-source-correspondences-and-their-permitt.md) through [SIE.6](../../engineering-dpf-suite/sie/26-sie-6---fuse-source-qualified-claims-without-erasing-conflic.md) for correspondence, identity or the conclusion the records support together.

Match quantities, units, direction, gross or net basis, allocation, observation time and coverage where those distinctions can change the conclusion. Could several entries describe one act, or identical entries describe separate acts? Use the evidence that links the entries to those acts. For each matching consistent with the evidence, apply §4.3 to each distinct effect once. If no matching fits, resolve the conflict before relying on the records. Compare the answers to the question in §4.1. If they differ, retain what holds under every possible matching, such as a bound on a total, or seek evidence that rules out the alternatives that matter (§5.2).

[OPS.15][OPS] supplies comparison of observations for matching subjects and bases when that operational comparison is needed. It does not determine the obligation's fulfillment rule. Once the claims are adequately aligned, compare the observations on that basis.

#### ADM.10:4.3 - Apply the fulfillment rule to established performance

Determine which evidenced effects satisfy which part of the obligation under the supplied rule. Establish when performance took place and when it took effect under the rule. If the question concerns what a participant could have established at the time, apply the rule with the evidence then available to that participant. For what you can establish now, include any relevant later evidence for that same period (§5.1).

Use the following distinctions where they affect the reconciliation or the next action:

| Difference | What must be resolved |
| --- | --- |
| Meaning or identity | Whether the records concern comparable claims about the same subject or event. |
| Time or coverage | Whether one account is earlier, later or covers a different interval or subset. |
| Quantity or condition | Whether established performance meets the amount or usable condition actually owed. |
| Authority or allocation | Whether the governing decision permits the claimed change, correction, offset or application. |
| Unknown effect | Whether an earlier action actually supplied any of the condition; missing evidence is not proof of nonperformance. |

A known fulfilled part and an uncertain remainder can coexist. Report each with its basis. Do not infer that a whole obligation is settled merely because the case record is closed, or that an uncertain remainder is definitely unpaid.

#### ADM.10:4.4 - Select the correction that matches the discrepancy

When correction of a recording defect is required and performance is adequately evidenced, use the authorized correction procedure and retain the needed connection to the original event and prior account. Correcting a description does not undo or repeat the historical action. If the governing rule gives a recording act a constitutive effect, apply that rule explicitly.

What was still due at the cutoff? What could earlier instructions already have delivered without a report? What could they still deliver? Choose a way to complete performance without duplicating or disrupting their effect.

**How much can we add?** Suppose we owe an exact quantity by a deadline, with no excess allowed even later. Count deliveries as nonnegative amounts in the same units that add without reversals. We can deliver one additional amount in full by the deadline without affecting earlier instructions. Under the agreed terms, how much has already counted towards timely fulfillment? For a financial obligation, establish [how much the events discharge](../../fdm/12-fdm-4---establish-what-a-financial-action-changed.md#fdm444---derive-the-effect-and-remaining-position). Deduct the confirmed part once. Call the remainder `R`. Trace each earlier instruction from its issue. Check what the provider could have done between reports and what it can still do under its terms. Combine those possibilities only where the instructions, balances and any shared limits permit them together. In each such history count the other deliveries under earlier instructions, including those that may already have occurred without a report and those still to come, even if assured. Include any excess. Establish that at least one history fits. Adding the most each instruction could deliver can combine incompatible histories.

* **How much is free for a further instruction?** From `R` subtract the greatest possible total of those other deliveries, including late ones. This gives the most we can add without risking an excess. If the result is negative, even adding nothing may leave an excess.
* **How much do we need in time?** From `R` subtract the least those deliveries can supply by the deadline. Any smaller addition risks a shortfall. Use [the time of the effect, even if the report comes later](../../fdm/12-fdm-4---establish-what-a-financial-action-changed.md#fdm443---establish-what-actually-occurred).

Use [tight bounds](../../../sections/04-first-principles-framework-architectural-reference/16-fpf-reference-16---big-fpf-storylines.md#fpfreference1610---control-as-a-connected-transdisciplinary-construction) if either extreme need not be attained. For **exact fulfillment**, try working back from a proposed addition `x ≥ 0`. The other deliveries must supply exactly `R − x` by the deadline and nothing later. So one addition settles the quantity in every possible history exactly when those deliveries have the same total in all of them, that total is at most `R` and all of it arrives on time. Subtract that common total from `R` to find the addition. We may still be unsure which instruction did the work.

Check that the amount is permitted and deliverable. Reserve it against concurrent approvals. For a service that cannot be divided, check the available whole alternatives. Establish who may act (ADM.8) and how to obtain the result (ADM.9). Permission to edit a case record alone gives no authority to issue payment or amend the obligation.

**Would confirmation help?** First test each history on its own. A positive amount arriving late makes the addition needed by the deadline too large for the final balance, even with perfect information (§5.1). Could we bring the delivery forward, stop it or replace the instruction? Establish the effect of any change before counting on it. Where deliveries can be reversed or the new action affects earlier ones, follow each proposed course through the deadline and any later effects.

If each history permits one exact addition, who must fix the amount? Use what that party can learn by the time it must choose. Include the possibility of no reply. Histories still possible together must require the same amount. Otherwise one decision would have to supply two amounts. Agreement suffices if the party can choose and deliver that amount in time. If the issuer can authorize a provider to decide, check the mandate on what the issuer knows and the amount on what the provider will know. Check earlier reservations, instructions and approvals together across the outcomes they must serve.

**What if the terms allow a range?** With the same assumptions on deliveries, deduct confirmed timely deliveries once from both the minimum due by the deadline and the ceiling that must hold even later. For each history, subtract what the other deliveries supply in time from the remaining minimum and all they will supply from the remaining ceiling. Keep zero as the lower limit if there is no shortfall. A single amount must cover every shortfall and fit under every upper limit for histories that the chooser must still allow for. Any such amount settles the quantity, even if the shortfalls differ. Check permission, reservations and delivery as above. See [C.43 §4.2](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice) for the distinctions a report must preserve.

If the task requires establishing an unknown earlier effect, use applicable evidence about the same attempt or seek it through the provider. Reconcile any effect already established. Hold only the action that could duplicate a pending or uncertain effect. Establish how to resolve any uncertainty that still matters. Once an earlier instruction can have no further effect, what might it already have supplied? Use the authorized continuation for the part established as still due, or a permitted action that works across the remaining possibilities.

Resolve a dispute about the obligation or its interpretation from an applicable rule or existing authorized decision when that settles it. Use ADM.6 for the question still requiring a competent decision. The reconciliation cannot settle that dispute by choosing one participant's preferred record.

#### ADM.10:4.5 - Return the reconciled account and remaining action

Give the participants the bounded conclusion, material basis and any unresolved difference. Retain each participant's correct account and explain its correspondence where a common event is used.

When the account is settled, a brief statement can identify the obligation, the effect that fulfilled it, the time and any authorized correction to the record. For an unresolved case state the precise missing claim, any source or authority able to resolve it, and the conclusion or action that depends on it.

Reopen only the affected conclusion when new evidence, a corrected meaning, a valid changed obligation or a relevant effective-time fact arrives.

### ADM.10:5 - Archetypal Grounding

#### ADM.10:5.1 - One thousand owed, six hundred confirmed, four hundred unknown

Organization P owes supplier Q 1,000 units for invoice I. The supplied terms say that amounts credited to Q's designated account discharge the corresponding portion of this obligation. For this example there are no fees, offsets, other credits or changes to I.

Evidence confirms a 600-unit credit to that account. A second instruction for 400 units was issued, but its effect is unknown. The case record says “paid 1,000” because both instructions were sent.

The confirmed 600 discharges that portion under the supplied terms. Issuing the second instruction establishes the attempt. Let the amount actually credited from it be x, from 0 to 400 units. The outstanding amount is 400 − x. A ceiling of 400 is already established. An exact balance at that time calls for grounds about x. To issue the remainder, also establish what the instruction can still deliver. Closing the case record supplies no such grounds.

For the exact balance, establish how much of the second instruction reached the designated account. A qualified statement of credit tied to this attempt can suffice. If that contribution is missing, the handler uses the original reference to ask the provider. The possible returns have different consequences.

| Provider result | Reconciliation and next action |
| --- | --- |
| The 400 was credited to Q's designated account | The supplied terms establish full fulfillment. The authorized handler corrects the account or evidence linkage as needed; there is no remaining payment to issue. |
| The attempt failed without a credit and can no longer take effect | The available evidence establishes 400 still outstanding under the stated assumptions. The competent participants arrange the properly authorized remaining provision. |
| Exactly 150 of the second instruction had been credited by the cutoff | At the cutoff 250 remained. Before issuing any of it, check for credits since then and for any still to come. Prevent concurrent approvals from committing the same remainder. |
| The effect still cannot be established | Retain the confirmed 600 and the 400-unit uncertainty. Keep any potentially duplicate payment on hold. Pursue the effect inquiry while an authorized, attainable route remains. |

Apply §4.3. Suppose the confirmed second credit occurred on 10 September but the provider's report arrived on 12 September. The event time remains 10 September. A report made on 11 September with only the earlier evidence should have stated uncertainty. The handler can now correct the record to show the credit on the 10th.

Return to the partial credit of 150. P must pay exactly by the due date, with no overpayment even later. Credits are final. Treasury can still arrange one authorized payment by the deadline without affecting the earlier instruction. At the cutoff, `R = 1,000 − 600 − 150 = 250`. The provider now promises just one future credit of 100, on time. Has Q received anything between the cutoff and that promise? If another 100 arrived without a report, exactly 50 would settle the invoice. If nothing arrived, it would take 150. While both histories remain possible for treasury, no fixed amount chosen by treasury guarantees settlement (§4.4).

What if the provider accounts for **the entire period after the cutoff**? In each alternative below, treasury knows what the provider guarantees. The guarantee covers every credit under the earlier instruction since the cutoff, including any made before the reply reaches treasury, and any yet to come.

* **One credit of 100 and no other credit.** Adding more than 150 risks an excess. If the 100 is credited by the deadline, adding 150 in time settles the invoice exactly. If it comes later, P needs 250 by the deadline. That would leave 100 extra after the late credit. Finding out the date can settle which problem we have. In the late case we need a different way to complete the payment.
* **Either 100 by the deadline or nothing at all, with no late credit in either case.** Treasury needs to add 150 or 250 respectively. When could treasury still complete either payment? Could it tell the outcomes apart in time? Use any report together with treasury’s own evidence. Choose a time that leaves both payments possible. If notice of every failure to credit would have reached treasury by then, silence then tells it to add 150. If both outcomes remain possible whenever treasury could still cover the shortfall, adding 150 avoids overpayment but can leave 100 unpaid. No fixed amount chosen by treasury guarantees exact settlement. Could it authorize the provider to settle the shortfall up to 250? If the provider can establish the final outcome in time, that one instruction works with funds and authority in place for either amount (§4.4).

#### ADM.10:5.2 - Compare debit, credit and fee before deciding fulfillment

In a different case, P's account shows a 1,000-unit debit, while Q's account shows a 990-unit credit and a separate fee claim. Before inferring an unpaid balance, the handler establishes the event correspondence, quantity bases and actual fee allocation.

If the supplied terms require a net 1,000 credit to Q, the 990 credit alone does not establish full performance of that condition. If a different applicable term assigns the fee differently, its competent interpretation determines the institutional consequence. The two record totals cannot choose the term.

A receipt of 1,000 allocated to another invoice cannot by itself close I. Establish the allocation rule and authority. In a separate case two instructions for 100 each concern I and one for 100 concerns J. Each successful transfer credits 100 to the invoice named in the instruction. Two succeeded and one for I failed definitively. Whichever instruction for I succeeded, we can credit 100 to each invoice (§4.2).

### ADM.10:6 - Bias-Annotation

The most accessible ledger can appear to be the truth for every question. Inspect whether it records instructions, effects, obligations or a participant's classification before relying on it.

Financial examples make quantities visible, but administrative fulfillment can concern usable access or another condition. Do not force every such condition into a monetary balance.

### ADM.10:7 - Conformance Checklist

**Recognition.** The result distinguishes the obligation, its fulfillment rule, evidenced performance and records. It states what is established, what remains uncertain and which correction or provision is actually needed.

**Assurance for reliance.** Trace the conclusion through the event correspondences the evidence permits, the governing rule and the quantities, conditions and times that matter to the question. Examine a missing-effect, changed-allocation or delayed-evidence case that matters to the proposed conclusion or next action. Verify that a record correction and any new provision use their own authority, and that uncertainty has not become an invented settlement or duplicate action.

### ADM.10:8 - Common Anti-Patterns and How to Avoid Them

**The ledger is closed, therefore the obligation is discharged** substitutes record status for the applicable fulfillment condition. Apply the rule to evidenced performance.

**The totals match, therefore the accounts agree** ignores gross/net basis, identity, allocation or time. Align the claims before comparing amounts.

**Unconfirmed means unpaid** turns missing evidence into an instruction to repeat. Recover the earlier effect and retain uncertainty until the result supports a continuation.

**Correcting history by changing the event** treats a revised account as another payment or a retroactive obligation change. Distinguish authorized description correction from actual provision and constitutive acts.

### ADM.10:9 - Consequences

Participants can see which portion of a claim is established, why apparently different accounts may both be correct and what work remains. Reconciliation can avoid duplicate provision and direct corrections to the holder of the authority needed to make them.

The process depends on adequate event evidence and an applicable fulfillment rule. A precise unresolved account may be the only supportable result. Broader accounting correctness and operational effectiveness require their own qualified evidence.

### ADM.10:10 - Architectural Rationale

The obligation, performance and record have different change conditions. Their connection is established through event correspondence and the operative institutional rule. Keeping those conditions separate permits a later correction of knowledge without changing the event, and a legitimate additional action without treating every discrepancy as missing performance.

### ADM.10:11 - SoTA-Echoing

The working question is how to determine fulfillment across participant accounts without confusing instructions, effects and records. The July laboratory supplies the administrative problem. Use an account suited to the question while preserving accounts needed for other purposes. Partridge and colleagues' [accounting][PARTRIDGE-A] and [agentology][PARTRIDGE-B] arguments support preserving participant-relative meanings around an established common subject.

For the administrative comparison, connect that account to the comparable-observation question in [OPS.15][OPS], the meaning and identity work in [SIE.4 through SIE.6][SIE], and the recovery of uncertain provider effects in [SYSE.26][SYSE]. The substantive fulfillment rule remains an explicit local input.

Direct matching of two records suffices when their semantics, coverage and evidence already support the requested conclusion. In §§4.1–4.4, apply the institutional rule and identify any effect that remains unresolved while retaining adequate existing records.

The 2018 papers explain how participants represent the same subject. A claim that one administrative system performs better than another needs comparative evidence applicable to the services and conditions being judged. Reopen the affected reconciliation when the obligation, source meaning, allocation, evidence or effective-time basis changes. A broader financial or accounting claim needs its qualified method and evidence.

### ADM.10:12 - Relations

ADM.3 supplies material effectivity distinctions; ADM.4 establishes participant-relative correspondence before this pattern determines what performance fulfills. ADM.7 supplies a missing claim check. ADM.8 establishes any needed permission, and the provider performs remaining provision through ADM.9. ADM.6 returns an unresolved substantive question to its competent source.

[SIE.4 through SIE.6][SIE] and [OPS.15][OPS] supply meaning, identity and observation comparison within their scopes. The handler uses those results under the actual fulfillment rule; the obligation and any authority needed for payment come from the applicable rule, agreement or authorized decision.

### ADM.10:End
