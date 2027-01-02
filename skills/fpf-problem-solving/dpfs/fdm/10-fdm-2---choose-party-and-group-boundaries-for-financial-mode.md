## FDM.2 - Choose Party and Group Boundaries for Financial Modeling

**Type:** Architectural

**Status:** Stable


### FDM.2:0 - Use this when

Use this pattern when the boundary between companies, accounts, funds or groups could change the answer to a financial question. A founder’s portfolio and a reporting group can have different members. For a payment question, identify the party that must pay.

Identify the parties and underlying positions relevant to the question. Establish the grouping criterion, aggregate or support relation the use requires. If several claims share a limit, find what has already used it and who can draw on what remains.

Use an adequate established boundary directly. A different display arrangement alone need not reopen an undisputed debtor or reporting subject.

### FDM.2:1 - Problem frame

One fund tracks investments by legal entity. Another groups startups that share founders. Both views can be useful. A common founder establishes that grouping but leaves each entity’s debts and accounts subject to its own terms.

Choose the relation for the question. To assess payment, establish the debtor’s timely usable resources. For portfolio risk, shared exposure can matter even where no entity supports another. For a consolidated report, apply its inclusion and elimination rules. Connect these views when the intended use needs more than one.

### FDM.2:2 - Problem

A convenient group key is often used as if it settled control, liability, support and resource availability together. Adding the members' balances then conceals the very restriction that changes the financial answer.

Separate-entity accounts can miss correlated exposure or an actual support arrangement. Choose a boundary that preserves the relation relevant to this question, and enough of the underlying positions to interpret the aggregate.

### FDM.2:3 - Forces

An aggregate simplifies comparison when it retains the distinctions that affect the conclusion. Check the membership or support used in the conclusion at the time the question concerns.

A relation can establish a duty or power, or support an expectation of voluntary action. State which applies. An expected transfer can inform a scenario. A claim of committed funding also needs evidence of the commitment.

### FDM.2:4 - Solution

*Which parties belong together for this question? → What can each claim or use? → Which demands draw on the same support? → What does the total settle, and whose position could still differ?*

#### FDM.2:4.1 - Start with the financial consequence being examined

Start with the consequence the recipient needs: the exposure of a group, the position of any one member, or what several holders can do under the same arrangement. A total can describe the first and leave the other two open. Hold one member's position fixed and consider a change in the other members' rights or draws. Then hold the total fixed and vary who can use it by the required time. Follow a difference down to the accounts, claims or rules that explain it. Stop at the group when its established account already answers the question.

For a payment, identify the obligor, the event that discharges the obligation and when that event is due. For a portfolio question, identify the investments or exposures and what their aggregation means for risk. For a report, identify the framework adopted or required for the entity and period. Use its purpose and applicable authority to select the rules. Use [SIE.5][SIE] if entity identity or continuity is disputed.

#### FDM.2:4.2 - State why these members belong together

Choose the relation that defines the group for this question, such as a common founder, control, contractual support or inclusion under a reporting rule. Establish membership at the relevant time to the extent the answer depends on it. For a complete list, justify each inclusion and check coverage from a source that could also reveal omitted parties. For example, work from the undertakings that can draw on the facility, including those never drawn, and reconcile their holders with the list. A supported total or restriction covering every admissible member can settle a threshold without naming them individually. A request for the list itself still calls for the list.

Different criteria can produce overlapping groups. Keep them connected when the receiving use needs them. A single hierarchy need not carry every financial relation.

#### FDM.2:4.3 - Recover what connects the positions

For a claim about support or resource availability, establish the relation that would justify it. A guarantee, committed facility, transfer permission, control relation and expected voluntary payment confer different rights or support different expectations.

Identify the parties, what each can require, the conditions, timing and limits. Even where a parent controls a subsidiary, check restrictions on the use of the subsidiary’s funds. Distinguish the power to direct a transfer, permission to make it, a duty to provide support and evidence that the recipient can use it. Establish when each takes effect. A claim belonging to one participant may provide nothing to another when that other participant must act (§5.1).

When a transfer is expected, state the reason for the expectation and its role in the scenario. A risk assessment can use that expectation. To include support in cash already available, establish that the debtor can use it by the relevant time.

#### FDM.2:4.4 - Build the warranted aggregate

Combine only amounts whose meaning, time, currency and inclusion rule are adequate for the receiving use. Preserve restrictions and conditional relations that can change the result.

