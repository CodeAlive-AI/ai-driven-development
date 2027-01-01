## A.19.ECS - CharacteristicSpace Construction: Define What Counts as Better

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

**Use this pattern when** an object version is to be improved or judged, but the evaluation that says what "better" means is not yet available, not yet explicit or not yet adequate for the object.

### A.19.ECS:1 - Problem frame

`A.19` says how a `CharacteristicSpace` is structured: declared characteristics, declared scales, slots, value sets, declared coordinate groups, and no hidden normalization or aggregation. `A.19.ECS` says how to make such a `CharacteristicSpace` for the evaluated object, so the object can be evaluated and `E.23` can run an improvement loop without inventing values.

The ordinary output is an evaluation characteristic-space specification: a grouped set of characteristics, scales, value meanings, evidence-basis rules, missingness rules, result-row shape, calibration points, coordinate-specific evidence payloads, protected trade-offs, status meanings, and stop or reopen conditions for one evaluated object kind and use scope.

**When to use another pattern.**

- If a suitable evaluation already exists, cite it and use `E.22` for question framing or `E.23` for repeated improvement.
- Use `A.17`, `A.18`, and `C.16` when the problem is one characteristic, one scale, or measurement admissibility and scale lawfulness.
- Use `C.16.P` first when candidate coordinate wording still hides whether the use under repair is a characteristic, scale, coordinate, score, metric label, quality-term repair, or subject-pattern relation.
- Use `A.19` when the problem is the structure of `CharacteristicSpace` itself.
- Use `C.25` when the evaluated EntityOfConcern is a composite engineering quality family that already fits Q-Bundle form.
- Use `F.18` when the problem is durable naming.
- Use `E.21`, `E.9.DA`, or `E.2.DA` when the evaluated EntityOfConcern is respectively one FPF pattern version, one `DRR`, or one FPF-level Pillar-adequacy evaluated EntityOfConcern.

**First useful move.** State what is being evaluated and for which use. If a test is prescribed, start from what it asks you to establish (§4.2, move 1). To find what the work depends on, follow the actual or proposed task to the step where someone would use the object. Compare what they could do with and without the object, allowing for any help they could use instead. If the result stays the same, check what help it took, what the user could establish independently and what options remained. If a difference matters for this use, trace it back to a property of the object. If no such difference emerges, a substitute may supply the same help. Trace the contribution the work uses back to what each supplies (§4.2, moves 1–3). A prescribed test may already identify the property. Look for ways the object could meet it or fall short (§4.2, move 2). What difference would that make to the recipient’s findings or choices? Establish which outcomes are possible in that domain and which inputs fall outside it. Use attainable cases to test the distinctions. Where a rule excludes an outcome, give the grounds for that exclusion. A case that has yet to be found leaves its attainability open.

**Existing-evaluation boundary.** If the answer is "use this existing evaluation" and the evaluated object kind, use scope, floor, protected trade-offs, and stop meanings are already recoverable, do not construct a new `CharacteristicSpace`.

**What goes wrong if missed.** A team says "improve this" and then chooses convenient scores. A scale set appears from nowhere. A low score can conceal that the evaluation does not apply to this kind of object. One visible value improves while the intended use gets worse. A review can say "better" but cannot say which object property changed, what trade-off was protected, or why improvement may stop.

**What this buys.** `A.19.ECS` gives improvement work a way to create the missing evaluation before the loop starts. It keeps `E.23` universal: `E.23` changes the object and asks an evaluation to re-evaluate it; `A.19.ECS` helps build that evaluation when none is yet adequate.

**Primary EntityOfConcern.** The primary EntityOfConcern is the construction of one evaluation `CharacteristicSpace` for one evaluated object kind and declared use.

**Intended reader.** The intended reader is an engineer, analyst, pattern author, evaluator, steward or method designer who must define what counts as improvement for an evaluated object before running an improvement loop.

### A.19.ECS:2 - Problem

FPF already has named patterns for single characteristics, scales, coordinate values, Q-Bundles, and repeated improvement. The gap is the construction of a useful grouped scale set for an evaluated object kind.

Recurring failures:

1. **Scale set from air.** An evaluation lists coordinates because they are familiar, not because they discriminate the evaluated object kind or use.
2. **Wrong-kind comparison.** Objects outside the declared kind are scored as if they were weak objects under improvement, or are silently skipped, instead of being returned to evaluation selection before opening or handled by an object-kind-fit defect/value after opening.
3. **One-score collapse.** Several independent characteristics are averaged into one score, hiding object-kind-fit defects and trade-offs.
4. **Unstated polarity.** Readers cannot tell which direction is preferred or when a value has no preferred direction.
5. **No floor or exceptional meaning.** Values are recorded, but nobody can say what is viable, exceptional, or still inadmissible for the declared use.
6. **No evidence or missingness rule.** A coordinate value is asserted without saying what observation, content locus, test, example, source, or judgment can justify it, or what absence means.
7. **No protected trade-off.** The evaluation encourages improvement on visible coordinates while damaging safety, usability, affordability, source preservation, entry cost, neighbour fit, or another value that should constrain the change.
8. **No stop or reopen condition.** Improvement continues forever or stops after a convenient checklist closure, not because the evaluation says the evaluated object has reached the declared aim.
9. **Specification underdeclaration.** A new evaluation is mentioned in prose, table, rule, or local rubric, but its declared specification does not make evaluated object kind, coordinate set, value meanings, status meanings, relations, and non-use boundaries recoverable.
10. **Result-form underdeclaration.** The evaluation has coordinates, but the returned result can be a prose impression, a two-column value table, or a checklist count without its evidence basis, Scale-appropriate rationale, calibration discipline, or required coordinate-specific payload.
11. **Evidence-basis leakage.** Evidence needed to justify the evaluation result, corpus projection, currentness, retrieval, or parity is written as if it were the evaluated object's own method or user action.

