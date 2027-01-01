## A.4 - Compare a System's Intended Design with Its Operating Conditions

> **Status:** Stable

### A.4:1 - Problem frame

**Use this when** you need to establish whether an independently identified System’s operation matches a design account, or to choose how to establish that. The account may state an intended operating condition, required result or predicted behavior. To choose an acceptance rule, compare the errors the alternatives would allow (§4, step 2). To change what gets measured or reported, check which findings must remain possible (§4.2). Select the account edition and its operative comparison criterion before diagnosing a discrepancy or choosing a change.

The first useful result is a fit, a discrepancy or the missing/incomparable basis. An engineer can obtain that answer without starting an adaptation loop or changing the System or its design.

**Not this pattern when.** Reuse a sufficient direct domain comparison. Use A.1.1 for an unresolved model-applicability question, C.2.1 for episteme identity and edition relations, A.3.4 for an actual change claim, and B.4 when repeated adaptation itself needs coordination. An unchanged theorem being cited is an episteme-use question, not a System design/operation comparison.

### A.4:2 - Problem

| Failure | Practical consequence |
|---|---|
| A design account is treated as the actual System. | Editing the account appears to improve a System whose operation has not changed. |
| An operating result is compared with an unspecified target or under different conditions. | A reported pass or failure cannot guide the receiving decision. |
| A discrepancy automatically triggers design revision. | A still-applicable target may be weakened merely to make the discrepancy disappear. |
| Measurement, its record and target change are conflated. | A new observation is mistaken for a changed subject or a new System. |

### A.4:3 - Forces

| Force | Tension |
|---|---|
| Stable subject, changing accounts | Compare the continuing System with the selected account without deriving System identity from document versions. |
| Intended result and actual facts | Preserve a normative target while learning what is happening; a descriptive prediction can raise a different revision question. |
| Comparable evidence and effort | Obtain the facts needed by the criterion while reusing an adequate comparison or observation. |
| Diagnosis and authority | Discover a discrepancy without presuming which participant may change the subject, account or receiving use. |

### A.4:4 - Solution - One Bounded Comparison

1. **Select the subject, account and use.** Follow the intended use back to the equipment or service that supplies it. Identify that System and what you must compare with its operation. Identify the design target and any applicable rule. Distinguish them from a prediction about how the System would work. The same observation can bear on both. To establish what someone actually relied on, look at the decision they made and the evidence they used. Check the agreement or the design record for the edition applicable to that installation and period. For a proposed alternative, identify it as such. State what someone needs to establish or decide from the comparison. Keep the System's identity under its own rule and the account's identity under C.2.1. Which claim in the account could this comparison settle? If two accounts are in question, [compare each with the same operation where their conditions allow](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a451---one-continuing-pump-two-selected-design-accounts).

   **Does the test describe the use?** In [acceptance test-driven development](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd) the design of the System's behavior at its boundary takes the form of a test programme. At entry into service use the applicable programme to assess the available evidence. Does it establish the response under the stated conditions? Where a fresh test is due or needed to settle the question, reproduce those conditions, observe the behavior and compare it with the expected result. [Which commitments already apply](../06-cluster-a-iv-a---signature-stack-boundary-discipline/03-a-6-b-boundary-norm-square.md#a6b53--quadrant-d-deontics--commitments)? Whether the programme adequately describes the use remains a hypothesis.

   Trace what the part supplies to where it is used in the enclosing System. Identify the intended or predicted outcome there. Who relies on it, and what else does it depend on? For a prediction of success on every occasion, recover the range of uses it covers. Look for a case in that range where the part passes its test and the outcome fails. A possible failure under all the stated assumptions refutes the implication. To establish it, rule out such a failure throughout that range. To check how the whole actually worked, use evidence from its operation. If the local test passes and the result still fails, compare the operating conditions and check what the part delivered during that run. Follow the delivery to the point of use, looking for diversion, delay or modification. If the part supplied the specified contribution and all the stated assumptions held in the failed run, revise any claim that together they guarantee success. If you need to tell two explanations apart, look within their common range for conditions under which they predict distinguishable outcomes. Allow for uncertainty and use observations from those conditions, if available. For a predicted success rate, compare rates across the specified population and period (step 2). If the whole succeeds despite a local failure, find what supplied the result before attributing it to the System. An obligation can still be unmet ([§5.1](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a451---one-continuing-pump-two-selected-design-accounts)).