**How far does shared cover reach?** For each demand establish the amount that qualifies after applying its own terms and limits. Check which events consume or restore the allowance, including payments under linked instruments. Use those events to calculate how much remains at the first demand. Group demands that can draw on the same remaining allowance before it is restored. For amounts in the same units, any excess of their sum over the allowance must go uncovered by it. If each unit of the allowance can serve any qualifying demand and this is the only remaining limit, the excess, or zero if there is none, is exact. Apply the allowance to the demands in turn until it or the demands run out. If separate allowances cover separate demands, test each on its own.

When more than one source can cover a demand, seek an allocation that respects every applicable limit. Establish who can allocate the cover. Hold fixed the demands, dates and order that this party cannot choose. For a small finite set of choices and claims in discrete units, try each combination of amounts, dates and order that party can choose. At each step try every permitted split between eligible sources, including any uncovered part. Credit each unit of the debt once. Charge each payment against every limit it consumes, applying the priorities and any reinstatement before the next draw. Carry forward what each claimant can still demand. To find the least possible shortfall, compare what remains uncovered under all feasible allocations. If even an allocation allowing shortfalls is impossible, identify which limits on amounts, timing or priority conflict with the claims or with one another. To show that full cover is possible, stop as soon as a permitted allocation covers every demand in full. To promise it before the demands are known, test the earlier choices below.

To answer for a particular claimant, determine what has priority and who can allocate the remainder (§5.1). To establish receipt, look for evidence of payment. An answer about the extent of cover can be complete before anyone uses it.

For a reporting result, use the provisions governing consolidation, recognition, measurement or elimination, including material exceptions, or a responsible accountant’s supported treatment. If control determines a disputed boundary, establish the relevant ownership and decision rights. For example, under AASB 10 (§11), identify the activities that significantly affect returns. Whose rights confer the power to direct them now? If different investors can each direct different activities unilaterally, find which activities most affect returns and who directs them. Examine what that investor stands to gain or lose and how exercising that power could change its own returns. Check whose interests a decision maker represents. Protective rights alone or authority exercised solely as an agent do not establish control by their holder. Apply an available qualified determination or seek one for the entity and period if the result requires it. Until then, identify which aggregate remains unresolved.

Use an established reporting boundary and treatment to identify included entities, align their accounting bases and make required adjustments. If amounts remain incompatible, explain why they have to stay separate. Use [MA.4][MA4] for account construction and reconciliation. A valuation, conversion or netting operation needs its own applicable rule.

For a disputed treatment, identify the rule or judgement that determines the operation, the parties and period it covers, and conditions that could change it. Apply a sufficient existing treatment. Establish a missing jurisdiction or reporting basis from the available authority, or obtain a determination if one is still needed.

**When must the funds be ready?** From the event that counts as payment, work back through settlement, the provider’s cutoff and any approval to the steps that require funds. Establish an authorized route and the debtor’s usable balance at each such step, including intervening receipts and obligations ([FIN.2][FIN2]). Count support under §4.3. When money moves between members, deduct it from the sender’s usable funds when the sender loses access. Include it for the recipient when the recipient can use it. Account for the interval between those events, including any separate credit that bridges the gap (FDM.5:4.3). For a risk question, retain shared exposures and dependencies relevant to the scenarios. A group’s exposure and a member’s payment capacity can differ.

Establish that the report and the applicable restrictions admit an allocation, then test the payment over the allocations they allow. If the total and the account limits conflict, identify the incompatible premises. A separately established limit on the debtor can still decide the payment on its own grounds. If every allocation leaves enough for the same authorized payment route, a lower bound can settle the funding question. To show that the report leaves the sufficiency of funds open, find two permitted allocations with the same report, one sufficient and one short, or show why both exist.

**Can the payer choose the route in time?** Suppose one binding instruction remains. For each allocation consistent with the evidence and terms, find the instructions that would complete the required payment on time, including any permitted split. Group allocations by everything the payer can tell apart at the time of choice. Keep only instructions that work throughout each group. Any instruction issued on that information must work for the entire group. Conversely, a common instruction for each group suffices if the payer can choose it then and the choices for different groups are independent. Even when every allocation has enough funds, a group may have no common instruction (§5.1). For earlier commitments, check that the same preparation supports the choices it must leave open ([Library.Reference §1.4.11](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference1411---strategic-organizational-and-economic-coordination-of-independent-aims)).