### A.19.ECS:3 - Forces

| Force | Tension |
|---|---|
| **evaluated-object-kind discrimination vs broad reuse** | The evaluation must fit the evaluated object kind, but it should reuse existing FPF characteristic and scale discipline where possible. |
| **Small first version vs enough coordinates** | A useful first evaluation can be compact, but it needs enough coordinates to block false improvement and wrong-kind comparison. |
| **Measurement admissibility and scale lawfulness vs content judgment** | Some coordinates are measured through `C.16`; others are evidence-backed content values. The evaluation must say which is which. |
| **Improvement direction vs trade-off protection** | Preferred movement must be visible without turning every coordinate into an optimization command. |
| **Contrast cases vs overfitting** | Contrast cases are needed to test the scale set, but the evaluation must not become a list of examples only. |
| **Reusable specification vs local use** | A reusable evaluation must make the same evaluation characteristic-space elements recoverable across uses. A local project can use a smaller specification when the use is bounded and non-reusable. |
| **Local stop vs open-ended improvement** | A loop may stop for the declared use while the object and the scale set remain improvable under a new use, source, or comparison concern. |

### A.19.ECS:4 - Solution

Construct an evaluation specification that declares an A.19 `CharacteristicSpace` and its use. The space contains the characteristic slots, Scale bindings and value meanings. The evaluation separately supplies the object kind, use scope, contrast cases, evidence and missingness rules, result content, calibration, protected trade-offs, statuses and stop or reopen conditions; these consumer rules do not become fields of the space.

`EvaluationCharacteristicSpaceSpec := <EvaluatedObjectKindRef, ObjectVersionUnderImprovementRef?, DeclaredUseScope, WorkingReaderScope, QualificationWindow, DiscriminatingCaseSet, ObjectKindFitRule, CharacteristicSlotSet, ScaleBindingSet, PolarityAndPreferredMovement, FloorAndExceptionalMeaningSet, EvaluationEvidenceBasisRule, EvidenceAndMissingnessRule, ResultRowShape, AdjacentValueRationaleRule, CalibrationPointSet, CoordinateSpecificEvidencePayloadRule?, ProtectedTradeoffSet, DominanceOrComparisonRule?, StatusValueSet, StopOrReopenCondition, NeighborPatternExitSet, E22QuestionFrameUse?, E23StartCondition>`

#### A.19.ECS:4.1 - Local names and kind settlement

| Local name | Use | Non-use boundary |
|---|---|---|
| `EvaluationCharacteristicSpaceSpec` | Local specification for constructing one evaluation `CharacteristicSpace`. | Declaring an evaluation alone establishes neither a value for the evaluated object nor permission to act. |
| `EvaluatedObjectKindRef` | Kind of object being evaluated. | — |
| `DeclaredUseScope` | Use for which the evaluated object is being judged or improved. | Not all possible uses. |
| `DiscriminatingCaseSet` | Cases whose evaluations should differ for the declared use, with the scope and grounds for any outcome that cannot occur there. | Tests the choice of coordinates and the kind boundary. |
| `ObjectKindFitRule` | Determines whether the object belongs to the evaluated kind. For an admitted object the floor and its supporting facts determine the property verdict. | Kind fit can be established while a property value remains unknown. |
| `CharacteristicSlotSet` | The grouped slots, each binding one characteristic to one scale. | Not an arbitrary checklist and not hidden aggregation. |
| `ScaleBindingSet` | The chosen scale and value meaning for each characteristic slot. | — |
| `PolarityAndPreferredMovement` | Direction of preferred movement for each coordinate, or a statement that the coordinate has no simple preferred direction. | Not permission to optimize one coordinate while damaging protected trade-offs. |
| `FloorAndExceptionalMeaningSet` | Viable-for-use and exceptional-for-use value meanings for declared coordinates. | An exceptional value does not establish that future improvement is impossible. |
| `EvaluationEvidenceBasisRule` | The checked evidence loci required for the result: object version, corpus/projection loci when corpus-facing, source-currentness loci when currentness is valued, comparator loci when parity is valued, worked-case loci when case coverage is valued, and any missing or unchecked basis that limits the conclusion. | An unchecked premise leaves its dependent value unestablished; it supplies neither a low property value nor a positive evaluation. Do not infer values from reputation, review state, or absence of visible defects. |
| `EvidenceAndMissingnessRule` | What justifies a value and how missing, censored, unknown, object-kind-fit, or boundary-return cases are handled. | Claiming a property value still requires the evidence specified by the rule. |
| `ResultRowShape` | Required result content: coordinate, value and a short rationale, with evidence loci or payload when needed. | A paragraph or table is sufficient when it carries that content; a value list without its basis is insufficient. |
| `AdjacentValueRationaleRule` | For a discrete ordered Scale, explain why adjacent alternatives misstate the evidence; at the top value, state what would lower or reopen it. For a continuous Scale, justify the value or interval at the applicable resolution and uncertainty. | Do not invent adjacent values for a dense Scale or order for nominal categories. |
| `CalibrationPointSet` | Reusable cases and reference values for common disagreements, including 3/4/5 or equivalent adjacent values when the Scale has them. | Calibration uses the declared Scale and supplies no second score system. |
| `CoordinateSpecificEvidencePayloadRule` | Extra payload that a coordinate needs when a category label can fake discharge: comparator plus selected ingredient plus current locus, source plus adopted payload plus currentness window, projection locus plus retrieval cue, or another payload named by value. | Not the evaluated object's method, and not live evaluated-object text unless the evaluated object itself is an evaluation result or projection carrier. |
| `ProtectedTradeoffSet` | Qualities or neighbour claims that must be checked when visible coordinates improve. | Not a hidden veto without a declared evaluation pattern or value meaning. |
| `PrecisionRepairKindRule` | Rule for checking pre-repair and post-repair evaluated object kind, characteristic kind, relation or claim kind, ontic slot, relation position, use relation, admissible use, and scope when coordinate or evaluation wording is repaired; cite another pattern's definition or constraint when it governs that meaning; name a ClaimGraph only when its identity or edition changes the use. | Not permission to change object kind or slot, relation position, use relation, or claim kind by cleaner wording. |
| `StatusValueSet` | Local admissible-use result values for the evaluation. | Not release state, gate status, or evaluator praise. |
| `E23StartCondition` | Minimum condition for using this evaluation inside `E.23`. | — |

