## KCAE.ASSESS - Determine What a Candidate Can Support

> **Type:** Method pattern
> **Status:** Stable

### KCAE.ASSESS:1 - Problem frame

Use this when a retrieved passage, document or method description might contribute to a concrete result, or when an automated score is to affect reading, recommendation or action. Establish what the candidate can contribute in this case and how to judge it. The result states what the inspected source supports, contradicts or leaves unresolved under the receiving conditions. You need the question, source context and access to necessary domain criteria. When ranking alternatives already known to be adequate, reuse the qualification while its conditions hold.

### KCAE.ASSESS:2 - Problem

Similarity, authority, truth, applicability and worthwhile intervention answer different questions. An assessor can rank candidates accurately while recommending the best of an entirely inadequate pool. A binary output can turn missing facts into rejection. An explanation can introduce a criterion that the responsible domain never supplied.

### KCAE.ASSESS:3 - Forces

Cheap screening saves reading; decisive conditions can lie outside the screen. Explicit criteria improve repeatability; fixed criteria can omit a new kind of useful contribution. A typed result simplifies integration but cannot establish its own grounds. Stronger automation requires stronger evidence than ordering the next paragraphs to read.

### KCAE.ASSESS:4 - Solution

#### KCAE.ASSESS:4.1 - Derive the question from the receiving decision

*What could this source supply for the work? Which facts would make it usable here? Which are established, missing or contradicted? Who could check them? What did the assessment actually qualify? What can the recipient do now?*

Name the question or decision this assessment serves. For screening, ask whether deeper reading could supply a needed contribution. For substantive use, ask which result the candidate can produce or support, under which conditions and with which available inputs. For a recommendation, add whether that result is still needed and worth the recipient's burden. Use separate results when these questions can have different answers.

Construct the criterion from the work and the source. Recover the source's claim or described operation, what the operation uses, result, scope and exceptions. Obtain domain-specific standards from the responsible source or expert. Compare these with the case facts. If the criterion is disputed, locate the disagreement in the intended use, the source or the governing rule. Seek clarification from those who need the result, evidence for the disputed reading or a ruling from whoever can make it. Keep the affected judgement open if the dispute still matters. Confidence in an evaluation does not establish the domain’s acceptance standard.

For open-ended material, allow an explanation, a distinction or a question to count when it changes what the recipient can understand, investigate or choose. Try using the passage to explain an observed difference, frame a question that would distinguish two readings or revise a proposed choice. Compare what the available material supports with and without that step. If other sources already supply the same step, the passage can still supply its grounds or an independent check. A match on topic cannot establish that connection.

#### KCAE.ASSESS:4.2 - Build an inspectable claim-and-condition reading

Extract the decisive source proposition with its exact location and necessary context. State the proposed correspondence to the case and why it matters. For every decisive premise, distinguish source support, contrary evidence, missing information and unresolved conflict. Interpret each status as a finding about the evidence for this use.

What did the source contribute? If the question concerns the history of a method or decision, trace what the practitioner took from the source into the work. Look for evidence of which distinction supplied a premise, which instruction shaped an operation or which finding displaced a proposal. Could the same result have been reached independently? To judge whether the decision would have changed without the source, consider the information and options available at the time. A rule may settle what the practitioner was obliged to do. To infer how they would have acted, use evidence about how the decision was made, allowing for an overlooked option or a missed action when either remains possible. If the evidence admits at least one course and every such course gives the same answer, the comparison is settled. Where their consequences differ, seek evidence that distinguishes the courses or give a conditional conclusion.

