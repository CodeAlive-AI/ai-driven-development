## A.4 - Compare a System's Intended Design with Its Operating Conditions

> **Status:** Stable

### A.4:1 - Problem frame

**Use this when** a decision depends on whether an independently identified System's operation matches a selected design account, and that comparison is unresolved. The account may state an intended operating condition, required result or predicted behavior. Select the account edition and its operative comparison criterion before diagnosing a discrepancy or choosing a change.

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

1. **Select the subject, account and use.** Identify the System, the design account edition and the decision this comparison must inform. Keep the System's identity under its own rule and the account's identity under C.2.1. Choose the relevant account claim rather than treating the entire design as one test.
2. **Recover the operative criterion.** State the target or expected behavior, relevant conditions, any units and tolerances required by the comparison, and the rule for comparing the account claim with actual facts. Identify what force the account claim has:

   | Account claim | What the comparison can establish |
   |---|---|
   | Normative target, such as a required minimum flow | Whether the actual operation meets that target under the rule. A miss does not by itself make the target inapplicable. |
   | Descriptive prediction | Agreement or discrepancy between predicted and actual behavior under the prediction's conditions. Model revision remains a separate decision. |
   | Applicability condition | Whether the named condition is met. Use A.1.1 when the question is the model's applicability to this subject/use; do not substitute target conformance for that judgment. |

3. **Obtain or reuse comparable facts.** Recover the actual operating conditions and results required by the criterion. Check their temporal reference, units, tolerance, relevant configuration and measurement uncertainty when it affects the selected decision rule. If the design and observation concern different conditions, use an already justified translation only within its limits. Otherwise name the missing basis. Use C.27 when temporal adequacy is itself unresolved. If you need to preserve earlier comparisons when changing how you observe the System, see §4.2.
4. **Perform the comparison and return its boundary.** State what meets the criterion, the discrepancy, or the missing or incomparable premise. Qualify the result to the named System, account claim, conditions and use. When a rule withholds acceptance because the evidence is too uncertain, distinguish that outcome from an established physical failure. A partial comparison can leave other requirements unexamined.
5. **Separate any response decision.** Keeping the present use, qualifying reliance, changing the System and revising the account are different possible next decisions. Use their own authority and subject methods when needed; B.4 coordinates repeated adaptation. Do not replace the selected target with an easier one and report that as improved conformance. Stop at the comparison when it answers the working question.

#### A.4:4.1 - Observation, change and continuity

An observation may involve dated measurement Work. Recover that Work under A.13 and A.15.1 only when the receiving claim needs the occurrence; identify the result and its relied-on evidence under their own patterns. A new record does not establish a target change. A.3.4 governs any actual before/during/after change claim, and A.12 distinguishes actual acting and changed participants when internal action is asserted.

Changed account claim content identifies a different C.2.1 episteme. An obtaining edition relation is a further claim with its own conditions, including any actual branching. Neither an account edit nor overlapping operation and design work decides the System's continuity. Practices may define design and operating regimes where useful.

#### A.4:4.2 - Which departures from the design could a replacement instrument miss?

**Start with the requirement.** Identify the operating conditions and times at which the System must meet the requirement. Which of those occasions could go unrecorded? Include them when reconstructing the runs that could have produced the record (A.3.4 §4.1.1). For a requirement that must hold throughout a period, try to fit a violation between readings. What about the System or the instrument would rule it out?

**What could you establish from each record?** Suppose the old and proposed instruments observe the same range of possible runs without affecting how the System operates. Keep the requirement and the deadline for a finding fixed. Use the following test for conclusions that must hold in every case consistent with the evidence. If the decision rule permits a risk of error, assess that risk under the proposed arrangement (§9).

1. Take one possible run. What could each instrument report by the deadline? Include runs in which nothing arrives. If the recipient cannot tell a missing report from an occasion when none was due, keep both possibilities. Include the other information the recipient would have by then under each arrangement. Keep every pair of old and new records possible for that run. Repeat for the other runs.
2. Take each record **on its own**. Which runs could give it? If none fit, check the report and your assumptions. Can you establish that the operating conditions for this comparison held (§4 step 2)? If so, you can establish conformance when every run that fits meets the requirement and a discrepancy when every such run violates it. If both outcomes remain possible, the question stays open.
3. Take a pair in which the old record established conformance or a discrepancy. Could the same **new** record come from a run outside the required conditions? Could it come from one with the opposite outcome? Either run exposes a loss, even if its own old record was inconclusive. If you can rule out both for every pair, every earlier finding of conformance or discrepancy survives. To repair a loss, find what would distinguish the conflicting runs in time (C.29.1 §4.4).