These names are local to this pattern.

#### A.19.ECS:4.2 - Construction moves

Use these moves when constructing or repairing an evaluation. They are not a mandatory work sequence; each move is a required content question whose answer must be recoverable before the evaluation is used for improvement.

1. **Name the evaluated object kind and use.** Say what object kind is being evaluated and for which declared use. When designing criteria for someone else’s decision, recover that decision and the terms governing it from the initiating sources (E.22:4.0). For an open request to improve something, trace what it enables someone to do. Try removing its contribution. Could the recipient still do the same work, perhaps with help? Check what the help would cost and what longer or harder tasks the proposed change could make possible. Where several gains are possible, propose them to whoever can set the aim. An established use or a prescribed test supplies its own starting extent. If the evaluated object kind is not recoverable, stop before choosing coordinates.
2. **Build the discriminating cases.** Follow the intended use or a record of the work to a step or finding that depends on the object. Look for a property or combination of properties that would let the recipient proceed or warrant the finding. Propose cases in which that condition holds and cases in which it fails. Check against actual instances or the constraints on the object and its use that the features of each proposed case can occur together. Derive the expected result independently of the scoring rule (move 8). To test the boundary of the kind, look for an input that fails a condition of membership. Show how the evaluation distinguishes a passing object, a below-floor object and an input outside the admitted kind when those cases are possible. If membership or the operating conditions entail one outcome for the whole admitted domain, show why. Identify an empty domain separately. An excluded input calls for evaluation selection or, when already submitted, the declared kind-fit result.
3. **Choose candidate characteristics.** Where move 2 gives contrasting cases, follow the difference in the recipient’s result back to what changed in the object or its interaction with the user. If membership alone settles whether a condition holds, identify the defining property that settles it. Try measuring or judging the relevant property under those conditions. Draw further candidates from the object kind's failure modes, first-principles structure, user or operator harms, domain tradition, current `SoTA`, existing evaluations, and FPF neighbouring patterns named by value.
4. **Bind each slot.** For each candidate, state the characteristic, chosen scale, value set, admissible domain, missingness semantics, and whether the value is a measurement claim or a content evaluation. Keep the property value, object-kind fit, and missing observation distinct. An observed absence of required support can justify a low value; an unperformed check cannot establish that absence. A local diagnostic code such as `0` may represent missing basis only when declared as a code, without the arithmetic or comparison rights of a measured zero. Preserve supported values while leaving dependent conclusions open.
5. **What is missing? What can go?** Could two attainable objects agree on the retained readings and other information available in time yet require different findings or decisions? For a guarantee that the recipient can act, try to find one feasible choice for all cases they still cannot distinguish (A.19 §0). Restore the missing distinction or narrow the claim about what the evaluation can support. Before removing coordinates together, check that the remainder still supports each required judgement, explanation and report. If a property follows from the kind or conditions, give that argument and keep its consequence wherever needed.
6. **Split compound coordinates.** Separate independently needed judgements, different object kinds and incompatible scales. Use the neighbouring pattern for a claim it governs. Several possible remedies for one failure need not require several coordinates.
7. **State preferred movement and trade-offs.** For each declared coordinate, state the preferred direction or explain why no simple direction exists. Name the protected trade-offs that must be checked when the coordinate improves. To find a protected property, follow the improvement into the recipient's work. Which previously possible action might it disable? If another action restores the result, check whether the recipient was promised that particular action or freedom to choose between them.
8. **Define result form, evidence basis, and calibration.** State the required result content, evidence basis, Scale-appropriate rationale rule, calibration cases for common disagreements, and any coordinate-specific payload needed for high or floor-reaching values. For calibration, look for a disagreement that would change a required finding, its grounds or a permissible action. If the conditions already settle the question throughout the admitted cases, show why. Use the rules that apply in that situation to establish which actions are permitted. For a conclusion about what will work, trace the step to the contribution it needs. Derive the effect from the design under stated assumptions or use independent evidence of performance. Compare that judgement with the evaluation. Agreement with a label produced by the same scoring rule cannot establish that the rule protects the action.
9. **Set the floor.** What must the recipient still be able to do? Derive the acceptable combinations for that use. Give a minimum alone when meeting or exceeding it is exactly what suffices. Define exceptional performance, status and when to stop or reopen. For each way to discharge the obligation, derive the combinations of properties that let the recipient use it. If any way will do and the recipient can tell which to use, take their union. If every way must remain available, take the intersection. Before the recipient can tell the cases apart, [require a common choice](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice) or a preparation allowing later choice. Use a numerical cut only where an operating limit, a justified risk calculation or an authorised choice settles it. If two attainable objects with the same score still require different decisions, no cut on that score can separate them.

   **Will one lower limit do?** Suppose every attainable case in scope has an established pass or fail decision and at least one passes. For a finite set of totally ordered scores, try the lowest passing score. Any higher limit would lose that pass. A failure at or above it would pass under any limit low enough to retain it. If all failures are below it, the limit works. If some decisions remain open, a known failure at or above a known pass still rules out a single lower limit. Agreement on the decided cases alone cannot establish it for the rest.

   **Can we set a separate floor on each coordinate and require all of them?** Take a finite set of attainable profiles with known decisions and at least one pass. The test settles the question for those profiles. For a conclusion over the whole use, cover all attainable cases and check that the same profile never calls for different decisions. Use a total order on each coordinate, with higher preferred. For each coordinate take the lowest value among passing profiles. A higher floor there would lose a pass. If any failing profile meets every one of these limits, it would meet any limits that kept all passes. Otherwise the limits work. The combined minima need never occur in a single profile. When this test fails, try one set of floors per passing profile, each requiring at least that profile’s value on every coordinate. Accept a profile if it meets any one of these sets in full. Every pass meets its own limits. If a failure does too, no rule can fit these decisions if it must preserve a pass whenever no coordinate gets worse. Return to the protected conditions and the meaning of the coordinates. For several decisions, [find the boundaries each still needs](../09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer).
