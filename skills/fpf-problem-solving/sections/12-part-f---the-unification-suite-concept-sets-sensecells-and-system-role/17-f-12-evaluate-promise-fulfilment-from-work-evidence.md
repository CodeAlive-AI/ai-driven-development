## F.12 — Evaluate Promise Fulfilment from Work Evidence (Service Acceptance)

**“Judge a promise from what happened, in a stated window, with evidence that bears on the promised outcome.”**

**Type:** Architectural pattern.

> **Status:** Stable

**Builds on:** F.1 **Question-Relative Source Selection**; F.0.1, F.2, F.3, and F.17 for exact source-local meaning and optional addresses; F.5 for naming; F.9 only for actual relations between local meanings; F.10 for status families and windows; F.11 for the Method, MethodDescription, and Work distinctions; A.2.3 for `U.PromiseContent`; A.15.1 for evaluation Work; and A.6.1 for the applied evaluation operation and its result binding.

**Coordinates with.** C.2 and C.16 for observation, characteristic, scale, unit, and measured-value claims; A.3.2 when a selected evaluation MethodDescription edition changes the result; A.10 for evidence use; B.3 only when an actual named assurance claim is current; C.16.P and A.6.RCD when indicator or proxy wording hides an unsupported relation; E.13 only when a proxy is optimized or used as a target, incentive, gate, release argument, reputation signal, repair target, or decision driver; and direct transformation or control patterns when outputs are material.

**Scope.** F.12 explains the claims needed to justify a promise-fulfilment judgement.

### F.12:1 - Intent & applicability

**Intent.** Establish which promise applies, what it covers and how the agreed rule judges fulfilment. A recipient can be owed an action, a result or the continued availability of a service. Use that distinction to choose what to inspect. For a measured characteristic, recover the observations, measurement basis and values the judgement uses.

Recover a separate dated evaluation Work when the claim or receiving use consumes that performance history. Map the result to F.10 status when needed, and identify a durable verdict episteme when another use needs that assertion. Keep these objects and relations distinct so a reader can see what would change the result.

**Use this when.** A recipient needs to know whether an agreed result was delivered. The promise can concern an act by a named party, a usable product, a service over time, or a characteristic such as response time.

**Do not use this when.** The question is only what the promise says, how the Method is described, or how a measurement is made. Use the direct A.2.3, A.3, A.15, or C.16 pattern. F.12 does not turn a lexical cell or comparison row into a verdict subject.

### F.12:2 - Problem frame

1. **Plan ≠ proof.** A diagram or playbook is treated as evidence that its promise was met.
2. **Output ≠ outcome.** Commands or setpoints are mistaken for the consumer-relevant result.
3. **Word ≠ measure.** *Availability*, *latency*, or *incident* is used without recovering its exact local meaning and characteristic.
4. **Proxy by assumption.** Monitor output is called a proxy before asking whether the observation and measurement model already concern the promised characteristic directly; when they do not, the needed indicator relation has no defining or testing rule.
5. **Evaluation disappears.** A verdict appears without the selected facts, acceptance rule, calculation or other application that supports its result. A claim about who performed the evaluation additionally needs its actual performance basis.
6. **Status families collapse.** `Satisfied`, `Violated`, and `Inconclusive` are treated as one universal scale even though the first two are ClauseStatus values and the third is an EvidenceStatus value unless an exact local result scale says otherwise.

### F.12:3 - Forces

| Force | Tension to resolve |
| --- | --- |
| **Promise and occurrence** | The promise determines which cases count. Delivery records may cover only the cases someone acted on. |
| **Local meaning and integration** | Sources use different words, while the judgement must join their claims without a generic Bridge. |
| **Parsimony and realism** | One compact pattern must cover thresholds, percentiles, shares, counts, and bands. |
| **Evidence and feasibility** | Evidence must bear on what was promised. A measured indicator can leave the promised outcome undetermined. |

### F.12:4 - Core idea (didactic)

**Start with what would count even if nobody acted.** Find the rule or agreement that makes a promise apply to this recipient and occasion. A.2.3 supplies the content of the promise. For a claim that a particular party undertook it, establish the commitment under A.2.8. A service offer and the customer's request can differ from the terms they eventually accepted.

**Choose the population before looking for delivery records.** What makes a case eligible? If it is an event in the recipient's work, look for those events, including any that went unanswered. If it is a period of service, account for the time with no activity. If the promise concerns only work actually performed, use the specified occurrences. This choice matters whenever the provider can omit a case and leave every completed job looking satisfactory. If the act of admitting a case can change what you see, use §6.1 before relying on the register. When eligibility is uncertain, §6.2 shows which facts could settle the verdict.

**Choose the check from the promise.** Ask which fact would settle whether the promised act occurred or the outcome held. If a record is missing, check what the terms say about that record. It may be evidence about delivery, an input to the acceptance calculation or something the provider separately promised to supply. The same record can serve all three purposes. For the outcome itself, ask how much the gap could change the result. Recover a dated evaluation Work when its performance is itself in question.

**Could the recipient have chosen otherwise?** If the promise included keeping a choice open, what options did it cover (A.2.3)? What ends the right to choose? Has that happened? For the time it was in force, reconstruct what the provider had already done and could still do. At each change that could have closed an option, ask how the provider could have honoured any choice still allowed then. Start from the actual preparations. Allow different responses once the provider could tell which one to make (C.39:4.3.4). Before concluding that an option was lost, account for any other way to deliver in time.

