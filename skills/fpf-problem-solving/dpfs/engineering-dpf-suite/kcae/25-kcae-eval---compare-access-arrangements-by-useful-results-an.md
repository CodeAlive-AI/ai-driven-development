## KCAE.EVAL - Compare Access Arrangements by Useful Results and Full Cost

> **Type:** Method pattern
> **Status:** Stable

### KCAE.EVAL:1 - Problem frame

**Use this when** adopting, replacing or repairing an access arrangement requires evidence of its practical gain, or a failure needs attribution to the operation that can be repaired. A benchmark score, successful API call or convincing demonstration cannot answer every such question.

The result can identify where access failed or support a decision to adopt, retain, change or stop an arrangement. Do not run a large study for a harmless reversible lookup whose adequacy is already inspectable. Scale the comparison to the consequence and uncertainty of the question or choice at stake.

### KCAE.EVAL:2 - Problem

Retrieval can improve while the final answer remains wrong. A better assessor can appear worse because it receives poorer candidates. An inexpensive model can raise human review or refresh costs. A synthetic test set derived from the same summaries as the index can hide the distinctions the arrangement was meant to recover.

### KCAE.EVAL:3 - Forces

Real episodes have greater practical relevance and less convenient labels. Whole-use comparisons establish value but can hide the cause. Controlled component comparisons explain a difference but narrow its reach. Broad coverage, independent judging and repeated trials consume the same resources the system is meant to save.

### KCAE.EVAL:4 - Solution

#### KCAE.EVAL:4.1 - State the decision and serious alternatives

*Where did the answer first lose something the recipient needed? If that is the whole question, trace the attempt and test competing explanations (§4.4). For a proposed change, what would we change, compared with what? What has to reach the recipient and at what cost? Where could the change make a difference? Which cases could still reverse the choice? What should we repair or keep, and when should we compare again?*

Recover the receiving use, population, corpus editions, permitted data flows and adoption consequence from KCAE.USE. For a comparison, choose a credible arrangement a capable practitioner would use, including the incumbent where relevant. A threshold question can be settled by direct evidence or a bound on the arrangement in question. Depending on the work, a credible alternative may be manual reading, exact or lexical search, a hybrid retriever, an established long-context workflow or a competent existing agent. A weak toy baseline makes an addition easy to justify and hard to trust.

For a gain attributed to a change, state the proposed difference and compare complete feasible arrangements, including the required extraction, source reading, assessment and delivery. Keep common components, instructions and sources equal when the question is one component's contribution. When other changes cannot be excluded, identify them and limit attribution to the combination tested.

Choose whether the decision requires better useful results at a fixed resource boundary, lower cost at a required quality, or a transparent tradeoff. Keep non-negotiable permission and safety constraints separate from preferences. Exclude infeasible alternatives before comparing costs.

#### KCAE.EVAL:4.2 - Build episodes that can defeat the design

Use episodes when the remaining question concerns what readers or services can actually obtain, when they can distinguish the competing arrangements, or when an episode is itself required. An established access restriction or a reliable upper bound on service time may already settle its corresponding question. For an empirical evaluation, use actual episodes where access permits, or independently construct cases representing the intended conditions. Retain the original request, relevant sources, case facts and required result. To estimate performance on new work, keep evaluation cases independent of those used to design queries or tune thresholds, accounting for near duplicates.

When work episodes or test cases are needed, select challenges from the uses the evaluation must cover. They can include unknown source names, cross-language wording, useful non-pattern prose, distant prerequisites, misleading vocabulary, an important exception, missing facts and no useful corpus contribution. Where the service promises to recognize that it cannot help, include naturally answerless cases from the receiving work. Add source changes, stale indexes, revoked access and partial availability when the intended installation must handle them. Select proportions from the expected workload or report separate strata. Establish how a deliberately balanced test set relates to that workload before combining the results.