10. **Recover dependent claims and their rules.** When a coordinate depends on a separate evidence, assurance, gate, Work, decision, publication, naming, measurement, quality-bundle, OEE/NQD or mathematical-lens claim, identify its subject, relation and the rule that defines or constrains it. An ordinary pattern citation can locate that content. Identify a ClaimGraph only when its identity or edition affects the use; the citation itself establishes no subject fact.
11. **Start `E.23` with a usable evaluation basis.** A repeated improvement loop can start only when the evaluated object version, evidence basis, result form, and evaluation are recoverable for re-evaluation.

#### A.19.ECS:4.3 - Evaluation specification minimum

A.19.ECS does not prescribe a publication or record form. It states which evaluation characteristic-space elements must be recoverable before an evaluation characteristic space is reusable for judgement or improvement. The selected publication or record form may be an FPF pattern, local engineering standard, rubric, table, review form, model card section, protocol note, or project rule, but that form is not governed here.

The evaluation characteristic-space specification must make these items recoverable by value:

| Specification item | Required content |
|---|---|
| `Evaluation problem frame` | Evaluated object kind, declared use, first useful move, existing-evaluation boundary, and what goes wrong if no evaluation exists. |
| `Non-use boundary` | Boundaries that distinguish this evaluation from other questions or claims relevant to its declared use. |
| `Local names and kind settlement` | Any local names used, their meanings, and the boundaries needed to interpret or apply them. |
| `Evaluation expression` | How the required evaluation content is made recoverable in the chosen form. |
| `Object-kind fit rule` | Grounds for admitting an object or treating its dependent coordinates as inapplicable. For an admitted object, specify how the evaluator distinguishes a supported pass, a supported failure and insufficient grounds. |
| `Evaluation evidence basis` | Loci named by value that must be checked or named when a value depends on object version, corpus projection, source currentness, mature comparator, worked case, retrieval, or other external evidence. |
| `Result-row shape` | Coordinate, value and short rationale, plus the evidence locus or payload required for that value. These are content requirements, independent of table or prose layout. |
| `Coordinate set` | Coordinate heads, evaluated-object properties and use conditions, scale/value meanings, evidence loci, and protected trade-offs. |
| `Calibration and payload rules` | Scale-appropriate calibration cases and required coordinate-specific payloads; use adjacent 3/4/5 cases only where the Scale has those values. |
| `Status and stop condition` | Admissible-use statuses, local stop meanings, and reopen conditions. |
| `Worked slices` | Attainable cases that exercise the decisive distinctions, including the treatment of an outside-kind input when possible. Identify the grounds for any outcome excluded throughout the declared domain. |
| `Common anti-patterns` | The false interpretations or values the evaluation must block. |
| `Neighbouring-pattern claim assignment` | Neighbouring FPF patterns named by value and the claims being made that each pattern defines or constrains. |

This minimum is a content requirement, not a file-format requirement. For an FPF pattern publication form, `E.8` still governs the authoring form. `A.19.ECS` only states what the evaluation must make recoverable so that `E.22` can frame an improvement-oriented quality evaluation and `E.23` can run a repeated improvement loop.

When construction or repair changes coordinate wording or evaluation wording, compare the pre-repair and post-repair evaluated object kind, characteristic kind, relation or claim kind, ontic slot, relation position, use relation, admissible use, and scope. Cite another pattern's definition or constraint when it governs the repaired meaning. Identify its ClaimGraph only when identity or edition matters to the repaired use.

A cleaner phrase that changes those items, treats a coordinate position as an object kind, or loses the value's slot, relation position, use relation, or claim kind is a changed evaluation decision, not a wording repair.

#### A.19.ECS:4.4 - Discriminating-case test

Check which of the following outcomes can occur for this use and whether the evaluation can distinguish those that require different findings or actions. If the domain definition rules one out, verify the implication and apply the floor to the remaining possibilities. If the domain is empty, there is no instance on which the evaluation shows success or failure. If attainability is unresolved, state what is known about the evaluation.

1. **Passing evaluated object.** The object belongs to the evaluated kind and the applicable evidence establishes that it passes the rule chosen for this use. Where the rule allows alternative sets of floors (§4.2, move 9), meeting any one set in full suffices. An admitted object can still have an unresolved verdict if the required grounds are missing.
2. **Below-floor evaluated object.** The object is of the evaluated object kind or a declared comparable family, but fails the declared floor rule. With alternative sets of floors, show how it falls short in each set.
3. **Outside-declared-object-kind boundary case.** Before the evaluation is opened, the object should return to evaluation selection or construction rather than be treated as the evaluated object kind. If the evaluation has already been invoked for that object, the result identifies the object-kind-fit defect or repair status and marks the affected coordinates inapplicable under the declared rule. It does not assign weak property values to an object outside their domain.

If a proposed alternative falls outside the kind, check whether the use calls for comparing different ways to achieve the same result. Establish the basis for that comparison separately.
#### A.19.ECS:4.5 - Scale-set improvement