For example, a customer could choose collection or delivery until noon or until placing a binding order, whichever came first. At ten the supplier gave up the only delivery slot and had no other way to deliver in time. At eleven the customer placed a binding order for collection and collected the goods. The supplier completed that order but failed to keep delivery available for the last hour before the choice. Had the customer committed to collection at nine, releasing the slot at ten would have been consistent with the promise.

For any such finding, ask what the evidence establishes about the interval before the choice. A record of the eventual outcome alone can leave availability undecided. A better arrangement devised today matters to this finding only if the provider could actually have used it then.

Use the following details as needed to justify the result:

1. the exact **`U.PromiseContent` claim** being evaluated;
2. the eligible case, population or period, and any delivery Work that took place;
3. the promised outcome or characteristic and its scope;
4. the **evidence** bearing on that outcome, including scale and unit for the measured values used;
5. the explicit **window** and population boundary;
6. the evaluation Method and, when its performance history is claimed or consumed, the independently admitted dated evaluation Work that enacts it;
7. the selected evaluation inputs, applied rule and result; recover the exact A.6.1 application and result binding when that identity is claimed or required by the governing rule;
8. the acceptance rule and the result scale it declares; examples include Boolean, trichotomous, graded, `N/A`, and `Inconclusive`-including scales; and
9. the PromiseContentUse, delivery, fulfilment, measurement, evidence-use, any separately defined indicator or proxy, reliance, and status relations that connect these claims.

The operation returns a value on its declared scale. A separate F.10 rule may warrant a ClauseStatus or EvidenceStatus for that result and use. If the evidence leaves the threshold open, say so. `Inconclusive` can itself be a local acceptance result when the scale provides for it.

When the receiving decision concerns acceptance of a commissioned result, ask what effect the arrangement gives this evaluation. A passing value settles acceptance if the agreement makes it decisive and the other required conditions hold. A customer empowered to accept a disclosed deviation can accept an item whose measured value still misses the target. The terms determine what the acceptance covers and whether correction is still due. For several linked undertakings, use A.6.C:4.1.

A plain summary may say **met**, **not met**, or **cannot judge** while distinguishing the result on its declared scale, the standing of the evidence and the status of the clause.

A SchemeSenseCell addresses a local meaning. The evaluation concerns what was promised and delivered, the supporting evidence, the conclusion the rule permits and any status that depends on it. A comparison table can display that argument.

### F.12:5 - Minimal vocabulary

* **Promise-content claim** — the exact `U.PromiseContent` under A.2.3, including its subject, scope, target, and conditions.
* **Delivery Work** — what the provider actually did, as a dated `U.Work` occurrence or a defined population of occurrences. A case can be eligible even when there is no such occurrence.
* **Observation** — the actual observation occurrence and its result under C.2 and C.16.
* **Measured value** — a value for a named characteristic on an explicit scale and unit.
* **Window** — the time, batch, episode, phase, or other bounded evaluation interval under F.10.
* **Evaluation Work** — the dated Work in which a System enacts the evaluation Method over the selected facts and states; identify it when the evaluation account or receiving use consumes that performance history.
* **Evaluation application and result** — the application of the rule to its selected inputs and the result on the acceptance specification's declared scale. An exact application identity and argument/result binding use A.6.1 when that formal claim is current.
* **Evaluation rule and result scale** — the stated comparison or aggregation and its declared admissible results. Boolean, trichotomous, graded, `N/A`, and `Inconclusive`-including scales are examples, not defaults.
* **Status use** — a separate F.10 application of an exact EvidenceStatus or ClauseStatus value to its exact target, scope, window, and use after the direct result is recovered.
* **Verdict episteme** — an optional C.2.1 episteme that states the evaluation result or status when another use needs a durable assertion; it is not the operation result or the fulfilment relation.
* **Indicator or proxy relation** — only a separately defined or tested relation in which one observed characteristic or result stands in for another subject or outcome for this use, with exact participants, coverage, and loss. The word *proxy* does not create it.
* **Evidence use and reliance** — the independently established direct relations supporting the acceptance claim, represented in A.10's descriptive evidence-provenance path, with a local reliance disposition for the bounded use. B.3 enters only for an actual named assurance claim. Neither the path nor the disposition creates an indicator relation or the acceptance result.

### F.12:6 - The binding, as eight practical rules

**R1 — Match the promise to delivery.**
Identify the terms in force for the recipient on that occasion. Match the cases they cover to the actions and outcomes you can establish. Investigate unmatched cases. An incomplete work log and an unanswered request can leave the same gap. Was one service due for each recipient, or did the results have to work together? A signed receipt can settle a promise to deliver an existing report. A separately promised new review requires grounds that it took place. If the order leaves the method of judgement to the evaluator, select evidence that distinguishes the outcomes permitted by the terms. Keep the exact promise content, `PromiseContentUse`, delivery and fulfilment distinct under A.2.3. An abstract service label or lexical cell is not enough, and the later evaluation does not make those delivery-side relations obtain.

**R2 — Establish what the evidence concerns.**
Ask whether the evidence directly concerns the promised outcome in its window. A receipt naming the recipient and the promised edition may establish delivery. For a measured characteristic, check whether the observation and measurement model directly concern that characteristic. If they do, use C.16 for measurement and A.10 for evidence use. Commands, approvals and MethodDescriptions can establish a separately promised command, approval or document when the evidence supports it. A claim about a subsequent outcome needs grounds for that outcome.

**R3 — Recover an indicator relation when one is needed.**
If a distinct observed indicator stands in for the promised characteristic or outcome, name both participants and cite the pattern that defines or tests that exact relation. Use C.16.P to recover the construction and distortion risk. If no current rule supplies the relation, return A.6.RCD `missing-governor` for that inference. Look for direct evidence or an independent bound that settles the original question.