The reference set may be incomplete. Pool candidates from several credible routes and obtain source-based judgements from appropriate readers. Sample beyond the pool where practical. Keep unjudged material separate from material found irrelevant. When several answers can serve the work, judge sufficiency and conditions. Exact agreement with one preferred answer can miss a useful alternative.

**Which judgements could reverse a comparison?** Suppose two searches cover the same finite population under the same criterion and we compare the numbers of distinct relevant units found. Give every unit the same identity and relevance decision in both searches. Units found by both or by neither contribute zero to the difference. Start with the difference for the judged units, first search minus second. For a lower bound subtract the number of unjudged units found only by the second. For an upper bound add the number found only by the first. Each of these units can change the difference by at most one in its direction. Both bounds are attainable if all assignments of relevance to the unjudged units remain possible.

Use the same comparison for the *order* of recall when both fractions have the same positive denominator. If the range spans outcomes that change the decision, which judgements could settle the relevance of units found by just one route? With independent judgements, examine those units directly. With linked judgements, apply the constraints to all compatible assignments. Even a unit found by both searches can then settle the comparison by determining the relevance of another unit. The amount of recall still depends on how many relevant units there are in all. For an empty relevant population, assess the promised behaviour on an unanswerable question separately. [Does a gain in recall settle adoption?](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval51---which-passage-could-reverse-the-comparison)

Synthetic questions generated from an index can be useful development probes. Keep that origin visible and do not use them as the only evidence that the same index finds unfamiliar distinctions. Check the languages and forms of negation and qualification that affect the decision in each intended use.

