## E.8.ECSPF - Author an FPF Pattern from an Accepted Evaluation CharacteristicSpace Specification

> **Type:** Authoring method pattern
> **Status:** Stable
> **Normativity:** Normative

### E.8.ECSPF:1 - Problem frame

Use this pattern when an accepted `EvaluationCharacteristicSpaceSpec` constructed or repaired under `A.19.ECS` has been selected for durable FPF publication, and an author must turn it into a practitioner-facing pattern. The author must explain how to perform the evaluation defined by that specification so its values remain usable, reviewable and bounded.

`A.19.ECS` guides construction or repair of the specification: what is evaluated, for which use, how values are justified and what the result permits. Section 4.3 below identifies the complete accepted content to publish. `E.8` supplies the ordinary FPF authoring form. `E.8.ECSPF` tells the author how to carry the accepted specification into that form.

The specification, its `CharacteristicSpace`, the authored pattern content, a later evaluation of an object, and the result of that evaluation remain different things.

**Not this pattern when.** Use `A.19.ECS` when the characteristic-space specification is missing or inadequate. Use `E.8` when the pattern is not an evaluation-characteristic-space pattern.

Use `E.21`, `E.9.DA`, `E.2.DA`, `F.18`, `C.25`, or a project-local evaluation when one already supplies the value meanings for the evaluated object and use. Use `E.22` to frame one quality evaluation and `E.23` to run repeated improvement.

Use a local rubric, table, or project rule instead of an FPF pattern when the evaluation is not intended for durable FPF reuse.

**First useful move.** Start from the accepted `A.19.ECS` specification. Before presenting coordinate tables or conformance rows, name the evaluated object kind, declared use, working reader, qualification window, and first action-guiding evaluation use in the pattern's recognition text.

**FPF-publication boundary.** If the evaluation is local, temporary, or project-specific, do not publish an FPF pattern. Keep the `A.19.ECS` specification in the local publication form. For each neighbouring FPF pattern the evaluation uses, cite the pattern and name its contribution.

**What goes wrong if missed.** The pattern, the accepted specification, the evaluation, and its result collapse into one supposed object. The pattern then becomes a score sheet, review form, checklist, or taxonomy. The coordinate table appears before the working situation.

Readers can see values but cannot tell when to use them, what to do after an evaluation result, which objects are outside the declared evaluated-object kind, or which neighbouring pattern supplies the needed evidence, assurance, gate, work, decision, naming, measurement, or improvement guidance.

**What this buys.** `E.8.ECSPF` lets an author publish evaluation guidance as a pattern: practitioner-readable first, exact enough for review, and bounded enough for a later evaluator to use with the framing guidance in `E.22` or the repeated-improvement guidance in `E.23`.

**Primary EntityOfConcern in plain terms.** The primary EntityOfConcern is the authored FPF pattern content and its publication form for one accepted evaluation characteristic-space specification.

**Primary working reader.** The first reader is an FPF author or reviewer turning an accepted evaluation characteristic-space specification into a reusable FPF pattern for later practitioners, managers, and stewards.

### E.8.ECSPF:2 - Problem

An author can use `A.19.ECS` to produce a good evaluation characteristic-space specification and still lack guidance on publishing it as an FPF pattern.

The author can use `E.8` to produce a good generic FPF pattern and still lack guidance on where to place a coordinate set, object-kind-fit rule, evidence basis, result-row shape, calibration points, status set and stop condition when they are the pattern's main content.

Recurring failures:

1. **Publication-form/content collapse.** The accepted specification, its `CharacteristicSpace`, the authored pattern, a later evaluation, and the evaluation result are treated as one object.
2. **Table-first pattern.** Coordinate rows arrive before evaluated object kind, use, first move, FPF-publication boundary, and object-kind boundary.
3. **Checklist substitution.** Conformance rows replace the `Solution` instead of checking a readable evaluation method.
4. **Underpublished values.** Coordinate names are present, but reader or qualification limits, value meanings, missingness, polarity, protected trade-offs, comparison rule, status meanings, neighbouring exits, or stop and reopen conditions are missing.
5. **Missing distinctions.** The explanation supports one decision while other attainable outcomes require different action.
6. **Neighbour theft.** Claims about evidence, assurance, gates, work, decisions, naming, measurement, OEE or NQD, or mathematical lenses are carried as if this evaluation-characteristic-space pattern defined or justified them.
7. **Pattern-quality confusion.** The author uses `E.21` to judge whether the FPF pattern version is good, but forgets that the new pattern must still carry the accepted evaluation characteristic-space specification for one evaluated object kind by value.
8. **Quality-carrier leakage.** `E.21` values, corpus projection, README/ToC/E.11 alignment, retrieval, cold-reader evidence, monolith parity, landing evidence, or developer/reviewer/executor correspondence for the publication form are written into the evaluation pattern as if they were the evaluated object's method.

### E.8.ECSPF:3 - Forces

