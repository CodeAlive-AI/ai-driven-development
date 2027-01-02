## NSTD.6 - Declared-Use Narrative Rendering Quality Evaluation

> **Status:** Stable

> **Type:** DPF evaluation pattern body

> **Primary EntityOfConcern:** `NarrativeRenderingQualityEvaluationCharacteristicSpace@Context`, the characteristics, scales and evidence used to evaluate a narrative rendering for a specified use.

### NSTD.6:1 - Problem frame

Use this pattern to assess a version of a narrative for a particular reader or listener and use. An editor can inspect an existing handout or an unaccepted draft. Decide whether the question concerns the present product, its fidelity to a specified source, or what the author did to produce or repair it.

The evaluated object, `NarrativeRenderingVersion@Context`, is an identifiable version of a narrative account as expressed for a reader. A script, a slide sequence or a generated draft may contain one. Identify the account within a collection or teaching programme. An unknown source or a defect can itself be an evaluation finding. Assess the authority of the collection, the reliability of its generator or the quality of the entire programme under the criteria for that object.

Identify the version, its reader and the work the account should support. At each point of use, what must that reader be able to tell or do? Select the relations and characteristics on which that depends. Check them together under the same conditions. Check that the criteria distinguish an adequate account from a deficient one and refer a question about another object to the appropriate evaluation.

A technical narrative can be easy to read and still turn precedence into cause or omit the condition under which a reader must consult the source.

A repeatable evaluation identifies the grounds for each judgement. Use it in `E.23` when the task includes improving the narrative.

Select the characteristics below for the use in question. They cover source selection, structural recovery, order, time and roles, source return and engagement. Examine evidence, assurance, ethics, publication authority or historical work when the corresponding claim is at stake.

### NSTD.6:2 - Problem

A fluent narrative can misstate a relation. An accurate one can leave learners unable to follow it. To judge a version for its use, specify the object, characteristics, scales, evidence, treatment of missing information and thresholds. Show what supports each value, what an exceptional result would establish and what could repair a consequential deficiency.

### NSTD.6:3 - Forces

| Force | Tension |
| --- | --- |
| Fluency and structural recovery | A reader can follow the prose while missing a relation needed for the task. |
| Engagement and informed use | A compelling story can conceal an uncertainty that changes the reader’s choice. |
| Local use and a reusable scale | A short rubric may serve one project. To compare judgements across cases, evaluators need common value meanings and stated conditions. |
| Measurement vs evaluation | Some values may be measured through `C.16`; many are ordinal content evaluations. |
| Improvement and proxy measures | Improving a measured indicator can damage a quality the indicator omits. Track the consequential effects on those qualities as well. |

### NSTD.6:4 - Solution

Use an existing evaluation result if it answers the question for this narrative version, reader and use. If a suitable evaluation specification is available, apply it to the version. Develop or adapt a specification for any remaining question about which characteristics to judge and what evidence counts.

For explanatory technical prose, apply `F.19` to the connected text. Compare the account and any separately issued prompt with the work the intended reader needs to do. Check whether their subject, the relations between the relevant parts and the reasoning available to the reader still support that work. Then assess how each optional contrast, qualification or additional proposition contributes to the reader's understanding in this genre. Use `F.19:4.4` for a proposed warning and `F.19:4.5` for the reading evidence the conclusion needs. This judgement contributes to `LanguageStatePrecisionAndCoarseningFit`.

Decide what counts as a supported answer. Compare a factual account with evidence and a literary reading with the text and serious alternatives. For a deliberately open story, the reader may need to explain why several interpretations fit. For a fictional construction or a hypothetical real scenario, inspect the premises and their consequences. If the question concerns audience experience, examine evidence of that response. Use NSTD.9 for an interpretation still needed and NSTD.10 to construct missing events. Comparing two expressions can establish fidelity. Whether the source was adequate, the new account was worth producing or the audience responded as intended requires grounds for that claim.

A faithful story can show every step of a particular run. If the author was asked to explain how to design a procedure for a range of situations, use EXD.Reference:3 and EXD.6:4.1 to see whether the finished story lets the reader produce and justify a suitable design. Several designs may be admissible. Give the story credit for the decisions and grounds its reader can recover. If a reviewer can perform the missing step, establish where the intended reader could get it in time. A relation stated in a later lesson can support a later use. An earlier task that needs it calls for an accessible source, prior preparation or an earlier explanation.

