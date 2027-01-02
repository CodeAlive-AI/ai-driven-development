## C.17 - Characterising Generative Novelty and Value

**Type:** Evaluation and measurement-use pattern; normative where stated.

> **Status:** Stable

### C.17:0 - Use this when

Use C.17 to judge the novelty, usefulness or eligibility of a design, code change, theory, policy proposal, dated Work occurrence or finite candidate set. To judge surprise, compare the outcome with what the model led you to expect (§4.3). For a collection, check the coverage or spread of its members. For a search, distinguish what was tried from what was kept and when a viable result first became available (§§5.1–5.2).

For *learning progress*, *learned novelty*, or information gain described as *learning*, first resolve any hidden bearer or result through `E.10.LRN` and the direct result owner. Continue here if a question of novelty, use, surprise, creativity or other characterization remains.

**What changes in practice.** Replace a creativity label with a supported judgement. For novelty, compare the bearer with the relevant alternatives (§1.1). For usefulness, trace what it would let the recipient do. For eligibility, find the limits that govern this use and check their sources (§4.4). Give the difference or consequence, the evidence, uncertainty and limits. Stop if that qualitative answer meets the request and no further check is due. Another team can reuse it where those grounds still hold.

If a value matters, develop its coordinate. To compare profiles, for example by dominance, use a declared comparator. For later inspection preserve the grounds for each claim. Can the next team still reconstruct the comparison if a source withdraws (§4.1)?