Improve an evaluation when its use misses a consequential defect, rejects an admissible object, recommends a harmful repair, fails on a new use, or demands more work than its decision value justifies. First distinguish a defect in the evaluation from a failure to perform it, unavailable inputs, or reliance beyond its scope. A better-written specification and more agreement among evaluators do not by themselves establish better decisions.

Use the following comparison to decide whether to adopt a change:

1. **Identify what would improve for the recipient.** State what the recipient could establish or justify better, which decision or action could change, or how a change could reduce the cost of obtaining the result. Keep the present evaluation as the basis of comparison. Where judgements disagree, trace the disagreement back through the rule to the evidence and try changing the step that led to it. If the rule treats two different performances alike, try recovering the missing distinction from the evidence already collected. If the evidence itself makes them look alike, look for a point in the work where you could observe the difference. For excessive cost, try omitting a step and check what it contributed (move 2).
2. **Establish the relevant differences independently.** Derive from the use which outcomes, costs and protected qualities matter and which variations can occur. Exercise attainable disagreements when they can change the adoption decision. A subject rule can establish the comparison across its domain. For example, removing a duplicate calculation preserves verdicts if the retained calculation entails the same result for every admitted input. If the second calculation was independently obtained to expose an error, account for the checking function it served.
3. **Apply both evaluations to the same material.** Keep object versions, task conditions and available evidence comparable. Inspect missed defects, false objections, the proposed action, damage from that action and the work needed to obtain and use the answer. Investigate disagreement through the conflicting grounds and conditions; neither majority agreement, stricter verdicts nor a larger finding count establishes practical improvement.
4. **Justify adoption for the intended use.** A change fitted to known cases needs independent grounds covering the claim made for it. These may include new observations under the intended conditions or a subject argument establishing the result across the required domain. State what the evidence covers and any prior exposure or help in an empirical trial. An individual new case can settle its own decision. A wider adoption claim needs grounds for that reach.
5. **Choose at attainable cost.** Use `C.11.DUA` to weigh the gain in what the recipient can establish, justify or do, including any saving in effort, against preparation, data collection, independent judgement, interpretation, repair, repeated evaluation, maintenance, transition and displaced useful work. Keep uncertain and non-commensurable costs visible. Adopt for the supported use, retain on a bounded trial, revise, reject, or keep the existing adequate evaluation.
6. **Preserve scoped results.** Keep earlier results with their original scope. For the same earlier report, try varying what was left out within the limits of the evidence. If the new comparison changes, seek the omitted readings. Otherwise use the common answer where established. Check which earlier comparisons still apply and which require a conversion or a correspondence between local meanings (A.19 §5.2.4). Establish the required links between subjects, scales and conditions of use, or leave that comparison open. Revisit the affected conclusions. If only the preference changes, can you recover the new choice from the retained readings (A.6.0 §4.10.1)? If the evaluation also determined which variants could be developed further, compare what can still be built (C.18 §4.4.3).

This comparison checks the evaluation's practical contribution. Use `E.21` separately when the specification is an FPF pattern whose quality is in question; `E.9.DA` for the decision record selecting it; `E.2.DA` for FPF-level Pillar adequacy; `F.18` for naming; and `C.16`, `A.17`, `A.18`, or `A.19` for measurement, scale or characteristic-space admissibility. Their results answer those questions and can supply premises here. Use `E.23` when repeated improvement of the evaluation is needed.

An independent subject basis and a bounded adoption comparison can settle the choice without creating an endless sequence of numeric meta-evaluations. If a decisive premise remains unknown, retain the corresponding limit or trial disposition; another score does not supply that premise.

See §5 for the distinction between developing a criterion and justifying its adoption.

### A.19.ECS:5 - Archetypal Grounding

**FPF pattern quality.** The evaluated object kind is one FPF pattern version. The existing evaluation is `E.21`, so `A.19.ECS` stays closed unless `E.21` itself is being redesigned. `E.23` may improve the pattern version under `E.21`.

**DRR adequacy.** The evaluated object kind is one `DRR` version for a declared campaign-decision use. The existing evaluation is `E.9.DA`. If a campaign needs a different DRR adequacy coordinate, `A.19.ECS` can test whether that coordinate belongs inside `E.9.DA`, another evaluation, or no current FPF pattern.

**FPF Pillar adequacy.** The evaluated object is FPF as a corpus or release candidate. `E.2` gives the Pillars; `E.2.DA` is the evaluation. `A.19.ECS` explains why `E.2.DA` needs evaluated object, use, eligibility, coordinates, evidence loci, stop meanings, and neighbour governing relations rather than a Pillar essay.

**Name improvement.** The evaluated object is a durable term candidate. `F.18` already supplies a grouped lexical quality vector: `SemanticFidelity`, `CognitiveErgonomics`, `MorphologicalActionFit`, and `AliasRisk`, plus NQD discipline over candidate names. `A.19.ECS` treats `F.18` as an existing local evaluation for naming, not as a reason to build another one.

**No evaluation yet.** “Make onboarding better” leaves the intended change open. Must newcomers finish in time with coaching or decide on their own? A newcomer who can decide independently and one who cannot may both finish in time if a coach supplies the decision. To assess independent choice, recover what the newcomer did before help. §4 gives the characteristics, floors, evidence and trade-offs E.22 needs to frame the evaluation and E.23 to improve the method.

**Worked comparison.** A team proposes replacing a review criterion that counts source links with one that checks whether a required claim is supported. A known defective text has many links but omits the dependent claim; a difficult admissible text uses one sufficient source and a different valid explanation. The new criterion detects the omission and preserves the admissible explanation. A proposed repair that copies every source paragraph would make ordinary use harder, so the comparison also checks the repaired text.

