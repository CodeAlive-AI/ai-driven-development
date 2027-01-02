## E.13 - Pragmatic Utility and Proxy-to-Value Alignment

> **Type:** Part E FPF evaluation and repair pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### E.13:0 - Use This When

Use E.13 when a project treats a visible measure, score, proxy, benchmark, dashboard, quality value, review result, release posture, or evidence volume as if it were the practical value or objective itself. You can also ask in advance whether a rule using those measures could preserve all the approvals and refusals the work requires. Use §4.5.1 to trace what each assessor would have to accept, construct such a rule where possible or show which verdicts conflict.

Look for situations such as these:

- a metric improves, but the team cannot say what intended value improved;
- a quality score, all-`5` posture, assurance level, citation count, source count, or review pass becomes the target;
- a proxy is used as a gate, incentive, resource-allocation signal, reputation signal, or release argument;
- a model, method, pattern, or system is formally better while users or operators are worse off, or safety, maintainability, learning, or decision quality worsens;
- an evaluation loop adds apparatus to satisfy the evaluator instead of improving the object of concern.

**First useful move.** If you have only the measure, trace a change in its reading to the decision it could affect and to the work it affects (§4.1). Establish who depends on that work and what they need from it, or say what remains unknown. Name the intended value and the measure separately. State how the proxy is used now: measure, target, incentive, gate, release argument, decision driver, reputation signal, repair target, or orientation cue.

**What goes wrong if missed.** The team optimizes the proxy and loses the value. It can produce a better score, cleaner review proof, larger source packet, or more complete record while practical utility gets worse.

**What this buys.** FPF can keep measurement, evaluation, and quality loops useful without letting their visible outputs replace the value they were meant to serve.

**Not this pattern when.**

- If the question is whether a measurement scale is admissible, use `C.16`.
- If the question is ordinary pattern quality, use `E.21`; use `E.13` only when a visible quality value is being treated as the practical value.
- If the question is DRR adequacy, use `E.9.DA`; use `E.13` only when DRR marks become a surrogate for decision usefulness.
- If the question is whole-FPF Pillar adequacy, use `E.2.DA`; use `E.13` only when Pillar values become the target.
- If the question is assurance, gate passage, evidence sufficiency, or decision authority, use the governing pattern for that claim before treating the visible proxy as value.

### E.13:1 - Problem Frame

Practical work often needs visible measures. Teams use scores, dashboards, quality coordinates, tests, evidence counts, source freshness rows, release checks, and counts of worked examples because practical value can be hard to observe and steer directly.

The danger starts when the visible measure becomes the object being optimized. A proxy can be useful as a signal and harmful as a target.

A pattern can become easier to defend while harder to use. A safety dashboard can look better while unmeasured hazards increase. A review result can look more complete while the decision it was meant to support becomes less decisive.

`E.13` governs the proxy-to-value repair. It asks whether the visible measure still serves the intended value in the declared use, and what became worse when the measure improved.

### E.13:2 - Problem

Typical failures include:

1. **Measures replace objectives.** Teams speak as if the score, metric, benchmark, assurance level, or all-`5` posture is the value.
2. **Evaluation loops become reward functions.** A checking reader asks for improvement; the author adds fields, guards, source rows, proof sketches, and relation catalogues until the visible evaluation looks better.
3. **Unmeasured value is damaged.** Usability, safety margin, maintainability, learning, domain fit, affordability, or operator action quality gets worse while the proxy improves.
4. **The proxy's use is unspecified.** The same metric is treated as orientation cue, target, incentive, gate, and release proof without saying which use applies.
5. **The payoff has no grounds in the work.** The account neither connects the proposal to the intended value under its stated conditions nor supports a claim that the value was realized.

### E.13:3 - Forces

| Force | Tension |
| --- | --- |
| Measurement vs value | Projects need visible signals, but signals can replace the value they indicate. |
| Local optimization vs protected qualities | A local score can improve while another value-bearing dimension worsens. |
| Evaluation signal vs object improvement | A visible evaluation mark can be easier to raise than the object is to improve. |
| Proxy affordability vs value evidence | A proxy is cheap; demonstrating value can be expensive. |
| Release confidence vs ongoing distortion | A proxy may be safe for orientation but unsafe as a gate, incentive, or release argument. |

### E.13:4 - Solution