**Could the change affect operation too?** If a controller acts on the readings, check whether it would issue the same commands. Where it would act differently, derive the possible runs under each rule of action (A.3.3 §4.4.1) before judging performance.

**Who detected the discrepancy?** In an actual run, follow the observation through the first assessment and any corrections. Who first identified the discrepancy? Who received that finding in time to act (C.44 §4.6)? If the equipment received several commands, trace which took effect (A.3.4.P §4.4.1).

**Which limits would expose a loss?** Return to the comparison of records for the same runs. Here both records independently establish the required operating conditions. Suppose a developer needs to retain the ability to check whether a quantity meets a minimum that may change later. For each record, find the lowest and highest values the quantity could actually take among the runs that fit. The following test assumes both extremes are attained. When the quantity must meet the limit at each of several checks, first find the minimum *within each run*, then compare those minima across runs. The best reading at each check may come from a different run (§5.3).

* Any limit up to and including the lowest value is met in every possible run. If the new record admits a lower value, set the limit at the old minimum. The new record leaves open whether the System met it.
* Any limit above the highest value is missed in every possible run. If the new record admits a higher value, set the limit at the new maximum. The old record established a discrepancy. The new one allows the quantity to reach the limit.

To preserve both kinds of finding for **every** lower limit, the interval between the new extremes must therefore fit inside the old interval for each pair. This is sufficient too. If every value in the old interval met a limit, every value in the new one meets it. The same argument holds when all values fall short. For one specified limit, use the test for that requirement alone. If you have only conservative estimates of the extremes, a wider interval may reflect the estimates alone.

##### A.4:4.2.1 - Which combinations of functions must we still be able to check?

Suppose the next engineer can require any set of functions to be available together at a particular time. For each possible run, list all the functions available at once at that time. This test assumes one such set per run. The System meets a requirement exactly when that set includes every required function. If the decision concerns what someone could configure next, first establish who can choose the configuration and by when (A.2.3 §4.1.1). Apply §4.2 to that requirement under those rules.

As in §4.2, compare every pair of old and new records that could come from the same run. Suppose both records establish the required operating conditions. For each record, list the possible sets of available functions over all the runs that fit that record. Assume each list is finite. Two sets can each contain a function that the other lacks. To compare these sets, use the partial order by inclusion (C.29.PO §4.2). What takes the place of the lowest and highest values in §4.2?

* **To preserve every finding of conformance**, find the functions common to all sets on the old list. Each must remain common to all sets on the new list. A record establishes conformance exactly when every required function is common to all its sets. If one function drops out of that intersection, a requirement for just that function exposes the loss.
* **To preserve every finding of a discrepancy**, take each maximal set on the new list, one that no other set on that list strictly includes. Does some set on the old list contain it? If none does, require that whole combination. The old record ruled it out and the new one leaves it possible. Every set on the finite new list is contained in some maximal set on that list. So if each maximal set passes this test, every combination possible under the new record was possible under the old one.

**Example of losing a finding about a combination.** An old record leaves two possibilities for a device. Either A alone or B alone was available. A new record allows those same two possibilities and one more in which A and B were available together. Either record leaves open whether A was available. The same goes for B. The old record established that the device fell short of a requirement for both at once. The new one leaves that question open.

**What to keep for later comparisons.** The common functions and the maximal sets suffice for these requirements. If all the required functions are common, the System met the requirement. If no maximal set contains all of them, it fell short. In the remaining cases the record leaves the answer open. To decide what several reporting systems must preserve between them, use A.6 §4.7.1.

### A.4:5 - Archetypal Grounding

#### A.4:5.1 - One continuing pump, two selected design accounts