These are development results on known cases. For adoption, obtain grounds that cover the intended use beyond what was fitted to those cases. An applicable rule, general argument or independent existing evidence can suffice. If the claim concerns how a participant performs, use evidence of that participant’s work under the relevant conditions, including help or prior exposure that could have supplied the choice. Consider the cost of obtaining the needed grounds. If the new criterion merely produces objections or requires a whole-corpus reading for every local use, revise it or retain the earlier procedure within its supported scope.

### A.19.ECS:5.1 - Bias-Annotation

A.19.ECS corrects score-first bias. Teams often begin improvement by choosing convenient scores, visible dashboards, or familiar criteria. Start where the recipient needs the object. What could they still do or establish without its help? Trace the contribution to a property of the object. Use differences that can actually arise to choose what to judge and what other gains to protect (§4.2). If the test is prescribed, start with what it asks you to establish.

It also corrects evaluation-reuse bias. A reusable evaluation is useful only when it fits the object kind and use. If the existing evaluation already fits, use it; if it does not, construct or repair the evaluation characteristic space before starting an improvement loop.

### A.19.ECS:6 - Conformance checklist

| Check | Requirement | Why |
|---|---|---|
| `CC-A19ECS-1` | An evaluation characteristic-space specification SHALL name evaluated object kind, use scope, reader scope, and qualification window. | Prevents context-free quality claims. |
| `CC-A19ECS-2` | The specification SHALL distinguish attainable outcomes that change the required finding, its grounds or the decision and state how outside-kind inputs are handled. For an outcome excluded from the declared domain, give its exclusion grounds. | Could identical readings conceal a difference the recipient must establish? |
| `CC-A19ECS-3` | Each coordinate SHALL bind one characteristic to one scale, including for an ordinal content evaluation. State separately whether the value is a measurement claim or a content evaluation. | Preserves A.17/A.18/C.16/A.19 discipline. |
| `CC-A19ECS-4` | Each coordinate SHALL state value meanings, polarity or no-simple-direction value rule, evidence rule, and missingness rule. | Makes values replayable. |
| `CC-A19ECS-5` | The specification SHALL justify the floor and state exceptional, status, stop and reopen meanings for the declared use. | Lets improvement stop locally without claiming final perfection. |
| `CC-A19ECS-6` | Protected trade-offs SHALL be named when improving visible coordinates can harm another live value. | Blocks Goodhart-style improvement. |
| `CC-A19ECS-7` | The specification SHALL not average ordinal coordinates or turn undeclared coordinates into hidden pass, waiver, or failure. | Preserves non-scalar comparison. |
| `CC-A19ECS-8` | Wrong-kind objects SHALL return to evaluation selection before opening. After invocation, report the kind mismatch and the declared inapplicability of dependent coordinates instead of assigning low property values outside their domain. | Preserves declared coverage and distinguishes object fit from property quality. |
| `CC-A19ECS-9` | If made reusable beyond one local use, the evaluation characteristic-space specification SHALL make the minimum items in `A.19.ECS:4.3` recoverable by value. If the selected publication form is an FPF pattern, `E.8` also applies to that publication form. | Prevents underspecified evaluations. |
| `CC-A19ECS-10` | If the evaluation itself changes, justify its adoption or trial through §4.5 and name the comparability effect on earlier results. Keep known-case development, independent adoption evidence and full cost distinguishable. | Prevents silent value drift and improvement claims based only on the new evaluator. |
| `CC-A19ECS-11` | The evaluation characteristic-space specification SHALL state any evidence, assurance, gate, work, decision, publication, naming, measurement, Q-Bundle, OEE/NQD, mathematical-lens, or related claim as a subject assertion or named relation by value when that claim is being made. The coordinate Solution carries the evaluation construction itself; a subject-pattern locator, reference boilerplate, architecture-placement rationale, and neighboring content stay in relations, rationale, source-basis, or decision-rationale material unless they change a coordinate. | Prevents an evaluation from becoming a second ontology or reference boilerplate. |
| `CC-A19ECS-12` | A reusable evaluation characteristic-space specification SHALL state what would lower, reopen, or retire the evaluation: missing contrast case, changed use, changed source-use relation or source-currentness status, hidden trade-off loss, or corrected neighbouring-pattern claim assignment. | Makes high-value evaluation claims falsifiable instead of permanent praise. |
| `CC-A19ECS-13` | A reusable evaluation specification SHALL define the required result content and require a short rationale for every coordinate value, in a sufficient prose or table form. | Makes the value and its basis recoverable. |
| `CC-A19ECS-14` | It SHALL define the evaluation evidence basis and any coordinate-specific evidence payload needed for source-currentness, comparator, corpus-projection, worked-case, retrieval, or external-currentness claims. Apply the declared missingness rule when evidence is missing or unchecked. Lower a value for that absence only when the coordinate's value rule evaluates evidence adequacy or otherwise makes that absence a lower value; do not infer a low property value merely from an unknown value. | Makes values replayable while preserving missingness and the declared coordinate coverage. |
| `CC-A19ECS-15` | When different evaluators will reuse it, the specification SHALL provide calibration cases for common disagreements: adjacent-value cases where the Scale has them, or the applicable reference values, resolution and uncertainty for continuous readings. | Keeps calibration compatible with the Scale. |
| `CC-A19ECS-16` | It SHALL declare where result evidence, corpus-projection evidence, retrieval evidence, comparator evidence, currentness evidence, and quality-status evidence live. These payloads SHALL stay in the evaluation result, evidence basis, projection carrier, or selected publication carrier unless the evaluated object itself is that carrier. If the payload implies a user-facing action for another evaluated object, publish that move or boundary, not the carrier proof. This is an evaluation-payload placement rule, not a lexical ban: evidence-use payloads do not enter live evaluated-object text merely because they are true or useful to authors or evaluators. | Prevents evaluation evidence from leaking into the evaluated object's method or live text. |
| `CC-A19ECS-17` | If construction or repair changes coordinate wording or evaluation wording, perform a pre/post check of evaluated object kind, characteristic kind, relation or claim kind, ontic slot, relation position, use relation, admissible use, and scope. Use the relevant definition or constraint from another pattern when it governs the repaired meaning; identify a ClaimGraph only when its identity or edition affects use. | Prevents coordinate cleanup from changing what the evaluation evaluates. |