Use E.13 only when the indicator is optimized or used as a target, incentive, gate, release argument, reputation signal, repair target, or decision driver.

**R4 — Perform the evaluation.**
Select the delivery facts, affected-state references and measured values that the acceptance rule uses. Apply its comparison or aggregation with the specified population, exclusions, uncertainty treatment and result scale. For example, an incident rule can compare the time from notification to restoration with the promised limit.

**When a record is missing, read the terms before estimating what happened.** Apply any agreed rule for missing data to the calculation it governs. If the provider promised to supply the record or to perform a particular procedure, check that undertaking separately. For a question about the actual outcome, start with what the available evidence establishes.

**Work back from the point at which the verdict would change.** For a promise covering every case, one confirmed failure can settle the question. For a minimum share of equally weighted cases, establish how many cases count and how many more successes would reach the threshold. Could the unclassified cases supply that many? How many successes can other evidence already guarantee? For weighted shares, compare the corresponding weights. If the number of eligible cases itself is uncertain, use §6.2.

Check that the facts you rely on can hold together. Resolve conflicts or use independent grounds that settle the question. If the entire range you can establish gives the same verdict under the rule, report it. If the range spans different verdicts, check which of them can really occur. A tighter bound may settle the question. If several verdicts still fit the evidence, report what you know and what you would still have to establish.

When the claim or receiving use consumes a dated evaluation occurrence, establish the A.13 evaluator at the scale claimed and the Work that enacted the evaluation Method under A.15.1 and A.2.3:4.3. The committee's joint evaluation can answer for the committee. If the terms call for two separate expert judgements, establish both on those terms. Add F.6 only for precise assignment-bound attribution.

Recover an exact A.6.1 application and its argument/result binding when claimed or required by the rule. Cite a particular MethodDescription edition when its content changes the evaluation or replay.

**R5 — Use the declared result scale.**
Read the admissible results from the acceptance specification’s `verdictScaleDescriptionRef`. For a measured promise, recover the characteristic, scale, unit, aggregation and comparison used by its rule. Typical calculation shapes include:

* a value at or above, or at or below, a threshold;
* a stated percentile at or below a target;
* a share such as good time divided by total time;
* an event count within a limit;
* all relevant values remaining inside a band.

The calculation shape does not select a verdict scale. Use the exact scale declared by the acceptance specification.

**R6 — State every needed relation directly.**
Use A.2.3 for promise use, delivery, and fulfilment; C.16 for observation and measurement; the defining or testing pattern for any indicator relation; A.10 for the descriptive evidence-provenance path and bounded reliance on independently established direct relations; B.3 only for an actual named assurance claim; and F.9 only when distinct local meanings themselves require a semantic relation.

One generic Bridge cannot establish clause–Work fit, measurement, indicator validity, evidence, evaluation, status, or fulfilment. A passing reliance disposition requires the evidence demanded by the acceptance claim and its direct rule; a descriptive path alone is insufficient.

**R7 — Keep the window and population explicit.**
Count eligible cases from the event the promise names. Compare that population with the one the records cover. Resolve omissions, exclusions and duplicates before relying on a count, or bound their effect. A monthly verdict, a batch verdict and an incident verdict answer different questions. Keep earlier verdicts with the promise, monitor and window used at the time.

**R8 — Preserve result, status, and assertion boundaries.**
Keep the result on its declared acceptance scale. When the evidence leaves more than one fulfilment outcome open, state the unresolved decision and its grounds. Assert a ClauseStatus such as `Satisfied`, `Violated` or `Pending`, or an EvidenceStatus such as `Inconclusive`, only under its applicable F.10 rule. Create a verdict episteme when another use needs that durable assertion.

#### F.12:6.1 - What can we still establish after changing which cases get through?

**Find the earliest event the promise covers.** Trace one eligible case from there, then check what other routes eligible cases can take. Where could the case disappear before the provider recorded it? Find out who could observe that event before the loss and which cases their observations could miss. A record made before the admission check can show that a request was sent. You may still need evidence that it arrived, that the recipient got a reply, or that a promised way of making requests remained available. Choose from the terms in force (§4).

**Example of identical reports after two different changes.** A maintenance team promises a response within an hour of each alarm at a plant. The team’s register shows eight alarms, all answered in time. Did the plant raise only those eight alarms? A repair could have eliminated a fault. A new relay could instead have suppressed two further alarms before the team saw them. Establish whether the plant’s own alarm history covers every alarm upstream of the relay. Match the alarms to responses, including any made through another channel. If ten alarms occurred and only eight received timely responses, the team missed two. Now vary the promise. If only alarms received at the desk qualify and the hour starts on receipt, establish which alarms arrived and when. Check any separate promise to relay alarms.

**Back to the change you propose.** Keep three questions apart.

* Did the provider meet the promise in each period? Apply that period’s terms to its cases, including those absent from the register. Use R4 when the record leaves the result uncertain.
* How would a different rule score the **same past outcomes**? Keep the cases and their outcomes fixed. Apply each proposed eligibility rule to the full population it needs. If you will lose the detail, decide first which groups to count. For each population subject to a minimum share of successes, multiply that share by its size and round up for equally weighted cases. Combine contributions from disjoint groups before applying a joint threshold. C.29.1 §4.4.1 shows how to preserve that decision for binary outcomes. If cases carry different weights, retain what you need to compare the weight of successes with the required weight (R4). Apply the agreed rule for an empty group. If the deadline itself changes, a count of replies that met the old deadline may be insufficient. Check whether the response times will still be available.
* What would happen **if we changed how we work**? An earlier warning could change the responses. A repair could prevent the events themselves. Choose an outcome that makes the comparison meaningful to the recipient and establish what supports that comparison under C.28. Recounting the old responses cannot supply those new outcomes.