Use `ProxyToValueAlignment` to recover the intended value, the proxy's current use, the value at risk, and the justified repair or stop. A short answer or local repair is enough when it settles the case.

When later review, reuse, or reliance needs a note, use the fields below that change the conclusion.

```text
ProxyToValueAlignment:
  ObjectOfConcern:
  IntendedValueOrObjective:
  ProxyOrVisibleMeasure:
  ProxyKind:
  CurrentProxyUse: <orientation | measure | target | incentive | gate | release argument | decision driver | reputation signal | repair target>
  AffectedDecisionOrWork:
  ProtectedQualities:
  WhatImproved:
  WhatGotWorse:
  MinimallyViableValueSlice:
  AdmissibleUseNow:
  BlockedOverread:
  RepairOrStop:
  ReopenCondition:
```

Record only the fields needed for the current conclusion, repair, stop, or later reliance. Use them to explain the relationship between the proxy and the intended value.

#### E.13:4.1 - Name the Value Before the Proxy

Name the intended value, objective, or practical payoff in terms of the work it is supposed to improve. If you have only a score, look for a rule or decision that uses it. Trace what would change at another score. Look for the intended gain and who depends on it in the original request, the rule or the work the change would affect. Compare any proposed purpose with the available evidence of the original aim and with that work (§4.3). Which obligations and consequences can you already establish? Seek the views of those involved where their aims or judgements matter and respect their right to take part. If only the proxy can still be named, report that the project has a measure. Its connection to the intended value has yet to be shown.