| Force | Tension |
|---|---|
| **Recognition first vs coordinate completeness** | Coordinate meanings and required result content must be inspectable, but the reader must see the working situation and first evaluation use before those details. |
| **Generic E.8 form vs evaluation content** | The canonical pattern skeleton stays fixed, but the evaluation has special content fields from `A.19.ECS`. |
| **Reusable FPF pattern vs local evaluation** | FPF publication is useful only when the evaluation is durable and reusable beyond one local project. |
| **Value meanings vs checklist burden** | Give the selected values and statuses and explain what they mean while keeping the pattern readable as practitioner guidance. |
| **Related-pattern statements vs second ontology** | For each outside claim, the pattern must state the concrete contribution it uses from neighbouring content, without forcing every contribution into one verb list or becoming a directory of possibly related patterns. |
| **Evaluation of object vs evaluation of FPF pattern version** | The evaluation judges its evaluated object; `E.21` may separately evaluate whether the authored FPF pattern publication form is good enough. |

### E.8.ECSPF:4 - Solution

When an accepted `A.19.ECS` specification is selected for durable FPF publication, use `E.8` to write a pattern that teaches the specified evaluation, with these additional placement rules:

1. **Keep the objects separate.** The accepted specification says what the evaluation requires. The publication form arranges the pattern. The authored content teaches a later practitioner how to evaluate an object. That later evaluation produces a result. The specification, its `CharacteristicSpace`, the evaluation, the evaluated object and the result each remain distinct from the pattern.
2. **Put recognition before coordinates.** The opening text names evaluated object kind, declared use, working reader, qualification window, first evaluation use, FPF-publication boundary, what goes wrong, and what the pattern buys before any dense table.
3. **Carry the complete accepted specification by value.** Put every required value, and every optional value whose trigger holds, where a practitioner needs it. Do not discharge this move by citing `A.19.ECS`, copying field names, or pointing to an author-only record. The `Solution` and its nearby practitioner-use sections carry the selected values from the accepted specification.
4. **Publish the grounds for the distinctions.** Explain the rule the evaluator can use throughout the intended range, including kind fit and the floor where they can vary. Where the evaluator must change how a decision is reached, work through that change and its grounds. One derivation may establish the decision for a whole range of values. Add a contrasting case where readers need it to recognize another way of deciding. If the accepted specification excludes an outcome, explain what excludes it and how the evaluator can recognize those conditions. Report an empty domain or unresolved attainability under A.19.ECS §4.4.
5. **Keep ordinal coordinates separate and protect against proxy improvement.** Do not create an undeclared total, average, or “overall score” from ordinal coordinates. Whenever a visible value improves, ask whether any intended value or protected trade-off became worse. If the published guidance would reward that loss, stop the comparison and reopen the specification.

   If a bounded use needs scalarization, name the method, its use, any information loss, and its applicability and stop or return conditions; do not present that scalar as “the evaluation”.
6. **Keep checklist rows secondary.** Conformance checks verify that the evaluation is recoverable and usable. They do not become the user's method.
7. **State the concrete contribution used for each outside claim.** When `Relations` or a grounded local boundary makes a claim about, for example, evidence, assurance, work, naming, measurement, or improvement, cite the applicable `PatternID` and say in ordinary terms what its content contributes here. It may supply an evidence-use boundary, an assurance calculus, a gate decision rule, a measurement test, repair guidance, or something else; these are examples, not a closed vocabulary.

   The `PatternID` is enough for ordinary use. Identify an assertion, episteme edition, or `ClaimGraph` only when interpretation, migration, conflict, publication, or reuse depends on that identity. Treat guidance as a `U.Method`, a qualifying `U.MethodDescription`, or a Method use only after its own admission test passes and the current claim needs that identity.

   Use `F.19` for ordinary wording repair. When a repair can change an FPF-governed meaning, confirm that the evaluated object and its kind, relation or claim kind, live ontic slot, relation position, use relation, admissible use, and scope remain recoverable before and after the repair, as applicable to the changed claim.
8. **Keep pattern-quality evaluation separate.** For a pattern-quality conclusion, use an adequate `E.21` result for the exact pattern version, declared use and relevant conditions. Assess what remains open. If the commission asks for a new assessment, carry it out under the specified conditions, including any required independence. A later evaluator uses the guidance published in the pattern to evaluate the declared object kind.

   The `E.21` result, corpus-projection evidence, README/ToC/E.11 alignment, retrieval or cold-reader evidence, monolith parity, landing evidence, and developer/reviewer/executor correspondence stay in the quality, review, projection, or release carriers unless the pattern's own `EntityOfConcern` and user-facing action are that evaluation or projection work.

The authoring flow and the quality-improvement flow are different. First an author carries an accepted specification into a pattern. Later a practitioner may use that pattern's guidance to evaluate an object and record a result. `E.22` and `E.23` provide guidance for framing or repeating that work.

A reviewer's later `E.21` evaluation of this pattern is evidence about the authored pattern, not part of the object evaluation that the pattern teaches. That evidence may cause edits to recognition text, coordinates, cases, or boundaries, but it remains outside the pattern unless rewritten as user-facing evaluation guidance.

#### E.8.ECSPF:4.1 - Canonical placement table