**Could a reader succeed without making the connection?** Use [NSTD.3:4](18-nstd-3---repair-missing-or-unsupported-narrative-connections.md#nstd34---solution) to find what the reader must combine. Can the reader answer from the last passage, prompt, key or another source alone? A direct answer may suffice. To assess use of an earlier conclusion, find a change in its grounds that would change the later judgement or its justification. Check whether the reader’s task would reveal that difference. When other grounds suffice, credit the answer as far as they warrant. To make two passages necessary for an exact answer across a set of tasks, find two permitted versions with the same first passage and different required answers. Keep all other clues outside the second passage fixed, including what the choice of materials tells the reader. Make the reverse comparison for the first passage. Show how to obtain the answer from both in time. This rules out always ignoring either passage. To require both for one particular task, start each comparison from that task. A reader might otherwise use only one passage there. If the assignment requires combining the facts in a particular way, check whether the work would show how the reader did it. Arrange any observation already due. Seek an additional performance only if the available work leaves a consequential question about actual use unresolved.

**Which choice did the reader make?** If the reader must discover a distinction, check whether the prompt or earlier material has already made it for them. Leave the distinction open while keeping the grounds for finding it available. A reader given the distinction can still show how to use it (§5.3). A fresh task after a hint can show what the reader now notices. For the original attempt use evidence from before the hint.

**Could the answer have suggested the question?** Pause before the turn. From the account so far and the assumed knowledge, identify what raises the question and what is still open. If the continuation supplies the first reason to ask, move that reason earlier when the task needs it there. To establish what a reader noticed, look for work from before the disclosure. If a further observation matters, ask what remains open and why before showing the continuation. For spontaneous recognition, use only evidence from before the prompt.

A later explanation can show how the reader connects the passages now. To establish how the reader arrived at an earlier answer, examine the attempt and the help available then. Check the text separately. Even if every premise is sound and the reader succeeds, try the omission in NSTD.3:4. Could the reader have used the fact and skipped the turn?

Use `NarrativeRenderingEpiplexity` to assess how much selected structure a reader can correctly extract. It specializes [FPF `C.2.8 ExtractableStructuralInformation`](../../sections/09-part-c---kernel-extension-specifications/12-c-2-8---extractablestructuralinformation-structure-this-read.md). Identify the receiving narrative episteme (the account conveyed), the particular expression conveying it and the reader or observer. Specify the source structure, correctness criterion, usable prior knowledge, operations, help, access and budget. A rendering reference can identify both account and expression when it is unambiguous. Record the conditions under the basis, scale and evidence fields below.

If naming the additional and missing relations answers the question, report them. Before counting, derive the relations from the reader’s work and the subject sources. Could two accounts preserve every selected relation and still warrant different answers? Trace the next use to find out. For a decision rule, compare what it permits with and without a condition. Where possible, try a case that fails just that condition (C.37.CF §4.4). Would the first answer, a later action or the reason for stopping change? If so, include the distinction or narrow the question. Try omissions together where one can mask another (NSTD.Reference §1.1). For a story, try changing what a participant knew before acting while keeping the outcome fixed.

Fix the unit of comparison, then count the selected semantic relations correctly recovered. A fraction `n/N` needs a fixed nonempty selected set. For each unit preserve the participants, predicate, polarity, modality and conditions that change use. Count a relation once however often it is repeated or depicted. Keep its identity with the count. Two readers may each recover four of five relations while only one recovers the condition for stopping. If the selection changes, compare the accounts again on a common selection or report the separate results and what changed. Give any ordinal or nonnegative weight its structural meaning. Score utility separately. Use the formal mapping in `C.2.8` for a bit estimate.

State whether the basis is a conditional walkthrough, an observed reading or a formal estimate with a specified mapping. For a conditional estimate, show how to derive the credited relations from the passages and permitted means within the budget. If the count concerns a single reading, show how to obtain them together. If the reader may choose what to pursue, [compare the sets of relations they can recover together](../../sections/09-part-c---kernel-extension-specifications/12-c-2-8---extractablestructuralinformation-structure-this-read.md#c2844---positive-direction-and-scale-choice) before concluding that a revision preserves their options. For an observed reading, ask whether the reader could have given the same response without recovering the relation. Separate what the first response demonstrates from what it leaves open ([C.2.8:4.5](../../sections/09-part-c---kernel-extension-specifications/12-c-2-8---extractablestructuralinformation-structure-this-read.md#c2845---reading-results-estimates-and-robustness)). Establish a maximum, impossibility or reliability across a class only with evidence covering that claim. For a computational amount, specify the method and model. Retain the first response, help used and source returns. A familiar relation can still be recoverable from the expression. If an expert supplies a correction from prior knowledge, attribute that correction to its source. Decide whether correctness means recovering the source’s claim or recovering a warranted relation in the subject.

To isolate the effect of expression, hold the expressed claims and the other relevant conditions constant. A substantive change can identify another episteme under `C.2.1`. Report any changed access, preparation or help with the comparison it qualifies. Report performance after a perturbation or transfer under the new conditions. Use `C.11.CRC` and `C.11` to compare effort and usefulness when relevant. A sufficient existing rendering can stay in use.

```text
NarrativeRenderingQualityEvaluationCharacteristicSpace@Context:
  evaluatedObjectKindRef: NarrativeRenderingVersion@Context
  declaredUseScope:
  objectKindFitRule:
  discriminatingCaseSet:
  characteristicSlotSet:
  epiplexityBasisRule:
  scaleBindingSet:
  valueMeaningSet:
  evidenceBasisRule:
  missingnessAndLoweringRule:
  resultRowShape:
  floorAndExceptionalMeaning:
  protectedTradeoffSet:
  stopOrReopenCondition:
  neighboringGoverningPatternRefs:
```

Identify the object before assigning a value.

| Object-kind case | Handling |
| --- | --- |
| Narrative account, whether candidate or accepted | To support reliance on the account, evaluate every characteristic whose failure would defeat the intended use. One decisive failure can justify withholding reliance (step 4 below). |
| Narrative rendering below a required floor | Report the supported value and what the reader loses. Choose a repair that reaches the work entrusted to the editor. A local correction can restore one passage. For a recurring failure, inspect the source, authoring direction or review criterion that could keep producing it. |
| The question concerns another object | Evaluate that object under its own criteria, such as reliability across a generator’s operating range or authenticity of a source archive. |
| The object proves to be another kind after the evaluation has begun | State the mismatch and stop assigning values to this object under the narrative criteria. |

Judge each selected quality on its own question. What does the reader need from this property of the account? Locate where they need it, what would suffice there and what would defeat that use. A flaw in one respect can leave another judgement intact. Use the following default ordinal scale for these quality judgements. Apply the lowering rules below. Higher values indicate better support for that work. For `NarrativeRenderingEpiplexity` report the structural amount and its separate use condition. See §5.4 for the difference between recovering the selected relations and being able to apply the rule, and for the grounds for adjacent quality values.

| Value | Meaning |
| --- | --- |
| Unassigned (record code `0`) | The grounds for this judgement are missing or the evaluation stopped. Give the reason. Keep the code outside the quality order. |
| `1` | On this question the account gives the reader no usable guidance or a misleading answer. |
| `2` | The reader gets a useful lead and can tell what to investigate. Establish the answer from other grounds before relying on it. |
| `3` | The reader can complete an identifiable part of the work and recognize where to stop. State where that support ends and what would let them go further. |
| `4` | For this aspect of the account, the reader has what the work requires under the stated conditions. The reader can recognize any necessary return to the source and make it in time. |
| `5` | The support at `4` is in place. The reader can also trace why the conclusion holds throughout the stated range and recognize the limits that matter there. A single record can settle a narrow question. If the claim covers changed conditions or how the account was constructed or revised, the grounds must cover them too. |

For teaching or other reliance on an account, the default is that each necessary relation must be recoverable with the stated support by the point of use. Establish this on the evidence required for that use. Recovering other details cannot compensate for a missing prerequisite. Specify those relations at the grain the task needs. A required distinction and its stop condition may suffice. Judge the amount recovered and the use condition separately. A fact recovered at the end can count for a retrospective reading while leaving an earlier choice unsupported.

**Can the reader use the results together?** Follow the same reading from the first choice to the last. Include time spent finding and consulting any sources. Identify what signals each necessary return and show how to complete it before the decision. One accessible route suffices if the task accepts any one and the account or prior knowledge gives a way to find it. For a promised choice, keep the options available together until the choice is due. From that same preparation follow each permitted selection to its result. A missing prerequisite on a required route can defeat the use even with a high total (A.19.ECS §4.2).

The default floor for each essential ordinal quality is `4`. This includes `OrderingRecoverability` and `SourceReturnReadiness` where needed. When the account demonstrates a route through a constraint-governed unfolding structure, apply that floor to `DemonstrativeSliceRecoverability` for the route and the source constraints this use needs. For local, low-risk orientation, a floor of `3` can suffice. Specify which part must work and exclude downstream uses the account cannot support. Select the structure before evaluating a narrower use. Removing a difficult relation after seeing the answer defines a different comparison.

Result-row shape:

```text
NarrativeRenderingQualityResultRow@Context:
  narrativeRenderingVersionRef:
  declaredUseScopeRef:
  characteristicId:
  characteristicName:
  scaleRef:
  value:
  evidenceBasisRefs:
  missingnessClass:
  loweringReason:
  repairAction:
  professionalOrAuthorityRefs?:
  reopenCondition:
```

For repeated improvement, collect the relevant judgements in a result for the version and use being compared.

```text
NarrativeRenderingQualityEvaluationResult@Context:
  evaluatedNarrativeRenderingVersionRef:
  declaredUseScopeRef:
  evaluationCharacteristicSpaceRef: NarrativeRenderingQualityEvaluationCharacteristicSpace@Context
  evaluationPurpose:
  evidenceBasisRefs:
  resultRows:
  protectedTradeoffSet:
  belowFloorRows:
  candidateImprovementProposalRows?:
  nonUseBoundary?:
  stopOrReopenCondition:
```

When repeated improvement is wanted, use `E.23` with `NSTD.6` as the evaluation of the narrative. Use `E.22` first if the quality question still needs framing.

```text
NarrativeRenderingImprovementLoopInput@Context:
  e22QuestionFrameRef?:
  objectUnderImprovementRef: NarrativeRenderingVersion@Context
  objectVersionBeforeRef:
  objectUnderImprovementEvaluationRef: NSTD.6
  improvementAim:
  protectedTradeoffSet:
  costAndRiskAccount:
  allowedChangeSlice:
    narrativeRenderingVersion | NSTD.1-intake | NSTD.2-ordering |
    NSTD.3-event-model | NSTD.4-viewpoint | NSTD.5-engagement |
    NSTD.7-generation-and-inspection | NSTD.8-learning-route |
    NSTD.9-interpretation | NSTD.10-story-construction |
    evaluationCharacteristicSpace
  returnedFindingOrProposalRows:
  expectedReEvaluationResultForm: NarrativeRenderingQualityEvaluationResult@Context
  neighboringGoverningPatternRefs:
  stopContinueSwitchOrHoldCondition:
```

To judge improvement, evaluate the changed version through `NSTD.6` or a declared stronger evaluation. Compare supported values with an applicable baseline. Obtaining a first value for an unassessed quality can improve the evidence without changing the account. Claim the gain that comparison establishes under the protected conditions. Specify what the change should improve and which qualities it must protect, including for a style edit, another generation attempt or added drama. If the change affects the source set or its currency, admission of generated material, the teaching or publication medium, an ethics, evidence or assurance claim, or the evaluation criteria, identify the applicable method. Include that work in the change being assessed or commission it separately. Use `B.4` for a claim about evolution under repeated use. Under `G.11`, reconsider affected results when the source, reader observations, teaching evidence, generation practice or FPF edition changes enough to alter reliance. Reuse sufficient unaffected results.

Before assigning values, recover the source and use basis for the question being answered.

For current-product quality, derive the necessary structure from the work readers need to do, their prerequisites and qualified subject sources. Use the account to refine that selection and inspect what it conveys, hides or loses. Point to the relevant source and rendering passages. Recover the ordering rationale, conditions for source return and any consequential event, mechanism, viewpoint, agency, engagement or learning-route relations, using `NSTD.1` through `NSTD.5` and `NSTD.8` as needed. Report this reconstruction as a present assessment with its uncertainties. Missing subject grounds, inaccessible returns and unsupported relations affect that assessment under their own criteria.

For a promised transformation, compare the named source and result against the preservation or change promised. For a claim about how the work was performed, use records or other evidence of the relevant actions. Trace the actual selection, order, mechanism, viewpoint, engagement and learning-route choices that the claim needs under `NSTD.1` through `NSTD.5` and `NSTD.8`. State which actions the evidence establishes. If the history remains unknown, give that limit to the work relying on it.

Evaluate a candidate before acceptance when its quality is in question. The result may support acceptance, repair or rejection. Use `C.35` for generated or discovered content intended to inform architecture work. Before reusing a narrative as evidence, establish the relevant subject grounds. Use `A.10` when the source-to-use account is implicit or must remain reproducible. For assurance, authority to publish or an effect on human learning, obtain evidence or authorization appropriate to that claim.

Carry out the parts of the evaluation that answer the question.

1. Identify the version and the particular account in its text, slides or other expression. Follow the narrative across as many lessons or documents as its intended use requires. Evaluate the course, source collection or generator in its own right when the question concerns such matters as learning, provenance or the reliability of subsequent outputs.
2. Select evidence for the claim. Inspect the subject and rendering for present quality, compare the named source and result for promised fidelity, or establish the claimed work from evidence of its performance. A single admissible route can show that an outcome is possible. One admissible route that misses a deadline refutes a claim that every admissible route meets it. A reader who must choose a route as conditions change needs the rule for that choice and a way to recognize when it applies. At each turn, hide later disclosures. Try following the rule with only what the reader can know by then. If two cases still look alike, try one course for all the cases the reader cannot distinguish (EXD.3 §4.1.1). Assess that content even when the illustrated route is correct.
3. Identify the work this reader or listener needs the account for and the conditions under which the judgement holds. State limits that affect reliance on the result.
4. To support reliance, evaluate every characteristic whose failure would defeat the declared use or make it unsafe. Check whether this reader can use the required results together at the points of use. If the account cannot support an indispensable step in that work, this can already justify withholding reliance for that use. To refute a promise of one workable route, rule out every permitted alternative under the promised conditions. Complete any other assessments required. Select additional characteristics only when their result matters to the question.
5. When a quality falls below its floor, identify the loss for the intended reader. For a repair of this account, change the passage or underlying source that prevents the reader from completing the intended work. If the commission concerns recurring failure across accounts, establish what in their production or acceptance permits it. Check what an author following the proposed change would produce. Use the affected passages to judge that change and state what further evidence a claim about its frequency would require.
6. Before claiming an improvement, re-evaluate the affected characteristics if the version or selected source basis changes.

Missingness and lowering rules:

| Missing or defect condition | Lowering rule |
| --- | --- |
| Selected structures cannot be identified from the task and subject sources | Leave the structural amount unassigned. Use `NSTD.1` to complete source selection, `NSTD.9` if the needed interpretation is missing or disputed, or `NSTD.10` if the proposed events still need construction. State any separate mismatch in the evaluated object. |
| The reader, correctness criterion or another consequential condition of comparison is unknown | Leave the affected unconditional value unassigned. Where the answer depends on preparation, trace the result back to the knowledge, access and operations that would suffice. Check other routes before calling any of these necessary. Report supported conditional results and examine independently answerable questions. |
| The reader needs to recover an order but the account and permitted sources leave that order ambiguous | Set `OrderingRecoverability` no higher than `2` for that use. An evident chronology can supply the order directly. |
| The reader cannot recover a distinction of time, viewpoint, participant or mediation required for this use | Set `TemporalPostureAndRoleFit` no higher than `2` for that use. Use `NSTD.1` or `NSTD.4` to restore the needed cues. If several readings should remain open, check what supports each. For two voices in the same words, try restoring a clue in the surrounding account (NSTD.4 §4.3). Spelling out who thought what can itself remove an intended effect of free indirect discourse. |
| The reader needs the rationale for selecting material or the assumptions about its use, and cannot recover these from the account and permitted sources in time | Set `SourceStructureSelectionFit` no higher than `2` for that use and return the selection question to `NSTD.1`. Lower `TemporalPostureAndRoleFit` if its time or participant distinctions are also missing. Leave structural amount unassigned if its own selection, correctness or observer basis is unavailable. |
| Reliance requires a return to the source and the reader lacks a way to recognize or complete it in time | Set `SourceReturnReadiness` no higher than `2` for that use. A self-contained answer can settle a question that requires no return. |
| The account presents one route as obligatory although the governing conditions allow other routes, or omits a branch, return or exit that would change the reader’s conclusion or action | Set `DemonstrativeSliceRecoverability` no higher than `2` for that use. Restore the missing choice and governing condition through `NSTD.1`, `NSTD.2` or `A.22.CGUS`. Accept an admissible route as a sufficient demonstration when the claim only requires one such route. |
| Simplification, literary wording or drama obscures a source relation, distinction of precision or limit of a coarser account needed for this use | Set `LanguageStatePrecisionAndCoarseningFit` no higher than `2`. Repair the specific loss when its meaning is known. Use `C.2.LS`, `A.6.3.CSC`, `E.17.EFP`, `E.10`, `A.6.P` or `C.16.Q` for a remaining question of language state, coarsening, explanation or precision, then reassess the affected characteristic. |
| Only an intended effect or seed is available, without an identifiable narrative account | No narrative version is yet available for this evaluation. Develop the cue through `A.16.1`, `NSTD.1` or `NSTD.2`, or evaluate the cue for its own use. |
| Persuasion conceals an uncertainty, risk or alternative material to the reader’s choice | Set `EngagementBoundedness` no higher than `3`. Restore the relevant condition or alternative through `NSTD.5`. Use the applicable `D.1`–`D.5` contribution if a consequential value or harm question remains for an affected party. |
| A generated narrative is still a candidate | Evaluate it for the stated use. Record the basis and limits. Use `NSTD.7` when the generation method needs repair and `C.35` when the content is meant to inform architecture work. |
| A claim about evidence or assurance lacks grounds | State which claim is unsupported and recover its criterion. Use `A.10` for a source-to-use account that is implicit or must be reproducible and `B.3` for a specified assurance claim. Judge each quality under its own criterion. Leave an unsupported structural amount unassigned. |
| The present product can be assessed, but its construction or repair history is unknown | Use the available product evidence for current quality. Report the historical limit to whoever relies on that claim and apply the relevant source, use and admission criteria to their own questions. |

A defined trial in which the reader recovers none of the selected relations supports observed recovery `0` for that trial. An empty selected set has no recovery fraction. Identify the object before assigning an amount. A walkthrough can support a conditional estimate. Use an existing reading for what it establishes. Arrange a specifically commissioned observation in time (EXD.6 §4.3.1). For an optional trial weigh what it could establish against its cost.

For each question about what the account makes possible, work from the stated preparation and the material available at first use. Show the inference or route, including any source return, or give the competing readings or missing grounds that leave it open. Use evidence of a particular reading for claims about that performance.

Default narrative rendering quality characteristics:

| Characteristic | Evaluation question | Low-value repair action |
| --- | --- | --- |
| `SourceStructureSelectionFit` | Do the chosen relations support the reader’s question about the whole or parts at issue, including any interaction on which its conclusion depends? What grounds support the selection and any assumption about reader interest? | Use `NSTD.1` to recover a missing distinction or connection before changing the style, drama or generation instruction. |
| `NarrativeRenderingEpiplexity` | Which selected relations can this observer correctly extract from the account through this expression under the specified conditions? When comparing alternatives, which relations differ? | Use `C.2.8` for structural amount. Return a selection gap to `NSTD.1`. Repair a missing or false relation, its expression or a needed source return through the method for that problem. Reassess recovery if the repair changes what can be extracted. Use `C.33` for an additional question about architecture-description adequacy. |
| `OrderingRecoverability` | Can the reader recover the order the task requires and recognize any consequential change of order? | Use `NSTD.2` to clarify the relationship that was lost. Explain the author’s ordering choice when the reader needs its rationale. |
| `DemonstrativeSliceRecoverability` | Can the reader identify which route the account shows, why the source permits it, and which other possibilities matter for the intended inference or decision? | Use `NSTD.1`, `NSTD.2` or the source method to recover a constraint, alternative, loop or exit whose omission changes that use. |
| `TemporalPostureAndRoleFit` | Can the reader distinguish the relevant time, mediation, participants and viewpoints? If two voices must sound in the same words, what in those words and their context lets the reader hear each contribution (NSTD.9 §4.3)? | Use `NSTD.1` or `NSTD.4` to distinguish observation, live reporting, proposal or fiction and the roles of speakers and actors. Obtain work-role, performer/assignment or architecture-admission evidence when the corresponding claim needs it. |
| `EventMechanismSupport` | Can the reader reconstruct events, mechanisms, dependencies, or state changes when required? Can the reader use a conclusion from several passages where the account depends on it? | Trace the missing connection with [NSTD.3:4](18-nstd-3---repair-missing-or-unsupported-narrative-connections.md#nstd34---solution). For a causal claim, supply evidence of the mechanism or state only the connection the sources support. |
| `ViewpointAgencyDiscipline` | Does the viewpoint convey the source relation and accurately attribute action, capability, responsibility and permission? | Use `NSTD.4` to distinguish the protagonist or actant from whoever acted, held a role or a permission, or bore the relevant responsibility. Examine the ethical question when it arises. |
| `EngagementBoundedness` | Does engagement serve the intended effect while preserving source relations and the conditions needed for the reader's choice? | Reopen `NSTD.5`; restore the missing condition, revise the device or keep a sufficient simpler account. |
| `LanguageStatePrecisionAndCoarseningFit` | Does the chosen language state make the needed relations, precision and coarsening limits recoverable for this use? In explanatory technical prose, what does each optional rhetorical branch contribute to the intended reader? | Apply the connected `F.19` reading to explanatory technical prose, retaining the distinctions that change its use. For a remaining question, use `C.2.LS` for a threshold-bearing language-state profile, `A.6.3.CSC` for narrowed-use coarsening, `E.17.EFP` for explanation-facing retelling, `A.16.1`/`A.16.2` for cue or backoff, and `E.10`, `A.6.P` or `C.16.Q` for precision restoration. |
| `EthicsEvidenceAssuranceRouting` | For a consequential claim about value, harm, evidence, assurance or policy, are the grounds and limits available for this use? | Identify the unresolved issue and use the pertinent `D.1`–`D.5`, `A.10`, `B.3` or professional contribution. |
| `MediumAndPublicationFit` | Does the carrier fit the reader and use without changing the claim? | Route publication or audience-unit questions to `E.17`, `E.17.AUD`, or `NSTD.8`. |
| `SourceReturnReadiness` | Can readers recognize when to return to the relevant source or method, find what they need and use it in time? | Restore the cue or access, bring the missing grounds into the account or narrow the supported use. |
| `LearningRouteReconstructionFit` | Can the learner reconstruct the needed relations and perform the action assigned to them, including a choice of their own when the task calls for one? | Use `NSTD.8` to repair a missing relation, a premature solution or a task that omits the learner’s decision. Inspect the materials for a design judgement and the learner’s response for a performance judgement. |

Use `LearningRouteReconstructionFit` for the learner action the narrative promises. For reconstruction, establish whether the account supports the required links and any necessary return to source. For a decision using that route, include the differences the learner must recognize and the choice they must make. If independent design is promised, identify the organizing relation, criterion or check the learner must choose. If the commission also asks for the grounds, give the learner a way to develop and express them. For a judgement about the design, try answering each prompt from what the learner has been taught, can consult or is being asked to discover. Locate where the lesson shows how to find a needed answer if the learner cannot yet do it. Keep a first attempt before that help when the learner’s own discovery matters. Credit a learner with a choice from their own work under the help available to them. The separate count of correctly recovered relations retains its stated denominator.

### NSTD.6:5 - Archetypal Grounding



#### NSTD.6:5.1 - Worked judgements and their grounds


These excerpts illustrate individual judgements on constructed accounts. Read each with the question and conditions in its row. Earlier acceptance is unnecessary, and a change in use can change the judgement.

| Case | Characteristic | Value | Evidence basis | Low-value repair |
| --- | --- | --- | --- | --- |
| FPF seminar handout | `NarrativeRenderingEpiplexity` | Qualitative illustration. The numerical amount is unknown. | The case assumes that learners can recover the EntityOfConcern, forces, solution and relevant exits. Their names alone specify neither equal units nor a denominator or an observed trial. | Retain this limited finding. If transfer matters, derive how to choose a pattern after a relevant change of circumstances using the handout and assumed preparation. To report a learner’s transfer, use evidence of their choice and grounds under the changed conditions. |
| FPF seminar handout | `SourceReturnReadiness` | `4` | Each slogan in the constructed handout links to the relevant pattern. Before applying one in a new situation the exercise directs the reader to that pattern’s conditions. The learners can follow the links and use those conditions in time for the exercise. For `5`, show how they can trace why each return is needed and where the conditions cease to apply. A changed case can answer a remaining question about that range. | Reconsider this value if a change in task, preparation or access affects the return, or if a reader cannot find or use it. Repair a confirmed failure even if the source text is unchanged. |
| FPF seminar handout | `EngagementBoundedness` | `4` | This clearly fictional failure story invites readers to compare workloads and gives them the relevant conditions before they choose. The value is a judgement about the design. | If increased attention is claimed, use an appropriate observed comparison. Restore any condition the persuasive use conceals. |
| Incomplete lesson on contracting a loop in a plane with one point removed | `LanguageStatePrecisionAndCoarseningFit` | `2` | The analogy of tightening a loop invites the reader to look for a continuous deformation. It leaves open the restriction that matters for deciding whether a proposed deformation is allowed. | Explain that the loop must avoid the missing point throughout. Show where to find the formal conditions before assessing the proposed contraction. |
| Homotopy explanation | `OrderingRecoverability` | `4` | The lesson labels the opening image as a suggestion. It identifies the definition and steps on which the proof depends, with time to consult each before use. | For `5` on this explanation, show where readers can trace why each dependency holds and how that constrains the order. If the lesson promises transfer to other problems, establish the grounds for that wider claim. |
| Franchise continuation probe | `SourceReturnReadiness` | `4` | An editorial note accompanying the key scene in the Readme says, “If a scene assumes access before Wednesday, consult the supplied premise that the character first obtains the key on Wednesday.” The editor has that premise alongside the draft and time to check each proposed scene before accepting it. This assesses access to the premise. The Tuesday scene still needs a continuity repair. | If the premise or proposed access changes, reopen that continuity comparison. Check an appropriate changed case when robustness across cases matters. Reconsider new use conditions if they affect the return. |
| Live commentary | `EventMechanismSupport` | `3` | The live brief calls for the confirmed change of lead and grounds for a provisional explanation. The commentator reports the order correctly and identifies loss of pace as a possibility still to be checked. The listener can use the race update, while the account leaves open what supports that explanation over its rivals. | Add the observations supporting a loss of pace if available. Could a rival have gained speed while the former leader held pace? If times become available, compare each competitor’s pace before and during the change on comparable stretches. |
| Generated graph-to-text narrative | `EventMechanismSupport` | `1` | The brief asks why B occurred. The graph establishes only that A preceded B. By presenting A as the cause, the draft gives the reader an unwarranted answer. | Remove the causal claim or obtain the missing support (NSTD.3, NSTD.7). |
| Revised draft for the same brief | `EventMechanismSupport` | `2` | The revision states the order correctly and asks whether A affected B. The reader has a lead to investigate. The graph supplies no evidence that A contributed to B. | Keep A before B. How could A have brought about B? Look in accounts of what led up to B for another way it could have occurred. Could an earlier event have prompted both A and B? Trace what each explanation would lead you to expect. Where the predictions differ, look for evidence (NSTD.3 §4). If no such evidence is available, keep the causal question open. |



#### NSTD.6:5.2 - An existing product and an unknown manufacturing history


An editor receives an onboarding handout with a qualified subject basis and source links. The record of its creation is missing. The editor identifies the relations needed for onboarding from the task and the subject sources, follows them through the present explanation and exercises, and tests a meaningful changed case. Inspection can establish a missing return or false relation. A strong boundary test can support a high present-product value. What the author did remains a historical question.

To assess fidelity to a particular seminar, the editor compares that seminar with the handout. To establish that the author reviewed or corrected it, the editor needs evidence of the action. A successful reader response bears on the reader’s performance. A generated draft can likewise receive a current-product evaluation before an acceptance decision or any historical investigation.



#### NSTD.6:5.3 - Before and after evaluation repair


Take a variant of the §5.1 handout. It keeps the story about comparing workloads. A new exercise asks learners to choose which of two assignments to offer a team. Two slogans name the patterns for checking capability and available time, but their links have been lost. Neither set of conditions can be found in the time allowed.

An initial evaluation reads as follows.

> The narrative is strong because readers liked it and remembered the main point.

The judgement asserts liking and recall of the main point. It leaves open the evidence for those claims, which source relations the readers recovered, what the relations support and which uses the result permits.

A more useful evaluation distinguishes the tasks.

> For onboarding, assume learners can retrace the ordinary route for using a pattern. That suffices for a retelling. A numerical amount still needs defined units and evidence. To assess the exercise, derive the choices still open from the handout and the help allowed. To assess actual application, examine learners’ work. The story’s invitation to compare workloads preserves the conditions for that comparison (`EngagementBoundedness` `4` for that use). In the new exercise the pattern names give learners a lead, but neither return can be completed in time (`SourceReturnReadiness` `2`). Restore both routes before relying on the handout for this decision.

With the help allowed and the time available, follow both links, retrieve the conditions and apply them together to each offer. Check whether the labels identify the sources or also give away the choice. A label naming the right assignment could improve the answer while taking that choice away. For an observed attempt, check what help the learner received. Reuse a previous amount only if its selection, scale, conditions and evidence still apply. Reassess recovery where the new access or wording could change it. A quality value of `4` supplies no numerator or denominator.

**Does the question leave the reader a choice?** Suppose the archival guide in NSTD.3 §5.5 ends by asking readers to check the surname against a clear photograph. A reader can do that without considering why the transcripts agree. With the matching texts and the accounts of how Ada and Ben made them, try the question “What does their agreement tell the editor, and why?” Following each entry to its source gives two direct readings of the date and only one of the surname. To assess a particular reader’s reasoning, look for those grounds in their work. If a new response is needed, ask the question before offering the comparison.

Now change how Ben made his transcript. Suppose he transcribed the whole letter from the original before seeing Ada’s copy. Which judgement should change? The editor now has two direct readings of the surname and still has two of the date. The change in grounds shows what the question can reveal. If comparing actual answers, allow for what seeing one version may have taught the reader about the other.

**Which choice did the reader make?** In this example, “Assess the date and the surname separately” tells the reader to make two judgements. The reader can still weigh the evidence for each.

Compare the open question with the instruction to judge the entries separately. Credit the reader for the choices left to them in each version (§4).



#### NSTD.6:5.4 - Adjacent-value calibration


Use the revised instruction in C.37.CF §5.1. Only the display has changed. Assume the reviewer has already established that a user can still recover what they need to act. Given those two facts, reuse of the review is permitted exactly when the reviewed claims, the question and the qualification window all still match. Count each match as a separate necessary condition. Assess use of the rule separately. Under those assumptions, the ‘only if’ rules out reuse when any match fails. The ‘if’ permits it with all three. To assess the reviewer’s own use, look for both inferences in the work. Treating a match of claims alone as sufficient would permit reuse even when the question has changed.

A later check needs a source argument. If the argument cannot be recovered, stop that check and return to the source. Count this conditional instruction as one unit. The fifth is the instruction to preserve earlier results unrelated to the missing argument. The rows illustrate three possible recoveries of these five units from the same account. A decision to reuse the review still needs the rule and the facts of the case. Hold the reader, preparation, facts, material, permitted operations, help and budget fixed.

| Correctly recovered units | Selected set size | Meaning at the fixed conditions |
| --- | --- | --- |
| `3` | `5` | `3/5`. The reader recovers all three matches needed for reuse under the assumptions above. |
| `4` | `5` | `4/5`. The reader also recovers when to stop the new check and return to its source. |
| `5` | `5` | `5/5`. The reader recovers all four units above and knows to preserve the unrelated results. |

Now let the new display separate an exception from the row it qualifies. The user can read all the words but can no longer tell which instruction applies. The display condition fails. Even if the reviewer recovers all five units, the rule bars reuse. To check whether the reviewer also recognises that the user must still be able to tell how to act from the new display, count that prerequisite as a sixth unit. Apply the whole rule with all three matches present and the display condition failed. To establish what the reviewer did, check which premise governed their conclusion. Reassess each version against that selection. Keep the original `5/5` for its narrower question.

Apply the lowering rules in §4 first. These comparisons illustrate adjacent values within the remaining range. For `3`, the reader must be able to tell which part they can use and where the grounds run out. If a gap is hidden, judge what they can still establish reliably under §4.

| Characteristic | `3` means | `4` means | `5` means |
| --- | --- | --- | --- |
| `OrderingRecoverability` | The reader can reconstruct the sequence and use the ordinary steps. A required explanation of why the telling departs from that order is missing. If the required order itself is ambiguous, the ceiling is `2`. | The reader recovers the required order and the significance of departures in time to use them. | The reader can reconstruct the order and its grounds throughout the declared use, including any conflicts among event, disclosure and decision times that bear on it. |
| `EventMechanismSupport` | The reader can reconstruct a change and identify an explicitly tentative explanation. The grounds needed to assess the explanation are missing (§5.1, live commentary). | The reader can recover which connections the source supports and with what strength before relying on them. | The grounds for the requested connection are traceable even where the same sequence permits competing explanations. For a claim across viewpoints, the account also preserves what each can disclose. |
| `ViewpointAgencyDiscipline` | The reader can locate the witness and establish what the witness could see. The account leaves them without the grounds needed to attribute a decision. | The viewpoint serves its purpose and the evidence supports the required attribution. | Across the claimed range, the reader can trace each attribution to what the participant could know, do or decide, including a change of viewpoint where one is part of the use. |
| `EngagementBoundedness` | The scene invites a comparison that reveals a genuine choice. The reader can tell that one condition needed to decide is missing. | The scene invites the reader to consider the choice and makes the relevant conditions available before the decision. Establish actual interest from a reader’s response. | The grounds show how the device sustains the intended experience while leaving the reader able to recover each consequential qualification and choice. Ground a claim about audience response in reception, and a claim of improvement in a comparison with the earlier treatment. |
| `SourceStructureSelectionFit` | The selected material supports one required inference. The reader can identify the open question but lacks a relation needed to resolve it. | The selected relations and timely returns supply what the use requires. | The grounds cover the claimed range of use. A changed case can establish a use within that range, reveal a limit or refute a broader claim. Coverage of several conditions requires grounds that address those conditions. |
| `LearningRouteReconstructionFit` | The learner can retrace part of the account. A required relation, return or independently assigned choice still lacks grounds or the opportunity to use them. | The route supports the commissioned action across its required conditions, including any change or exceptional case in the brief. Reconstruction can suffice for a retelling. When the learner must choose or design, the route supplies grounds and leaves that choice for the learner. Evidence about a learner comes from their response. | Readers can trace the grounds for the assigned action and recognize where those grounds end, including under a consequential change in the presentation or conditions when that belongs to the use. Show what supports this judgement for the specified reader and task. |



#### NSTD.6:5.5 - Use an evaluation to improve a narrative


For the variant in §5.3, compare the revised handout with the one that lost two links. The following proposal concerns the design of the exercise.

```text
NarrativeRenderingImprovementLoopInput@Context:
  objectUnderImprovementRef: the handout for the assignment exercise
  objectVersionBeforeRef: the variant in §5.3
  objectUnderImprovementEvaluationRef: NSTD.6, especially source return and the learner’s own choice
  improvementAim: let learners reach and use both sets of conditions by the decision, raising SourceReturnReadiness from 2 to at least 4
  allowedChangeSlice: the two links, their labels and position in the handout
  protectedTradeoffSet: source fidelity, conditions for comparing workloads and the learner’s choice between assignments
  costAndRiskAccount: include time to consult both sources and check whether a label gives away the answer
  expectedReEvaluationResultForm: reassess the affected NSTD.6 judgements for the same exercise
  stopContinueSwitchOrHoldCondition: stop when both returns work in time and the protected uses hold. Reconsider the format if the time needed exceeds the allowance.
```

If you want to establish an improvement in learners’ performance, compare responses with comparable preparation, cases, support and time. Account for what an earlier attempt may have taught them (E.23 §4.1.1).

Regeneration can produce a candidate improvement when the versions, change, protected qualities and basis for reassessment remain identifiable. Another repair might add a source link and a task about the limit of an analogy. Compare the changed result under the selected evaluation in `E.23`. Increased engagement by itself establishes only the change in engagement, when that effect has been observed.



#### NSTD.6:5.6 - Evaluate a seminar handout or an architecture story


Use `C.2.8` for structural amount in any narrative within its scope. `NSTD.6` specifies the narrative, expression, observer and use conditions. Use `C.33` when the question concerns the adequacy of an architecture description. Also assess source selection, access to the source, effort or usefulness if these affect the question.

In the §5.1 handout with its links intact, a practitioner moves from the problem frame through forces and solution to checks. It names the source sections, explains the order, gives the learner a reconstruction task and specifies when to return to the source. Suppose the necessary relations are recoverable with the stated support. The other selected quality values may reach `4` or `5` under their own criteria. To quantify structural amount, use the structural scale.

A fluent architecture story explains that the chosen architecture felt coherent. It omits the rejected candidates, architectural characteristics and a route back to the sources. That defeats the use requiring those comparisons. Assign a structural amount only when the selection and conditions are established. High engagement can coexist with below-floor `OrderingRecoverability` or `SourceReturnReadiness`.

Reliability of a generator on unseen topics requires evidence about the generator across its stated range. A single generated narrative can still be inspected for a visible continuity error. If its source is unknown, leave fidelity and structural amount unassigned where their required basis is missing.

### NSTD.6:6 - Bias-Annotation

A reader’s enjoyment, an expert’s approval, a fluency benchmark and performance on a test each establish different things. For this narrative, state the characteristics the use requires, their scales, thresholds, evidence, treatment of missing information and implications of a deficiency. Distinguish the characteristic being judged from the procedure used to evaluate it. Evidence, assurance and authority to admit, act or publish have their own criteria.

### NSTD.6:7 - Conformance Checklist

| Check | Passing condition |
| --- | --- |
| `CC-NSTD6-1` | Evaluated object kind, declared use, and object-kind fit rule are explicit. |
| `CC-NSTD6-2` | When developing or qualifying a specification, test whether the criteria distinguish an adequate account, a deficient one and an object of another kind. For any excluded case, show why it cannot arise here (A.19.ECS §4.4). Apply a qualified specification directly when it covers the present use. |
| `CC-NSTD6-3` | Each characteristic has a declared qualitative comparison or a bound scale. Structural-amount values preserve their tuple, selection, conditions, granularity and evidence kind. Show how to combine the necessary relations within one time allowance from the same start (§4). A quality value alone supplies no count. |
| `CC-NSTD6-4` | Value meanings, evidence basis, missingness rules, floor, exceptional meaning, and stop or reopen condition are declared. |
| `CC-NSTD6-5` | Each row states the value or why it is unassigned and its evidence. For a deficiency, name the reason, any proposed repair and the conditions for reconsideration. Identify a responsible professional or decision holder when their contribution or authority matters. |
| `CC-NSTD6-6` | Claims about measurement, evaluation, evidence, assurance, admission, decisions, publication or pattern quality have the grounds and, where applicable, the authority their use requires. |
| `CC-NSTD6-7` | If repeated improvement is claimed, the `E.22` or `E.23` input names object version, `NSTD.6` as evaluation, improvement aim, protected trade-offs, allowed change slice, cost and risk account, and expected re-evaluation form. |
| `CC-NSTD6-8` | An improvement claim identifies a gain over an applicable baseline under the protected conditions. Evaluate the changed version or affected part through `NSTD.6` or a specified stronger evaluation on a comparable basis. |
| `CC-NSTD6-9` | Assess current quality from the product and its subject/use basis, fidelity from the source and resulting versions, and historical construction or repair from evidence of those actions. Address any admission claim under its own conditions. |

### NSTD.6:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair |
| --- | --- | --- |
| Fluency benchmark value as quality | Smoothness replaces structure recovery. | Inspect the selected relations and evidence. Return a missing basis or repair a demonstrated loss through `NSTD.1` through `NSTD.3`; fluency alone establishes neither a high nor a low amount. |
| Style repair as precision repair | A nicer wording pass is treated as sufficient while relation kind, quality sense, language-state threshold, or coarsening loss remains hidden. | Lower `LanguageStatePrecisionAndCoarseningFit` for the unresolved defect. Clarify it directly when its meaning is determined, or use the relevant precision, coarsening, explanation or language-state pattern for the remaining question. Re-evaluate the repaired rendering before claiming improvement. |
| Prompt loop as improvement | The worker keeps regenerating more engaging drafts without a named object version, allowed change slice, protected trade-offs, or re-evaluation. | Open `E.22` when needed, route the repair to `E.23`, and re-evaluate the changed version through `NSTD.6`; otherwise retain it as a candidate without claiming improvement. |
| Overextending a quality result | A wider evidence, assurance or admission claim lacks its own grounds. | Use the quality result within its established scope. Use `A.10` when a source-to-use account is implicit or must be reproducible, `B.3` for a specified assurance claim and the applicable admission rule for a decision. |
| Evaluating a different object | A judgement about one narrative is used to rate its generator, source archive or whole course. | Select the evaluation for that object. A script or generated draft can still be assessed as a narrative when it expresses one. |
| Reconstructed history as evidence | A plausible route inferred from a good product is reported as the author's actual construction or repair. | Retain the current-product result and mark the historical claim unestablished until its own evidence is obtained. |
| Treating an evaluation procedure as a characteristic | A script used to obtain a value is put in the place of the property being judged. | Specify the characteristic through `A.19.ECS`. Identify the automated measurement or evaluation procedure, the conditions in which it operates and the result it supplies. |

### NSTD.6:9 - Consequences

A reader can use the result to judge the version for the declared task. When improvement is wanted, the values, floors and observed losses identify changes that `E.23` can compare. Establishing the grounds for reliance can require more time or access than a preliminary reading.

### NSTD.6:10 - Rationale

Following `A.19.ECS`, identify the object and use, then select characteristics whose values distinguish adequate from deficient use. An improvement claim can be only as informative as the evaluation on which it depends.

### NSTD.6:11 - SoTA-Echoing

FPF `A.19.ECS` and `C.16` distinguish evaluation and measurement. `C.2.8` supplies reader-relative structural amount and defines the conditions for its formal epiplexity estimate. `C.33` addresses architecture-description adequacy. Effort, learning and usefulness can vary independently of amount. Use the language-state, coarsening or explanation method for the particular repair needed.

Castricato et al.’s [model-theoretic account](https://aclanthology.org/2021.nuse-1.10/) relates the information a narrator makes available to an evolving reader model. In Mengelkamp et al.’s [reading-goal experiments](https://doi.org/10.1002/acp.70036), the effect on comprehension depended on the condition and readers could overestimate their performance. In Georgiou et al.’s [narrative-memory study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11852912/), recall after scrambled presentation could follow the original story order. Recall, recognition and reconstruction therefore warrant distinct questions. A well-ordered retelling can leave the reader’s earlier interpretation open. To assess an earlier decision, use evidence from the point where they had to make it. The ordinal meanings above are this framework’s criteria.

[Primor and Katzir’s review of multiple-text integration (2018)](https://doi.org/10.3389/fpsyg.2018.02294) distinguishes selecting information, relating texts and making inferences. [Trivedi and colleagues (2020)](https://aclanthology.org/2020.emnlp-main.712/) examine a related evaluation problem in question answering by language models. A model can give the right answer without combining the intended facts. This suggests a test for the task in §4. Withhold one passage and try to justify the answer. Success can reveal an alternative source of support. If the purpose is to assess integration, choose a judgement that needs the passages together.

Consider a reader judging a causal explanation. A fluent account can turn precedence into cause, so compare its causal relation with the source. If the question concerns what a reader understood, use their answer or an appropriate task when the available evidence warrants that work. For an expressive account, select the characteristics its purpose actually requires.

Ma et al.’s [story-generation survey](https://aclanthology.org/2026.eacl-srw.39/) identifies continuing challenges in coherence, consistency, diversity, control and evaluation. Rahman et al.’s [G-KMS](https://www.mdpi.com/2079-8954/14/2/175) uses structural, semantic and engine-execution checks for its RPG. Choose a check for the claim at issue. Inspect the draft for a visible continuity defect. Use appropriate evidence from a reader when the claim concerns their experience.

### NSTD.6:12 - Relations

Uses `A.19.ECS`, `A.17`, `A.18`, `C.2.8`, `C.16`, `C.16.Q`, `C.2.LS`, `A.16.1`, `A.16.2`, `A.6.3.CSC`, `E.17.EFP`, `E.10`, `A.6.P`, `C.33`, `E.22`, `E.23`, `B.4`, `A.10`, `B.3`, `E.17`, `C.35` and `G.11`. For an improvement comparison under `E.23`, identify the version, change, protected qualities, cost, risk and reassessment. Use `B.4` for evolution under repeated use and `G.11` when changed grounds affect reliance. Reconsider the affected judgement when its object, use, source, characteristics, language or precision conditions, cue, backoff, coarsening, explanation, structural basis, scale, threshold, evidence or proposed repair changes materially. The Architecture and Narrative Work Bridge relates structural recovery under `C.2.8` to the separate architecture-adequacy question under `C.33`. The Semiotic and Language-Precision Bridge covers language, expression and precision, and the Source Use and Refresh Map covers support and currency. Consult `NSTD.Reference:11` for the meanings and sources of the characteristic names. For a commissioned explanation, EXD.Reference:3 recovers the necessary subject grounds and EXD.6:4.1 compares them with the reasoning available to the reader.

### NSTD.6:End