For a broad synthesis, vary the underlying evidence independently of its presentation. When counting current positions of distinct respondents, duplicating an old edition or adding an overlapping summary must not create another respondent or inflate the count. To count files or mentions, use the corresponding unit instead. A new current counterexample or changed qualifying note must be able to alter the claim it defeats. Inspect whether a rare consequential position survives the map, reduction and delivery, and whether unknown membership remains unknown. Compare the final claims with original-source coding on a manageable dossier. A count of processed summaries alone leaves this question open. [KCAE.SURVEY §5.1](18-kcae-survey---report-what-a-collection-of-documents-says.md#kcaesurvey51---one-consultation-two-summaries) provides a constructed example, not an empirical success rate.

#### KCAE.EVAL:4.3 - Observe the complete useful result and full cost

For performance in use, examine what the arrangement enabled the recipient to obtain. A correct explanation, a usable conditional proposal, the missing fact that determines the next action or a completed application can each be the required result. Use an existing adequate record or obtain the judgement of the recipient or a qualified assessor. For a commission requiring independent acceptance, establish the agreed decision by an assessor who meets the applicable authority and independence conditions. An earlier acceptance can suffice when its scope and terms cover this use. Examine omissions or unsupported advice that could change that use.

**Who made the choice?** Establish the help that will be available in the intended use. For a claim about continuing once help ends, withdraw the assistance that will cease. Leave available everything the participant can still use, including what they were entitled and able to retain. Which choices must they now make for themselves? To test whether they can discover something already supplied, give them a comparable new task before anyone supplies that part of the answer. For a claim of learning, compare with earlier ability and examine other changes that could account for the gain. [Who selected the source?](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval5---archetypal-grounding)

Where costs enter the decision, measure or bound the relevant costs over its horizon, including preparation, extraction repair, indexing, storage, refresh, all model/tool calls, latency distribution, main-context consumption, human reading, interruptions, follow-up questions, application and recovery. Report total model input separately from residual main-window capacity. Report medians together with tails or failures where those change adoption. Support empirical claims with observations. State the assumptions behind any estimated costs or results.

For paired episodes, compare alternatives on the same case where this does not contaminate the reader. When the first exposure teaches the answer, compare first encounters across comparable recipients. Randomising order alone leaves that learning in place. Keep the judge's criteria independent of the preferred implementation. If a model judges outputs, test its agreement and failure cases against source-grounded human or otherwise competent judgement; do not assume self-evaluation is neutral.

Report uncertainty appropriate to the data and decision. Observing a mechanism run on a few deliberately chosen inputs establishes what ran and which failures occurred on those inputs. Estimating a population success rate requires grounds for the sampling and uncertainty. A small trial may justify a reversible next trial.

#### KCAE.EVAL:4.4 - Isolate the failed contribution before repairing

Work back from the missing or incorrect result. At each step compare what could have reached the next participant with what they would have needed. A condition may already be absent from the input, may have been overlooked or may have been dropped on delivery. To distinguish explanations that would change the finding or repair, vary the suspected contribution while holding the other relevant choices and conditions fixed. To locate the earlier failure, ask which explanations the original evidence and the comparison together rule out. A replay alone may show only what works now.

- Supply an adequate source to the same assessor and delivery path, then compare with the original run. Was the source already among the candidates? Did the assessor receive its qualifying passage in usable form? What part of the judgement reached the recipient? If adding a previously absent candidate restores the result with the other relevant conditions held fixed, candidate availability contributed to the failure. Moving an existing passage into view or drawing attention to it tests a different change. Where several conditions changed together, report what the combined change achieved and what remains unlocated.
- Hold the candidate pool and source context fixed while comparing assessors. This separates candidate availability from ranking and condition judgement.
- Hold a qualified contribution fixed while varying delivery. A recipient who cannot recover or use the contribution can then expose omitted context, excessive compression, unavailable tools or missing preparation.
- Hold the source snapshot and queries fixed while varying representation or route. Inspect not only aggregate retrieval scores but unique useful discoveries and unique harmful omissions.
- Replay a controlled source change through build, persistence, reload and use. Compare the affected result with unchanged controls.
- Hold inquiry content fixed while changing the encounter occasion. Observe interruption and uptake, not merely whether a notification was sent.

These substitutions diagnose an operation under controlled inputs. They do not prove that the repaired whole will produce those inputs naturally. Follow the changed result back to the receiving use. Reuse a still applicable guarantee or observation. Re-run that use when its outcome remains open or a new run was commissioned. To estimate a combined gain, compare the working combination with the same baseline. A change in one component can alter the input or cost of using another. [Try following an added source into the answer](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval5---archetypal-grounding).

For an encounter implemented with retried events and stored claims, interrupt the implementation after claiming work, during execution and after committing the result. Present a concurrent duplicate and a later completed duplicate. Observe whether unfinished work has an actual continuation, whether a stale owner can publish, and whether an external effect can be repeated or remains unknown. A constructed state trace can expose a missing branch. It does not establish a real database's atomicity, scheduler behavior or recipient idempotency. Keep those implementation questions separate from a classifier's inquiry quality.

#### KCAE.EVAL:4.5 - Qualify scores for the decision they control

For retrieval, recall over known relevant units, rank-sensitive measures and coverage can help diagnose finding. Their meaning depends on the judgement set. For screening, inspect false positives, false negatives, abstentions and unknown inputs at the proposed threshold. For claimed probabilities, test calibration on the relevant population and scoring event (KCAE.ASSESS §4.4). For example, compare the predicted probability of finding a usable article with how often a usable one was found under that search rule. Estimating acceptance of its advice needs observations of acceptance. For typed group choice, retain its within-group meaning; test logical relations among questions separately when the application depends on them.

For a threshold chosen from performance data, use the costs of missed and incorrect actions on the development set. A threshold prescribed by the receiving agreement is an input to the evaluation. Freeze the thresholds for the held-out comparison, or account explicitly for adaptive tuning. Include near-boundary cases and no-use outcomes. Include difficult cases drawn from the intended material as well as deliberate mismatches. A calibrated score cannot create missing source evidence or domain permission.

Test which candidate the service actually returns. Compare the ranking decision, the adequacy result for that candidate and the governing source conditions. Where these can diverge, vary them separately. Can the service qualify the selected candidate, choose a separately qualified alternative or abstain? Establish what the user would be entitled to conclude on each branch ([KCAE.ASSESS §5](19-kcae-assess---determine-what-a-candidate-can-support.md#kcaeassess5---archetypal-grounding)).

Use executable calculation for counts, ratios, confidence intervals or cost arithmetic where needed. Preserve denominators and the treatment of unknowns. Report “not assessed” separately from failure and success. If a metric cannot distinguish the practical failure that motivated the change, add an appropriate receiving-result observation rather than decorating the same metric.

#### KCAE.EVAL:4.6 - Make the adoption and refresh decision

Relate observed gains and losses to the original use. Keep the incumbent if it still delivers what recipients need within the limits on its use (§§4.1–4.3), fulfils any service obligations and the gain from changing it does not justify the cost of building and maintaining the alternative. For a narrower profile, check whether the gain in one stratum warrants the cost. Can you recognise that stratum before choosing and still serve the others? Change the source preparation, route, assessor, delivery, observer or memory indicated by the evidence. A source gap may require obtaining a source rather than improving retrieval.

Name what the evidence supports, what it leaves untested and which condition reopens the decision. A changed corpus, model, language population, authority rule, workload or privacy constraint can defeat the original comparison. Preserve an operational fallback and observation during a bounded rollout if that is the selected use. A favorable laboratory result alone is not deployment or human benefit.

### KCAE.EVAL:5 - Archetypal Grounding

Suppose CedarBench compares an existing hybrid search workflow with a proposed direct-block supplement on withheld support episodes. Cases include protocol ambiguity, old translations, useful table notes and naturally unsupported requests. Both alternatives use the same source snapshot, assessor, delivery and recipient rules. Include the proposed route’s additional call and maintenance costs in the comparison.

Suppose the correct exception appears when a reviewer supplies its source. Inspect the original run before choosing a repair. If the finder missed the source and adding that candidate under otherwise equivalent conditions restores the qualified answer, repair the finding route. If the candidate pool already contained it, find out whether the assessor saw the protocol v1 condition and how that condition figured in the judgement. A correct judgement whose delivery preserves only an upbeat first sentence calls for a delivery repair. If the original trace cannot distinguish these accounts, the manual result shows one workable arrangement. To test that contribution, change it alone. A replay can show its effect in the tested conditions. To locate the earlier failure, check whether the comparison also distinguishes what happened then. For adoption, use the evidence that covers the intended arrangement and its receiving conditions. Repeat the affected use where that evidence is missing or a new trial is commissioned. The supplement can bring in the exception and also overwhelm the assessor. If a shorter delivery saves space by dropping that same exception, it loses the very gain we need to assess ([§4.4](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval44---isolate-the-failed-contribution-before-repairing)).

The team may rely on its contracted search service while the contract holds. Does it have the ability to choose sources for itself afterwards? A trial in which the service chose the source can show how the team judged the material supplied. If the team can keep and use a licensed copy of the note, let it do so. For a new choice of source, observe the team from a comparable request whose source has yet to be chosen, with the permissions and aids the team will retain. The original delivery of advice may already have satisfied the order for advice. If we also changed the question wording or removed tools, we may have measured several changes together. Repeat the relevant comparison with the intended languages, particularly if an assessor qualified in English has to recognize a negated condition in a translation ([§4.3](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval43---observe-the-complete-useful-result-and-full-cost)).

A filter may exclude deliberately unrelated repositories and still miss the governing footnote in the right manual. Try a question where the candidate ranked first fails the threshold for adequacy and one further down passes. Also try a candidate above threshold that conflicts with the protocol in force. Which answer actually reaches the operator? The [screening decision](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval45---qualify-scores-for-the-decision-they-control) has to preserve the identity of the assessed article through delivery.

#### KCAE.EVAL:5.1 - Which passage could reverse the comparison?

For another decision, the engineer compares the hybrid route and the direct scan alone on one query. The scan finds two relevant passages the hybrid route missed. The hybrid route finds one relevant passage the scan missed and two more that have yet to be judged. All other passages occur on both lists or neither. The lead of the scan can be as large as one or as low as minus one ([§4.2](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval42---build-episodes-that-can-defeat-the-design)). With neither relevant the scan leads. With one relevant the two routes tie. With both relevant the hybrid route leads. Judging a passage found by both cannot by itself change that difference when all judgements are independent. Now suppose an edition rule makes the two unjudged passages applicable exactly when a third passage found by both routes applies. If all three count as relevant exactly when applicable, checking that shared passage settles the lead.

Now suppose the one already judged relevant and found only by the hybrid route is the only source for the applicable exception. The scan alone can have greater recall and still fail the receiving use. Compare the proposed combined service with the incumbent on the required answer, including the cost of finding and reading that passage ([§4.6](25-kcae-eval---compare-access-arrangements-by-useful-results-an.md#kcaeeval46---make-the-adoption-and-refresh-decision)).

### KCAE.EVAL:6 - Bias-Annotation

Authors tend to select examples their design can answer and count improvement where it is easiest to measure. Start from the receiving work and include natural failures and no-use cases. Avoid tuning on the final test, treating model agreement as independent truth, or omitting preparation and interruption costs. Readers can more reliably reuse a conclusion limited to the cases tested than a score that overstates the evidence.

### KCAE.EVAL:7 - Conformance Checklist

Which explanation of a failure or decision about adoption, assurance or repair does the evidence support? For a comparative claim, are the alternatives credible and their results and costs comparable? If new-use performance is at issue, could the evaluation expose a missing or unsupported answer, and was it independent of the development cases? If independent acceptance was commissioned, is the required decision established for this use? If a particular operation failed, does the evidence identify where intervention can help? After a repair, establish its effect on the receiving use. State which conditions the conclusion covers and what change would reopen it.

### KCAE.EVAL:8 - Common Anti-Patterns and How to Avoid Them

A green API test establishes interface behavior, not useful advice. A stronger retriever with a weaker prompt is not a clean model comparison. An oracle candidate trial is a diagnosis, not end-to-end performance. A gold-free case is not necessarily a true no-answer case; inspect its source basis. A cheap query does not make an expensive maintained service cheap.

### KCAE.EVAL:9 - Consequences

Engineering choices become revisable on evidence relevant to the receiving work. Some promising additions will be rejected or narrowed. Evaluation itself costs work. Reuse results that still apply. Inspect changes that could affect the finding, its grounds or the decision. Carry out any separately required check. Choose measures and cases for that use. The method requires neither every possible metric nor a fixed sample size.

### KCAE.EVAL:10 - Architectural Rationale

Evidence about the whole arrangement can settle whether it delivers a specified result, respects a restriction on access or meets a performance threshold. A claim of advantage depends on what another feasible arrangement would provide. Where a consequential failure still has several possible causes, controlled substitutions can identify which operation to change. Return that repair to the result its recipient needs.

### KCAE.EVAL:11 - SoTA-Echoing

AgentRetrievalBench contributes a concrete warning about natural no-gold retrieval and limited evidence from artificial controls. Typed-decision audits expose confounding and coherence questions that an output schema alone cannot resolve. KCAE.Reference:9 preserves their scope; neither establishes support-library efficacy. Classical information-retrieval evaluation remains useful for component diagnosis. This pattern adds receiving use, source change, reader sufficiency, encounter and full lifecycle cost to the adoption question. Reopen metrics when they cease to distinguish the failure that matters.

### KCAE.EVAL:12 - Relations

KCAE.USE supplies the decision and workload. Every other KCAE method supplies an operation that can be examined without making its local success the whole result. C.11.DUA supplies advice and evidence burden; A.3.1.FT supplies qualified method-transfer questions when transfer is claimed.

### KCAE.EVAL:End