**Who did the work?** Start with the event or period the promise covers. Trace who did what and what reached the recipient. Follow subsequent use when it matters. For example, in the alarm case the relay might have sent an automatic acknowledgement and an engineer might have diagnosed the fault later. Which action did the terms require? Check who performed it under A.2.3 §4.3. If the promise calls for a qualified responder, establish when the qualification had to hold and what happened at any handover (A.2.5 §4.5).

**When you need to know who improved the rule**, start with a case it could miss. Who identified the omission? Compare a report of it with the evidence and hints available to its author beforehand. A reviewer asked to verify a known omission can confirm it without having discovered it. Who chose the change? Follow the proposal into the version installed and the decisions in which it was used. Who tested the revision? Look for the comparison that showed what happened both to the missed case and to cases the old rule handled correctly. An admission log alone can leave all three contributions open.

#### F.12:6.2 - Which unresolved cases could change the verdict?

The terms may be clear while some facts that determine eligibility are still missing. A.2.6 §7.1 asks whether the conditions of a claim apply. The acceptance rule tells you which occurrences count under those conditions. For example, under identical conditions a customer may be owed a reply to each of several requests.

**Keep cases together when the same fact decides them.** Apply any agreed treatment of missing data first (R4). Find the outstanding fact and follow what each possible answer would change. Recalculate both the number of eligible cases and the number of successes among them. If two facts depend on one another, use only combinations that can hold together. When the terms themselves are in dispute, show what follows under each reading and identify who can settle which one governs.

**How many cases missed the target?** When every case either succeeds or fails, subtract the number of successes from the number of eligible cases in each account consistent with the evidence. Report the possible counts of failures or their bounds. Combining the largest population from one account with the fewest successes from another can overstate what was possible. If any number of failures could have gone unrecorded, a register of completed work alone puts no upper limit on misses.

**For a minimum share, count what each case contributes towards the target.** Suppose the list of possible cases is complete, each eligible case has equal weight and the required minimum share of successes is `p/q`, with `0 ≤ p ≤ q` and `q > 0`. For `s` successes among `n > 0` eligible cases, the target is met exactly when `q × s − p × n ≥ 0`. So each eligible success contributes `q − p`, each eligible failure contributes `−p` and an excluded case contributes zero. Check a possible empty population separately under the terms. For fixed nonnegative weights, multiply each contribution by its weight. Use the comparison only for positive total eligible weight.

**Which fact should you check if you have time for one enquiry?** Suppose the cases that certainly count have positive total weight. The remaining cases fall into disjoint groups. Each group counts in full or stays out, and any combination of those choices is possible. You know how each case would score if included. You can establish whether any one group counts. The answer tells you only about that group.

1. Add the contributions of the cases that certainly count. For each unsettled group, add up what it would contribute if included.
2. For the lowest possible total, include all groups with negative contributions and omit the positive ones. For the highest, do the reverse. Both choices are possible under the assumptions. If the lowest is at least zero, the target was met. If the highest is below zero, it was missed.
3. If both verdicts remain possible, choose a group whose contribution has the largest absolute value. Call that value `w`. The more favourable answer includes a positive contribution or excludes a negative one. It raises the lowest total by `w`. The other answer lowers the highest by `w`. In each case the other groups can still vary as before. Will the raised minimum reach zero and the lowered maximum fall below zero? If so, either answer settles the verdict. If either test fails, every smaller change fails that test too. No single question about one group's eligibility can then guarantee a verdict, though a particular answer can still help.

**Example of choosing which fact to recover.** A repair service promises a timely reply to at least two thirds of eligible requests. The service replied to three requests known to be eligible, two on time and one late. Three more requests qualify together under a possible contract extension. The service replied to two of them on time and one late. A separate order would add one request that received a late reply. Either, both or neither may qualify. Before reporting you have time to check just one approval, for the extension or for the separate order. Each group counts exactly when the corresponding approval was in force.

At two thirds, each timely reply adds one and each late reply subtracts two. The three known cases total zero. So do the three covered by the extension if it applies. The one late reply on the separate order would subtract two. The totals range from −2 to 0. Only the order can change which side of the threshold you reach. Retrieve the decision on that order. Inclusion means the service missed the target. Exclusion means it met the target exactly. The number of late replies to eligible requests still ranges from one to three before that check. If the order counts, the answer is two or three. If it does not, the answer is one or two. In each case the remaining difference turns on the extension.

Now suppose that any subset of the four disputed requests could qualify and that you could check just one of them. Counting only the late one of the three under the extension can turn a pass into a failure. Counting only the two timely ones can offset the late reply on the separate order. The range is now −4 to 2. No one request shifts an endpoint by more than two. Even the most favourable answer leaves a possible failure, so a single eligibility check cannot guarantee a verdict.

**What will the next evaluator need?** To find a later target the record could fail to settle, look for two possible accounts that agree on everything the record retains but give different shares. Any minimum above the smaller share and at most the larger one gives different verdicts. For example, return to the original groups and suppose the separate order counts. With or without the extension, the two-thirds calculation gives −2. The shares are 4 out of 7 with the extension and 2 out of 4 without it. A 55% target separates them. Even the order decision and the original total together leave that verdict open. For your own record, keeping the success count and the eligible count together allows any minimum share to be tested on the same cases with the same success criterion. For a weighted share with unchanged weights, keep the total eligible weight and the weight of successes together. If eligibility itself may change, apply §6.1 to decide which groups you will need to count separately and which eligibility facts will still have to be established.