In this constructed case, `Pump37` operates under condition set C. A justified domain comparison uses exact flow values in L/min under those matched conditions. The available observation is 105. Account D1 requires at least 100; account D2 requires at least 110.

| Selected basis | Comparison | Bounded result |
|---|---|---|
| D1, C, minimum 100 L/min | 105 ≥ 100 | This flow requirement is met. |
| D2, C, minimum 110 L/min | 105 < 110 | Flow misses this requirement by 5 L/min. |
| D2 under C, observation under C′, with no justified translation | The comparison premise is missing. | Unresolved comparison, not a failed pump or a false design. |

Selecting D2 changes the comparison basis; it does not physically change Pump37. Editing D1 into D2 changes the account's claim content. Its historical edition relation, if claimed, must independently obtain. The discrepancy against D2 may justify a later response question, but supplies neither change authority nor a requirement to revise the design.

#### A.4:5.2 - Distinguish the actual event and its next use

| Working situation | Correct exit |
|---|---|
| A pump circulates coolant while its CAD account is edited. | Compare the observed circulation of the continuing pump with the selected design claim. The CAD edit changes the account. If the question attributes the circulation to dated Work, establish that occurrence and its performer. |
| An author cites an unchanged theorem. | Use the direct episteme-use rule for the citation; the cited theorem remains unchanged. |
| An unused pump weathers. | A.3.4 can qualify the actual material change without invented Work. If later design conformance matters, compare the resulting condition with the selected criterion. |
| A sensor measurement produces a new observation record. | Use the observation as warranted input to the comparison. Measurement and result do not by themselves establish target change. |
| A pump's internal control System performs maintenance. | A.12 distinguishes acting and changed participants. The System's identity rule can preserve the same pump; compare its relevant resulting facts if the intended use requires it. |

#### A.4:5.3 - Example of replacing two pump readings with one number

Suppose a pump must deliver at least 100 L/min at each of two scheduled checks. A meter measures both flows exactly. After the second check a recorder sends the pair to a reviewer, who has no other evidence of the flows. Could a replacement send just the mean?

At first, each flow can only be 90 or 110 L/min and every pair is possible. A mean of 100 L/min tells us that one reading was 90 and one was 110. Either check could have shown 110, but those two high readings cannot belong to the same run with this mean. We know the pump fell short even though we cannot say when. Means of 90 and 110 identify both readings. We can recover the lower of the two readings in every case, so we can still check any required minimum.

Now suppose the pump can also deliver 100 L/min and all nine pairs are possible. A mean of 100 could also come from two readings of 100. The lower of the two flows could be 90 or 100 L/min. For a required minimum of 105 we can still establish a discrepancy from this mean. For 100 we have lost both kinds of finding. The old pair (90, 110) established a discrepancy and (100, 100) established conformance.

**How much detail must the recorder keep?** For the original requirement, one bit can tell the reviewer whether both readings reached 100 L/min. If the next engineer may set any minimum, report the smaller reading. Two different minima must give different reports because setting the limit at the larger minimum separates the two answers.

**Back to your comparison.** Which changes of requirement must your record accommodate? When must the recipient be able to use it? Even a full report can arrive too late if a low reading at the first check calls for immediate action.

### A.4:6 - Conformance Checklist

| ID | Requirement | Purpose |
|---|---|---|
| **CC-A.4.1** | Identify the System, selected account edition, account claim and receiving use. | Fix the comparison's subject and basis. |
| **CC-A.4.2** | Distinguish normative target, descriptive prediction and applicability condition; recover the comparison rule. | Prevent a failed target test from silently becoming an applicability or revision decision. |
| **CC-A.4.3** | Use comparable actual facts with the required conditions, temporal reference, units and tolerances, or state the missing premise. | Give fit and discrepancy their warranted scope. |
| **CC-A.4.4** | Return the bounded comparison before any separately selected adaptation. | Preserve a useful answer without compulsory change. |
| **CC-A.4.5** | Keep account identity/edition, actual Work, target change, System continuity and response authority under their direct rules. | Allow overlapping activity and branching accounts. |

### A.4:7 - Consequences

The practitioner can distinguish a changed System, changed knowledge of its operation and a changed design criterion. A discrepancy becomes actionable because it names the unmet condition or missing comparison basis. Reusing adequate facts and stopping at a sufficient answer keeps a simple comparison small.