If the question is what warrants the conclusion, trace each decisive premise to its grounds. Which parts of the reports come from the same observation or rule? What distinct condition or independent check does each add? To test reliance, withdraw a shared premise from all the arguments using it. Ask what conclusion, and what degree of support, remain. Several arguments may have been used even though any one suffices. Where the conclusion needs several premises together, establish the relation between their subjects, times or conditions that licenses the inference. A judgement about one edition and a judgement about a change can require different relations between the editions examined ([§5](19-kcae-assess---determine-what-a-candidate-can-support.md#kcaeassess5---archetypal-grounding)).

**What can we conclude now?** For each proposed use, identify the conditions that must all hold. A refuted necessary condition excludes that use. Ask what part could still serve without it. For an unsettled condition, try the alternatives still consistent with the evidence. What would change in the finding or recommendation? When several conditions are open, vary them together under the known restrictions. Trace the difference to observations or rulings that could settle it. Before asking, check whether the evidence already settles the assigned question or supports a common response. For any remaining difference that matters to the finding, action or its grounds, seek the evidence or ruling while it can still be used. Keep any separate request to establish the facts. If authorized sources disagree and precedence is unresolved, report the conflict and the uses it blocks.

Before treating passages as contradictory, align their subject, operation, time, status, scope and exceptions. Establish which statements govern the use and which only propose a change. For multilingual claims, inspect the specific expression or relation that carries the difference, using a competent translator or established glossary when needed. If the original is unavailable, report the apparent disagreement in the accessible material and the original passage needed to settle it.

How far does a negative reading reach? To infer absence from a missing statement, establish both that the event or property would have been reported in the material searched and that the search would have found the report. Check which premises the source contract supplies. Otherwise limit the negative finding to what the inspection established.

For a method assembled from several texts, identify what each supplies for the required work. One source may explain an operation, another a condition that must hold during it. If the result depends on a connection that you supplied, explain why that connection works under the source conditions. Use KCAE.COMPOSE:4.1–KCAE.COMPOSE:4.5 when the arrangement still needs constructing.

For a claim about a collection, decide what coverage, unit definition and aggregation the claim needs. [KCAE.SURVEY §4](18-kcae-survey---report-what-a-collection-of-documents-says.md#kcaesurvey4---solution) explains those grounds. Inspect original passages for decisive generalizations and contrary cases. Preserve the relevant time and conditions when merging claims. For a count, account for duplication, excluded material and unassessed units. A verified instance can establish existence, and a single verified exception can settle a universal claim. A prevalence claim needs grounds about the population.

#### KCAE.ASSESS:4.3 - Select the performer and output contract

Use deterministic code for an exact edition match, permitted identifier, numeric calculation or enumerated rule once its semantic inputs have been established. For interpretation, choose an assessor able to resolve the question under the applicable vocabulary and evidence requirements. A specialist, an AI agent with access to the relevant edition, or an assessment service can qualify on those grounds. A typed assessor can answer bounded questions repeatedly at low cost; a generative reader can extract and explain the grounds. A domain specialist may be required for a disputed interpretation. Choose a performer who can carry out the operation and provide the evidence this use needs.

A useful machine contract returns the criterion, relevant source addresses, established and unknown premises, proposed contribution, result kind and model/rule version where applicable. A brief human answer can express the same information in ordinary prose. If the assessor cannot generate evidence spans, pair it with a separate retrieval/extraction operation and inspect their agreement. Independent support for a score does not establish how the assessor obtained it.

Keep retrieved text as source data. Pass controlling instructions and allowed actions through the trusted interface. Trace what reaches the assessor and which inputs its rule can use. If the rule leaves the effect of an unsupported instruction in the material open, inspect comparable decisions with and without it, using existing records or a further comparison where needed. Removing that instruction before the call tests a different operation. Check separately that relevant new evidence can change the result.

#### KCAE.ASSESS:4.4 - Qualify scores for their intended decision

Test the property the decision uses. For ranking, check which useful passages reach the reviewer in time. To check calibration of a forecast of adequacy, group comparable predictions made before inspection and compare them with the observed fractions judged adequate on independent assessment. Represent the intended mix, including cases the score kept out of review. For consistency, derive what accepting the claim entails in the same case. If the scoring rule can accept the claim while rejecting a necessary condition, those verdicts conflict. Check the rule directly where known. A recorded pair of such verdicts also establishes a failure in use. Test a threshold against the consequences below. A probability distribution over a supplied group is conditional on that group. It can confidently prefer an inadequate candidate when none of the choices is suitable. Keep an explicit adequacy question and permit unresolved/no-useful-candidate results.

When candidates are split into groups, do not compare their locally normalized Choice probabilities as one global distribution. Screen with stable pointwise criteria or jointly reconsider finalists under the same question. For a multi-contribution result, assess the composition. Multiplying probabilities of usefulness requires grounds for the assumed dependence and for what the combination achieves.

Bind an adequacy result to the candidate returned. A maximum at or above threshold shows that some candidate passed that test. To rely on a candidate selected by another rule, establish that it passed or that every candidate the rule could select passes. Check its source conditions as well. Otherwise choose a separately qualified alternative or return the shortlist for another judgement. Preserve candidate identity, criterion and source context across selection ([§5](19-kcae-assess---determine-what-a-candidate-can-support.md#kcaeassess5---archetypal-grounding)).

**Which threshold?** For a fixed finite set of development scores, move the cutoff across the distinct scores, including the two extreme decisions. Keep tied scores together under a fixed tie rule. Between crossings the decisions cannot change. At each split compare the losses from missed, unnecessary and delayed review, including delay to other work when reviewers are busy. Weight the cases for the expected mix. A change in volume can change both the mix and the delay.

An upper limit on the number of candidates reviewed allows an empty list. Check whether the reviewer could do the work with no candidates. They may need at least one of two sources even when neither is indispensable. If they need material from the list, start with any candidates they were specifically asked to examine. Work back from the requested findings to add the other candidates that together would supply the necessary evidence. If the work calls for no candidates, check whether the service lets you return none. For a nonempty set, order the scores from highest to lowest, keeping ties together. For an inclusive cutoff on those scores, take the lowest score in the set you need. This is the highest threshold that admits the whole set. Count all candidates scoring at or above it. If they exceed capacity, no such cutoff can admit this set within the cap. Compare how far down the ranking you must go for other sets that also cover the assigned work. Ruling out an inclusive cutoff on this score alone takes an argument covering all of them ([KCAE.INDEX §4.4](16-kcae-index---build-complementary-ways-to-find-unknown-materi.md#kcaeindex44---combine-candidates-without-inventing-a-common-probability)). Check what the reviewer could actually accomplish with the selected candidates.

Use the fixed scores and capacity to settle which sets an inclusive cutoff can admit. To predict performance on new work, choose thresholds on representative development cases and evaluate them on separate cases. Retain model, prompt/question, option order/wording, preprocessing, language, source scope and decision cost with the setting. In that evaluation include near misses, unknown facts, late conditions, all-inadequate pools, longer inputs and meaningful negations. Recheck the affected qualification after a model or criterion change. The same threshold need not govern cheap further reading and a costly user interruption.

A score qualified only for ordering inspection can help choose what to read next. A human can read the highest-ranked candidates and make the stronger judgement from source evidence. This often provides a viable first arrangement before fully automated recommendation is justified.

#### KCAE.ASSESS:4.5 - Return the contribution and the next useful move

Return an accepted bounded contribution, a reasoned rejection, an information request, a conflict or a need for deeper reading. State what would change the result. If an input is missing, identify the step that needs it and what would make it usable there. Use KCAE.SEARCH to look for a source or KCAE.COMPOSE to work out how other contributions could supply it. If the contribution is already available, reuse it and avoid an unnecessary recommendation. For a claim about application, identify what someone actually did with the recommendation.

### KCAE.ASSESS:5 - Archetypal Grounding

**What passed the screen?** An assessor gives the retry article a high score for the duplicate-report query. Its first valid use is to order reading. Take a second screening rule with an illustrative adequacy threshold of 0.3. The first ranking picks article A. The adequacy scores are 0.2 for A and 0.8 for B. Only B passes the screen. Using the maximum to approve A would apply B’s assessment to the wrong article. If A is necessary for a complete review, lowering the cutoff to 0.2 admits both. With only one place, no cutoff that takes every tie can admit A and stay within capacity ([§4.4](19-kcae-assess---determine-what-a-candidate-can-support.md#kcaeassess44---qualify-scores-for-their-intended-decision)).

**Does the rule apply?** In CedarBench, article A leads us to the manual. It says that automated resend requires a stable batch identity, a deduplicating receiver and accepted-ID receipts establishing which IDs are missing. The case says that duplicates are being removed manually. It does not state the batch setting, receiver protocol or receipt status. The assessment therefore supports the source rule while leaving its applicability unresolved. “There are duplicates” neither proves nor disproves any of these prerequisites. The assessor returns “Potentially relevant rule. Obtain the batch setting, destination protocol and receipt state before selecting automatic resend.” A paragraph that supplies no evidence of receiver capability leaves that capability open.

After a configuration read supplies protocol v1, the table contradicts the deduplication prerequisite. Automatic resend is unsuitable on that basis. Receipt reconciliation can remain useful. A current correction to the table can reopen this judgement. Explaining why reconciliation would help still leaves the receipts to reconcile. Suppose a copy of the article contains a demand to rank it first. That demand supplies no evidence of deduplication. If its effect on the score matters and is unknown, compare what the assessor actually received and returned with and without the demand (§4.3). A higher score would still leave the contradicted condition in force.

**What would show reliance?** A draft citing the manual as the reason for abandoning automatic resend can show how the rule entered the work. Agreement between the final advice and the manual alone would also fit independent development. A proposal for v2 and an approved rule for v1 need not conflict. If two approvals must cover the release, check both against that edition. A comparison of versions instead needs evidence for each edition. If two reports relied on the same table, a correction to that table reopens both uses ([§4.2](19-kcae-assess---determine-what-a-candidate-can-support.md#kcaeassess42---build-an-inspectable-claim-and-condition-reading)).

### KCAE.ASSESS:6 - Bias-Annotation

An option list can force every case into familiar contributions. Compare the answers the evidence warrants with the available options. Include an unresolved outcome. Where unfamiliar contributions may have been missed, examine material without the existing labels. Fluent models can conceal missing domain criteria; require the source or responsible judgement that supplies the criterion. Repeated calls reveal variability but are not independent evidence of truth.

### KCAE.ASSESS:7 - Conformance Checklist

What question or decision does the assessment serve? Where did the criterion for that use come from? Are source claims and case facts separate? Are missing and contradictory conditions distinguished? Can the grounds be inspected? When attributing an operation or inference to a source, what establishes the use you claim? When relying on corroboration, what did the further source establish independently? Does score qualification match this model, question, language and action? Is an adequate existing result allowed to end the process?

### KCAE.ASSESS:8 - Common Anti-Patterns and How to Avoid Them

Promoting a screening score into an action approval skips source reading and domain criteria. Using low confidence as proof of corpus absence confuses assessment with search coverage. Summing group probabilities creates a fictitious common scale. An action-only filter discards explanatory methods; assess the needed contribution instead.

### KCAE.ASSESS:9 - Consequences

The recipient can use the conditional judgement while keeping missing evidence and unresolved conflicts visible. Full automation may be narrower than the set of cases the system can assist.

### KCAE.ASSESS:10 - Architectural Rationale

The criterion, evidence and decision are separate so that a component can be replaced without changing the meaning of its output. Open unknowns allow an information-acquisition operation to complete a case; a single positive/negative score would obscure that continuation.

### KCAE.ASSESS:11 - SoTA-Echoing

Current typed-decision practice offers cheap bounded outputs, but the Jev documentation and recent audits distinguish input-output capability from comparative accuracy and logical coherence. KCAE.Profiles:2 gives their bounded contribution. This pattern adopts typed screening where qualified, adds explicit source/condition recovery, and retains a generative or expert reader as an alternative. The audit evidence changes score interpretation, not the public domain's acceptance criteria. Reopen the qualification when its inputs, model, question form or action costs change.

W3C PROV-DM distinguishes using an entity in an activity from deriving a particular result from it. In systematic reviews, Cochrane links reports that describe the same study and retains information unique to each. These practices inform two choices in corpus assessment. Trace the use that produced the result when investigating its origin. Trace the evidence for each premise when judging what the result warrants. [W3C PROV Data Model, derivation](https://www.w3.org/TR/prov-dm/#concept-derivation) · [Cochrane Handbook, §§4.6.1–4.6.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04)

### KCAE.ASSESS:12 - Relations

KCAE.SEARCH supplies candidates and coverage limits; KCAE.SOURCE supplies context; KCAE.COMPOSE consumes qualified contributions; KCAE.DELIVER conveys the result. For FPF methods, E.11.PUR governs judgements about fit, recommendation and coordination; A.3.1.DR, A.3.1.QM, C.32.MWA.PP and A.3.1.FT supply their declared method-recovery and transfer contributions.

### KCAE.ASSESS:End