### A.19.ECS:7 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| **Scale set from air.** | Coordinates appear because they are familiar. | Follow the intended use to a step that depends on the object. Compare what would let the recipient proceed with what could prevent it. Trace the difference to a property the evaluation needs to distinguish (§4.2, moves 1–3). |
| **Wrong-kind object forced through the table.** | Objects outside the declared kind are either scored as weak members of that kind or silently exempted from declared coordinates. | Add an object-kind-fit rule and boundary cases: before opening, return to a suitable evaluation; after invocation, record an object-kind-fit defect/value or repair status. |
| **Checklist masquerading as characteristic space.** | A list of tasks is treated as coordinates. | Convert each task row to an evaluated EntityOfConcern property with a characteristic, scale, value meaning, and evidence rule, or move it to work planning. |
| **One total quality score.** | Several ordinal values are averaged. | Use coordinates, statuses, dominance or comparison rule, and protected trade-offs; do not scalarize unless a neighboring pattern governing the claim declares the operation. |
| **Improvement without floor.** | A loop continues because more change is possible. | State floor, exceptional meaning, stop condition, and reopen condition. |
| **Hidden value drift.** | The evaluation changes while old evaluations are compared as if nothing changed. | Version the evaluation and state comparability, bridge, or retirement. |
| **Evaluation theft.** | The new evaluation starts asserting evidence, assurance, gate, work, decision, or publication truth without the corresponding predicate and case facts. | State each neighboring subject assertion under its predicate or constraint and leave only the value evaluation here. |
| **Values without their basis.** | An evaluator returns a value or impression without the required evidence and rationale. | Make each value and its grounds recoverable in sufficient prose or a table; apply the declared missingness rule where needed evidence is missing or unchecked. |
| **Evidence basis as evaluated-object method.** | Corpus projection, retrieval, currentness, comparator, monolith-parity, quality-status evidence, or author or reviewer turn correspondence is written in the evaluated object as if it were what the evaluated-object user does. | Move the evidence to the evaluation result, evidence basis, projection carrier, or selected publication carrier; keep only the user action or boundary that the evidence justifies. |
| **Coordinate wording as ontology change.** | A coordinate or repair name sounds cleaner, but changes the evaluated object kind, characteristic kind, relation or claim kind, admissible use, or scope. | Treat it as a changed evaluation decision, recover the pre/post kind relation, and repair or reopen the evaluation rather than accepting lexical cleanup. |

### A.19.ECS:8 - Consequences

A conforming `A.19.ECS` result lets `E.22` ask a useful improvement-oriented quality-evaluation question and lets `E.23` run a repeated improvement loop without inventing values during the loop.

It also gives object-specific evaluation patterns such as `E.21`, `E.9.DA`, `E.2.DA`, and `F.18` a common construction shape: evaluated object kind, use, contrast cases, coordinates, value meanings, evidence basis, result-row shape, calibration points, coordinate-specific payloads, protected trade-offs, status meanings, and local stop or reopen condition.

Reuse may require additional explanation of the evaluation's applicability, value meanings, evidence requirements and limits. When a local rubric is enough, keep the rubric local. When reuse is needed, carry the evaluation by value.

### A.19.ECS:9 - Rationale

An evaluation used to justify improvement must distinguish practical gains from changes to convenient proxies. Its object-kind fit, value meanings, evidence, missingness, protected trade-offs and stop conditions explain what a better reported value permits the practitioner to conclude.

`A.19` governs the structure of `CharacteristicSpace`; `A.19.ECS` governs the construction method for evaluations of declared EntityOfConcern kinds and uses. `A.19.ECS` governs the selected characteristics, scales, coordinate construction, and evaluation-use boundaries of the evaluation characteristic space, not its publication or record form. An FPF pattern is only one possible publication form when the evaluation belongs in FPF; a local rubric, standard, table, or project rule is enough when the use is local.

`E.23` stays a universal loop method because it does not need to know how every domain chooses its scales. Domain and FPF-specific evaluations such as `E.21`, `E.9.DA`, `E.2.DA`, and `F.18` keep coordinate choices inside those evaluations.

### A.19.ECS:10 - SoTA-Echoing