| E.8 section | Evaluation-specific content |
|---|---|
| `Problem frame` | Evaluated object kind, declared use, working reader, qualification window, first useful evaluation use, FPF-publication boundary, what goes wrong without this evaluation, and what practical move the evaluation enables. |
| `Problem` | Failure modes that the evaluation prevents: wrong-kind scoring, hidden value drift, proxy value, one-score collapse, missingness confusion, or neighbour theft. |
| `Forces` | Tensions among reuse, coordinate count, readability, measurement admissibility, trade-off protection, local stop, and open-ended improvement. |
| `Solution` | Every required accepted-specification value and every triggered optional value: object and use, reader and qualification limits, cases and kind-fit, coordinate and scale bindings, value meanings and preferred movement, evidence and missingness, result form and calibration, coordinate-specific evidence, trade-offs and comparison, statuses, exits, and stop or reopen conditions. |
| `Archetypal Grounding` | A worked account of how the rule leads to decisions over its intended range and how to handle an input outside the declared kind when one can occur. Give the grounds for an excluded outcome where these matter for the use. |
| `Bias-Annotation` | Known skew in source examples, reader family, domain tradition, measurement preference, benchmark preference, or FPF-internal reuse. |
| `Conformance Checklist` | Checks that the specification is recoverable, not that a reviewer likes the evaluated object. |
| `Common Anti-Patterns` | Score-sheet pattern, checklist-as-solution, table-first recognition failure, neighbour theft, one total score, hidden value drift. |
| `Consequences` | What changes in practice after a conforming evaluation use, its scope, next action, stop or reopen, and the concrete contribution supplied by neighbouring content for any outside claim. Add a denied consequence only when a plausible intended reader has an independent reason to infer it. |
| `Rationale` | Why this coordinate set and publication form are selected, including relation to `A.19.ECS` and existing evaluations named by value. |
| `SoTA-Echoing` | Current practice that changes evaluated-object selection, coordinate choice, value meaning, missingness, comparison, or stop discipline. |
| `Relations` | `A.19.ECS`, `E.8`, `E.21`, `E.22`, `E.23`, and the domain or neighbour patterns that supply the outside claims. |

#### E.8.ECSPF:4.2 - Local names and kind settlement

A later practitioner uses the authored guidance to evaluate an object and obtain a result. Establish the identity of a `MethodDescription`, `Method`, assignment, or dated `Work` only when it matters to the receiving claim. The specification, its `CharacteristicSpace`, the authored pattern, that evaluation, and its result remain distinct.

#### E.8.ECSPF:4.3 - By-value carry-through

Carry the accepted specification through the pattern in practitioner order. “By value” means that the reader can find the selected value and use it; a field name, an `A.19.ECS` citation, or an author-only attachment is not enough.

| Practitioner need | Accepted values that must be present |
|---|---|
| Recognize whether to enter | `EvaluatedObjectKindRef`, `DeclaredUseScope`, `WorkingReaderScope`, `QualificationWindow`, and `ObjectVersionUnderImprovementRef` when the evaluation is tied to one object version. |
| Test the boundary | `DiscriminatingCaseSet` and `ObjectKindFitRule`, including which outcomes are possible under the domain and floor, and how outside-kind inputs are handled. |
| Judge the object | `CharacteristicSlotSet`, `ScaleBindingSet`, `PolarityAndPreferredMovement`, and `FloorAndExceptionalMeaningSet`, with the coordinate and value meanings rather than their field labels. |
| Justify and record a result | `EvaluationEvidenceBasisRule`, `EvidenceAndMissingnessRule`, `ResultRowShape`, `AdjacentValueRationaleRule`, `CalibrationPointSet`, and `CoordinateSpecificEvidencePayloadRule` whenever a coordinate triggers such a payload. |
| Protect a useful result from false improvement | `ProtectedTradeoffSet`. Include `DominanceOrComparisonRule` whenever the accepted specification declares a comparison rule. |
| Continue, stop, or leave this evaluation | `StatusValueSet`, `StopOrReopenCondition`, `NeighborPatternExitSet`, `E22QuestionFrameUse` when selected, and `E23StartCondition`. |

Express the fields in the Solution in prose or tables. Preserve the accepted `ResultRowShape` and any serialization required by the receiving use. Show how to get from the evidence to a value under the specified rule. For a discrete ordered scale, compare adjacent descriptions. For categories, compare the alternatives that may be confused. Which condition distinguishes them? Trace it to what the evaluator can inspect, derive or observe. For a continuous scale justify a value or interval at the stated resolution and uncertainty. In a trial, account for the help given. Where several answers still fit, apply the status rule with its provisions for missing evidence. Could any combination still consistent with that evidence change the decision? If the rule already settles it, explain why and report any undetermined values separately. Where a distinction is still needed, show what could settle it or when to leave it open. Preserve every assessment or observation the specification separately requires.

Place each rule where it affects the practitioner’s judgement. Where evaluators might disagree, use a worked comparison at the scale’s own resolution to make the distinguishing evidence easier to recognise.

### E.8.ECSPF:5 - Archetypal Grounding