**For your own evaluation**, look for the fact that links the cases before treating them as independent choices. When groups depend on each other, one answer can settle several contributions at once. Recompute the attainable range under each answer, observing the joint conditions. The largest individual contribution can then point you to the wrong question. If the evidence permits no consistent account, resolve the conflict before relying on the calculation. For a duty to reply in an individual case, establish separately who was bound and on what grounds (A.2.8).

**Further reading.** Feng, Huber, Glavic and Kennedy, [*Efficient Uncertainty Tracking for Complex Queries with Attribute-level Bounds*, §3.2](https://arxiv.org/pdf/2102.11796#page=4), explain how alternative completions of incomplete data affect query results. The calculation here uses the stated eligibility conditions to identify attainable totals.

### F.12:7 - Evaluation shapes

Choose the calculation by asking how a failure in one case affects the answer. A promise about each occurrence can fail on a single case. For a share, use the threshold and the eligible total to find how much failure, if any, the rule permits. With nine eligible deliveries, for instance, a promise to make at least 90% on time calls for all nine. Eight would give only 88.9% after rounding. For a percentile, use the agreed order and rank convention. A promise about a continuous interval calls for evidence that covers what could happen between readings. The examples include evaluation Work where its history matters.

#### F.12:7.1 - Availability share

Promise: availability is at least 99.9% for a calendar month. Identify the covered hours, including any during which service was absent. Identify any service-delivery Work that took place. Evidence: observations and measurement results for the promised availability characteristic. A System performs evaluation Work; its A.6.1 application binds the in-scope values and returns the declared result.

If the observation model already concerns the promised characteristic, there is no proxy relation. If synthetic probes measure a different characteristic, identify the rule relating it to user experience. State which regions or degradations the probes leave uncovered and how that limits use of their evidence. Without a defining or testing rule return `missing-governor`. If the rule exists, apply it and limit the verdict to what the probe evidence supports.

#### F.12:7.2 - Latency percentile

Promise: p95 response latency is at most 120 ms for a stated request population and window. Evidence: response-time observations for that population. Evaluation Work applies the declared sampling, exclusion, and percentile rule and binds its result on the declared acceptance scale. Sampling bias or missing paths can leave the percentile threshold open. Apply any F.10 status rule or declared local result scale separately.

#### F.12:7.3 - Safety or quality band

Promise: temperature remains within `[L,U]` during the batch phase. Evidence: calibrated temperature observations for the relevant EntityOfConcern and interval. Evaluation Work applies the stated sampling, uncertainty, and band rule; the exact application binds the values and returns a result on the declared scale. A ClauseStatus follows only through its own rule.

#### F.12:7.4 - Incident duration

Promise: restoration occurs within 60 minutes for each in-scope incident. Find all incidents from the agreed starting event. Match each to the handling Work, if any. Evidence: observations of the defined start and restoration events. Evaluation Work applies the elapsed-time rule to those bindings and returns its declared result. A BPMN design may be a MethodDescription under A.3.2, but it is not either Work occurrence or evidence of the result.

### F.12:8 - Invariants

1. **Exact promise.** The evaluation identifies the `U.PromiseContent` claim, not merely an SLO label or cell.
2. **Delivery-side relations.** The eligible cases, the delivery Work actually performed and the applicable A.2.3 promise-use, delivered-outcome, and fulfilment relations remain distinct from evaluation.
3. **Outcome evidence.** Establish the outcome the agreement makes relevant. An authenticated approval can discharge a promise to give that approval. To conclude that an approved change produced a particular effect, establish the effect or a warranted relation to it. For a measured promise, connect the values to the characteristic, work and conditions specified.
4. **Direct-before-proxy.** When observation and measurement directly concern the promised characteristic, use C.16 and A.10 and add no proxy. For a distinct indicator, identify its participants and the rule that defines or tests their relation. Return `missing-governor` if the rule is missing. If it is known, check its conditions for this case.
5. **Window and population.** Both are explicit and match the promise.
6. **Evaluation basis.** The selected inputs, applied acceptance rule and result remain recoverable. A claimed or rule-required dated evaluation Work and exact A.6.1 application satisfy their separate admission and binding conditions.
7. **Declared result scale.** Characteristic, scale, unit, aggregation, threshold, exclusions, and admissible result values are stated as applicable. Boolean, trichotomous, graded, `N/A`, and `Inconclusive`-including scales are examples, not defaults.
8. **Status separation.** Distinguish the acceptance result, any EvidenceStatus and any ClauseStatus. Each status requires its applicable F.10 rule. When the evidence leaves the fulfilment decision open, report that limit even if the status rules supply no value.
9. **Optional verdict episteme.** A durable C.2.1 assertion is created only for a named later use and never replaces the application result, status-use occurrence, evidence relation, or fulfilment relation.
10. **Bounded reliance.** A.10 supplies the descriptive evidence-provenance path and local bounded-reliance disposition; B.3 is used only for an actual named assurance claim; E.13 is used only for an optimized or decision-driving proxy.
11. **Non-retroactivity.** Later promise, monitor, MethodDescription edition, or interpretation changes do not silently alter past evaluations or assertions.
12. **Cells are addresses only.** An F.17 cell may identify local meaning but establishes none of the substantive claims above.

### F.12:9 - Micro-examples

#### F.12:9.1 - SaaS uptime

* **Promise content:** availability ≥ 99.9% for the named service scope in June.
* **Coverage:** Account for the agreed service hours in June, including intervals with no requests. Identify the delivery Work during those hours under A.2.3.
* **Evidence:** synthetic-probe observations, with regions and outage-detection coverage stated. If their measurement model directly concerns the promised availability characteristic, no proxy is added; otherwise the distinct probe-to-user indicator relation needs a defining or testing pattern.
* **Evaluation:** the evaluating System applies the rule to the June window. Verified good time gives a lower bound. Include any unclassified time that could still be good when finding the upper bound. Check whether either bound already settles the threshold, using the indicator relation and regional coverage above.
* **Status or summary:** report whether the threshold was met, missed or remains open. Where a formal status is needed, apply the rule for that status and retain its basis.

#### F.12:9.2 - Furnace temperature band

For a batch soak the promise covers the product throughout the soak phase, within `[720,740] °C`. The operator has readings from a thermocouple at one point. Which parts of the product and which times can those readings cover? Use the measurement model for that point. To use it as an indicator elsewhere, establish the relation between that point and the rest of the product.

Suppose that throughout the soak the monitored point is known to stay between 724 and 736 °C, including uncertainty and the changes possible between readings. If the temperature anywhere in the product differs from that point by at most 3 °C, the whole product stays between 721 and 739 °C. This establishes compliance for the batch. A bound of 6 °C would leave the verdict open on these grounds. An established excursion anywhere in the covered product would settle it against compliance. Use F.10 for a separate clause or evidence status.

#### F.12:9.3 - Incident restoration duration

For a promise to restore service within 60 minutes of each notification, a notification starts an eligible case. The provider's two closed tickets show restoration after 20 and 35 minutes. The recipient's notification log identifies a third incident. For that case the service record shows continuous loss of access for 70 minutes after notification. That one incident defeats the promise. Suppose instead that the record ends at minute 40 while access is still down. The evaluator needs to know whether service returned by minute 60. A separate observation of restoration at minute 55 would settle that case. If the provider also promised the recipient a continuous record through restoration, check delivery of the record separately. The evaluation Work compares elapsed time from the agreed event with the limit for each incident. The playbook describes the procedure (A.3.2).

### F.12:10 - Anti-patterns & remedies

| # | Anti-pattern | Symptom | Why harmful | Remedy |
| --- | --- | --- | --- | --- |
| **A1** | Plan as proof | A diagram or runbook is cited as proof that the service ran. | The plan describes an intended operation. | Establish the promised act or outcome. If delivery of the runbook itself was promised, check its delivery. |
| **A2** | Output as outcome | An issued command is taken to establish the change it was meant to produce. | A command can be issued successfully even when the change fails. | For a promise to issue the command, check issuance. For a promise about the result, use evidence about the result or a warranted relation to it. |
| **A3** | Cell as subject | ClauseCell, WorkCell, or MeasureCell bears the result or status. | Lexical address replaces promise, Work, evaluation, and evidence. | Cite the actual values; retain a cell only as an address. |
| **A4** | Generic Bridge | One Bridge is claimed to connect promise, Work, measure, indicator, result, and status. | Several distinct relations disappear. | Use A.2.3 for promise-side relations, C.16 for measurement, the defining or testing pattern for an indicator relation, A.10 for evidence use, A.15.1 and A.6.1 for evaluation, F.10 for status, and F.9 only for local-meaning relations. |
| **A5** | Windowless result | “We met the SLA” omits the relevant period, population or applied rule. | The acceptance claim cannot be justified for its declared use. | Recover the window, population, inputs, rule, result and applicable scale; add evaluation-Work or application identity when claimed or required. |
| **A6** | Percentile mirage | Annual pooled p95 is used for a monthly promise. | Aggregation and promise scope differ. | Evaluate within the promise’s exact window and population. |
| **A7** | Proxy by label | Synthetic probes equal user experience because they are called a proxy. | The text skips the direct-measurement question and any actual indicator relation. | First test whether C.16 already measures the promised characteristic. If not, name both indicator participants and its defining or testing pattern; use C.16.P and return `missing-governor` when absent. |
| **A8** | Work mismatch | Evidence concerns another product, region, or occurrence. | The result is about the wrong subject. | Match every observation to the judged Work or population. |
| **A9** | Silent units | “Latency ≤ 120” omits scale or unit. | The threshold is ambiguous. | State characteristic, scale, unit, and conversion basis. |
| **A10** | Hidden aggregation | A global result rests on a subset with no rule. | Evidence scope is overstated. | State the aggregation or confine the result. |
| **A11** | Status on umbrella | “The service is Satisfied.” | Promise content, delivery Work, evaluation result, target clause, window, and F.10 status use disappear. | Recover the direct result first, then state the exact ClauseStatus use only if its rule applies. |
| **A12** | Retroactive renorming | A new monitor silently rewrites old results and status assertions. | Historical claims lose identity. | Preserve old basis; issue a new evaluation when authorised. |
| **A13** | Universal trichotomy | Every evaluation returns Satisfied, Violated, or Inconclusive. | ClauseStatus, EvidenceStatus, and the acceptance specification's own result scale collapse. | Use the declared result scale; map to F.10 status separately, and use a plain “met, not met, or cannot judge” summary only as a rendering. |

### F.12:11 - Extended worked examples

#### F.12:11.1 - CDN latency by region

Promise content: p95 end-user latency ≤ 200 ms per region per month. For each region establish which requests count, including how to treat requests that received no response. Match those requests to the delivery Work in that month. Evidence: response-time observations tagged by region and path. If probes measure the promised characteristic directly, use C.16 and A.10 without a proxy. If they indicate a distinct user-experience characteristic, name the exact probe-to-user relation, its defining or testing pattern, and last-mile loss.

Evaluation Work applies the regional rule to its observations. A numerical p95 needs a nonempty population with the required measurement basis. If the population was empty, use the contract’s specified empty-region treatment. Missing observations alone do not establish an empty region. A single region that breaches its threshold suffices to reject a promise made to every region. To accept it, the evidence must cover them all. A separate promise about the pooled population uses that population’s latency distribution and can give a different answer.

#### F.12:11.2 - Stroke care door-to-needle

Promise content: at least 90% of in-scope ischemic-stroke episodes achieve door-to-needle ≤ 30 minutes in the quarter. The eligible population consists of the episodes specified in the agreement. Include eligible episodes even if the promised intervention never occurred. Evidence: observations of defined door and needle events. Evaluation Work binds those events and divides the qualifying count by the eligible count when the denominator is positive. For an established empty eligible population, use the stipulated empty-population treatment or report that the percentage is undefined.

If missing triage tags or ambiguous events leave both threshold outcomes possible, identify what remains unresolved. A formal evidence status, clause status or local acceptance result needs its own applicable rule.

#### F.12:11.3 - Cold-chain warehouse

Promise content: product temperature remains in `[2,8] °C` for at least 99.5% of each day. Delivery Work: the daily storage occurrence or defined population. Evidence: calibrated thermistor observations. First ask whether the measurement model directly concerns product exposure. If the measurement concerns another characteristic, such as air temperature at the sensor, establish its indicator relation to product temperature and account for stratification loss. Return `missing-governor` if no rule defines or tests that relation. Preserve what direct evidence can establish. Where a rule exists apply it with the available coverage.

Apply the promise to the entire in-scope day. For a duration test, bound time in band. Brief excursions in eight different minutes might total less than one minute. Suppose instead the agreement counts whole minutes, in band only if the product stays in range throughout. The known in-band count is a lower bound. Adding all unclassified minutes gives an upper bound. Of 1,440 minutes, 1,433 in band suffice for 99.5%. Eight confirmed out of band already establish failure. With 1,430 confirmed in band and ten unclassified, two further in-band minutes would give 1,432 and four would give 1,434. If both completions are compatible with the evidence and the applicable rule, both outcomes remain possible. An independent bound establishing that at least three of the ten minutes were in band already settles this threshold. Use the contract's own treatment of missing readings and assess a separately promised trace on its own terms. Retain relevant indicator limits in the result, status and reliance claim.

#### F.12:11.4 - SaaS incident restoration duration

Promise content: restoration within 60 minutes for each in-scope incident. Delivery Work: each incident-handling occurrence. Use the start event named by the contract and the observed restoration event. If notification at 10:00 starts the clock and service returns at 11:15, the interval is 75 minutes. This incident misses the agreed limit by 15 minutes. The 35 minutes from the start of repair at 10:40 to restoration at 11:15 exclude the first 40 minutes after notification. Apply the declared duration rule per incident. Quarterly reporting aggregates those results or their separately warranted statuses.

### F.12:12 - Reasoning about promise fulfilment

1. **Match scope.** Find the applicable promise and derive the eligible cases from its terms. Which cases could be missing if you started from the work log? Keep A.2.3 promise use, delivery and fulfilment distinct.
2. **Name the window.** Make time, batch, phase, and exclusions explicit.
3. **Test the direct grounds.** Establish whether the available record, observation or argument already settles what was promised. For a measured characteristic, check whether the observation and measurement model concern it directly. Use C.16 for the measurement and A.10 for its use as evidence.
4. **Recover an indicator only when needed.** When another characteristic stands in, name both participants, the defining or testing pattern, coverage, and loss. Use C.16.P to recover the indicator. Return A.6.RCD `missing-governor` when its defining or testing rule is missing. A known rule can also show that the indicator fails for this use.
5. **Interpret the values the rule uses.** When the judgement depends on measured values, identify the characteristic, scale, applicable unit, aggregation and uncertainty. A qualitative rule may instead depend on who acted, on which object, under which conditions.
6. **Perform the evaluation.** Apply the declared rule to its selected inputs and recover the result on its scale. For a gap in the record, distinguish what the rule counts, what the evidence establishes about delivery and what documentation was promised. Identify the performing System, dated Work and exact A.6.1 application when that performance account is claimed or required; keep the actual admission and binding grounds. Cite a MethodDescription edition when it changes the result or replay.
7. **Use evidence directly.** Recover the direct evidence-use claims, the descriptive A.10 path and its bounded-reliance disposition. Enter B.3 only for an actual named assurance claim, and E.13 only when a proxy is optimized or drives a decision, gate, incentive, release argument, reputation signal, or repair.
8. **Keep the result on its declared scale.** Boolean, trichotomous, graded, `N/A`, and `Inconclusive`-including scales are examples, not defaults.
9. **Map status separately.** Report the result that the acceptance rule and the evidence establish. Apply the corresponding F.10 rule before assigning a clause or evidence status.
10. **Create a verdict episteme only on demand.** Use C.2.1 only when another use needs a durable assertion about the result or status.
11. **Aggregate explicitly.** Population-level results and statuses follow the promise's stated quantifier; they are not inferred from a few green cases.
12. **Preserve history.** New promises, monitors, evaluation methods, or scales create new evaluations rather than changing old ones silently.

### F.12:13 - Relations

**Builds on:**

- Use **F.1** and **F.0.1** to recover exact sources and local claims, and **F.2**, **F.3**, and **F.17** only when expressions or durable addresses are needed.
- Use **F.5** for clear designations, **F.9** only for an actual relation between distinct local meanings, **F.10** for separate EvidenceStatus and ClauseStatus uses and windows, and **F.11** to keep Method, MethodDescription, Work, and output distinct.
- Use **A.2.3** for exact promise content, PromiseContentUse, delivered outcome and fulfilment; **A.15.1** for admitted delivery Work and any claimed evaluation Work; and **A.6.1** when the exact evaluation-operation application and result binding are current.

**Uses direct subject patterns.** Use C.2 and C.16 for observations, characteristics, scales, units, and measured values. When the measurement does not directly concern the promised characteristic, use C.16.P to recover the distinct indicator relation and cite the pattern that defines or tests it; use A.6.RCD `missing-governor` when no such rule exists.

Use A.10 for descriptive provenance and bounded reliance, B.3 only for an actual named assurance claim, E.13 only for optimized or decision-driving proxies, and the appropriate direct pattern for kind, control, or transformation claims.

**Constrains:** Reporting and assurance preserve the promise content, judged delivery, applicable conditions, supporting evidence, acceptance rule and result scale. Preserve observations and measured values when the judgement uses them. Any claimed evaluation Work, exact application, verdict episteme, EvidenceStatus, ClauseStatus, evidence use, material reliance, indicator relation and F.9 relation retains its own meaning and grounds. A relation-specific CL or loss is reported with that relation rather than folded into the result or status.

### F.12:14 - Migration notes

1. **Promise revision.** Keep the old promise-content identity, evaluation results, and status assertions; evaluate the new claim separately.
2. **Monitor change.** State whether the new observation model directly measures the promised characteristic or needs a separately defined indicator relation; preserve past evidence identity.
3. **Scope correction.** Retire a result or status assertion about the wrong Work or population and issue a corrected evaluation rather than redefining the promise.
4. **Scale and unit change.** Apply the direct conversion and measurement relations; use F.9 only when local meanings also differ.
5. **Population refinement.** Check what the promise distinguishes. A new regional breakdown can refine the evidence for the same joint test. A minimum for each region changes the test if only the joint total mattered.
6. **Indicator retirement.** Prefer direct measurement when available; keep prior indicator-dependent results, status assertions, and evidence uses with their original limits.

### F.12:15 - Acceptance tests

#### F.12:15.1 - Static conformance

* **SCR-F12-S01 (actual subjects).** What made the promise applicable? Could a recipient have been owed a result even if no work was recorded? Identify what was owed, to whom and under which conditions. The evidence establishes the result for the delivery, occurrence or population selected by that promise. Recover observations, measured values or a particular evaluation procedure when the commissioned judgement or the terms require them.
* **SCR-F12-S02 (scope match).** Evidence covers the decision claimed. For a result about linked undertakings, establish the connection that the agreement makes material, including any separately outstanding obligation.
* **SCR-F12-S03 (evidence).** The cited grounds support the promised outcome in the conditions judged. When a measurement supplies those grounds, its observations concern that characteristic or reach it through an established indicator relation.
* **SCR-F12-S04 (evaluation explicit).** The selected inputs, applied rule, supported result, characteristic, scale, unit, aggregation, threshold and exclusions are recoverable as required by the acceptance claim. Any claimed or rule-required performing System, evaluation Work, enacted Method and exact A.6.1 application satisfy their direct admission and binding conditions.
* **SCR-F12-S05 (indicator boundary).** Direct measurement adds no proxy. For a distinct indicator, identify both participants and apply the defining or testing rule. Return A.6.RCD `missing-governor` if no such rule is available. Limit the acceptance conclusion to the evidence the rule supports.
* **SCR-F12-S06 (direct relations).** Promise use, delivery, fulfilment, measurement, indicator, evidence use, assurance or material reliance, evaluation, status, and any verdict assertion use their defining or testing patterns.
* **SCR-F12-S07 (result and status).** The operation result stays on its declared scale; ClauseStatus and EvidenceStatus are mapped separately, and evidence insufficiency is never implicit target falsity.
* **SCR-F12-S08 (optional episteme).** Identify a durable C.2.1 verdict episteme when a receiving use needs that assertion, keeping it distinct from result and status.
* **SCR-F12-S09 (no generic Bridge).** F.9 is used only for a real local-meaning relation and establishes none of the other relations.
* **SCR-F12-S10 (temporal identity).** No timeless or retroactively rewritten result or status assertion appears.

#### F.12:15.2 - Regression

* **RSCR-F12-E01 (relation update).** A changed indicator, evidence, or semantic relation affects only evaluations that depended on it.
* **RSCR-F12-E02 (edition change).** Source-local meaning remains tied to the edition used by each evaluation.
* **RSCR-F12-E03 (population drift).** Add an eligible case with no matching delivery record. Does the evaluation still cover the case and distinguish missing evidence from established non-delivery? Evaluate a changed definition of eligibility separately. Then keep the cases and observations fixed and change only the rule for counting missing records. Which result, if any, changes? Move the point of observation past a filter that can reject an eligible case. Which conclusion can still be justified from the surviving records (§6.1)? Let one eligibility decision affect several cases, then allow separate decisions. Can you still settle the verdict from the same evidence (§6.2)?
* **RSCR-F12-E04 (window partition).** Weekly and monthly results and statuses remain distinct; any roll-up states its aggregation.
* **RSCR-F12-E05 (indicator retirement).** Direct measurement changes future evaluations without silently rewriting prior indicator-dependent results or assertions.

#### F.12:15.3 - Didactic distillation

> “Find the terms that apply. Who was owed what, and when? Start with the cases those terms cover, including any that might be missing from the work log. Ask what would establish the promised act or outcome. Check an indicator against what it stands for. Apply the agreed rule and see whether the remaining uncertainty could change the verdict. Report the result, its scope and any separate status the rule warrants.”

### F.12:End