The comparison costs the recovery of its account, criterion and relevant actual facts. It cannot supply missing domain law, resolve every uncertainty or decide who may alter a target. When repeated adaptation is warranted, B.4 consumes the result with the independently selected response and continuity rules.

### A.4:8 - Rationale

The difference between intended design and actual operation is a relation between an account claim and facts about its subject. A pump may operate while engineers edit its description; an observation may change knowledge while the pump remains unchanged.

Selecting the criterion first makes the distinction useful. The same observed flow can meet one requirement and miss another, and unmatched conditions can leave both conclusions unsupported. Keeping the response separate preserves an applicable target and permits a justified decision to retain the current arrangement, qualify its use or investigate further.

Repeated adaptation remains available through B.4 when the work needs it. Apply the subject-specific continuity rule and the account’s actual edition relations.

### A.4:9 - SoTA-Echoing

**Practice question.** How can an operating observation answer a design question while preserving the selected requirement, comparable conditions and a separate decision about what to change?

First identify what the comparison is meant to establish, then apply an explicit decision rule. The distinction in the NASA *Systems Engineering Handbook*, Rev. 2, NASA/SP-2016-6105, [§2.4](https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/) is useful here: compliance with specified requirements and suitability for intended use in the intended environment answer different questions. This supports §4 steps 1–3: a passed flow requirement is not by itself proof of operational suitability. NASA's wider life-cycle process is outside this bounded method; its source role here is the separation of comparison purposes.

For a quantitative requirement near a measurement limit, the competing answers are simple acceptance and guarded acceptance. [JCGM 106:2012, §§8.2–8.3](https://www.bipm.org/en/doi/10.59161/jcgm106-2012) supplies both: simple acceptance compares the measured value directly with the tolerance; guarded acceptance narrows the acceptance region to reduce false acceptance. The former is a suitable choice when the parties accept its risk and the measurement uncertainty is adequate for their purpose. The latter can cost more false rejections. Neither changes the specified tolerance itself.

Apply that comparison in §4 steps 2–4: retain the applicable rule and its uncertainty basis instead of silently treating every point estimate as decisive. Where the receiving use requires protection against false acceptance, guarded acceptance is the better answer at comparable effort when the uncertainty estimate is already available. Where that extra protection is unnecessary, reuse a sufficient simple comparison. Avoid automatically tightening the rule or weakening the requirement merely because the result is inconvenient.

The exact-value pump comparison in §5.1 needs no extra uncertainty calculation. In a separate constructed variant, the available estimate is `105 L/min`, its justified coverage interval is `97–113 L/min`, and the minimum requirement remains `100 L/min`. Simple acceptance accepts the point value. A selected rule requiring the entire interval to satisfy the minimum withholds acceptance because `97 < 100`. Both use the same observation; the second result does not establish that the pump delivers less than 100. This is why step 4 distinguishes an evidential limit from an established discrepancy, and step 5 leaves any response to its own authority.

Reopen the chosen rule if the uncertainty or condition-translation basis changes, or the receiving use changes the tolerated decision risk. If the selected account instead contains a descriptive prediction, return to step 2 and recover its prediction-comparison rule; a conformity-assessment source does not authorize recalibrating the prediction or revising a requirement.

[Cimatti et al., *Exploiting Assumptions for Effective Monitoring of Real-Time Properties under Partial Observability*, Definition 1 and Lemma 2](https://arxiv.org/pdf/2409.05456#page=9) show how to judge a requirement from incomplete observations. The evidence can establish that the requirement holds or that it fails, leave both possibilities open, or conflict with the assumptions. More precise observations can settle an open question. [Deshmukh et al., *Robust Online Monitoring of Signal Temporal Logic*, Definitions 3–4](https://arxiv.org/pdf/1506.08234#page=4) bound how strongly a property holds across completions of a partial signal. Section 4.2 compares two ways of observing the same operation. Even when neither record determines the other, comparing attainable extremes can settle which conclusions about a lower limit survive. A measurement coverage interval can exclude possible values. Using its endpoints as attainable extremes would change the claim.

### A.4:End