Guidance based on an evaluation `CharacteristicSpace` becomes reusable in FPF only when a practitioner can recognize the evaluated object and use before reading the coordinate table. The publication form must teach practitioners how to carry out the evaluation. A list of values alone is insufficient. The following slice shows the author's move from an accepted specification to practitioner-facing content.

**Accepted specification.** An author has an accepted `EvaluationCharacteristicSpaceSpec` for recurring evaluations of field-service handover instructions across projects. It has been selected for durable FPF publication. Each evaluation concerns one version of one instruction. For each revision, check that the specification still applies and establish the values for that version.

| Accepted value | Selected content |
|---|---|
| Evaluated object and use | One field-service handover instruction version, judged for readiness for a supervised first use. |
| Working reader and qualification window | A maintenance lead who did not author the instruction; the result remains qualified only while the named equipment configuration and safety-procedure edition remain unchanged. |
| Discriminating cases | A usable handover instruction; an instruction of the same kind that hides its stop condition; and a spare-parts catalogue, which is outside the evaluated object kind. Before invoking the evaluation, redirect an item of another kind to the appropriate evaluation. If the instruction evaluation has already been invoked for that item, identify the mismatch and mark both instruction coordinates inapplicable. |
| `FirstMoveRecoverability` | `0` when the lead cannot identify the first move in the trial. `1` when it is identifiable but the lead needs help beyond the instruction to state or perform it, or can complete only part of that task. `2` when the lead states and carries out the first move from the instruction without needing further help with that task. Keep the required supervision. If someone supplies the answer before the lead can try, that observation alone cannot establish whether the lead needed help. |
| `HazardBoundaryVisibility` | Judge the instruction and the guidance it cites and makes available for this use. `0` when no usable stop or escalation condition is recoverable from these materials. `1` when it can be recovered only from that cited guidance or from a passage placed after the first move. `2` when the instruction itself gives the applicable condition before the first move and says when to stop or escalate. |
| Evidence and missingness | For visibility, locate the applicable condition in the instruction and available cited guidance and compare its position with the first move. For first-move performance, observe one cold-reader trial. Cite the passages used for each value and any relevant trial evidence. Use a configuration in which the supervised first move can be observed under the applicable safety conditions. If the move may not be attempted, record the execution evidence as missing. An observed difficulty can warrant a low value. An unobserved required performance leaves the judgement dependent on it open. |
| Result and trade-off | Each row contains coordinate, value, adjacent-value rationale, evidence locus, and missingness. Improving first-move wording must not hide or weaken the hazard boundary. |
| Status and stop | Return `ready for supervised use` when the current text establishes `2` for visibility and the required trial establishes `2` for first-move performance. A demonstrated value below `2` warrants `repair`, including when the other value is missing. If the available evidence establishes no value below `2` and a required observation is missing, withhold the readiness decision until admissible evidence is available. Reopen after an equipment-configuration or safety-procedure change. |

**Corresponding recognition lines in the authored pattern.**

> Use this pattern when you must decide whether a field-service handover instruction is ready for a supervised first use by a maintenance lead who did not write it. Use it only for the named equipment configuration and safety-procedure edition. Locate the applicable stop or escalation condition. If the instruction itself fails to say before the first move when to stop or escalate, it already needs repair. For the performance assessment, give the lead the current instruction under the required supervision. If unprompted recognition is also at issue, observe what the lead notices and chooses before mentioning the move or condition. If you have to intervene, say what remains unknown about independent recognition. Ask the lead to identify the first move. Ask about the stop condition separately if assessing its recognition. Observe performance only when permitted. Record help, what the lead identified and where they found it. A spare-parts catalogue is outside this evaluation.

These lines carry the selected object kind, use, reader, qualification window, first move, and wrong-kind boundary. The citation “see `A.19.ECS`” alone would not convey them.

**Minimal Solution and result form.** The pattern then tells the practitioner to use the current instruction version, derive visibility from the text, judge first-move performance from the required cold-reader trial, and record both results or the missing evidence. A visibility value below `2` settles the need for repair even when performance is still unknown. For example:

| Coordinate | Value | Adjacent-value rationale | Evidence locus | Missingness |
|---|---:|---|---|---|
| `FirstMoveRecoverability` | `2` | Under supervision, the lead both named and carried out the move from the instruction without further help. A need for help with either would lower the value. | Opening instruction and both observations in the supervised trial. | checked |
| `HazardBoundaryVisibility` | `1` | The condition can be recovered only from the cited guidance, which is available for this use. | The instruction points to the safety reference after the first action. Only that reference states the boundary. | checked |

The result is `repair` because one coordinate is below the declared ready value. The revised instruction puts the stop condition before the first move and states when to stop or escalate. In a cold supervised trial, a lead who did not write the instruction states the first move from it, identifies why the condition permits proceeding and carries out that move without help beyond the required supervision. The instruction establishes visibility at `2`. The lead’s performance establishes first-move recoverability at `2`. This meets the stated readiness rule. Record recognition of the stop separately. A lead can miss a visible warning. If recognising it is required for readiness, revise the specification under A.19.ECS before relying on that verdict.