If a project uses a state-of-the-art claim to choose a method, what was compared? A method can lead on a benchmark while requiring help the team cannot obtain. It can also belong on the [current front](21-e-8---fpf-authoring-conventions-style-guide.md#e811---sota-echoing-normative-typed-comparison-to-contemporary-best-known-practice) with other methods and still make a trade-off the user would decline. Recover what each intended user needs and the means each would have in time. Keep any comparison that still bears on their choice.

#### E.13:4.2 - Type the Proxy Use

A proxy can be harmless as an orientation cue and dangerous as a target. State how the proxy is being used.

| Proxy use | Admissible use | Danger |
| --- | --- | --- |
| Orientation cue | Helps decide where to look next. | Mistaken for evidence of value. |
| Measure | Reports one declared characteristic under `C.16`. | Treated as the whole objective. |
| Decision driver | Informs a choice under the applicable decision rule. | The proxy displaces the intended objective or protected qualities in the choice. |
| Target | Work is optimized to move the proxy. | Goodhart pressure. |
| Incentive | The reward for a person, a team or a deployed agent follows the proxy. | Behavioral distortion and gaming. |
| Gate or release argument | Passage depends on the proxy. | Proxy becomes authority. |
| Reputation or status signal | People, teams, models, or patterns are ranked by the proxy. | Surrogation and status gaming. |
| Repair target | The object is changed to raise a coordinate or score. | Apparatus is added instead of value. |

#### E.13:4.3 - Ask What Got Worse

Whenever a proxy improves under optimization pressure, ask what became worse or more fragile.

**What could the measure miss?** Follow the work from the need it serves to the outcome and then into the figures. Who could be turned away before counting starts? What burden could pass to someone else or show up later? Could the reading be the same with and without that loss? Where could someone tell the difference, using evidence they may obtain? Check whether a person or system authorised to respond could learn of it while a response would still help.

Check at least usability, affordability, safety or harm boundary, maintainability, domain fit, source preservation, decision quality, learning, and neighboring-pattern fit when they are live in the case.

Report whose decisions, protected qualities and interactions the comparison covers. An effect on each part, a dependence between parts and an effect of their organization are different claims. For example, if two shifts need one specialist at the same time, their joint outcome depends on how that time is allocated. A claim about the improvement of one shift can be settled with the other shift's outcome still open.

#### E.13:4.4 - Require a Minimally Viable Value Slice

A minimally viable value slice gives the recipient enough grounds to judge the practical value claimed. For an expected consequence, relate the proposed change to the recipient's work and establish the conditions under which the consequence follows. Give the argument across the conditions claimed. A comparison or an observation can establish a premise or settle a question about the actual work observed. For a claim about actual improvement, examine use and the comparison needed to attribute the change.

Identify the grounds the value slice supplies, whose outcome it concerns and which variations its reasoning covers. A consequence of a binding obligation and an observed change in someone’s work support different claims.

A short account is sufficient when the recipient can recover the connection over the range in question. If a measure concerns a proxy, explain why it bears on the intended value.

A worked illustration can explain how a proposed repair would serve that value; it does not by itself establish an observed gain. Keep any claim about actual improvement within the comparison and evidence that support it.

**Would the change repay the effort?** For the same work and period compare the loss expected under each arrangement, including missed work, delay, new failure modes and the cost of changing and maintaining the arrangement. Keep costs on the side that incurs them. Combine only quantities on a justified common basis. For a finite partition of outcomes, multiply the mean loss in each group of positive probability by that probability and add the products. If the only change besides an extra check is a drop `d` in the probability of an error costing `L`, the expected saving per use is `d × L` less the extra cost per use. Count any initial cost once over the intended volume. Before acting on that saving, check each arrangement against the applicable limits and commitments. Keep only arrangements that respect them while they remain in force (§4.5).

**Could missing observations reverse the decision?** For a fixed population with one binary outcome per member, add the number of unverified outcomes to the verified successes for an upper limit. The verified successes give a lower limit. For a success rate divide by the same positive population size. Compare both limits with the threshold for that count or rate. Check how the rule treats equality. If they suggest different decisions, look for shared records or limits on the totals, match them to the same members and period, and check which assignments of the missing outcomes remain possible together. Only feasible assignments giving opposite answers establish that the evidence leaves the decision open.

When relying on a reduction in loss, what change in the frequency of error would justify the proposed effort? Check whether differences in reporting or selection alone could account for the observed change. A mechanism that could prevent a failure leaves open how often it would do so. To go from an observed group to a later population, as in the question left open at the end of §5, compare which people or cases enter, the conditions of the work and which outcomes are observed. Could the mix alone change the answer? For a mean over a finite partition, weight the group means by the later shares. Justify the mean for each group with positive share in that population. Where a group lacks support, try bounding its contribution. For a causal comparison check the grounds for carrying the effect across settings (C.28 §§4.4, 4.6).

#### E.13:4.5 - Repair by Value Movement

When the proxy has displaced the value, choose one or more of these repairs:

- where the governing rule permits it, change the proxy use from target/gate/incentive to orientation or bounded measure. If a binding requirement must change, propose the amendment under its authority and keep the current requirement in force until that amendment takes effect;
- for each quality at risk, decide when deterioration warrants intervention, what to change and who can act on which evidence.
- trace how someone could raise the measure while letting the intended value fall (§4.3). Try protecting the omitted work directly or changing what is counted, who checks it or how the score affects the work. Check whether the same loss or another can still occur and assess the effect on the intended value.
- split the claim: one measure report, one value claim, one assurance or gate claim if needed;
- narrow the claim to the consequence supported.

After any such repair, resume reliance when the repaired use is justified within the protected limits. Otherwise suspend that use and say what would reopen it.

##### E.13:4.5.1 - Can a rule based on these measures respect every required verdict?

**Who can refuse a poor proposal?** Start from what approval promises and [whose interests set the limits](../10-part-d---multi-scale-ethics-and-conflict-optimization/04-d-4---ethical-mediation-and-decision-use.md#d421---develop-and-compare-a-continuation). Follow work that deserves approval to the point where an assessor can stop it. What is actually visible there? Which changes should preserve that approval? A higher reading can be worse above a limit. Try to find a proposal that breaks the promise yet looks as good to every assessor. Each may be comparing it with a different success.

**Build a rule from the approvals owed.** For a guarantee include all ways a proposal can reach its assessors with what they would know by decision time. Trace each proposal through the observations, summaries and handovers that supply the checks. Enter one line per proposal and possible joint report, including errors, delays and missing readings as they can occur together. If an assessor can also see an earlier reading, include it in that assessor’s report. Use the same local report wherever that assessor sees the same information. For this finite calculation hold the reports and the path through the checks fixed. Work stops at the first refusal. Include what later checks would see if reached. Each check can use any rule on its own reports consistent with the promised comparisons. There are no quotas.

From the commitments and protected limits, independently of the proposed rule on the readings, derive which lines must pass and which must fail. If the verdict is required for a proposal whatever the report, include every possible line for it. Mark the required passes. Keep the required refusals for the conflict check below. Follow what those approvals commit the assessors to ([closure under joint implications](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms44---establish-the-gain-and-its-reach)). Here a case is one line in the review.

* A marked case requires approval of each of its local reports. The same report at the same check always gets the same verdict.
* Starting from each marked local report, mark every report at that check that the comparison rule treats as at least as good and requires to pass. Where improvement concerns the **work**, mark each required successor of a marked case even if all its readings change.
* When all its local reports have marks, mark the case. **Different passes can force those approvals together.**

Repeat these steps until no new marks appear.

Marking a case that must fail proves impossibility. Otherwise approve exactly the marked reports. Every mark is forced and the last rule accounts for every pass this produces. To implement this procedure efficiently, give each rule one conclusion and count its premise occurrences before processing any marks. List each occurrence under its premise. Queue the initial marks and the conclusions of rules with no premises. Add a mark to the queue only once. When processing it, subtract one from the corresponding count for each listed occurrence. Queue the conclusion of any rule whose count reaches zero unless you have already queued it. Each occurrence is processed at most once. With indexed lists this takes time linear in the numbers of possible marks, rules and premise occurrences. Listing them all may be unaffordable. One forced chain can expose a conflict. If *some* proposal must be guaranteed to pass, choose one and mark all its possible lines before propagating. One complete consistent branch suffices for possibility. To prove impossibility exclude every allowed branch.

**When only local improvements apply**, take fixed comparisons on each measure that include equality and are transitive. The following three results use this restriction.

**One decision on ordered measures.** Even on continuous scales, pass exactly those reports at least as good on every measure as **one and the same** required pass report. Every rule must include them, and transitivity keeps them closed under improvement. This is the [dominance principle in decision analysis](https://www.cs.put.poznan.pl/jstefanowski/pub/dominance.pdf) applied to the required verdicts. If a required refusal looks that good, no weights respecting those directions will help. Even without a conflict, [a single weighted sum can fail](../../library/reference/02-library-reference-1---one-connected-language-several-kinds-o.md#libraryreference1110---can-better-marks-force-a-worse-decision).

**Who needs which measures?** Compare each forbidden joint report with each compulsory one. List the measures where the former falls short or is incomparable. One check can separate the verdicts exactly when it retains a measure from each list. For separate checks on subsets of the same measures, each forbidden report needs **one check** seeing a measure from **every** list for that report. Only then is its local report unmarked there. Another check may stop another report. With equality alone this yields [selection by distinguishable inputs](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c40421---which-part-of-the-search-must-we-be-able-to-change). If choices affect which reports can occur, [derive the lists again](../08-part-b---trans-disciplinary-reasoning-cluster/31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion).

**How much freedom can two checks retain?** Pair their local reports. Cross out forbidden combinations and every pair that could improve into one, including by equality. Even an unattainable pair can thus bar approving its two reports separately. Start with all required rows and columns. A crossed intersection rules them out. Otherwise keep all columns clear across the required rows. Then keep all rows clear across those columns ([C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). Expanding each list against only the original other list could admit a forbidden pair. Both lists respect improvement. If an improved report could turn a clear pair into a crossed one, the original pair could also improve into a forbidden one and would already be crossed. Every excluded column conflicts with a required row and every excluded row with a retained column. Neither list can grow while keeping the other. Expanding rows before columns can yield a different pair of lists. To maximize the number of approvals you may have to compare alternatives. For a possible additional pass add one attainable pair to any required pairs. For a guaranteed pass add all rows and columns the chosen proposal can produce. Check every intersection in the resulting lists before extending them.

**When improvement of the work also binds**, a new approval can force a different report through. Close again under **all** the implications after adding a proposed pass or changing what a check sees. Reject an extension that forces a forbidden case. Compare alternative extensions where the choice is open.

### E.13:5 - Archetypal Grounding

| Case | Proxy pressure | E.13 repair |
| --- | --- | --- |
| Pattern quality loop | All-`5` pattern-quality posture becomes the target. | Use the ordinal judgements in `E.21` to locate possible improvements. Revise the pattern where content or access can improve practice. Compare what a reader with the same preparation would have to find, learn or do under each wording. For a claim about actual effort, use evidence of comparable work (§4.4). |
| DRR review | Source rows and selected-locus tables grow while the decision remains vague. | Use `E.9.DA`; the DRR improves only when selected answer, source payload, or first drafting action improves. |
| Safety dashboard | A lower incident count is used as proof of safety. | Split measure, reporting behavior, unreported hazard, and safety assurance; use the safety/assurance pattern for the stronger claim. |
| AI reward model | A model gets higher reward or judge score by exploiting the specification. | Treat the score as proxy; inspect unmeasured intended outcome and blocked value dimensions. |
| Manufacturing throughput | Throughput rises while rework, fatigue, or latent defect risk rises. | Check delivered usable output and apply agreed limits to rework, fatigue and detected defects. Assess the risk of undetected defects separately. |

Suppose the press shop counts stamped blanks leaving the press, while its customer accepts sealed units that pass inspection by 16:00. Compare two complete shifts on that basis. The press count rises from 100 to 120. The dispatch records include the customer’s acknowledgements of receipt and acceptance by 16:00: 95 sealed units on the first day and 80 on the second. As the output of the stamping operation, the extra 20 blanks support a claim about that operation. Using the accepted dispatch count as the measure of the whole service, the customer received 15 fewer usable units by the deadline. To attribute the drop to stamping, rework or another operation, trace the units affected and establish what would have happened under the alternative.

**Will a check save time (§4.4)?** A wrong dispatch costs 20 minutes and an extra check costs one minute per dispatch. If the check reduces the probability of a wrong dispatch by at least 0.1 in the intended work, the expected net saving is at least one minute per dispatch, with other costs unchanged. Describing how the check might catch an error identifies the mechanism. For the saving, establish the probability difference or a sufficient bound. A decline in recorded errors can also reflect changes in staffing, reporting or the jobs accepted.

**Which targets have we met (§4.4)?** For a course of twelve people, five verified successes, three verified failures and four unknown outcomes give five to nine successes. An at-least-40% target is met and an at-least-80% target is missed. Suppose all assignments of the missing outcomes are possible. Two more successes leave the course below 60%, three put it above. A 60% target remains open. If another record already establishes at least three more successes, that target is met even if we cannot name the three. Reports of ease from the same respondents answer a question about their experience. A rate for future courses needs a basis covering those participants and conditions.

### E.13:6 - Bias-Annotation

E.13 rules out two substitutions. In proxy-for-value bias, the visible measure, score, evidence volume, review result, release posture, or dashboard state is treated as the practical value itself.

In evaluator-satisfaction bias, a team adds apparatus to satisfy an evaluation signal while the governed object, user work, safety, maintainability, or decision quality does not improve.

### E.13:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-E13-1` | The repair names the intended value or objective before the proxy. |
| `CC-E13-2` | The proxy or visible measure is typed by current use: orientation, measure, target, incentive, gate, release argument, decision driver, reputation signal, or repair target. |
| `CC-E13-3` | If a proxy improved, the repair asks what got worse and names checked loci or protected qualities. |
| `CC-E13-4` | The ground for the claimed value reaches the recipient, use and conditions named in the claim. Where it reaches only part, identify that part and what would support the wider claim. |
| `CC-E13-5` | The repair does not treat evaluation values, source counts, review praise, all-`5` posture, assurance level, or release status as value by itself. |
| `CC-E13-6` | Stronger claims are governed by their direct patterns: measurement by `C.16`; quality evaluation by `E.21`, `E.9.DA`, or `E.2.DA`; assurance by `B.3`; gate passage by `A.21`; choice among options by `C.11`; decision authority by the applicable domain rule; and value and proxy alignment here. |
| `CC-E13-7` | Check the effect of the repair on the intended use and on protected qualities. State what permits continued reliance or requires a change or suspension. |

### E.13:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Score as value | A higher score is reported as practical improvement. | Name intended value, proxy use, and value slice. |
| All-`5` targeting | A pattern or DRR is rewritten to make every coordinate defensible as `5`. | Use each judgement to locate what needs improvement. Check what the change would cost the other qualities you need to protect. |
| Source-count proof | More citations or source rows are treated as better decision quality. | Ask what changed in the substance of the decision. |
| Dashboard myopia | A visible dashboard metric improves while unmeasured harm rises. | Who depends on the work? Compare what happens to them with what the dashboard counts. Who might be turned away before counting starts, or bear a cost the figures leave out (§4.3)? What loss would call for action, what could reveal it and who could act in time? |
| Proxy as gate authority | A proxy is treated as authority for release or gate passage without satisfying the rule that governs that decision. | Apply the governing release rule for release, `A.21` for gate passage, and `B.3` for an assurance claim; keep proxy use bounded. |
| Unsupported payoff | A passage promises a gain without showing why it follows for the recipient or what happened in use. | Supply the missing connection or observation. Limit the conclusion to what those grounds support. |

### E.13:12 - Consequences

- FPF can use scores and metrics without making them the object of optimization.
- Improvement loops gain a simple value-proxy stop condition.
- An expected consequence can follow from the structure of the work. A claim about achieved improvement needs evidence of the work and an appropriate comparison.
- Some attractive proxy improvements are rejected, split, or lowered.
- When a visible measure becomes a target, incentive or reason to release or repair something, allow for the cost of checking its connection to value. Include the effort of tracing what each assessor can see and which comparisons they must respect. Together these can force approval of a proposal the assessors must refuse (§4.5.1).

### E.13:9 - Rationale

FPF needs measurement, evaluation, assurance, and release checks as instruments for pursuing practical value. `E.13` keeps the visible instrument attached to the intended value and asks whether the value survives optimization pressure.

To repair a Goodhart-style failure, restore the relation among the intended value, the proxy, its use, the protected qualities, and the grounds for the expected benefit or the evidence of improvement in use. Adding another large audit cannot by itself restore that relation.

### E.13:10 - SoTA-Echoing

| Claim | Source lineage | Local adoption |
| --- | --- | --- |
| A measure used for decision or control can corrupt the process it monitors. | [Campbell, *Assessing the Impact of Planned Social Change* (1976), pp. 49–52](https://www.humanlearning.systems/uploads/08%20Assessing%20the%20Impact%20of%20Planned%20Social%20Change.pdf), a historical account of indicator pressure and distortion. | `CurrentProxyUse` distinguishes measure, target, incentive, gate, and release argument. |
| Proxy optimization has distinct failure modes. | [Manheim and Garrabrant, *Categorizing Variants of Goodhart's Law* (2018/2019)](https://arxiv.org/abs/1803.04585), distinguishing mechanisms of harmful proxy overoptimization. | `WhatGotWorse` and protected qualities direct attention to harm. Protecting a quality also takes action. |
| Measures can replace the strategic construct in decision makers' minds. | [Choi, Hecht and Tayler, *Lost in Translation* (2012)](https://scholarsarchive.byu.edu/facpub/8208/), on strategy surrogation and incentive compensation. | The proxy is never named as the value; the intended value is named first. |
| Optimizing an imperfect reward or specification can satisfy the formal signal while missing the intended outcome. | [Skalse et al., *Defining and Characterizing Reward Hacking* (2022)](https://arxiv.org/abs/2209.13085), a formal treatment of proxy and true reward divergence under stated policy assumptions. | Evaluation values, judge scores, and all-`5` posture are treated as proxies that require value-slice and protected-quality checks. |
| Useful measures should be derived from goals and questions. | [Basili, Caldiera and Rombach, *The Goal Question Metric Approach*](https://www.cs.umd.edu/~mvz/handouts/gqm.pdf), deriving measurement from goals, questions and interpretation context. | E.13 asks for intended value/objective before proxy and asks which decision or work the proxy affects. |
| Human values require stakeholder and use-context inquiry, not only formal metrics. | [Value Sensitive Design's tripartite methodology](https://vsdesign.org/vsd/), connecting stakeholder values with conceptual, empirical and technical investigations. | The minimally viable value slice may include user, operator, manager, safety, or affected-stakeholder evidence when those values are live. |

### E.13:11 - Relations

- **Implements:** `E.2` Pillar `P7 Pragmatic Utility`.
- **Complements:** `E.12` for cognitive ergonomics and `E.14` for human-facing working models.
- **Coordinates with:** `E.8` for authoring practical-payoff claims, `E.19` for review/admission proxy-to-value checks, `E.22`/`E.23` for improvement framing and repeated improvement loops, `C.16` for measurement admissibility, `C.25` for engineering quality-family endpoints, `E.21` for pattern quality, `E.9.DA` for DRR adequacy, `E.2.DA` for whole-FPF Pillar adequacy, `B.3` for assurance, `A.21` for gate passage, `C.11` for decisions, and `A.10` for evidence.
- **Used by:** improvement loops, release checks, pattern reviews, dashboards, metric-driven work, AI reward or judge-score cases, and any project where visible performance may displace intended value.

### E.13:End