**Not this pattern when.** For a missing alternative, first ask where it could have disappeared (§10). Use `C.40` to develop and examine a variation. If the means of producing the required change are themselves missing, start with [C.39.INV §4.1](106-c-39-inv---invent-a-method.md#c39inv41---work-back-to-the-change-you-need). Use `C.18` for the generation account and for Archive or Front maintenance. Use `C.19` to change pool treatment, `G.5` to declare selector-facing set results, `C.11` to make a choice and `A.13` to characterize agency or autonomy. Use C.17 to report characteristics and bounded conclusions, not to generate, retain, rank, approve, fund, enact, make a service promise, classify a person as creative, measure a person's creative capacity, organize a team, or prescribe a workflow.

Do not infer a person's or System's creative capacity from a C.17 result. Strong agency can still yield a weak result, while useful scaffolding can help produce a strong result; C.17 characterizes the bearer and evidence named in the claim.

### C.17:1 - The practitioner route

#### C.17:1.1 - Qualitative first move

Name the bearer and the judgement the reader needs. For novelty, identify a reference set and the supported difference. When you can choose the comparison basis, ask where an earlier instance would count against the novelty claim. Follow the feature or operation in question to work in which it could have appeared. Look for records that would show it, even under another name. Compare the nearest matches you can find (§4.1). Try using one in place of the proposal. What could the recipient still do, and what would become possible or be lost? An inventory can answer a question about its entries. A claim extending beyond it needs grounds that an omitted comparator or a distinction lost by the representation cannot overturn the conclusion. For usefulness, name the objective and the evidence for the practical effect. For eligibility, check the applicable must-criteria. What remains unknown? State the limits of each conclusion. When several judgements are due, give each on its own grounds. A supported difference and a useful effect can stand while eligibility remains open. See §9.1 for the three comparisons and the further grounds for a numerical Novelty value or a dated assessment.

#### C.17:1.2 - Obtain a coordinate or compare profiles

When the receiver needs a coordinate or a comparison of coordinate profiles under a declared comparator, use the steps that supply its grounds.

1. select one A.19 CharacteristicSpace and its `A.19.ECS` specification;
2. for a corpus-relative claim, fix the finite comparison corpus, inclusion rule, source editions, scope, comparison window and evidence.
3. for a usefulness or eligibility claim, identify the objective, acceptance criterion or applicable must-constraints.
4. identify how each requested value is obtained and the inputs, assumptions or observations it requires.
5. for each coordinate, cite an existing complete `C.16` measurement result, perform and constitute the missing C.16 measurement, or state a `C.2.1` non-measurement ascription under its declared rule;
6. form only the aggregate conclusion needed by the receiving comparison;
7. add an optional profile payload, representation, or record only when a named receiver needs it.

Return only the missing premise that blocks the current coordinate or conclusion. A missing measurement does not invalidate independent qualitative claims or other coordinates.

#### C.17:1.3 - Dated overall-assessment branch

Use this branch when the claim concerns the work of making an overall assessment. Establish which systems performed the relevant work and how their contributions produced the assessment under the admitted Method. A service can supply a coordinate measurement, two assessors can apply different criteria, and a board can adopt their combined judgment. Each attribution requires grounds for that contribution. For a particular dated `U.Work`, use A.13 and A.15.1 at the claimed scale, with the Method under A.3.1. Apply F.6 where attribution to a particular assignment matters. Where independent assessments are prescribed, check what the provision means by independence and how each assessment was made. A combined judgement alone cannot establish that the assessments were independent. A receiving question about the value alone may be settled by a reliable existing result.

Do not infer an A.6.1 operation application from the Method, Work, configuration, or result. If a receiving claim separately asserts an exact operation application or binding, satisfy the current A.6.1 application account and cite that application. Otherwise retain only the evaluator contributions, assignments, Method enactments, dated assessment Work and results that the claim needs.

### C.17:2 - Keep the evaluation objects distinct

| What the reader needs | C.17 treatment |
| --- | --- |
| Evaluation space | `CreativityCharacteristicSpace` is a local designator for one A.19 `U.CharacteristicSpace`. Its slots bind selected Characteristics to Scales and value sets. |
| Evaluation specification | One `C.2.1` episteme specializes `A.19.ECS` for the selected bearer kind and use. It states applicability, coordinate meanings, evidence and missingness rules, calibration, result shape, protected trade-offs, stop, and reopen conditions. |
| Comparison basis | For a corpus-relative claim, a finite corpus or reference set, with inclusion rule, source editions, coverage boundary, and comparison window. Use a separate source-selection episteme when the selection must persist. |
| Similarity or measurement procedure | One `U.Method`, with a separate MethodDescription when needed. Identify the model, encoder, distance definition, invariances, calibration, and limits used by that Method. |
| Generative expectation | One model episteme and its separately recoverable training basis: members or selection rule, source editions, training window, preprocessing, and evidence. |
| Evaluated bearer | The design, episteme, System, dated Work, finite set, or change under its already established kind. *Creative outcome* may remain ordinary prose; it is not another kind. When a change or Work episode has no single result episteme, identify that bearer and cite the result-and-evidence bundle used by the claim instead of wrapping the bundle in a new outcome kind. |
| Coordinate result | One claim about the bearer, characteristic, scale value, scope, use, window, method or probe, basis, rationale, uncertainty, and evidence. |
| Aggregate result | One `CreativityEvaluationResult` episteme whose EntityOfConcern is the bearer and whose claims state only the bounded coordinate and comparison conclusion. |
| Optional profile | `CreativityProfile` is a local, non-arithmetic payload containing selected coordinate-claim references, their declared arrangement, and any current frontier or incomparability annotation. |
| Representation and publication | A table, chart, dashboard, or publication form represents or publishes the payload or result. It is not the payload or result. |
| Optional record | A separate `CreativityEvaluationRecord` episteme may package references to the configuration, results, profile, evidence, rendering, and actual Work for a named receiver. |
| Assessment occurrence | To admit a dated overall assessment as `U.Work`, apply A.15.1:4.1, including the A.13 basis for each claimed actual performer. Use F.6 for a precise assignment-bound attribution when the use requires it. An asserted A.6.1 operation application also requires its own grounds. |

Changing a space slot, corpus membership or inclusion rule, model claims or training basis, objective, criterion, constraint, Scale meaning, scope, or window reopens only the coordinate claims that depend on that change and any aggregate conclusion that uses them.

#### C.17:2.1 - Preserve earlier results

Preserve an earlier result under its original edition and evaluation basis. Relate an earlier and a later result as editions only when both results and the continuity claim are recoverable.

### C.17:3 - Evaluation configuration

Use the questions that govern the coordinate or comparison being made:

- Which bearer is evaluated, for which use and ClaimScope, over which selected slices and window?
- Which CharacteristicSpace and `A.19.ECS` specification supply the Characteristics, Scales, value meanings, missingness rules, and admissible comparisons?
- Which finite corpus or reference set supplies the comparison basis, and how were its members admitted?
- Which Method, model, encoder, distance definition, calibration, and uncertainty basis produced or supports each value?
- If the Method compares a representation or observation instead of the bearer directly, which bearer and representation or observation are related, what describing, projection, measurement, or other stated relation supports the inference, and do the corpus members use a compatible comparison basis? If not, state the mapping and relevant loss.
- Which objective, acceptance criterion, and must-constraints are current, and which source epistemes state them? Their inclusion in the configuration does not make their claims true.
- If the result claims improvement or gain, which baseline and comparison or counterfactual Method make the difference testable?
- Which evidence supports the difference, consequence, coordinate, or comparison conclusion, and what use may rely on it?

For each objective, criterion, or constraint on which the result depends, keep its EntityOfConcern, effective ReferenceScheme, edition or currentness basis, and subject-defined predicate recoverable. Do not use a generic container label to answer several of these questions at once. Add only the source, scheme, scope, model-use, comparison, or evidence relation the current claim needs.

Keep prospective and observed readings distinct. A prospective reading may use a surrogate model and stated assumptions to compare designs before use; an observed reading uses later Work, service, or other outcome evidence. Do not overwrite the prediction as though it had been an observation. Preserve both results when the comparison matters, and reopen only the coordinates and conclusions that relied on the superseded prediction.

### C.17:4 - Core characteristics

Each selected characteristic has a declared Scale, polarity, admissible operations, missingness rule, and evidence route. An ordinal value is not averaged unless a declared model justifies an interval interpretation.

#### C.17:4.1 - Novelty: unlike which admitted set?

Novelty describes supported difference from a finite corpus. Suppose the declared Method gives a similarity calibrated or lawfully normalized to `[0,1]` for each like-for-like comparison. Keep each result on its Similarity Scale. On the corresponding Novelty Scale a smaller maximum similarity gives greater Novelty.

`Novelty = 1 - max similarity(bearer, corpus member)`

Use a nonempty set of comparable members. Establish the maximum directly or bound every remaining similarity by an attained value. Otherwise report bounds or name the subset assessed. For an empty corpus a value requires a separate initialization rule. For normalization to `[0,1]` name the source Scale and transformation. On another Scale give its own coordinate construction and resulting Scale.

When comparing representations or observations, identify the bearers and what was compared. Trace a difference of interest from the designs, acts or results through the encoding to the comparison. Try changing only the expression of the same content, then changing the feature in question and encoding it again. If the first change affects the comparison or the second goes undetected, check the original work or other evidence for the claimed difference. State what the comparison actually supports. Use compatible representations or give the mapping and its loss. If you compare like epistemes directly, there may be no intervening projection to check. For novelty of a claim, put the terms of earlier claims into correspondence and compare what follows under which assumptions (§9.5). For novelty of expression, the wording itself may be the feature of interest.

Identify the Characteristic and Scale editions, corpus and inclusion rule, source editions, window, Method, model or encoder edition, distance definition, invariances, calibration, uncertainty, ClaimScope, evidence and use. A change to a premise changes the comparison basis or result edition (§8). To reproduce it, who can obtain the inputs and run the Method?

**Can I reuse the old maximum?** With fixed similarities and only withdrawals, a surviving closest match keeps the maximum. Suppose suppliers have disjoint collections. At most `k` of these collections may disappear, each as a whole. All other members stay. Keep the maximum over any fixed comparable members. For each supplier with comparable members take the maximum over those members. Keep the leading `k + 1` such suppliers and values, or all if fewer. At least one of any `k + 1` survives. No omitted value can beat the largest surviving one of those kept. When you know which of these suppliers remain, take the greatest of their surviving maxima and the fixed one, if present. If notices are incomplete, try each withdrawal still possible on your information. Is there a comparable member in every case, and is the greatest value the same? This may settle the value while leaving the identity of a surviving match open. If the recipient must supply one, check what they can [identify and deliver in time](01-c-2---epistemic-holon-composition.md#c243---composition-γ_epist-and-propagation). If no comparable member remains, report that limit. Apply the empty-corpus rule if the corpus itself is empty. When one withdrawal can affect several choices, see C.18 §4.4.5.

These extra values serve to recover one maximum. A top-k measure such as a mean over neighbors is a different Method. When a comparison or pool decision depends on Novelty, check sensitivity. For example, examine the nearest matches and distances, vary a plausible corpus or Method, or remove a claimed invariance and report the effect. Claim robustness only to changes the evidence covers.

#### C.17:4.2 - Use-Value: useful for which objective?

Use-Value, historically also called `ValueGain`, reports the bearer's supported usefulness or contribution to one declared objective or acceptance criterion. An ordinary usefulness statement may use an ordinal Scale such as `Fail | Partial | Pass`; it does not need a counterfactual merely because the bearer is useful for the stated purpose.

For a gain, compare what the recipient could achieve with and without the candidate for the same objective, starting from the same circumstances and respecting the same binding limits. When it would join a set, include what the set already supplies, what the candidate enables in combination and what it would displace (C.11.CRC). For a change over time, `metric_after − metric_before` describes a difference when the Scale admits subtraction and the measurements have comparable grounds, including windows. To attribute the change, establish what would have happened over that period without the candidate (C.28). A prediction needs its model, baseline, uncertainty and conditions for revision. Cite the measurements, Work or other evidence for the comparison you made.

Use-Value may be one member of a declared Q-set, but it is not the whole Q-set by default. If it stays outside Q, name its use as a side condition or tie-breaker. Do not silently promote Novelty, Surprise, `DeltaDiversity_P`, or Illumination into dominance.

#### C.17:4.3 - Surprise: unexpected under which model?

Surprise reports how improbable one declared sample of the bearer is under one generative model. For a discrete probability, a common raw result is `-log p(sample)` in bits or nats. State the modeled sample unit and encoding and how bearer size is handled. Compare bearers only under a justified common extent, a declared per-unit or code-length normalization, or another calibrated rule suited to the model. For a continuous model, identify the measure as well as the representation; a density value alone is not representation-independent. Otherwise keep the raw model result within its exact basis and do not treat it as a comparable Surprise coordinate. Also identify the model episteme and edition, training basis, preprocessing, fit and out-of-distribution checks, calibration, refresh condition, and limits.

Novelty and Surprise answer different questions. A bearer may be unlike the selected corpus yet unsurprising under a broad model, or close to known examples yet surprising under a narrow model. Keep both results visible when both matter.

#### C.17:4.4 - ConstraintFit: which must-criteria hold?

ConstraintFit reports satisfaction of the declared must-constraints under their predicates and source epistemes. Where eligibility depends on being able to perform several operations together or in sequence, trace what each needs, consumes or leaves available. Establish that the same permitted arrangement supports the complete use (§9.1). Use `E.5`, `D.1`-`D.5`, or a service-acceptance pattern only when it supplies the predicate or source for the current must-criterion. A ratio such as `passed applicable must-constraints / all applicable must-constraints` is allowed when the applicable set is nonempty and the count treats each condition equally. State separately which applicable conditions are unverified and which failed. A weighted result needs its own declared rule and weights. If no must-constraint applies, omit the ratio and state that fact when the receiving use needs it; other eligibility conditions remain to be satisfied.

An unresolved must-criterion leaves any admission requiring its satisfaction unestablished. Keep any usable conditional comparison. A failing must-constraint makes the bearer ineligible for the affected use unless the receiving constraint or decision pattern recognizes an independently obtaining exception or waiver effect. A waiver speech act alone does not change eligibility. If no pattern defines the needed effect, return the missing relation rather than treating communication as authorization.

#### C.17:4.5 - AttributionIntegrity

AttributionIntegrity reports how completely the applicable provenance, authorship, source, and licence duties are met. First identify the duty set and the source that makes each duty applicable. One bounded local construction is `satisfied required duties / all applicable required duties` on a declared ratio Scale; mark unresolved and inapplicable duties separately rather than treating them as satisfied. Provenance links, licence scans, and acknowledgements are example evidence routes.

When the applicable-duty set is empty, do not compute the ratio. Omit AttributionIntegrity when the receiving use does not need it; when that use needs an explicit disposition, return `not applicable` under the declared Scale and missingness rule. That disposition is not a pass and cannot by itself pass a filter, break a tie, establish legal adequacy, or satisfy a must-constraint. Keep it distinct from an unresolved duty that does apply.

This reading does not by itself establish legal adequacy. It is measurable but not in the default dominance set; an applicable policy may use it as a filter or tie-breaker. When a duty is a must-constraint, its pass or failure belongs in ConstraintFit and affects eligibility there.

#### C.17:4.6 - EffortCost

EffortCost reports actual resource outlay through `A.15.1` dated Work, `B.1.6` resource aggregation, `C.16` measurement, and `A.10` evidence. Planned effort remains `A.15.2` WorkPlan content. Use cost-normalized readings for planning or comparison only under a declared rule; cost is not itself creativity, and a profile does not carry operational actuals.

### C.17:5 - Retained-set and optional applied readings

#### C.17:5.1 - Diversity and illumination

`Diversity_P` describes coverage or dispersion of one declared retained set under a named measurement policy. A local policy may, for example:

- take the mean distance over distinct unordered pairs under a common descriptor map, distance Method and Scale that permits averaging. With `n ≥ 2` members each member pairs with `n − 1` others. Counting each pair once gives `n(n − 1)/2` pairs. An observed subset has its own mean. State its coverage. To recover the whole mean establish the sum over all pairs.
- report how much of a declared feature partition is covered, using a stated covering radius or k-cover rule.

The result identifies the retained set and membership rule, measurement-policy and Scale editions, descriptor or feature source editions, distance or covering definition, comparison window, and evidence. A distance matrix or coverage map can show the calculation. When sensitivity to the kernel, distance definition, covering threshold or admitted-member set can change the requested conclusion or decision, use an adequate existing analysis or make the needed comparison and report its consequence. Keep a result on a fixed basis qualified by that basis; claim robustness only with grounds for it.

To measure what adding candidate `h` would change, identify the retained set `S` against which that addition is assessed. When the declared Scale admits differences, the marginal reading `DeltaDiversity_P` (also written `ΔDiversity_P`) is

`DeltaDiversity_P(h | S) = Diversity_P(S plus h) - Diversity_P(S)`

Both readings must be defined on a common measurement basis. For an ordinal Scale, report the order it supports. For a starting set with no eligible pair, the mean pairwise distance is undefined unless the policy specifies an initialization convention.

Choose the two sets from the question. To recover an addition score used at admission, use the baseline on which it was calculated. To report an observed change between two dates, compare the set readings at those dates. For the change attributable to the admission, establish what the set would have supported without it. If another member left, the same final collection can result from displacement by the newcomer or from an independent departure. A record of a single insertion can suffice when the other members would have stayed in either case.

Once `h` belongs to `S`, adding that same member again leaves `S` unchanged. To measure the loss from removing `h` now, compare the present set with the set left without it. If a new candidate would displace an incumbent, compare the set before the replacement with the one that would remain after it. The addition score can still be reported when that is what the policy asks for.

For joint admissions compare the resulting collections or add successive changes with the baseline updated each time. The intermediate readings then cancel. For family coverage count the union of newly covered families and subtract families lost. Two additions can cover the same gap. For a threshold on the number of families represented, even incomplete classifications can suffice. First check that at least one joint classification fits the evidence. Count the families certainly represented for a lower bound and all those possibly represented for an upper bound. For the threshold alone, stop when either bound settles it. If the bounds straddle it, which memberships are possible together?

**When does adding a novel candidate raise mean pairwise distance?** Start with at least one eligible pair. Keep the old pairs and distances fixed and include all `n > 0` new pairs. The new mean is a weighted average of the old mean and the mean over those new pairs, weighted by the respective numbers of pairs. It rises exactly when the latter mean exceeds the former. Even a correct comparison with the closest match (§4.1) can leave this average unresolved. For a replacement, remove the departing member’s pairs and count the new pairs with the remaining members only. The value of keeping the candidate for future work requires a separate comparison of what the collections enable.

Illumination is a report over `Diversity_P`, such as a coverage map or QD-score summary. It is telemetry, not a primitive characteristic and not part of the default dominance set. Use `C.18` to maintain an Archive or Front and `C.19` to state any pool policy that uses these readings.

Optional retained-set readings include:

- `FamilyCoverage`: coverage of locally defined families under a named policy and Scale;
- `MinInterFamilyDistance`: the smallest distance among declared families, with descriptor map, distance definition, Scale, and family-representation rule;
- `AliasRisk`: a near-duplicate or alias diagnostic with collision policy, descriptor source edition, and Scale;
- `DescriptorVector`: an optional descriptor payload whose dimensions and interpretation the same local policy declares.

These readings characterize the named set. They do not admit sources, select members, or widen applicability. For naming candidate sets, apply `F.18`'s head-term-family anti-inflation rule.

#### C.17:5.2 - Optional applied characteristics

Choose an applied reading by the distinction you need to make. The six local rules below specify ways to obtain a reading when their assumptions fit. Use one only when the receiving question needs it and identify its bearer, rule, Scale, and evidence.

- **`ReframeDelta`.** Compare the earlier and later problem-frame epistemes. One local ordinal rule uses `None` for unchanged meaning, `Local` for a change of meaning within the same scope, `BoundaryShift` for a change in which activities, participants or outcomes lie within scope, and `Systemic` for replacing the governing explanation of how the whole achieves its purpose. Use the highest applicable category. Splitting a description can leave meaning unchanged. Cite the scope and causal differences. Judge Use-Value separately.
- **`Compositionality`.** The bearer is the design or episteme being assessed. One local rule requires reuse of at least a declared number of components and evidence of at least one new relation among them; it may return a boolean plus a separately defined structure reading. Cite the component graph and component provenance.
- **`Transferability`.** The bearer is the design, result, or episteme whose use is tested in one named receiving setting. One local ordinal Scale is `use unsupported | only part of the use supported, with stated loss | full stated use supported`. Distinguish a loss that limits this use from one that leaves the required conclusions intact. Try the receiving job from the inputs available there. Identify the steps the recipient can carry out and the conclusions that follow. Trace each needed premise to what establishes it in the receiving setting. Cite the evidence for that use and explain any loss. A justified correspondence may suffice (§9.3). Cite a pilot where the inference or the terms of use require one. Use an F.9 Bridge only when a relation between different reference-scheme senses obtains.
- **`DiversityOfSearch`.** The bearer is a finite set of dated Work attempts. Count distinct approach classes under a declared local typology, optionally as a rate over a stated time window, and cite the tagged Work and typology. Cosmetic variants do not create new classes.
- **`Time-to-First-Viable`.** Specify the start of the Work episode. Is the event producing a result that would pass, or obtaining a passing test? Establish a dated event of the required kind and exclude every earlier one (§9.2). A dated success alone gives an upper bound on the time to the first. Look for discarded attempts as well as survivors. A later test can bear on earlier viability if the original result and conditions can be recovered. If no event occurred by the cutoff, report `not yet obtained` or a right-censored duration. Missing earlier records can instead leave the date unresolved.
- **`Risk-BudgetedExperimentation`.** Compare exploratory use under the WorkPlan and in dated Work with the allowed budget in the same measure. For a positive budget report each requested ratio for which the planned or realized use is known. Otherwise compare amounts directly. Cite their basis and show overruns. The reading confers no authority.

Readings about actual attempts, elapsed time, or realized experimentation depend on dated Work; planned experimentation depends on a WorkPlan.

#### C.17:5.3 - Other domain characteristics

The six applied readings above are examples, not the extension boundary. A configuration may select other Characteristics already established for the current use—for example, time or cost to probe, evidence sufficiency, safety or ethical risk, option value, or regret risk. Keep each selected Characteristic's bearer, Scale, polarity, defining source, Method, and evidence. A safety or ethical must remains an eligibility condition through ConstraintFit; evidence sufficiency does not become creativity; and scope does not become another coordinate merely because every claim needs one.

When one comparison covers several components, attempts, or Work occurrences, identify the lawful aggregation separately for each Characteristic. For example, compatible costs may sum, all declared must-constraints may have to pass, a domain risk rule may use its own conservative combination, and evidence may be combined for a named assurance claim under `B.3`. If no declared aggregation supports the combined reading, keep the component results separate.

Any prior or default used for Novelty, evidence, risk, or another selected reading remains a separately supported model or policy claim with its source and edition.

### C.17:6 - Results, profiles, and assessment Work

#### C.17:6.1 - Coordinate claims

For each selected characteristic, choose one route:

- cite an already constituted `C.16` measurement-result episteme and its complete measurand, Characteristic, Scale, Method, dated measurement Work, measurand relation or A.6.1 binding, any further bindings required by the claim, time, uncertainty, and evidence chain;
- if the current action measures the coordinate, constitute that complete C.16 chain before using the value;
- for a non-measurement result, state a `C.2.1` ascription and show how the declared rule and inputs produce the value. A model calculation and a classification by a criterion can each support such a result.

A numeric model output, criterion label, dashboard cell, or formula alone is not a measurement result.

#### C.17:6.2 - Aggregate result

`CreativityEvaluationResult` is one bounded `C.2.1` episteme about the bearer. Its ClaimGraph cites the selected coordinate claims, CharacteristicSpace and specification, scope, use, window, evidence, current eligibility consequence, and any frontier or incomparability conclusion. It is not an arithmetic total and does not create a universal creativity kind.

The result may establish eligibility for one comparison or non-domination within one declared set. Two eligible bearers may each perform better on a different criterion. If a missing value could change their ordering, report which comparisons remain open. Choosing, approving, publishing, retaining or enacting a bearer requires the grounds for that action.

#### C.17:6.3 - Optional payload, record, and rendering

Use `CreativityProfile` only as the local name for the optional non-arithmetic payload of coordinate-claim references, their arrangement, and current frontier or incomparability annotation. A table, chart, or dashboard is a separate representation. A `CreativityEvaluationRecord` is a separate optional episteme that packages references for a named receiver.

Do not alternate among *result*, *profile*, *record*, and *dashboard* as if they were synonyms.

### C.17:7 - Comparison, gates, and selection boundary

1. Use the criterion the recipient actually applies. Among eligible candidates a novelty comparison can settle a preference for the most dissimilar one under the agreed rule. When approval also depends on usefulness or another eligibility condition, establish that condition separately.
2. State the selected characteristic subset, polarities, eligibility conditions, and comparability basis of every dominance claim.
3. Preserve partial orders and incomparability. A Pareto or constraint-bounded Front follows from the declared rule; a plotted hull does not by itself establish that relation.
4. Do not force one scalar creativity score. If a receiving policy uses an index, publish its weights or curves, admissible transformations, uncertainty treatment, sensitivity, and drift rule while keeping the primitive coordinates queryable.
5. Do not average ordinal Scales without an accepted model that supports the conversion.
6. A result may state a frontier relation over a declared set. Use `C.18` to maintain the current Front and Archive, `C.19` to state pool treatment and tie-break policy, `G.5` to declare selector-facing results, and `C.11` to make the choice.

### C.17:8 - Evidence, uncertainty, and resistance to gaming

Every quantitative result names its derivation or evidence and the calibration, uncertainty and validity window required by its construction and receiving use. Keep aleatory and epistemic uncertainty separate and state any rule that combines them. A claim imported from another source or scale states the preserved meaning, lost meaning, direction, receiving use, and evidence limit; use `F.9` only when a Bridge between reference-scheme senses is needed.

Apply these anti-Goodhart guards:

- when a preference or approval uses novelty, establish each further condition that the governing rule requires.
- identify the editions of the corpus, encoder, model or Scale the result actually uses. A change to those grounds can require a new calculation.
- keep Illumination as telemetry unless an explicit policy promotes it for a named use;
- follow the proxy back to the choices it rewards. Could a change improve it by excluding difficult work or postponing a burden? Compare eligibility, retained opportunities, maintenance and cost to serve over the horizon of the claimed gain, including earlier opportunities the new procedure would miss. Use [GOALS.10](../../dpfs/management-dpf-suite/goals/19-goals-10---design-how-goal-measures-guide-the-choice-of-work.md) to examine what the selection rule permits.
- connect `DiversityOfSearch` to the declared experimentation allowance and report overspend;
- retain primitive coordinates and sensitivity when a composite index is used.

After a change to a corpus, inclusion rule, model, encoder, Scale, criterion, window or cross-source premise, identify both editions. Which coordinates and aggregate conclusions reopen? Does eligibility or front membership change? What calculation or observation would settle the difference? Use `B.4` and `G.11` to refresh the result. Keep this account of the change alongside it.

Goodhart's law is a useful historical warning, not evidence for any result.

Evidence can support a result without establishing assurance. Ordinary use stops with proportionate evidence. Enter `B.3` only for a named assurance claim.

When that receiving use requires independent assessment or segregation of duties, name the Systems that performed any bearer-producing, coordinate-measurement, or overall-assessment Work and the assignments relevant to the independence claim. State the relevant conflict or independence evidence. Do not impose this assurance arrangement on an ordinary qualitative discussion that makes no independence claim.

#### C.17:8.1 - Cross-scale and cross-source limits

What changes between the source and the intended use? When using results for parts to assess a whole, trace how the parts work together. For a claim that operations can overlap, locate when each needs the shared means. Can the available resources meet the demands that coincide? Try permitted changes of timing or allocation before ruling out overlap. For results over different intervals, check which observations each interval includes and how they contribute to its total or rate. For an inference across scales in either direction, identify the characteristics you can recover or combine, those still unknown, and cite the aggregation, projection, transition, temporal cross-scale, or Bridge relation on which the reading depends. Keep a plain distortion note next to the projection. If the receiving use needs the named A.0 qualifier structure, use `A.0:QF.2a` and its optional `OutcomeMapRef`, `TransitionRelationRef`, or `BridgeDistortionNote`; otherwise the plain loss statement is enough.

Different projections of the same retained set or frontier may preserve different information. A useful projection is not automatically information-preserving.

When claims come from different source schemes or corpora, do not compare by matching labels. State the mapping, Bridge when required, direction, loss, calibration, and receiving use. A target-use pilot may improve evidence for that use; it does not make the source and target bases identical.

### C.17:9 - Worked cases

Before choosing a score, ask what would distinguish the answers the recipient needs. A comparison with a design corpus may establish that an arrangement differs from earlier ones. A comparison of two assemblies under the same shop conditions may establish a gain for the shop. Admission for production can also depend on a tooling restriction. Look for the comparison and evidence each of these questions calls for. One design can have a result on one of them while another remains open.

#### C.17:9.1 - Pump design: stop early or open the measurement branch

Identify `P-22` as the exact design episteme. Compared with the admitted five-year pump-design set, its inspected split-clamp arrangement is a supported difference. Assembly evidence supports shorter assembly than the current shop design P-11, and the candidate must not require new tooling. The cited comparison uses the same assembly task and conditions. State what was inspected and the limit of that support. A second shop asking the same question can use the supported conclusion when its assembly conditions and comparison basis match.

To use Novelty value `0.42`, cite `P22-NoveltyResult-4`, an already constituted C.16 measurement-result episteme. Its chain identifies P-22 as the measurement subject, the Novelty Characteristic and Scale, exact similarity Method, the calibrated `[0,1]` CAD-graph similarity result used by the declared Novelty construction, encoder and model edition, uncertainty, dated measurement Work, actual bindings, time, and evidence. The Method compares `P22-CADGraph-7`, produced from and representing P-22 under `CADGraphProjection-2`, with graphs produced by the same projection for every corpus design; the result states that this projection omits surface finish and manufacturing tolerances. If the current action measures novelty, constitute that chain first. To check eligibility for this shop, follow each proposed assembly operation and check whether the shop can carry it out with the tooling it has. Check that the same tools can serve the complete sequence. Record the result. Knowing that the shop rules out new tooling leaves that question open.

A `CreativityEvaluationResult` can now report the supported difference and the assembly comparison with P-11. To establish eligibility, check each applicable must-condition. To place P-22 on a non-dominated front, use the declared comparison over eligible rivals (§7). The two results about P-22 alone leave its front membership open.

If an audit asks who produced `PumpCreativityAssessment-17`, establish the work by which the participating evaluator or evaluators applied `PumpCreativityAssessmentMethod-2`. A supplier of one coordinate need not have made the overall assessment. State any required assignment or independent approval, and the grounds for it. The MethodDescription explains the Method, the result states claims, and an assertion of an exact operation application or binding requires its own A.6.1 grounds.

#### C.17:9.2 - Software and algorithmic design

**Software design.** In this worked example, `ETL-Parallel-12` is compared with 40 admitted internal pipeline designs through `ASTGraphSimilarity-3`, whose declared Novelty construction uses calibrated `[0,1]` similarities. The Method compares AST-graph representations produced by the same declared parser and projection for the evaluated design and every corpus design; the result states that runtime configuration and deployment topology are not preserved by that projection. Its Novelty result is `0.36`.

A fixed-workload benchmark reports an 18% lower p95 latency than the serial baseline, but the segregation-of-duties test fails. The benchmark run, corpus edition, nearest-neighbour report, and policy test are the evidence.

The result therefore supports a latency gain but leaves the design ineligible for the stated use; if the candidate is revised for that use, repair the isolation boundary and repeat the affected tests before claiming that the revised design meets this constraint.

**Algorithmic search Work.** In six hours the team tagged nine dated attempts in `SpikeSet-7` by approach. The three declared classes represented in the Work records give `DiversityOfSearch = 3 classes`. The first runnable output appeared after 2 h 10 m. No one ran the held-out viability test during the search. Running it now can date a successful check. To date the first viable output, establish which dated version would have passed under the original conditions and rule out every earlier attempt. Testing just the survivor can leave that time unknown.

#### C.17:9.3 - Health analytics

The development group asks whether `Cardio-Readmit-H4` improved on its baseline in the original evaluation. On the same frozen test set, the held-out AUROC is `0.79` against `0.75`, clearing the declared uplift threshold of `0.03`. The model card, held-out plot and evaluation Work support that local Use-Value result. Hospital B asks a further question about performance there. Identify the population, definition of the outcome and conditions on which the original comparison depends, then establish what connects them to Hospital B. The case supplies the original test and no receiving-use pilot or other grounds for that transfer. Report the local result now. A justified correspondence or a suitable local test could support the receiving claim. Use an F.9 Bridge when the hospitals' reference schemes require one.

#### C.17:9.4 - Product reframing

`OnboardingFrame-v1` ends at job setup. `OnboardingFrame-v2` takes responsibility through the first usable result. The governing explanation stands. Adding that outcome to the frame gives `BoundaryShift` under §5.2. Suppose a four-week A/B trial assigns users at random to the existing one-task procedure or to one covering setup and support through first use. The revised group’s median time-to-value was 22% lower on the same outcome definition, clearing the 20% objective for this trial. The frame comparison establishes what changed in the model. The trial evaluates the procedures the groups used. Exploratory Work used 9 of the 12 allowed staff-days, so the realized risk-budget ratio is `0.75` with no overrun. The frame diff, A/B report, WorkPlan, and Work records support the result. This evidence can inform the later choice; it does not make the choice.

#### C.17:9.5 - Scientific and policy proposals

**Scientific proposal.** `ScalingRelation-S4` has Novelty `0.61` from the declared calibrated `[0,1]` similarity construction relative to the admitted literature corpus. The Novelty Method compares one text embedding that describes the proposal with embeddings produced by the same encoder for every corpus paper; the result names that projection and states that notation and experimental detail may be lost. To ask whether the scaling relation itself is new, compare the quantities, conditions and predictions in the papers after translating their notation. An earlier derivation under another name could settle that question even if the encoder put it far away.

Its Surprise is `4.1 bits per token` under `PriorModel-2`, using the same versioned tokenizer and abstract-text sample unit for the proposal and model basis; the per-token normalization handles text length but does not support a claim about equations or full papers.

The corpus, neighbour report, model calibration and derivation evidence support those bounded coordinates. Independent replication is missing; any later empirical-use claim that requires it remains unsupported. Report the available coordinates now and obtain the required replication before making that dependent reliance claim.

**Policy proposal.** In a municipal permit-triage pilot, median processing time under `Policy-P8` is 12% below the prior-procedure baseline. Attributing the difference to the policy requires a comparison under §4.2. The policy passes the declared legal-form test. Subgroup error evidence required by the equity must-criterion is missing, so the pilot leaves eligibility open. Retain the conditional comparison. Do not treat the time gain as sufficient for approval.

### C.17:10 - Manager quick start

1. Identify the bearer and what the receiver needs to judge. For novelty, ask where an earlier instance would count and compare the closest matches (§1.1). For usefulness, trace what the recipient can achieve. For eligibility, check which limits apply and whether the same arrangement meets them together (§4.4).
2. State what the evidence establishes and where support ends. Stop if that meets the request and any required checks are complete.
3. For a coordinate, including an ordered category, select the space and specification. For a measurement, reuse an applicable C.16 result or obtain one. For a non-measurement ascription under C.2.1, state the rule and check its conditions.
4. For a comparison of profiles, apply the declared eligibility and dominance rules. Preserve open comparisons and established incomparability. For a single collection, report the set reading the question needs. For a change in that reading, identify the collections the change relates and compare them under the declared policy (§5.1).
5. **Where could a missing alternative come from?** Start with the result the recipient wants. To look beyond an adequate candidate, try producing its effect differently and follow the consequences into the next job (C.40). For a gap, follow each assessed result into the proposed use. Find the effects no candidate supplied together under the applicable limits. For each effect, look for a prior attempt that achieved it. Check whether that attempt interfered with another effect, exceeded a limit or dropped out before evaluation. Recover any grounds for exclusion. If no usable attempt turns up, look for a tool or operation that could produce part of the required effect (C.39.INV §4.1). Where two attempts supply different parts of what is wanted, try combining them. If one would undo an effect needed in the other, find the interfering action and check whether the effect could be used earlier ([C.39.INV §4.4](106-c-39-inv---invent-a-method.md#c39inv44---what-if-i-have-an-explanation-a-conflict-or-two-partial-successes)). Use C.40 for developing a variation, C.18 for generation and retention claims, C.19 for pool policy, G.5 for a selector-facing declaration and C.11 for a choice.

#### C.17:10.1 - Optional one-page comparison brief

When the same comparison must be reused, publish one short view containing the fields its recipients need:

- the working question, bearer, intended use, and stop;
- the finite corpus or reference set, inclusion rule, source editions, and window;
- the selected Characteristics, Scales, polarities, admissible operations, and missingness rules;
- the objective, must-criteria, eligibility consequence, and their sources;
- the Methods, models or priors used, with calibration, uncertainty, and evidence;
- the coordinate-result references and any declared set, frontier, or incomparability statement;
- the applicable C.19 policy, G.5 declaration, or C.11 choice reference when later work relies on one; and
- the basis-change and reopen condition when editions or evidence change.

The brief presents the configuration and results. Define a reusable transform or objective in its governing pattern and cite it here. Its appearance here creates no result, policy, choice, WorkPlan, prior or default.

### C.17:11 - Conformance checklist

| ID | Requirement |
| --- | --- |
| `CC-C17-1` | The result identifies the bearer, judgement, evidence and limit of use. Novelty has a comparison basis, usefulness has an objective, and eligibility has applicable conditions. |
| `CC-C17-2` | A reusable qualitative answer preserves the grounds and limits needed by its next reader. Quantitative coordinates and comparisons are developed when the judgement calls for them. |
| `CC-C17-3` | Every selected characteristic has a declared Characteristic, Scale, polarity, admissible operations, missingness rule, and evidence route under one selected A.19 space and A.19.ECS specification. |
| `CC-C17-4` | Can the recipient trace Novelty to the corpus, editions, comparison and evidence in §4.1? Check the representation link and relevant loss. For `1 - max similarity` justify calibrated similarity on `[0,1]` or an admissible normalization to that range. For reproduction establish access to the inputs and means of calculation. For a material decision report a robustness check suited to the change at issue. |
| `CC-C17-5` | Surprise identifies one model episteme and its separate training basis, modeled sample unit, encoding, size treatment, and discrete probability or continuous measure. A cross-bearer comparison uses a justified common extent, declared per-unit or code-length normalization, or another calibrated rule; otherwise the raw result stays basis-local. Use-Value identifies its objective or criterion; an improvement or gain also identifies its baseline and comparison or counterfactual Method. ConstraintFit identifies the must-constraints and their sources. AttributionIntegrity identifies the applicable duty set, the source or rule used to determine applicability, Scale, missingness rule, and evidence for each duty it evaluates. An empty applicable-duty set produces no numeric ratio; omit the characteristic or return explicit `not applicable`, distinct from an unresolved applicable duty. |
| `CC-C17-6` | Each coordinate is either a complete C.16 measurement result or a C.2.1 non-measurement ascription under an explicit rule. A displayed number alone fails. |
| `CC-C17-7` | Aggregate result, optional profile payload, representation or publication form, optional record, and any dated assessment Work remain distinct. |
| `CC-C17-8` | The comparison supplies the criterion the receiving rule requires. Establish each applicable Use-Value or ConstraintFit condition under its own rule. Reuse the novelty result when that rule makes it sufficient. A failed must-constraint excludes the bearer from the affected use unless a valid exception applies. |
| `CC-C17-9` | Dominance names the characteristic subset, Scale compatibility, polarity, eligibility conditions, and comparison rule. Frontiers are computed from that rule; scalarization is explicit and primitive coordinates remain available. |
| `CC-C17-10` | Every used retained-set or applied reading identifies its bearer or set, local rule and Scale, and evidence. A claim of change identifies both collections and the comparison its Scale admits. `Diversity_P`, Illumination, retained-set readings, and Work readings do not silently become selection rules or characteristics of a different bearer. |
| `CC-C17-11` | Uncertainty, evidence, time window, model or corpus drift, and any cross-source or cross-scale loss are visible at the claim that depends on them. |
| `CC-C17-12` | Admit dated overall-assessment Work under A.15.1:4.1 with its Method enactment, extent, containing System and the A.13 basis for each claimed actual performer. Use F.6 when attributing the Work to an exact assignment. Do not infer an A.6.1 operation application from those facts. When an exact application or binding is separately claimed, satisfy the current A.6.1 application account and cite that application. Coordinate-measurement Work remains separate. |
| `CC-C17-13` | Use C.17 for characteristics and comparisons. Identify the Method that produces candidates when new ones are needed. Use C.18 for the generation account, Archive and Front, C.19 for pool policy, G.5 for selector-facing declarations and C.11 for choices. |
| `CC-C17-14` | Earlier results retain their original editions and evaluation bases; an edition relation requires recoverable results and a recoverable continuity claim. |
| `CC-C17-15` | Start with the recipient’s question, prior knowledge and available material, without the proposed answer. Trace which comparison to make first (§1.1), what conclusion its grounds warrant and where that suffices. For any stronger claim, show which additional evidence its rule calls for and why. |

### C.17:12 - Common failures and repairs

| Failure | Repair |
| --- | --- |
| “It is creative.” | Name the bearer, comparison basis, practical criterion, supported difference, consequence, and limit. |
| Novelty without a fixed corpus and Method | Fix the finite corpus, inclusion rule, model or encoder, Method, Scale, and comparison window before using a coordinate. |
| Randomness treated as creativity | Distinguish how the result was generated from how unexpected it was under a model and how it differs from earlier work (§§4.1, 4.3). Check usefulness and eligibility on their own grounds when the claim needs them. |
| Gain without a baseline | Identify the alternative without the candidate and the comparison Method that supports the claimed gain (§4.2); otherwise report supported usefulness rather than gain. |
| One magic score | Keep primitive coordinates, gates, partial order, incomparability, and sensitivity visible. |
| Pretty scatterplot called a frontier | State the eligibility and dominance rule and compute the non-dominated set. |
| Ordinal arithmetic | Use order-safe summaries or justify the model that supports an interval interpretation. |
| Profile-plan blur | Keep the profile as coordinate-claim payload; put intended Work in a WorkPlan and actuals on dated Work. |
| Dashboard as evidence or result | Identify the result and evidence independently; treat the dashboard as a representation. |
| Global or cross-scale novelty | Identify the source and receiving comparisons and the mapping between them (§8.1). Could an omitted match or a distinction lost in that direction overturn the claim? State what the evidence supports for this use (§1.1). |
| Illumination or diversity silently drives selection | Identify the rule that gives the reading a role in this choice. Use C.19 for policy over a live pool, C.11 for a choice among fixed options. |
| Pattern, model, record, or assignment said to assess | For a claim about performance, identify the actual performer or performers and their contributions. A question about the result can use the assessment already available. |

### C.17:13 - Consequences

**Benefits.** Teams can discuss novelty and value before building a metric stack; readers can check whether stronger results are reproducible and comparable; trade-offs and incomparability stay visible; and generation, policy, choice, Work, evidence, and publication keep their own boundaries. No particular tool or rendering is required: an implementation is suitable when it preserves the declared configuration, result chain, evidence, and limits.

**Costs.** Quantitative claims require declared Scales, the relevant methods and inputs, and the evidence and uncertainty needed for their use. A corpus-relative value also requires a fixed comparison set. Comparing results across sources or Scales may require extra evidence or a justified correspondence.

**Limits.** A C.17 result does not prove that a bearer is good, authorize Work, define universal novelty, supply a selection policy, or establish assurance. It makes the bounded claims and their dependencies inspectable.

### C.17:14 - SoTA-Echoing and source use

**Source-use boundary.** The sources below change what a C.17 user inspects or reports. They do not install one creativity theory, automated judge, metric, or search algorithm as the FPF default.

| Current practice and source | Source-use decision | Concrete C.17 consequence |
| --- | --- | --- |
| Judge novelty and usefulness as distinct, context-dependent questions. Harvey and Berry, `Toward a Meta-Theory of Creativity Forms: How Novelty and Usefulness Shape Creativity`, *Academy of Management Review* 48(3):504-529 (2023), DOI `10.5465/amr.2020.0110`; Sen et al., `Automated Creativity Evaluation of Language Models Across Open-Ended Tasks`, ACL 2026, DOI `10.18653/v1/2026.acl-long.1061`. | **Adopt** the separation of creative breadth from task fulfilment and the dependence of usefulness on the practical situation. **Adapt** it by using the named comparison basis, Use-Value, and ConstraintFit already defined here. **Reject** a context-free creativity score and the cited paper's particular semantic-entropy or automated-judge machinery as universal FPF measures. | For a novelty claim, the first move names what the bearer differs from. For a claim of creative value it also identifies the practical objective or must-criterion. A novelty comparison can supply a novelty criterion. A claim about usefulness or eligibility also needs its own grounds. `CC-C17-1`, `CC-C17-5`, and `CC-C17-8` apply these distinctions. |
| Preserve a collection of different locally strong alternatives when the question needs coverage rather than one winner. Qin et al., `A survey on Quality-Diversity optimization: Approaches, applications, and challenges`, *Swarm and Evolutionary Computation* 100:102240 (2026), DOI `10.1016/j.swevo.2025.102240`. | **Adopt** the quality-diversity and illumination insight that coverage and local quality can matter together. **Adapt** it as `Diversity_P`, Illumination, or another declared retained-set reading. **Reject** MAP-Elites, a QD score, feature descriptor, container, or quota as a default C.17 method or selection rule. | In [Mouret and Clune's MAP-Elites (Fig. 2)](https://arxiv.org/pdf/1504.04909#page=3), a higher-performing candidate can replace the occupant of a cell while the number of occupied cells stays the same. Interpret a set reading under its own rule and evidence. Use `C.18` for Archive and Front maintenance, `C.19` for pool treatment, and `G.5` for selector-facing declarations; `CC-C17-9` and `CC-C17-10` keep these moves separate. |
| Test whether a result survives reasonable corpus, metric, and representation choices. Lu et al., `Rethinking Creativity Evaluation: A Critical Analysis of Existing Creativity Evaluations`, EACL 2026, DOI `10.18653/v1/2026.eacl-long.297`; Stein et al., `Exposing Flaws of Generative Model Evaluation Metrics and Their Unfair Treatment of Diffusion Models`, NeurIPS 2023, DOI `10.52202/075280-0165`. | **Adopt** sensitivity checking and comparison with evidence suited to the receiving domain. **Adapt** it by making the corpus, inclusion rule, Method, model or encoder, distance, calibration, and uncertainty part of the claim. **Reject** transfer of one metric across domains, minor prompt or implementation stability as validity, and leaderboard standing as evidence of the bearer characteristic. | For a load-bearing value, use a robustness diagnostic suited to the claim, such as neighbour inspection or corpus/Method sensitivity. Reuse an adequate result; run a further probe only when its contribution is needed. If the conclusion changes, report that dependence or incomparability instead of hiding it in one score; `CC-C17-4` and `CC-C17-11` make this visible. |
| Check whether optimizing a proxy stops improving the result that matters. Gao, Schulman, and Hilton, `Scaling Laws for Reward Model Overoptimization`, ICML 2023, PMLR 202:10835-10866, `https://proceedings.mlr.press/v202/gao23h.html`. | **Adopt** the warning that further proxy optimization can reduce performance under a separate target judgement. **Adapt** it by retaining primitive coordinates, gates, evidence, and held-out or delayed observations and by giving the local result a stop or reopen condition. **Reject** the reward-model setting or its fitted scaling law as a universal degradation model, and reject a rising proxy score as evidence that the bearer improved. | Trace how the rule rewards a choice. Could the score rise while the intended result gets worse? Compare consequences over the claimed period (§8) and check each applicable must-constraint (§4.4). Keep the original coordinates available when using a single score. Reopen the claims that relied on the proxy when later evidence challenges it. |
| [Bahlous-Boldi et al., *Dominated Novelty Search*, §4.2](https://arxiv.org/pdf/2502.00593#page=5) | Distinguish mean distance to fitter neighbors from difference from the closest match. | In §4.1 preserve the actual neighborhood rule. A replacement maximum alone cannot recover that mean. |

### C.17:15 - Open questions

The following are research questions, not current requirements:

- Under what evidence can a domain justify a stable distance across several creativity Characteristics without hiding their different Scales?
- How can several agents' partial frontiers be related without importing team-governance assumptions or forcing one scalar objective?
- What evidence is sufficient to treat an ordinal reading as interval-like for one declared frontier-estimation use?
- Which delayed observations best reveal when Novelty, Use-Value, or Illumination has become a gamed proxy?

### C.17:16 - Relations

- **Builds on:** `A.17`, `A.18`, `A.19`, `A.19.ECS`, `C.16`, `C.2.1`, `A.1.1`, `A.10`, and `B.3`.
- **Coordinates with:**

  - `E.10.LRN` for ambiguous learning-family wording;
  - `C.40` when the evaluation calls for developing and examining a variation;
  - `A.13` for exact evaluator recovery and any separate agency or autonomy claim;
  - `F.9` for an actual Bridge;
  - `F.18` for lexical candidate-family diversity;
  - `A.0:QF.2a` for an optional structured cross-scale qualifier;
  - `B.4` and `G.11` for evolution and refresh;
  - `A.15.1`, `A.15.2`, `B.1.6`, `A.3.1`, and `A.3.2` for Work, plans, resources, and Method descriptions;
  - `A.2.1` for the assignment needed by the A.13 core and `F.6` only for an expressly consumed precise assignment-bound attribution;
  - `A.6.1` only for a separately claimed application of one exact declared Mechanism operation.
- **Supplies results to:** `C.18`, `C.19`, and `G.5` for their set-side questions, `C.11.CRC` only when one finite configuration-relative comparison is missing, and `C.11` for choice, without taking over generation, set stewardship, pool policy, comparison, declaration, or choice.

### C.17:End

---