A simple `A.10` citation is enough to locate the evidence-use discipline for this ordinary case; identify the assertion or `ClaimGraph` only if later interpretation or reuse depends on its identity.

**Near miss, proxy improvement.** For a separate comparison, apply the same scale to both versions under the same qualification conditions. In the longer version the instruction gives the applicable stop condition and says when to stop or escalate before the first move. A lead in a cold supervised trial identifies the move but needs additional help to perform it. The two values are `1` and `2`. A different lead with comparable preparation, seeing only the shorter version in a separate cold trial, states and performs the first move from it under supervision without further help. This establishes `FirstMoveRecoverability` at `2` for that trial. It leaves the cause of the difference open. The editor removed the only statement of the stop condition and its reference, so `HazardBoundaryVisibility` is `0`. Finding the shorter sentence alone would leave performance untested.

The author must not add or average those ordinal values and call the rewrite better. The protected safety trade-off has been lost, so the pattern returns `repair` and the accepted specification must be reopened if its current status rule would reward that rewrite.

**Pattern-quality evaluation.** `E.21` is an evaluation for one FPF pattern version. Its publication form must still open with the working question "is this pattern good enough for the declared use?" before showing coordinates such as first-action recoverability, boundary fit, and SoTA binding.

**Local rubric.** A project team defines a temporary rubric for choosing a meeting room. The `A.19.ECS` specification may be adequate locally, but no durable FPF pattern is needed because the evaluated object kind and use do not recur across FPF practice.

**Object-kind boundary.** The equipment mentioned in this handover can be in working order while the instruction omits a necessary stop. Consider an inspection report that records only the condition of the equipment. Use it for what it establishes about that condition. It gives no handover instruction to evaluate. If the handover evaluation has already been invoked for this report, state that the item is an inspection report. Mark both instruction coordinates inapplicable. A low score would describe a shortcoming of an instruction. A missing observation would leave a question about an actual instruction open. Here neither question applies. To judge the report itself, select an evaluation for reports.

The pattern publication form must show that boundary before readers try to use the coordinate table.

### E.8.ECSPF:6 - Bias-Annotation

Evaluation-characteristic-space patterns are vulnerable to domain-example bias: the first examples can silently choose the evaluated object kind, use, and value family for later readers. A conforming publication form names known skew in examples, sources, reader family, domain tradition, measurement preference, benchmark preference, or FPF-internal reuse.

When the evaluation claims broad use, establish why the accepted value meanings and their grounds apply across that use. Include additional situations where a material difference affects evaluation. Retain the accepted discriminating cases specified in §4.3.

### E.8.ECSPF:7 - Conformance Checklist