For a shared line, include the draws that can consume the same capacity before it is restored, the authority to allocate it and the time at which the allocator learns which account needs funding. Find out who chooses. Reserving enough to serve whichever payee the payer selects can leave a shortfall when each payee is free to call. Test each proposed reservation against every combination and order of calls the terms leave open. At each later decision use the information available to that decision maker and carry forward all earlier commitments. A reservation for any one of several payees must still let the allocator reach whichever payee is selected in time. If that is impossible, seek earlier notice, authority to redirect funds or additional capacity. Check whether a proposed change would curtail an existing right. For several parties or successive decisions, [FIN.9 §4.3](../management-dpf-suite/fin/22-fin-9---compare-capital-investments-and-allocations.md#fin943---align-service-lives-and-preserve-later-choices) shows how to try their responses together.

For a service target expressed as a probability, use its population and criterion. Count success under a plan the participants can carry out, including what they will know when choosing. A sufficient lower bound on timely service can settle that question. To establish that a particular payment occurred use the effective settlement or other evidence for it.

#### FDM.2:4.5 - Return the boundary and its financial meaning

Return the relevant parties and the boundary, aggregate or support conclusion they justify for this question. Identify any missing identity, term, restriction, time or aggregation rule that materially limits use.

Use [SIE.6][SIE] to combine claims once their financial meanings are established. The combined account may retain several claims, a conflict, non-comparability or an unresolved premise. Use FDM.3 to derive conditional support flows and FDM.4 to establish the effect of an actual transfer when the question requires them. An established boundary may suffice on its own.

### FDM.2:5 - Archetypal Grounding

#### FDM.2:5.1 - A founder group and one debtor

Suppose X must pay 100 on day 7. Transfers from X’s account settle immediately. After other receipts and obligations, it has 20 available then. Y holds 150 in its own account. X and Y share a founder.

The founder group includes both entities and their respective balances. X’s identified cash covers 20 of the 100 due. The cash gap is 80. A timely credit facility which X can draw could cover it. To establish inability to pay, the shortfall must persist even after combining the sources X can use together by the deadline. To count Y’s money towards that payment, establish how and when it becomes usable by X.

Suppose an effective arrangement requires Y to transfer 80 to X before day 7. That establishes a support obligation. Timely performance would close the gap. To count the full 80 of support in addition to X’s own 20, establish receipt or another effective means for X to use that support by the due date.

Suppose instead the guarantee can be called only after X fails to pay. Under those terms the creditor may have a further recovery route, but payment under this guarantee would come too late to fund X’s day 7 obligation. X’s other sources may still permit timely payment. Use FDM.3 for the trigger, timing and beneficiary of the guarantee.

If Y has no support commitment but the founder is expected to arrange a voluntary transfer, keep that event in the scenario that assumes it. For a portfolio-risk question, common dependence on that founder or on the same market can justify examining the members together even when no transfer is possible.

**Does the guarantee cover both claims (§4.4)?** A creditor holds two debts of 60 each. Suppose both debtors default and both demands qualify in full. Each debt fits a limit of 80 in isolation. With one shared limit of 80 and no replenishment between demands, at least 40 of the 120 lies outside that cover, even on different demand dates. If the first demand takes 60, only 20 remains for the second. With two independent limits of 80, each dedicated to one debt, all 120 is covered. We can answer that question from the terms without claiming the creditor has been paid.

Suppose instead that one allowance of 60 covers either debt and another 60 covers only the first. Both claims qualify and each must be allocated when called. The creditor can choose which allowance to draw on. Using the flexible allowance for the first debt leaves the second debt uncovered. Using the restricted allowance for the first leaves the full 60 for the second. Now suppose the first debt is called before the second and the agreement requires the creditor to exhaust the flexible allowance first. The same total of 120 leaves 60 uncovered.

**Enough in total, but where?** Now X must send 100 and can use either of two accounts of its own. One contains 100 and the other zero. X must give just one instruction. Each authorized instruction must name one account and send the full amount from it. The payment settles in time if funded. With only a report of the total, X cannot guarantee the payment. Whichever account it names could be empty. A report identifying the funded account before the instruction is due suffices (§4.4). If X can instead instruct the bank to use whichever account holds the 100, that single permitted instruction works in both cases.

#### FDM.2:5.2 - A reporting group and an internal amount

Suppose the reporting practitioner has established the reporting basis and period and determined that P and S are consolidated for that report. Their aligned standalone accounts include P's receivable of 40 from S and S's corresponding payable of 40. The supplied consolidation treatment eliminates that internal pair in the group view.

Keep P’s right to receive 40 and S’s obligation to pay 40 available for a question about S’s payment. Eliminating the internal amount from a consolidated report does not discharge S’s debt. If the reporting boundary is unresolved, use an existing determination or establish it from the applicable basis. Seek a qualified decision when one is required. A common founder alone does not establish the elimination.

If P directs relevant activities only as an agent and has no power of its own over S, its instructions alone cannot justify consolidation under the test in §4.4. Return to the reporting boundary. This question about control leaves the 40 due under the agreement unchanged.


### FDM.2:6 - Bias-Annotation

An investor may track shared founders while a reporting system uses a legal identifier. Test the chosen grouping against the financial consequence the question concerns.

Evidence of past voluntary support can inform an expectation. It does not by itself establish a present obligation or remove the possibility that support will arrive too late.

### FDM.2:7 - Conformance Checklist

Check the following for the stated use of the boundary.

1. The financial question, relevant time and scope of the parties or positions are clear. A conclusion about joint use preserves any common limit and conditions of allocation on which it depends.
2. Group membership follows an identified criterion adequate for that question.
3. Liability, control, support, permission and expected behavior remain distinct where their differences matter.
4. An aggregate retains the necessary time, currency, restrictions and applicable composition rule.
5. A claim of available funding has adequate support for timely usability, and unresolved premises remain visible. For a guarantee covering all permitted draws, one plan must serve every combination the terms allow. For a probability target, test that target under one feasible plan (§4.4). Check any individual guarantees as well.

### FDM.2:8 - Common Anti-Patterns and How to Avoid Them

**Counting other members’ cash as the debtor’s.** Establish how the debtor can use that money through an authorized route in time to pay. If no such route is established, keep the balances separate for this payment (§§4.3–4.4).

**Reading a guarantee as cash in advance.** Use the actual trigger, beneficiary and payment conditions. The guarantee may answer a recovery question while leaving the immediate funding question open.

**Rejecting a useful risk group because its members are separate debtors.** Keep the debtor accounts and model the shared exposure for the risk use that needs it.

### FDM.2:9 - Consequences

Different group views can reveal shared exposure while preserving which party owes an amount and whether support is available in time. A single grouping can suffice for one of those questions.

Maintain several structures when their different uses justify the work, such as a consolidated report and a separate-entity payment account.

### FDM.2:10 - Architectural Rationale

The method begins with the consequence because there is no single group boundary that settles every financial question. It retains underlying positions so that aggregation can be interpreted and revised.

A single reporting tree is adequate when its rule and the receiving use match. The debtor’s own accounts can suffice when they establish the facts needed about that debtor. For payment, check what the debtor can use and which instruction it can issue in time (§4.4). Several connected views become useful when support, exposure and reporting differ. Their connection uses SIE's existing identity and composition methods, with the financial relations supplied here.

### FDM.2:11 - SoTA-Echoing

C.32.MWA explains how several useful structures can coexist. In a financial model, membership by founder, control or support can differ. Use SIE.5–6 when identifying the entities or composing their claims requires further work.

In §§4.1–4.4, select the boundary for the financial question, preserve the member positions and support conditions on which the requested conclusion depends. Identifying the debtor and any support relation can expose a shortfall hidden by the founder-group total. Extend the model when another material relation is needed.

Which positions use the same limit is itself a question about terms. In the [Sustainable Oils guaranty][GUARANTY] §2.7, the cap on aggregate liability is $15 million less amounts the guarantor has paid the borrower in respect of a specified note. A record confined to calls under the guaranty can therefore overstate the cap. Section 2.5 also provides for reinstatement if a payment must be returned. Apply those adjustments only where the terms provide for them (§4.4).

[AASB 10 §§5–20 and B86–B88][AASB10] illustrate the reporting operation. A tally of shares can miss a contractual right to direct the relevant activities. For this control test, power, exposure or rights to variable returns, and the ability to affect those returns through that power must coincide in the investor (§4.4). Consolidated statements on that basis require consistent accounting policies and adjustments eliminating intragroup balances. Apply the provisions that govern the report once its boundary is established. A different reporting basis calls for its own treatment.

Group membership can explain a shared exposure. For support, distinguish what the debtor can expect, what it can claim and what it can use in time (§§4.3–4.4, §5.1). Revisit an affected conclusion when membership, support terms, restrictions, reporting basis or the receiving question changes.

### FDM.2:12 - Relations

FDM.1 supplies positions, FDM.3 their conditional flows and FDM.4 actual changes. FDM.5 uses the relevant participant boundary when examining a service result.

Use SIE.5 for an unresolved identity and SIE.6 to compose claims. Use [FPF C.32.MWA][MWA] for a financial-practice architecture question involving several structures, starting from representative performed work or a prospective case. For a disputed reporting, liability or aggregation rule, obtain the applicable accounting, legal or financial interpretation.

### FDM.2:End