2. **Recover the operative criterion.** State the target or expected behavior, relevant conditions, any units and tolerances required by the comparison, and the rule for comparing the account claim with actual facts. Where you must choose an acceptance rule, check how well it limits false acceptance and what false rejections it would cost. Establish the force of the account claim.

   **Which observations should lead to acceptance?** When you can choose a binary rule, distinguish the range of actual values that qualify from the readings on which you will accept an item. With a justified joint distribution of actual values and readings, divide the possibilities by both boundaries. Find the probability of each of two regions. One contains nonconforming items accepted on their readings. The other contains conforming items rejected on theirs. Sum the probabilities of the cases in each region for a finite list. For a joint density, integrate it over the region. With the distribution fixed, moving a group of readings from acceptance to rejection removes the former error on that group and introduces the latter there. Use the two probabilities for that group to calculate the change in the overall risks. Check which risks the agreement limits. For a limit on the fraction of accepted items that fail to conform, divide the first region’s probability by the probability of acceptance under that rule when it is positive. With no acceptances that fraction is undefined. Apply each limit to the quantity it governs. Where the trade-off is open, follow the consequences of each error for the parties affected and find out which risks they would accept. Compare the expected costs of the errors under the rules still in contention. If costs vary by case, weight each case by its own cost before adding.

   For a decision on one measured item, use the probabilities conditional on its result. When only the expected cost of the two errors matters and correct decisions carry no cost, take the action with the smaller conditional expected cost. Minimising that cost separately for each reading minimises total expected cost when each choice is free and the distribution is fixed. The total is the average of these conditional costs. A prescribed common limit or a change in how items are submitted can require [comparing whole rules](35-a-3-3-pi---retain-the-information-needed-for-prediction.md#a33pi421---will-the-forecast-survive-a-change-in-how-we-respond). A nonempty range of compatible values can support a guarantee if all qualify. It gives no probabilities for the two errors.

   | Account claim | What the comparison can establish |
   |---|---|
   | Normative target | Whether the actual operation meets that target under the rule. A miss does not by itself make the target inapplicable. |
   | Descriptive prediction | Agreement or discrepancy between predicted and actual behavior under the prediction's conditions. Model revision remains a separate decision. |
   | Applicability condition | Whether the named condition is met. Use A.1.1 when the question is the model's applicability to this subject/use; do not substitute target conformance for that judgment. |

3. **Obtain or reuse comparable facts.** Recover the actual operating conditions and results required by the criterion. Check their temporal reference, units, tolerance, relevant configuration and measurement uncertainty when it affects the selected decision rule. If the design and observation concern different conditions, use an already justified translation only within its limits. Otherwise name the missing basis. Use C.27 when temporal adequacy is itself unresolved. If you need to preserve earlier comparisons when changing how you observe the System, see §4.2.
4. **Perform the comparison and return its boundary.** State what meets the criterion, the discrepancy, or the missing or incomparable premise. Qualify the result to the named System, account claim, conditions and use. When a rule withholds acceptance because the evidence is too uncertain, distinguish that outcome from an established physical failure. A partial comparison can leave other claims in the account unexamined.
5. **Separate any response decision.** Keeping the present use, qualifying reliance, changing the System and revising the account are different decisions. A [response time can meet the target and contradict the prediction](../09-part-c---kernel-extension-specifications/84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices). Use the grounds and authority for the decision at hand. B.4 coordinates repeated adaptation. Changing the target leaves the comparison with the original target intact. Stop at the comparison when it answers the working question.

#### A.4:4.1 - Observation, change and continuity

An observation may involve dated measurement Work. Recover that Work under A.13 and A.15.1 only when the receiving claim needs the occurrence; identify the result and its relied-on evidence under their own patterns. A new record does not establish a target change. A.3.4 governs any actual before/during/after change claim, and A.12 distinguishes actual acting and changed participants when internal action is asserted.

Changed account claim content identifies a different C.2.1 episteme. An obtaining edition relation is a further claim with its own conditions, including any actual branching. Neither an account edit nor overlapping operation and design work decides the System's continuity. Practices may define design and operating regimes where useful.

#### A.4:4.2 - Which departures from the design could a replacement instrument miss?

**Which departures could matter?** From the comparison in §4, identify the behaviour to check, the operating conditions and when it matters. Which of those occasions could go unrecorded? Include them when reconstructing the runs that could have produced the record (A.3.4 §4.1.1). For a limit that applies throughout a period, try to fit a violation between readings. What about the System or the instrument would rule it out?

**What could you establish from each record?** Suppose the old and proposed instruments observe the same range of possible runs without affecting how the System operates. Keep the comparison criterion and the deadline for a finding fixed. Use the following test for conclusions that must hold in every case consistent with the evidence. If the decision rule permits a risk of error, assess that risk under the proposed arrangement (§4, step 2).

1. Take one possible run. What could each instrument report by the deadline? Include runs in which nothing arrives. If the recipient cannot tell a missing report from an occasion when none was due, keep both possibilities. Include the other information the recipient would have by then under each arrangement. Keep every pair of old and new records possible for that run. Repeat for the other runs.
2. Take each record **on its own**. Which runs could give it? If none fit, check the report and your assumptions. Can you establish that the operating conditions for this comparison held (§4 step 2)? If so, apply the comparison criterion to the System’s behaviour in each compatible run. You can establish conformance if the behaviour matches the target or prediction in every such run. You can establish a discrepancy if it matches in none. If both outcomes remain possible, the question stays open.
3. Take a pair in which the old record established conformance or a discrepancy. Could the same **new** record come from a run outside the required conditions? Could it come from one with the opposite outcome? Either run exposes a loss, even if its own old record was inconclusive. If you can rule out both for every pair, every earlier finding of conformance or discrepancy survives. To repair a loss, find what would distinguish the conflicting runs in time (C.29.1 §4.4).

**Could the change affect operation too?** If a controller acts on the readings, check whether it would issue the same commands. Where it would act differently, derive the possible runs under each rule of action (A.3.3 §4.4.1) before judging performance.

**Who detected the discrepancy?** In an actual run, follow the observation through the first assessment and any corrections. Who first identified the discrepancy? Who received that finding in time to act (C.44 §4.6)? If the equipment received several commands, trace which took effect (A.3.4.P §4.4.1).

**Which limits would expose a loss?** Return to the comparison of records for the same runs. Here both records independently establish the required operating conditions. Suppose a developer needs to retain the ability to check whether a quantity meets a minimum that may change later. For each record, find the lowest and highest values the quantity could actually take among the runs that fit. The following test assumes both extremes are attained. When the quantity must meet the limit at each of several checks, first find the minimum *within each run*, then compare those minima across runs. The best reading at each check may come from a different run (§5.3).

* Any limit up to and including the lowest value is met in every possible run. If the new record admits a lower value, set the limit at the old minimum. The new record leaves open whether the System met it.
* Any limit above the highest value is missed in every possible run. If the new record admits a higher value, set the limit at the new maximum. The old record established a discrepancy. The new one allows the quantity to reach the limit.

To preserve both kinds of finding for **every** lower limit, the interval between the new extremes must therefore fit inside the old interval for each pair. This is sufficient too. If every value in the old interval met a limit, every value in the new one meets it. The same argument holds when all values fall short. For one specified limit, compare the findings for that limit alone. If you have only conservative estimates of the extremes, a wider interval may reflect the estimates alone.

If the possible values have finite bounds but an extreme need not occur, which comparisons change at equality? Every value is at least the greatest lower bound. For a minimum set at the least upper bound, every value falls short exactly when that bound cannot occur. Thus for inclusive minima retain both bounds and whether the upper one can occur. Even with the same bounds, a replacement that admits a previously excluded upper endpoint can lose a finding of failure. For inclusive maxima reverse the inequalities and track whether the lower bound can occur. [Which upper limits might a later engineer use](../../dpfs/engineering-dpf-suite/syse/40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work)?

**How much of the record must we keep?** Suppose the only change is to shorten the final record. The records under comparison establish the same operating conditions. The reviewer knows how to read the summary and will have no other evidence about the run. For each criterion the reviewer may apply to those same runs, ask whether the record shows conformance, shows a discrepancy or leaves both possible. [Group records by their answers to all the permitted questions](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer). One distinct report per group suffices. All the records in the group support the same definite findings and leave the same questions open. Merging groups would destroy a finding. Where two answers differ, one record settles the question and the other admits a run with the opposite outcome. Two records can therefore share a report even when they would give different findings on a question outside the agreed scope.

Suppose you have exact values at every required check. For one fixed minimum, a single bit can report whether all values reached it. If only one answer is possible, even that distinction is unnecessary. To answer for any minimum chosen later, keep the lowest value in the run. A limit set at the larger of two different minima tells them apart. Under the uncertainty assumptions above, keep the two attained extremes of the possible minima. A difference in either changes the finding for some limit. If a decision is due during the run, repeat the reasoning for what can be known and must be reported **by then** ([§5.3](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a453---example-of-replacing-two-pump-readings-with-one-number)).

##### A.4:4.2.1 - Which combinations of functions must we still be able to check?

Suppose the next engineer can ask whether any chosen set of functions was available together at a particular time. For each possible run, list all the functions available at once at that time. This test assumes one such set per run. The answer for that run is yes exactly when the set includes every function the engineer asked about. If the decision concerns what someone could configure next, first establish who can choose the configuration and by when (A.2.3 §4.1.1). Under those rules apply §4.2 to what the new configuration would have to provide.

As in §4.2, compare every pair of old and new records that could come from the same run. Suppose both records establish the required operating conditions. For each record, list the possible sets of available functions over all the runs that fit that record. Assume each list is finite. Two sets can each contain a function that the other lacks. To compare these sets, use the partial order by inclusion (C.29.PO §4.2). What takes the place of the lowest and highest values in §4.2?

* **To preserve every finding of conformance**, find the functions common to all sets on the old list. Each must remain common to all sets on the new list. A record establishes conformance exactly when every function under consideration is common to all its sets. If one function drops out of that intersection, ask about that function alone to expose the loss.
* **To preserve every finding of a discrepancy**, take each maximal set on the new list, one that no other set on that list strictly includes. Does some set on the old list contain it? If none does, ask whether that whole combination was available. The old record ruled it out and the new one leaves it possible. Every set on the finite new list is contained in some maximal set on that list. So if each maximal set passes this test, every combination possible under the new record was possible under the old one.

Checking each function separately preserves the answers for combinations only when those separate answers determine which combinations could occur. Try to add a jointly available set while keeping every separate answer fixed. If it permits a previously excluded combination, the separate checks would miss that loss ([§5.4](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a454---what-can-the-device-do-at-once)).

**What to keep for later comparisons.** The common functions and the maximal sets suffice for these comparisons. If every function in the chosen set is common to all possible runs, all were available together. If no maximal set contains them all, they could not all have been available at that time. In the remaining cases the record leaves the answer open. Why must a summary of the final record retain this much information? Asking for one function at a time recovers all the common ones. Ask about all combinations. Among those the record still allows, keep each one with no strictly larger possible combination containing it. These are exactly the maximal sets. If the engineer can ask about only some combinations, [compare the findings on those combinations](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a442---which-departures-from-the-design-could-a-replacement-instrument-miss) before deciding what to keep.

When several systems share the work, [test the proposed replacement](../06-cluster-a-iv-a---signature-stack-boundary-discipline/01-a-6---signature-stack-classify-and-place-boundary-claims.md#a6471---which-sources-of-evidence-can-change-independently). Which sources may change their reports independently? Under the [conditions in A.6.RO §4.3](../06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro43---which-source-must-preserve-each-distinction), find who can preserve each required distinction through every change. If those conditions fail, including when we cannot identify what came from each source in time, [compare what reaches us from all of them](../06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same).

### A.4:5 - Archetypal Grounding

#### A.4:5.1 - One continuing pump, two selected design accounts

In this constructed case, `Pump37` operates under condition set C. A justified domain comparison uses exact flow values in L/min under those matched conditions. The available observation is 105. Account D1 requires at least 100; account D2 requires at least 110.

| Selected basis | Comparison | Bounded result |
|---|---|---|
| D1, C, minimum 100 L/min | 105 ≥ 100 | This flow requirement is met. |
| D2, C, minimum 110 L/min | 105 < 110 | Flow misses this requirement by 5 L/min. |
| D2 under C, observation under C′, with no justified translation | The comparison premise is missing. | Unresolved comparison, not a failed pump or a false design. |

Selecting D2 changes the comparison basis; it does not physically change Pump37. Editing D1 into D2 changes the account's claim content. Its historical edition relation, if claimed, must independently obtain. The discrepancy against D2 may justify a later response question, but supplies neither change authority nor a requirement to revise the design.

**What does the flow test tell us about cooling?** Under D1 the design team expects a circuit with this pump to hold a machine below its temperature limit at full load. The pump meets the flow minimum throughout the trial. The machine overheats. The load, inlet temperature and other stated conditions all match. Tracing the coolant, the team finds that some bypasses the machine. Flow at the pump did not establish delivery to the machine. The team uses the machine’s heat balance to predict its temperature from the flow through it. To test the explanation, keep load and inlet temperature fixed. Compare two predictions, one using pump flow as though it all reached the machine, the other using only the flow through the machine. Within the supported range, look for a bypass setting where the difference would exceed the uncertainty of the comparison. For an authorised trial under those conditions, measure both flows and the temperature. Compare the observed temperature with both predictions, allowing for the uncertainty. It may fit both or neither. Return to [step 1](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a44---solution---one-bounded-comparison).

**How much uncertainty can we accept?** Now replace the exact observation with an estimate of `105 L/min`. Its justified coverage interval is `97–113 L/min`, and the specified minimum flow remains `100 L/min`. Simple acceptance accepts the point value. A selected rule requiring the entire interval to satisfy the minimum withholds acceptance because `97 < 100`. Both use the same observation. Check what coverage the interval promises. A coverage interval can leave possible values outside it (§9), so treating it as a list of everything the flow could be would overstate the evidence. The second result does not establish that the pump delivers less than 100. This is why step 4 distinguishes an evidential limit from an established discrepancy, and step 5 leaves any response to its own authority.

To choose between the two rules, suppose only one range of readings would change from acceptance to rejection. In a model of 1,000 comparable submissions, expect one deficient pump and nine conforming pumps in that range. Tightening the rule would prevent one false acceptance at the price of nine more false rejections on average. If both rules meet the agreed risk limits and only the two error costs matter, each fixed per error, tightening saves money exactly when a false acceptance costs more than nine times a false rejection (§4, step 2).

#### A.4:5.2 - Distinguish the actual event and its next use

| Working situation | Correct exit |
|---|---|
| A pump circulates coolant while its CAD account is edited. | Compare the observed circulation of the continuing pump with the selected design claim. Check whether the edit changes that claim, its expression or both. If the question attributes the circulation to dated Work, establish that occurrence, its performer and its relation to the circulation. |
| An author cites an unchanged theorem. | Use the direct episteme-use rule for the citation; the cited theorem remains unchanged. |
| An unused pump weathers. | A.3.4 can qualify the actual material change without invented Work. If later design conformance matters, compare the resulting condition with the selected criterion. |
| A sensor measurement produces a new observation record. | Use the observation as warranted input to the comparison. Measurement and result do not by themselves establish target change. |
| A pump's internal control System performs maintenance. | A.12 distinguishes acting and changed participants. The System's identity rule can preserve the same pump; compare its relevant resulting facts if the intended use requires it. |

#### A.4:5.3 - Example of replacing two pump readings with one number

Suppose a pump must deliver at least 100 L/min at each of two scheduled checks. A meter measures both flows exactly. After the second check a recorder sends the pair to a reviewer, who has no other evidence of the flows. Could a replacement send just the mean?

At first, each flow can only be 90 or 110 L/min and every pair is possible. A mean of 100 L/min tells us that one reading was 90 and one was 110. Either check could have shown 110, but those two high readings cannot belong to the same run with this mean. We know the pump fell short even though we cannot say when. Means of 90 and 110 identify both readings. We can recover the lower of the two readings in every case, so we can still check any required minimum.

Now suppose the pump can also deliver 100 L/min and all nine pairs are possible. A mean of 100 could also come from two readings of 100. The lower of the two flows could be 90 or 100 L/min. For a required minimum of 105 we can still establish a discrepancy from this mean. For 100 we have lost both kinds of finding. The old pair (90, 110) established a discrepancy and (100, 100) established conformance.

**What should the pump recorder send?** For the original flow test send one bit saying whether both readings reached 100 L/min. To let the next engineer set any minimum, send the smaller reading (§4.2).

**Back to your comparison.** Which other limits or tests might someone have to apply to the same run? For each comparison, what must the recipient learn from the record and by when? Even a full report can arrive too late if a low reading at the first check calls for immediate action.

#### A.4:5.4 - What can the device do at once?

An old record leaves two possibilities for a device. Either A alone or B alone was available. A new record allows those same two possibilities and one more in which A and B were available together. Either record leaves open whether A was available. The same goes for B. The old record established that the two could not have been available together at the time in question. The new one leaves that question open. The old maximal sets were {A} and {B}. The new list has one maximal set, {A, B}. Neither record establishes any common function ([§4.2.1](38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a4421---which-combinations-of-functions-must-we-still-be-able-to-check)).

Suppose the replacement keeps a separate indication for each function. Each indication tells us whether the function was certainly available, possibly available or certainly absent. Both say “possibly available” for either record. That suffices for a purchaser who will ask only about one function at a time. To retain the simultaneous test too, try also reporting whether A and B could have been available together. With just these two functions that covers the remaining nonempty combination. If separate suppliers prepare the indications, who can establish that last fact by the deadline? [Check the combinations of reports they might send](../06-cluster-a-iv-a---signature-stack-boundary-discipline/11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same).

### A.4:6 - Conformance Checklist

| ID | Requirement | Purpose |
|---|---|---|
| **CC-A.4.1** | Identify the System, selected account edition, account claim and receiving use. | Fix the comparison's subject and basis. |
| **CC-A.4.2** | Distinguish normative target, descriptive prediction and applicability condition; recover the comparison rule. | Prevent a failed target test from silently becoming an applicability or revision decision. |
| **CC-A.4.3** | Use comparable actual facts with the required conditions, temporal reference, units and tolerances, or state the missing premise. | Give fit and discrepancy their warranted scope. |
| **CC-A.4.4** | Return the bounded comparison before any separately selected adaptation. | Preserve a useful answer without compulsory change. |
| **CC-A.4.5** | Keep account identity/edition, actual Work, target change, System continuity and response authority under their direct rules. | Allow overlapping activity and branching accounts. |

### A.4:7 - Consequences

The practitioner can distinguish a changed System, changed knowledge of its operation and a changed design criterion. An observed discrepancy can challenge a prediction even when the System meets its target. When changing the report, the practitioner can work out which distinctions the recipient will need to check that target or a range of future targets (§4.2). A missing comparison basis instead identifies what to recover. Reusing adequate facts and stopping at a sufficient answer keeps a simple comparison small.

The comparison costs the recovery of its account, criterion and relevant actual facts. It cannot supply missing domain law, resolve every uncertainty or decide who may alter a target. When repeated adaptation is warranted, B.4 consumes the result with the independently selected response and continuity rules.

### A.4:8 - Rationale

The difference between intended design and actual operation is a relation between an account claim and facts about its subject. A pump may operate while engineers edit its description; an observation may change knowledge while the pump remains unchanged.

Selecting the criterion first makes the distinction useful. The same observed flow can meet one requirement and miss another, and unmatched conditions can leave both conclusions unsupported. Keeping the response separate preserves an applicable target and permits a justified decision to retain the current arrangement, qualify its use or investigate further.

Repeated adaptation remains available through B.4 when the work needs it. Apply the subject-specific continuity rule and the account’s actual edition relations.

### A.4:9 - SoTA-Echoing

**Practice question.** How can an operating observation answer a design question while keeping the original criterion or prediction clear, matching the operating conditions and leaving any change for a separate decision?

**Which comparison can settle the question of use?** The NASA *Systems Engineering Handbook*, Rev. 2, NASA/SP-2016-6105, [§2.4](https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/) distinguishes verification against specified requirements from validation in the intended environment. Retain the two questions. Knowing which comparison a test passed still leaves open what that pass predicts for the enclosing System. Adapt the approach in A. Levenchuk, *Systems Engineering*, R8, chs. 3 and 8. In §4, step 1, link the tests across scales from the start. Follow the part’s contribution to its use in the whole. Could the whole still fail within the stated range even with that contribution and all other assumptions satisfied? One such possibility defeats the guarantee. Evidence from operation can establish what actually happened and expose a mistaken expectation even when the supplier has met every commitment.

For a quantitative requirement near a measurement limit, the competing answers are simple acceptance and guarded acceptance. [JCGM 106:2012, §§8.2–8.3](https://www.bipm.org/en/doi/10.59161/jcgm106-2012) supplies both: simple acceptance compares the measured value directly with the tolerance; guarded acceptance narrows the acceptance region to reduce false acceptance. The former is a suitable choice when the parties accept its risk and the measurement uncertainty is adequate for their purpose. The latter can cost more false rejections. Neither changes the specified tolerance itself.

[JCGM 106:2012 §§9.3–9.4](https://www.bipm.org/en/doi/10.59161/jcgm106-2012) distinguishes the risk for a particular measured item from the two joint probabilities for an item drawn from the process. Apply §4 steps 2–4. Follow the governing decision rule and recover its uncertainty basis. If the parties can choose, compare the protection each rule affords with the required protection and cost of false rejections. The availability of an uncertainty estimate alone does not settle the choice.

**When should we look again?** [Waymo, *Safe to Deploy* (2025)](https://waymo.com/blog/2025/06/safe-to-deploy/) describes comparing predictions made before deployment with performance observed afterwards. Adopt this return to the prediction in §4, steps 1–4. A change of operating conditions calls for checking comparability before counting an observation against the prediction. The account describes one company's practice. Our test of the inference across scales in §5.1 is a separate construction.

Reopen the chosen rule if the uncertainty or condition-translation basis changes, or the receiving use changes the tolerated decision risk. If the selected account instead contains a descriptive prediction, return to step 2 and recover its prediction-comparison rule; a conformity-assessment source does not authorize recalibrating the prediction or revising a requirement.

[Cimatti et al., *Exploiting Assumptions for Effective Monitoring of Real-Time Properties under Partial Observability*, Definition 1 and Lemma 2](https://arxiv.org/pdf/2409.05456#page=9) show how to judge a requirement from incomplete observations. The evidence can establish that the requirement holds or that it fails, leave both possibilities open, or conflict with the assumptions. More precise observations can settle an open question. [Deshmukh et al., *Robust Online Monitoring of Signal Temporal Logic*, Definitions 3–4](https://arxiv.org/pdf/1506.08234#page=4) bound how strongly a property holds across completions of a partial signal. Section 4.2 compares two ways of observing the same operation. Even when neither record determines the other, comparing attainable extremes can settle which conclusions about a lower limit survive. A measurement coverage interval can exclude possible values. Using its endpoints as attainable extremes would change the claim.

### A.4:End