| Check | Requirement | Why |
|---|---|---|
| `CC-E8ECSPF-1` | The pattern SHALL carry every required value from the accepted `EvaluationCharacteristicSpaceSpec` and every optional value whose trigger holds, including reader scope, qualification window, neighbouring exits, and the applicable `E.22` and `E.23` conditions. A citation or field-name list alone does not satisfy this requirement. | Prevents loss between the accepted specification and practitioner-facing content. |
| `CC-E8ECSPF-2` | Recognition text SHALL state evaluated object kind, declared use, working reader, qualification window, first evaluation use, FPF-publication boundary, and object-kind boundary before dense coordinate tables. | Makes the evaluation use recognizable before detailed review. |
| `CC-E8ECSPF-3` | The `Solution` SHALL carry the accepted specification's values rather than leaving them only in conformance rows, SoTA rows, or examples. | Prevents checklist substitution. |
| `CC-E8ECSPF-4` | The worked account SHALL distinguish outcomes that can occur and change the receiving decision. Where the accepted specification rules out an outcome, the publication SHALL preserve its grounds. State when the domain is empty or attainability is unresolved. | Teaches the evaluator to use the distinction or establish when it cannot arise. |
| `CC-E8ECSPF-5` | Each coordinate SHALL state value meanings, polarity or no-simple-direction value rule, missingness rule, and protected trade-off when applicable to the declared evaluation use. | Makes evaluation uses repeatable and bounded. |
| `CC-E8ECSPF-5a` | The publication form SHALL prohibit an undeclared total or average over ordinal coordinates. Any admitted scalarization SHALL name its method, declared use, any information loss, applicability, and stop or return condition. | Prevents a convenient number from replacing the evaluation. |
| `CC-E8ECSPF-5b` | When one visible value improves, the evaluation use SHALL check whether an intended value or protected trade-off worsened and SHALL stop or reopen when the evaluation would reward that loss. | Blocks proxy improvement and Goodhart-style degradation. |
| `CC-E8ECSPF-6` | When the publication form makes an outside claim, `Relations` SHALL cite the applicable `PatternID` and state its concrete contribution in ordinary language. The contribution is not limited to a fixed verb list. A pattern citation SHALL NOT be retyped as a Method or MethodDescription. Simple relations stay free of phrase apparatus; retain use-changing architectural reasons under `E.8:4.2.3` and keep current development correspondence outside the pattern. | Prevents a second ontology or apparatus-overwrapped publication form. |
| `CC-E8ECSPF-6a` | Wording, naming, or precision-restoration repairs SHALL follow `F.19`. When a repair can change an FPF-governed meaning, it SHALL check the evaluated object and its kind, relation or claim kind, live ontic slot, relation position, use relation, admissible use, and scope before and after the repair, as applicable to the changed claim. For a claim outside this pattern, cite the applicable pattern id and state its concrete contribution. Require an assertion, episteme edition, `ClaimGraph`, `U.Method`, qualifying `U.MethodDescription`, or Method use only when its admission test passes and the receiving claim depends on that identity. | Prevents evaluation patterns from inheriting lexical cleanup as ontology drift or locator use as formal identity. |
| `CC-E8ECSPF-7` | When a pattern-quality conclusion about the authored publication form is required, its basis SHALL be an applicable `E.21` result for that pattern version and use. An existing result can suffice. A separately commissioned new assessment SHALL be performed under its stated conditions. Keep pattern quality distinct from the result of evaluating the object the pattern addresses. | Keeps pattern quality distinct from evaluated object quality. |
| `CC-E8ECSPF-8` | An author SHALL NOT turn a local, temporary, or one-project evaluation specification into an FPF pattern unless its reuse scope is durable and the patterns used for outside claims are named with their concrete contributions. | Blocks needless pattern growth. |
| `CC-E8ECSPF-9` | The publication form SHALL state what would lower, reopen, or retire the accepted specification or the guidance that carries it: changed object kind or object version, changed use, reader, or qualification window, changed use of a cited source, changed source adoption, adaptation, or rejection decision, missing contrast case, coordinate-value drift, missingness or comparison-rule change, or a correction to an exit or outside claim. | Makes maintenance of the pattern testable. |
| `CC-E8ECSPF-10` | The publication form SHALL state the required result row shape and evidence basis. When a value needs external, comparator, projection, worked-case or currentness evidence, carry that basis and apply the accepted specification's missingness rule. A verified absence warrants a lower value when that coordinate measures the presence of the required item. If the evaluator has yet to check, the value remains open. When the coordinate measures whether an inspection took place, use evidence about that inspection. | Preserves evidence-dependent values and missingness without converting an unknown property into a poor property value. |
| `CC-E8ECSPF-11` | A reusable pattern that teaches an evaluation SHALL publish calibration points for common disagreements, using adjacent values where the scale has them and reference values, resolution and uncertainty for continuous readings. It SHALL include any coordinate-specific evidence needed to justify the floor or exceptional values. | Makes the same evaluation guidance usable by more than one evaluator. |
| `CC-E8ECSPF-12` | The publication form SHALL keep `E.21` values, `PatternQualityStatus`, corpus-projection evidence, README, ToC, E.11 alignment, card or retrieval evidence, cold-reader evidence, monolith parity, landing evidence, Developer, Reviewer, and Executor correspondence, and other quality-carrier facts out of the pattern. These facts belong in the `E.21` result, `E.19` run record, README, ToC, E.11, card, retrieval, or projection carrier, or release or landing evidence carrier unless the content-use test shows that the pattern's own `EntityOfConcern` and user-facing action are that evaluation or projection work. | Prevents quality of the authored pattern from replacing the evaluation guidance it must teach. |

### E.8.ECSPF:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| **Score-sheet pattern.** | The pattern is mostly a table of values. | Use an accepted coordinate to show how the evaluator establishes and justifies its value for this kind of object. Put the working situation and practical consequence before the table and keep the complete evaluation available. |
| **Checklist-as-solution.** | Users are told only what must be checked. | Put the evaluation method and record shape in `Solution`; let checklist rows check that both are present and usable. |
| **Publication-form/content collapse.** | The accepted specification, its `CharacteristicSpace`, the pattern, the evaluated object, the later evaluation, and its result are treated as one thing. | State what each is and show that the pattern teaches the accepted specification; none of the other objects becomes the pattern. |
| **Positive-only case bank.** | Every example passes, but a below-floor result is possible in the intended use. | Explain how the rule identifies a below-floor case and what the evaluator should do. One derivation covering the alternatives can suffice. Check how the evaluation handles outside-kind inputs. If passing follows from the domain itself, publish that reasoning and what it establishes. |
| **Undeclared total.** | Ordinal coordinate values are added, averaged, or collapsed into an “overall score”. | Keep the coordinates visible; if a bounded scalarization is separately admitted, name its method, use, any information loss, applicability, and stop or return condition. |
| **Proxy improvement.** | A visible coordinate rises while a protected value becomes worse, yet the result is called improved. | Compare the changed values and protected trade-offs; stop or reopen when the evaluation rewards the loss. |
| **Related-pattern authority theft.** | The pattern claims authority over evidence, assurance, a gate or release decision, measurement, naming, or improvement. | Cite the applicable pattern and state the concrete contribution used here; keep only the evaluation claim in this pattern. |
| **Rubric promotion.** | A local rubric becomes an FPF pattern because it was useful once. | Keep it local unless durable FPF reuse and evaluated-object scope are established and every outside claim names the applicable pattern and its contribution. |
| **Frozen evaluation publication form.** | The evaluated EntityOfConcern kind, use, use of a cited source, source adoption/adaptation/rejection decision, or coordinate meanings change, but the pattern keeps the old values as if still current. | Reopen A.19.ECS for the changed evaluation specification. Establish whether earlier results remain comparable under the declared basis, need a justified transformation or new evaluation, or no longer support this use. Assert an F.9 Bridge only when its own two-sense relation is needed and obtains. |
| **Result without required grounds.** | The pattern names coordinates but leaves required values, rationales, evidence basis, or triggered payload unrecoverable in the result. | Restore that content in the result form, preserving the accepted `ResultRowShape` and any serialization required by the receiving use. |
| **Pattern-quality report as evaluation pattern.** | `E.21` status, all-`4` or all-`5` posture, corpus projection, retrieval evidence, README, ToC, E.11 alignment, monolith parity, landing readiness, or author or reviewer turn correspondence appears anywhere in the pattern as if it were the evaluation method. | Move that evidence to the quality, review, projection, or release carrier and keep the pattern body focused on the evaluation for the declared evaluated object kind. |
| **Apparatus-overwrapped publication form.** | The evaluation relation is written through ambiguous role, carrier, locus, flow, status, or package words that add no evaluated object kind, coordinate meaning, evidence rule, user-facing action, or exact flow position. | Apply `F.19`. If the meaning of a word or head, or the intended use, remains unclear, apply `E.10`, `E.10.ARCH`, `F.18`, or the pattern that defines the affected object or relation. |