| Claim | Cited practice line | Adoption in A.19.ECS | Boundary |
|---|---|---|---|
| Evaluation artifacts must declare intended use, object, criteria, and missingness before their values are useful. | Cited reporting approaches: BenchmarkCards/EvalCards practice for evaluation-card structure, model-card lineage for intended-use and performance-characteristic reporting, and HELM/VHELM/AHELM-style evaluation suites for scenario, metric, raw-result, and modality-extension transparency. | `A.19.ECS` starts from evaluated object kind, use scope, contrast cases, coordinate meanings, evidence rule, and missingness rule. | A.19.ECS does not prescribe a publication format. |
| Multicriteria evaluation needs preserved dimensions and protected trade-offs. | Cited QD overview: `A survey on Quality-Diversity optimization: Approaches, applications, and challenges`, Swarm and Evolutionary Computation 100:102240 (2026); retained design lineage: MCDA and value-focused thinking for criterion separation and trade-off visibility. | The pattern requires coordinate values, polarity or no-simple-direction value rule, protected trade-offs, status meanings, and stop or reopen conditions. | Scalarization belongs only to a neighboring pattern governing the claim or declared local method. |
| Improvement concern can damage the intended value when the evaluation is a weak proxy. | Cited proxy-risk studies: `Goodhart's Law in Reinforcement Learning` (ICLR 2024) and catastrophic-Goodhart reward-misspecification work (NeurIPS 2024); retained lineage: Goodhart taxonomy. | `A.19.ECS` requires evidence rules, missingness rules, protected trade-offs, and lowering/reopen conditions before a loop can treat a value as improved. | It is not an anti-measurement rule; it makes the measurement or ordinal evaluation explicit enough to be challenged. |
| OEE and NQD work keeps the quality side distinct from novelty, diversity, archive, pool, and selected-set semantics. | QD, OEE, and NQD neighbour basis: quality-diversity work evaluates quality together with novelty and diversity, while archive and front are separate relations. Use `C.17` for novelty and diversity characterization, `C.18` for archive and front relations, `C.19` for pool treatment, `G.5` for selected-set result declaration, `G.9` for parity, and `G.11` for currentness and refresh. When audience availability is current, use `E.17` for a source-backed publication face and return to source and `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability. | An evaluation may supply `Q` values. It does not thereby establish neighboring search, selection, retention, currentness, or publication claims. Examples include novelty, diversity, archive, front, pool, selected-set, parity, refresh, and publication claims; apply the named definitions and tests only when the corresponding claim is current. | `A.19.ECS` constructs an evaluation `U.CharacteristicSpace`; using it neither performs nor establishes OEE or NQD generation, selection, archive, publication, parity, or refresh. |
| Evaluator quality must be connected to the decisions it improves. | Kim et al., [*Rethinking Reward Model Evaluation Through the Lens of Reward Overoptimization*](https://arxiv.org/abs/2505.12763v1) (2025), studies reward-model evaluation in bounded mathematical tasks. HCD.18/.19 supply developed domain treatments of criterion error and support conditions; C.11.MV supplies the general comparison of a Method option's practical worth. | **Adapt:** §4.5 compares missed defects, admissible difficult cases, proposed repairs and cost. For instructional material, derive the tasks from what the reader must learn to do (HCD.18 §§4.2–3). Check what the material leaves the reader to decide and whether the criterion rejects a valid answer. To assess an actual attempt, establish which choices the reader made before help (HCD.19 §§4.2, 4.4). C.11.MV helps compare the worth of the alternatives. Establish the criteria and their validity in the subject. | Reward-model correlation, evaluator agreement and a better specification do not establish general decision usefulness. Reopen when a target use cannot obtain the independent basis the comparison needs. |
| Adaptive reuse can turn adoption cases into tuning material. | Dwork et al., [*Generalization in Adaptive Data Analysis and Holdout Reuse*](https://arxiv.org/abs/1506.02629) (2015), is statistical lineage; Iacob et al., [*The Red Queen Gödel Machine*](https://arxiv.org/abs/2606.26294v2) (2026), is cited bounded research on evolving evaluation. | **Adapt:** separate known-case development from independent adoption, preserve scope and expose cost in §4.5. | Neither statistical holdout guarantees nor benchmark improvement transfers automatically to qualitative framework evaluation. Reopen if leakage, a new population or comparison burden defeats the intended use. |

### A.19.ECS:11 - Relations

| Pattern | Relation |
|---|---|
| `A.19` | Defines `CharacteristicSpace`. `A.19.ECS` gives the method for constructing one evaluation `CharacteristicSpace` for an evaluated object. |
| `A.17`, `A.18`, `C.16` | Govern characteristics, scales, scale values, coordinates, measures, units, measurement admissibility, and scale lawfulness. `A.19.ECS` uses them by reference for each slot. |
| `C.25` | Governs Q-Bundle normal form for composite engineering quality families. `A.19.ECS` may select or repair the characteristic-space part before a Q-Bundle endpoint is used. |
| `E.22` | Frames one improvement-oriented quality-evaluation question after an evaluation is declared. `A.19.ECS` constructs the missing or inadequate evaluation. |
| `E.23` | Governs repeated improvement after evaluated object version and evaluation are declared. A.19.ECS constructs a missing evaluation and supplies the adoption comparison when that evaluation changes. |
| `C.11.DUA` | Weigh what the evaluation can help the recipient establish, justify or decide against the full cost of obtaining and using the result. Keep any independently required checks (§4.5). |
| `E.21` | Existing evaluation for one FPF pattern version. `A.19.ECS` explains the construction shape but does not replace `E.21`. |
| `E.9.DA` | Existing evaluation for one `DRR` decision-adequacy claim. `A.19.ECS` does not replace it. |
| `E.2.DA` | Existing evaluation for FPF-level Pillar adequacy. `A.19.ECS` explains why it must publish evaluated object, coordinates, values, evidence loci, status, and stop meanings. |
| `F.18` | Existing naming discipline with a grouped lexical quality vector. Use `F.18` for durable term and name improvement. |
| `C.16.P`, `C.16.Q`, `E.10`, `A.6.P`, `C.2.P` | Repair overloaded characteristic/scale/score, quality, lexical, relation, and source-use wording before it becomes a coordinate or status value. |
| `C.17`, `C.18`, `C.19`, `G.5`, `G.9`, `G.11` | Govern OEE/NQD novelty, diversity, archive, pool, selected-set, parity, and refresh semantics. An evaluation may supply `Q` values, but it does not govern the rest of OEE/NQD. |
| `C.29` | Use C.29 when defining or justifying coordinates leaves a mathematical representation or transfer question unresolved. An adequate local calculation or domain model needs no separate C.29 result. |
| `A.10`, `B.3`, `A.20`, `A.21`, `A.15` | Govern evidence, assurance, local CV, gates, and work when an evaluation result is reused for those claims. |

### A.19.ECS:End