### E.8.ECSPF:9 - Consequences

A conforming `E.8.ECSPF` publication form makes evaluation guidance findable, teachable, and reusable inside FPF. It lets a practitioner frame an evaluation with `E.22` or repeat improvement with `E.23` without re-inventing values.

It also makes the cost visible: a reusable evaluation pattern must publish more than a local rubric, because it must prevent wrong-kind use, hidden value drift, neighbour theft, and proxy-for-value substitution.

The pattern's output is bounded evaluation guidance and the form of its result. For product certification, release approval, an evidence claim, or an improvement decision, use the applicable pattern and establish the required result or decision.

### E.8.ECSPF:10 - Rationale

The split between `A.19.ECS` and `E.8.ECSPF` preserves the distinction between an evaluation characteristic-space specification, the pattern that teaches its use, a later evaluation, and the resulting record. `A.19.ECS` says what the specification must contain. `E.8.ECSPF` says how to carry that accepted content into an FPF pattern when durable publication is selected.

This prevents two symmetric mistakes: stuffing FPF pattern-format requirements into a general characteristic-space construction method, and publishing guidance whose accepted coordinate set is not recoverable by value.

### E.8.ECSPF:11 - SoTA-Echoing

**Source-use convention and qualification.** The current-source decisions below are qualified through 2026-08-15 for the identified editions and this publication-form question. Each source is used only for the content named in its row. Reopen the smallest affected row when a new edition, successor, or materially better competitor changes that adopted content, its scope, or its currentness; a bibliographic change alone does not reopen the pattern.

| Source and stable identity | Adopted content | Change made here | Boundary | Reopen condition |
|---|---|---|---|---|
| [Mislevy, Almond and Lukas, *A Brief Introduction to Evidence-Centered Design*](https://doi.org/10.1002/j.2333-8504.2003.tb01908.x) | Design the assessment task and the interpretation of observed performance together for the intended claim. | Follow an accepted coordinate from its meaning through the task a practitioner actually receives to the observation that warrants its value. | The specification determines the permitted help, evidence and return for this evaluation. | Revisit the task when a change in the allowed help or required performance affects the inference. |
| [*BenchmarkCards: Large Language Model and Risk Reporting* (arXiv:2410.12974)](https://arxiv.org/abs/2410.12974) | Structured documentation of benchmark properties, including targeted risks and evaluation methodology, to support informed benchmark selection. | When published evaluation guidance relies on a benchmark, its source basis identifies the benchmark properties that affect coordinate or evidence selection. | BenchmarkCards documents benchmark properties. It does not define the whole evaluation process or prescribe how to measure and interpret a result. | Reopen this use if a successor changes which benchmark properties are needed for informed selection. |
| [*Evaluation Cards: An Interpretive Layer for AI Evaluation Reporting* (arXiv:2606.09809)](https://arxiv.org/abs/2606.09809) | Composition of benchmark metadata, evaluation-run data, and model metadata into one interpretable reporting layer, with reader-sensitive interpretation. | The publication form keeps benchmark description, run evidence, evaluated-object metadata, and the evaluation result distinguishable when those values are required. | This is the 2026 *Evaluation Cards* paper. A separate 2025 proposal called *EvalCards* is not a source here unless its content is deliberately selected and identified. | Reopen if the reporting layers or their interpretive use materially change. |
| [*Holistic Evaluation of Language Models* (HELM, arXiv:2211.09110)](https://arxiv.org/abs/2211.09110) | Standardized scenario-and-metric comparison, multi-metric visibility, stated coverage and missingness, and inspectable prompts and completions. | The pattern publishes the declared scenario or use, metric or coordinate meanings, missingness, and evidence needed for comparison instead of a bare aggregate. | HELM is a language-model evaluation suite, not a general FPF publication method. | Reopen if HELM's comparison discipline is superseded for the adopted scenario, metric, or evidence use. |
| [*VHELM: A Holistic Evaluation of Vision Language Models* (arXiv:2410.07112)](https://arxiv.org/abs/2410.07112) | The HELM comparison discipline extended to vision-language models, with modality-relevant aspects and standardized prompting, inference, metrics, and released generations. | A claimed cross-modality evaluation must publish the modality-specific use, procedure, and evidence that affect its coordinates. | Only the vision-language extension is adopted; VHELM does not justify claims about every evaluated object or modality. | Reopen if a successor changes the adopted vision-language procedure or exposes a missing modality boundary. |
| [*AHELM: A Holistic Evaluation of Audio-Language Models* (arXiv:2508.21376)](https://arxiv.org/abs/2508.21376) | The HELM comparison discipline extended to audio-language models across audio-relevant aspects, with standardized prompts, inference parameters, metrics, and released outputs. | An audio-language evaluation must publish the audio-specific use, procedure, and evidence that change its coordinates. | AHELM is an audio-language source, not an agent-evaluation source and not evidence for unrelated modalities. | Reopen if a successor changes the adopted audio-language procedure or exposes a missing audio boundary. |
| [*A survey on Quality-Diversity optimization: Approaches, applications, and challenges* (2026, DOI 10.1016/j.swevo.2025.102240)](https://doi.org/10.1016/j.swevo.2025.102240) | Current overview, for this narrow question, of QD feature or descriptor spaces, local quality and objective heads, diversity, containers, comparison or dominance, and evaluation metrics. | The publication form keeps dimensions, comparison rules, and protected trade-offs visible when an aggregate would hide loss. | QD is optimization over a declared feature space, not a universal evaluation architecture. A bounded scalarization remains separately declared with its use, loss, and non-use boundary. | Reopen if a newer synthesis changes the QD comparison used here or if this pattern claims more than the narrow non-scalar lesson. |


### E.8.ECSPF:12 - Relations

| Pattern | Relation |
|---|---|
| `E.8` | Defines the canonical FPF authoring form. `E.8.ECSPF` specializes that form for publishing a pattern from an accepted evaluation specification with its `CharacteristicSpace`. |
| `A.19.ECS` | Guides an author in constructing or repairing the evaluation characteristic-space specification. `E.8.ECSPF` helps an author carry the accepted specification into an FPF pattern when durable reuse is selected. |
| `A.19`, `A.17`, `A.18`, `C.16` | Define the corresponding `CharacteristicSpace`, characteristic, scale, coordinate, and measurement-admissibility rules. |
| `E.21` | Guides a reviewer in evaluating the quality of the authored FPF pattern publication form. It does not replace the evaluation for one evaluated object kind. |
| `E.22` | Helps a practitioner frame one quality evaluation using the guidance published in the pattern. |
| `E.23` | Helps an acting system repeat improvement while reusing that published evaluation guidance. |
| `E.9.DA`, `E.2.DA`, `F.18`, `C.25` | Evaluations that may use this authoring specialization when their publication form is being written or refreshed. |
| `A.10` | Supplies the bounded evidence-use and provenance discipline when an evaluation result is used as evidence. A recorded value alone does not establish an admissible evidence use. |
| `B.3` | Supplies the assurance calculus when an evaluation result supports a named assurance claim made about an exact target claim. A favourable value alone creates neither assurance nor warranted reliance. |
| `A.20` | Tests a named internal constraint for a current transformation, operation application, or qualifying `A.6.4` assertion in a transformation-flow structure, for a stated case. An evaluation coordinate or status does not establish that constraint result. |
| `A.21` | Maps independently established check results under one applicable profile into a bounded `GateDecisionResult`. An evaluation result may supply a check input; it does not become the gate decision. |
| `C.11` | Supplies the general `ChoiceResult` form when an evaluation informs a choice. An evaluation result does not by itself select an option. |
| `A.15` | Supplies the distinctions needed when the claim depends on the identity of a `MethodDescription`, `Method`, assignment, or performed `Work`. Ordinary pattern use needs no such identity unless the receiving claim turns on it. |
| `C.17`, `C.18`, `C.19`, `G.5`, `G.9`, `G.11` | `C.17` governs novelty and diversity readings; `C.18` governs generation, front and archive records; `C.19` governs pool treatment; `G.5` declares selector-facing results; `G.9` supplies parity results and `G.11` governs currentness and refresh. Use each only for its current contribution. |
| `C.29` | Use it when a coordinate or comparison relies on a mathematical representation. Trace the values to the objects assessed and the rule used. What can you infer about them from the mathematical result, and when must you stop? Try varying a property the assessment needs while keeping the values fixed. If you can, seek more evidence, change the representation or limit the conclusion. |

### E.8.ECSPF:End
