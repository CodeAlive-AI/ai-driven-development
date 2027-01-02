## C.32.ACS - Architecture Characteristic Criteria Set

> **Type:** Architecture characterization pattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.ACS:1 - Problem frame

Use this pattern to decide which characteristics can rule out a proposed architecture, which distinguish the qualifying designs and which other uses or properties an improvement could put at risk. Identify the limits the work must still meet. An architect can start with a broad quality name or a specific difficulty in use.

* “Can we replace each unit on its own and still lose the service?” ([§5](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs5---worked-slices))
* “Maintainability matters. Whose work would change if we moved this interface?”
* “We can optimise only a few indicators. Which losses do we still have to watch for?”
* “Does teachability concern the Method or its description? What do the results of a particular class tell us?”
* “Can I trust the answer from this AI workflow? Which properties must hold together?”
* “Can a change of assignment leave the same role in place but break continuity?”

**First move.** Name the subject of each criterion and [work back from the result needed](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs42---criteria-set-construction). What must hold for one part? What depends on how the parts work together? If only the part is in question, keep that scope. Identify the conditions, scale or comparison, what a proxy could miss and when to return to the source. Use C.31.ASAP for a preference about scaling over a defined range.

These criteria can guide construction of alternatives in C.32, work on residuals in C.32.MLAO and evaluation in C.32.ACE. The set and its rows are local records. They refer to the characteristics and their uses. Each starter pack, Q-Bundle, measurement, evaluation, candidate set and subsequent choice or decision retains its own meaning and grounds.

How will you use each value? Violating a binding limit rules out the design. Meeting it can leave other conditions open. A preference can use the same quantity to rank admitted candidates. [Separate the two uses](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs43---row-use-classes).

The first useful result is a set of criteria with their meanings, use classes and necessary bindings. Use `ArchitectureCharacteristicCriteriaSet@Project` when a record helps:

For a first pass, identify the described holon, architecture use, a small set of draft criteria and their possible bearers. Keep missing bindings as explicit questions. Before admitting a criterion for its receiving use, establish its bearer or selected structure, claim scope and relevant context slices, reference scheme, applicable plane, scale form and use class, with the temporal qualification, protected losses and reopen condition needed by that use. An incomplete draft does not yet support that use. Add readings, target bands, and eval-program references only when the current receiving use needs them; add a selected `BoundedModelUseStructure` only when it independently changes interpretation of the row use.

```text
ArchitectureCharacteristicCriteriaSet@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureCriteriaProjectUseRelationRef?: U.RelationRef governed by the exact criteria-use or work-use pattern
  describedHolonRef:
  architectureUseRef:
  holonFamilyStarterPackRef?:
  sourceCatalogueRefs?:
  draftProjectCriteriaRows:
    - architectureCharacteristicRef:
      sourceHeadOrStarterPackRef?:
      bearerOrSelectedStructureRefs:
      rowClaimScopeRef: U.EntityRef referencing one U.ClaimScope
      selectedContextSliceRefs:
      modelUseStructureRef?:
      effectiveReferenceScheme:
      referencePlane?:
      qualificationOrEvaluationWindow?: when the criterion or its use depends on time
      endpointShape: singleCharacteristic | qBundle | qBundleSlot | sourceVocabularyOnly
      qBundleRef?:
      architectureQuestion:
      scaleFormRef:
      polarity:
      useClass: optimizationIndicator | monitoredGuardrail | contextOnly
      currentReadingRef?:
      targetBandOrStopCondition?:
      readingMethodRefOrNoReadingReason:
      evalProgramRefs?:
      proxyRisk: relevant risk, unresolved risk, or reason no material proxy risk was identified
      protectedCounterCharacteristicRefs?: when a loss needs protection
      receivingUseRef:
      sourceReturnCondition?: when source return can change the receiving use
  optimizationIndicatorRowRefs:
  monitoredGuardrailRowRefs:
  contextOnlyRowRefs?:
  improvementCycleRef?:
  reopenCondition:
```

For `ArchitectureCharacteristicCriteriaSet@Project` and `ArchitectureCharacteristicImprovementRow@Project`, `@Project` is a compatibility and retrieval cue only; it establishes no project entity, composite-work identity, context, authority, viewpoint, or parthood. A criteria set or improvement row local to one project names both the exact composite `U.Work` in `projectWorkOccurrenceRef` and the obtaining direct use relation for that exact record in `architectureCriteriaProjectUseRelationRef`; either field alone is insufficient, and a relation occurrence about the set is not reused for a distinct row. Otherwise the record remains retrieval-only and no project locality is asserted.

If precise Work is asserted, establish the A.13 basis for the System or Systems credited with performance at the stated scale. Independently admit the dated occurrence under A.15.1 from its performance history, Method followed, temporal extent and required containing-System relation. Add F.6 only when the receiving use consumes precise assignment-bound attribution through the same obtaining A.13 assignment and its declared species. F.6 identifies neither assignment nor performer; missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds hold.

`draftProjectCriteriaRows` are draft project criteria rows. They are not candidate architectures, selected architectures, or a selected set returned by `A.19.SelectorMechanism`.

What goes wrong if C.32.ACS is missed: the team says that the architecture should be more maintainable, scalable, modular, safe, or evolvable, but no one can say which selected structures carry the characteristic, which few rows are criteria for the next optimization, which rows only guard against loss, which C.25 Q-Bundle is involved, or which eval result can reopen synthesis.

The practitioner can narrow catalogue or starter material to criteria that matter to the assessment or choice, with optimization indicators distinguished from binding constraints and safeguards against proxy loss.

**Can the project use the criteria?** Identify what would disqualify a design. Apply the binding limits first. Trace which differences would guide an improvement or affect the preference among qualifying designs (§§4.2–4.3). Identify which rows protect against loss and which only help interpret a result. For each row in use, identify the bearer, scale, proxy risk, receiving use and reason to reopen it.

Not this pattern when the current work is choosing the holon-family starter pack, modeling a Q-Bundle, validating a measurement method, designing an eval program, synthesizing candidates, comparing or selecting candidates, choosing locally, declaring a selected-set result, publishing it to an audience, or deciding the project architecture.

Common exits by claim kind:

- `C.32.HCS` for holon-family starter packs.
- `C.25` for Q-Bundles and composite quality families.
- `C.16` for measurement templates, readings, units, thresholds, or comparability claims.
- `C.32.ACE` for eval-program framing and typed-result classification over declared rows; obtain each result separately under the pattern that defines and tests its kind and exact predicate or constraint.
- `E.13` when an indicator, score, or dashboard starts replacing the declared architecture concern.
- `E.22` and `E.23` for improvement-question framing and repeated improvement method.
- `C.32` for candidate synthesis and `C.32.MLAO` for residual-reducing candidates.
- `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, and `G.5` for selected-set result declaration. For publication, use `E.24.PUB` for the publication occurrence and audience availability, and E.17 when a source-backed face and source return are needed.
- `A.10` for source recovery and bounded reliance, `G.6` when an addressable provenance path is needed, and `B.3` for a named assurance claim; use the pattern that defines or tests any additional evidence or validity claim.
- `C.32.PAD` for project decision.

### C.32.ACS:2 - Problem

Architecture synthesis needs criteria. A multi-criteria or multilevel optimization phrase is empty until the criteria are named. In C.32-family work, those criteria are admitted architecture-characteristic rows or declared C.25 Q-Bundle slots of the described holon, each bound to its exact bearer, `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership, effective reference scheme, applicable plane and any qualification or evaluation window required by the use, and receiving use. A broad domain or bounded-context label supplies none of those bindings.

Architecture characteristics are not the same as user functions. Functional demand says what the holon must do. An architecture characteristic says whether the selected structures make that demand maintainable, controllable, replaceable, observable, evolvable, scalable, affordable, safe enough, or otherwise acceptable.

A catalogue supplies possible characteristics. Which differences could change the design? Separate indicators used to guide changes, conditions to protect and information needed to interpret the results. A short list that omits a decisive preference can recommend the wrong design.

C.32.ACS supplies the project criteria set and scale rows. It does not create the holon-family starter pack, define a Q-Bundle, validate a measurement method, run an eval, compare candidates, choose an architecture, or decide the project architecture.

### C.32.ACS:3 - Forces

| Force | Tension |
|---|---|
| Catalogue breadth vs project attention | Many quality names are available, but a project needs a small criteria set for the next improvement cycle. |
| Holon recurrence vs bearer rebinding | Characteristic heads can recur across kinds of holon and scales of composition. Each project row identifies the actual bearer and the measurement scale for its characteristic. |
| Optimization indicator vs guardrail | A row can drive optimization, protect against loss, or only provide context. These uses must not collapse. |
| Architecture characteristic vs function | Functional adequacy constrains synthesis, but functional characteristics are not architecture criteria by name. |
| Q-Bundle richness vs row use | Composite quality families belong to C.25, while ACS admits rows or slots for architecture work. |
| Eval program vs criterion | An eval program can read or compare rows, but it is not the row and not the project criterion. |

### C.32.ACS:4 - Solution

Construct or reuse criteria from the project improvement question, architecture constraints and relevant starter or source contributions. Use the criteria-set record when it helps keep their bindings and use classes recoverable.

#### C.32.ACS:4.1 - Kind settlement

`ArchitectureCharacteristicCriteriaSet@Project` is a C.32.ACS-local project working record: it holds criteria-row references and use classifications for improvement work. Each `draftProjectCriteriaRows` entry is another local record form, not the referenced `U.Characteristic`, Q-Bundle slot, scale, predicate, measurement result, eval program, or eval result. The set and rows create no new `U.*` kind and replace none of those objects.

A criterion can exclude a design, distinguish eligible designs or protect a result at risk. It can still matter when every candidate fails or when other constraints leave only one design to check. Identify the bearer, conditions and architectural dependence. How could changing the arrangement affect this characteristic? What else might the same change affect? Follow the consequences into use before claiming an improvement ([§5](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs5---worked-slices)).

A C.25 Q-Bundle is the structured form for a composite quality family. A scale row binds one characteristic or Q-Bundle slot to a bearer, scale form, use class, and receiving use. A row whose scale form exposes exception growth, interface variation, or another scale-sensitive characteristic remains a criterion row; a preference between architecture alternatives over a declared scale window is a separate `C.31.ASAP` claim. An architecture-characteristic eval program belongs to `C.32.ACE`; it frames evaluation of one declared row, coupled rows, Q-Bundle slots, or C.32 candidate palettes while each typed result remains under the pattern that defines and tests that result.

#### C.32.ACS:4.2 - Criteria-set construction

Work in this order:

1. Name the described holon, architecture use, and improvement cycle or one-pass eval use. Connect the receiving role and situation to a needed result, the quality that matters, the structures or binding constraints that determine it, and an observation, justified bound or existing result that can answer the criterion. Keep a Method, its description, a performed Work occurrence and the performing System distinct when choosing that bearer. For every admitted row, bind the claim scope and relevant context slices, effective reference scheme and applicable plane, with any qualification or evaluation window required by the criterion or receiving use. Preserve every declared slice selector. A proposed row can retain a missing binding as an explicit question until admission. Designate a selected A.1.1 `BoundedModelUseStructure` only when it independently changes that row's interpretation.

   **Where does the limit come from?** For a limit imposed by a rule or agreement, establish which designs and uses it covers. To derive a limit from the work, identify the result the recipient must still be able to obtain. Vary what the proposed design contributes to it, keeping dependencies intact. Which values still allow that result with the other contributions? For a guarantee cover the promised range. Use a limiting combination only when it bounds the others. If the boundary depends on another property, keep that [relation](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading) in the criterion. Test both properties when a change that helps one could harm the other.
2. Use C.32.HCS when a family starting point is needed. Directly recoverable project pressure or adequate existing criteria can supply the starting point. Source catalogues supply possible heads whose project bindings need examination.
3. Build draft project criteria rows. There may be dozens of draft rows when broad scanning is needed, but each row must have a possible bearer, use reason, and pattern for the next question.
4. For each source or starter head, decide whether it is one architecture characteristic, one C.25 Q-Bundle, one Q-Bundle slot, or only source vocabulary.
5. Try shortening the list of indicators that guide improvement. For the same eligible alternatives, establish what the full preference implies. Try to recover that comparison from the shorter list. If you cannot apply the rule directly, check whether the remaining values determine the missing contribution or bound it closely enough. Look for a reversal, a new tie or a lost option, including alternatives that look identical on the shorter list. If you have no designs yet, vary a property you propose to leave out, respecting the other design constraints. Keep an indicator if losing it could change the guidance or ranking you need. Check the reported grounds too. Keep all binding constraints and necessary guardrails. Test all omissions together.
6. Classify remaining admitted rows as `monitoredGuardrail` or `contextOnly`. A guardrail protects a binding condition or guards against a loss caused by optimizing another row; a context-only row helps interpretation but does not drive optimization now.
7. Bind each admitted row to its bearer or selected structure, scale form, applicable polarity, current reading or no-reading reason and receiving use. Examine material proxy risk and protect the characteristics or constraints it could compromise. Add a source-return condition when returning to omitted source detail can change that use.
8. What does the intended use call for? Which criteria follow from it, which come from agreements or rules, and which express something a participant would like to achieve? What does the design with the evidence at hand already establish? To assess whether a method covers the work, derive what the work requires independently of what the method happens to find. Compare that with what its rules ensure under the stated conditions. Could one observation settle several of the remaining questions? Include any required independent assessment and evidence of actual performance. Compare the effort of obtaining and renewing the evidence for the set, allowing for shared data. Keep an unanswered criterion visible if the affordable observations miss the distinction it needs. Use [C.32.ACE](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) to develop an evaluation for the declared rows, including inputs to `A.19.SelectorMechanism`.
9. Reopen the affected criteria when the recipients change what they want to achieve or how they value the outcomes, when a rule or commitment changes, or when a change in the work or its environment could make an old limit inadequate. Reopen the set also when the holon family changes, a B.2 whole reidentification changes the bearer, a guardrail degrades, an eval program no longer fits its use conditions, including a parity frame when the inference relies on one, or the source-currentness relation changes the acceptable trade-off.

**Did the performer improve, or did someone take over the difficult choices?** A dispatcher used to pick out which changes deserved a call. Now a colleague or a monitoring service flags those changes. The dispatcher makes every call and a larger share of the remaining choices is correct. Start from the same requests for service before either selection. Which choices did each still have to make? Include choices that disappeared, moved or arose under the new arrangement. A call made in time can count for the service even when the dispatcher never got a chance to recognise the need independently. Keep the extent of those opportunities beside the success rate. If the choice is whether to withdraw help after a lapse, compare who noticed the lapse and redirected attention, even when the call went out on time. [Assess attentional reliability](152-c-44-ar---evaluate-attentional-reliability-in-work.md#c44ar4---solution) on the chosen bearer and [test the required combination](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c2544---guard-reading) on the same requests.

#### C.32.ACS:4.3 - Row use classes

Use `optimizationIndicator` when the quantity guides a proposed change or distinguishes eligible alternatives under the current preference (§4.2, step 5).

Use `monitoredGuardrail` when the row protects a binding condition or guards against a loss caused by optimizing another row. Guardrails can have readings and eval results, but they do not define the cycle's optimization direction.

When one quantity serves both purposes, give the binding condition and the preference separate rows. Apply the limit to the unit it governs. Does it concern every use, a specified proportion of uses or an aggregate? For selection, apply the preference among qualifying designs ([§5](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs5---worked-slices)).

Use `contextOnly` when the row helps interpretation but should not drive improvement, comparison, or selection in the current cycle.

**Stop condition.** Stop C.32.ACS when the criteria needed for the receiving question have their use class, bearer or selected structure, scale form, relevant scope and conditions, material proxy risk and protected losses, plus any ACE, Q-Bundle or source-return contribution that the use needs. A precise unresolved draft can finish a question about what remains missing; it cannot stand in for a usable criterion.

**Lowering condition.** Remove optimization use when the quantity neither guides a change nor distinguishes eligible alternatives under the current preference. Also stop relying on it for optimization if a material proxy risk remains uncontrolled. Classify it as a guardrail or context only when it can support that use; otherwise retain the unresolved question and stop reliance on it. A missing scale or other binding can remain in a draft for repair. Keep a term as source vocabulary only when its project concern or use cannot be recovered. Use C.32.HCS for a missing family starting point and C.25 for a composite quality; measurement, evaluation, comparison and decision uses retain their own conditions.

#### C.32.ACS:4.4 - Improvement-cycle use

When a row is used inside an improvement cycle, add:

```text
ArchitectureCharacteristicImprovementRow@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureCriteriaProjectUseRelationRef?: U.RelationRef governed by the exact improvement-row-use or work-use pattern
  criteriaRowRef:
  rowClaimScopeRef: U.EntityRef referencing one U.ClaimScope
  selectedContextSliceRefs:
  modelUseStructureRef?:
  effectiveReferenceScheme:
  referencePlane?:
  qualificationOrEvaluationWindow?: when the criterion or its use depends on time
  useClass:
  currentArchitectureReadingRefOrQualitativeState:
  evalResultRefs?:
  intendedArchitectureChangeDirection?: where this row guides a change
  candidateSelectedStructureChangeRefs?:
  expectedGain?: for a proposed improvement
  protectedLosses:
  observedReadingAfterChange?:
  nextSynthesisTrigger?:
  stopContinueOrSourceReturnCondition:
```

The row prepares improvement work. It does not carry a claim outside its declared scale and use. A reading or other typed eval result over a declared row retains its result kind and conditions; another pattern may use it as source material for bounded claim reliance under A.10, improvement feedback, comparison input, selection input, or decision input only when that pattern for the next question is named by value. It does not become the characteristic, the declared architecture concern, the architecture choice, or the optimization direction.

### C.32.ACS:5 - Worked slices

**Service during replacement.** Either of two units can carry the full load. Service stops if both stop. A replacement takes one hour in both designs. In one design we can replace the units in turn and keep the other unit running throughout each replacement. In the other, opening the shared enclosure for either unit requires both to stop. If the service must continue, reject the second design even if replacement takes less work. Compare labour among the designs that qualify. For a question about one unit’s replacement time alone, that hour gives the answer ([§4.2](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs42---criteria-set-construction)).

**Manufacturing cell.** If the operator must keep the cell available during setup changes and wants to reduce work per change, evaluate continuity under the permitted change and compare setup work among the designs that qualify. A further criterion belongs in the set when its outcome could change the commissioned finding or choice. C.32 can use the resulting criteria to develop fixture candidates.

**Both designs draw the same current.** The cell has 10 A available. Either fixture would draw 12 A, ruling both out. What limit should a redesign meet? A second load draws 2 A. If the two draws add and can coincide at their peaks, at most 8 A remains for the fixture. If an interlock excludes any overlap, the full 10 A is available to it. Could waiting for the other load to stop interrupt the service we meant to preserve? Return to [§4.2](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs42---criteria-set-construction).

**Two uses of response time.** On the specified workload the longest response time must be at most 100 ms. Among eligible designs prefer a smaller maximum. A lower price cannot compensate for a single late reply. Reuse the same maximum for two different rules ([§4.3](83-c-32-acs---architecture-characteristic-criteria-set.md#c32acs43---row-use-classes)). [Would every late reply rule out the design under a different promise?](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace5---worked-slices)

**Method-family architecture.** A review lead needs a method that detects affected dependent claims without repeating unrelated reading. HCS supplies evidence reuse, change reach and exception growth as possible heads. ACS prepares criteria for comparing a fixed local search with a method that follows the changed claim into its direct uses. To build a reference independently of either search, work back from each conclusion in scope through the premises it uses, including indirect ones. If a separate assessment is needed, give another reviewer the source and scope and have them trace those dependencies before seeing either search result. Establish where a change affects the conclusion or its justification. Compare both searches with the findings. Where coverage is uncertain, report which dependencies you could check. Without independent evidence both methods can miss the same dependency and still appear complete. The bearer is the Method; the relevant structure is the connection between source recovery and dependent-use comparison. Candidate rows concern missed dependent claims under the declared task family and effort to obtain a useful review, subject to keeping the correct content usable. Check that the revision still supports the conclusions and uses that remain warranted, including any that now require different grounds. Known defective and difficult admissible cases can support a bounded comparison; a claim about actual release effort requires observations from performed Work. Teachability remains a C.25 question when learner preparation and support matter.

**AI-agent architecture.** Suppose a service helps archivists answer from the applicable edition of a rule before their decision deadline. Freshness and timely retrieval can then affect the same answer. If the commissioner also wants local policy owners to correct an obsolete routing rule, evaluate that ability in the configurations proposed for use. Keep observability or rollback as design options until a required use or constraint gives them a role in comparison. For a reading from a single benchmark run, state what was evaluated, the scale, the workload and what the reading can establish. A comparison across designs also depends on the operating conditions that must correspond for that comparison.

**Team and assignment architecture.** Suppose a hospital commissions a comparison of arrangements for escalation. It wants timely decisions, a clear account of who is responsible and traceable custody of the supporting evidence, subject to its safety and coverage requirements. Would allowing a different role kind affect coverage, or would replacing a particular holder affect continuity of an existing assignment? Those questions concern different objects and can have different answers. ACS creates separate criteria because A.2.7 can compare or relate local kinds but does not substitute holders. The kind-substitutability row binds the exact local kind-relation structure and predicate; the assignment-continuity row binds the exact assignment occurrences, holder Systems, and continuity predicate. Keep safety and the required coverage as guardrails while improving decision time, accountability clarity and evidence custody. Check coverage across required shifts. A holder can keep the same assignment and still leave a night shift uncovered. Protect assignment continuity too if the hospital requires it. Apply the resulting criteria to staffing alternatives when that choice is commissioned.

### C.32.ACS:6 - Kind and Receiving-Claim Boundary

C.32.ACS governs project criteria-set construction for assessing or improving an architecture. It does not govern:

- holon-family starter packs, governed by `C.32.HCS`;
- architecture-characteristic eval programs, governed by `C.32.ACE`;
- C.25 Q-Bundle normal form, governed by `C.25`;
- C.16 measurement templates or readings, governed by `C.16`;
- C.31 modularity and reusable-structure characteristic repair, governed by `C.31`;
- C.31.ASAP scale-preference claims, governed by `C.31.ASAP`;
- E.22 question framing and E.23 repeated improvement method, governed by `E.22` and `E.23`;
- C.32 candidate synthesis, governed by `C.32`;
- A.19.CPM comparison, A.19.SelectorMechanism selection, C.11 local choice, G.5 selected-set result declaration, E.17 source-backed publication-face and source-return work, E.24.PUB publication-occurrence and audience-availability work, or architecture-decision work for `C.32.PAD`.

### C.32.ACS:7 - Conformance requirements

| Requirement | Required result |
|---|---|
| `CC-ACS-1` | The criteria set names the described holon, architecture use, and receiving use; every admitted row names its exact `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership, effective reference scheme, applicable plane and any qualification or evaluation window required by the use. |
| `CC-ACS-2` | Source catalogue, HCS starter pack, draft project criteria rows, optimization indicators, monitored guardrails, and context-only rows remain distinct. |
| `CC-ACS-3` | The indicators guide the current work without losing a binding condition or a preference that could change the choice. Check the effects of any reduction (step 5). |
| `CC-ACS-4` | Each admitted row names a bearer or selected structure. A draft with an unresolved bearer remains a question and cannot guide the dependent architecture choice. |
| `CC-ACS-5` | User function, architecture characteristic, Q-Bundle, scale row, reading, eval program, and eval result remain separate. |
| `CC-ACS-6` | Any composite quality family belongs to `C.25`; ACS may reference the Q-Bundle or one declared slot. |
| `CC-ACS-7` | Before an optimization row guides a change or evaluation, examine its material proxy risk and retain the constraints and counter-characteristics needing protection. If no material proxy loss is found, retain the basis of that judgment rather than inventing a loss. |
| `CC-ACS-8` | Eval-program construction belongs to `C.32.ACE`; eval programs are not used as criteria rows. |
| `CC-ACS-9` | The criteria set does not compare, select, publish, decide, certify, or carry an architecture-adequacy claim by itself. |
| `CC-ACS-10` | A project-local criteria set or improvement row names both `projectWorkOccurrenceRef` and the obtaining `architectureCriteriaProjectUseRelationRef` for that exact record; the suffix or either reference alone asserts no locality. |
| `CC-ACS-11` | A criteria row remains distinct from its referenced characteristic or Q-Bundle slot, scale, predicate, measurement result, eval program, eval result, and receiving decision object. |
| `CC-ACS-12` | `modelUseStructureRef` appears only when an independently selected `BoundedModelUseStructure` changes the row interpretation; it never replaces row claim scope or context-slice membership. |
| `CC-ACS-13` | A scale-sensitive ACS row names the exact characteristic or Q-Bundle slot, bearer, scale form, and use class; any preference between alternatives over a scale window is separately governed by `C.31.ASAP`. |

### C.32.ACS:8 - Common failures and repairs

| Failure | Working symptom | Repair |
|---|---|---|
| `CatalogueCopyAsCriteriaSet` | A project imports a long list of ilities and treats the list as architecture guidance. | Use HCS for starter heads, then build ACS rows, mark optimization indicators, and keep guardrails and context-only rows separate. |
| `TooManyOptimizationIndicators` | Dozens of rows drive optimization at once. | Which rows guide the next change or affect the preference among eligible alternatives (§4.3)? Check each proposed reduction with earlier omissions still in force (§4.2, step 5). Classify the others by their use; preserve every binding constraint and necessary guardrail, regardless of the core size. |
| `FunctionGoalAsArchitectureCriterion` | A user-visible function is used as the architecture optimization criterion. | Recover the function claim through `A.6.F`. Hold the function fixed and vary a connection or an allocation. Which property of the arrangement accounts for a difference in what the user can obtain or what it costs (§4.2, C.32.HCS §4.1)? |
| `QBundleDuplicatedAsScaleSet` | Maintainability, availability, security, teachability, or trustworthiness is treated as one ACS row when the truth depends on several typed slots. | Open `C.25`, construct or reference the Q-Bundle, then select the relevant slots for ACS and preserve any requirement on them jointly. Keep any report-only proxy outside the criteria row unless its bearer, scale, proxy risk, and receiving use are declared. |
| `EvalProgramAsCriterion` | A test, monitor, source-side fitness function, benchmark, dashboard, or eval result is named as the criterion. | Name the characteristic row first; eval-program construction belongs to `C.32.ACE` and measurement claims belong to `C.16`. |
| `BearerCarryoverWithoutRebinding` | An engineered-system row is copied to architecture around a Method, local system-role kind, separate System-classification judgment, assignment, or cultural-evolution case without changing the exact bearer, predicate, scale, or admissible use. | Use HCS if you need a starting set or a new characteristic, even for the same family. In ACS bind each row to the relevant bearer and selected structure for this use. An admitted Method remains its own holon, while a local kind or assignment retains its separate kind. |
| `LocalGainHidesCounterLoss` | A candidate improves one row while worsening evidence burden, control burden, source-return cost, or functional adequacy. | Add monitored guardrail rows and open `E.13` when proxy-to-value drift appears before comparison or next synthesis. |
| `ReadingAsDecision` | A better reading is treated as the selected architecture. | Keep the reading as feedback. Use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, `G.5` for selected-set result declaration, and `C.32.PAD` for a project architecture decision. For publication, use `E.24.PUB` for the publication occurrence and audience availability, and E.17 when a source-backed face and source return are needed. |
| `ContextLabelAsRowScope` | A domain, team, project, or bounded-context label is used as if it delimited every criterion row. | Bind each row's exact `U.ClaimScope`, selected A.2.6 context slices, scheme, applicable plane and any required window, preserving every declared selector; add a selected model-use structure only when it changes interpretation. |

### C.32.ACS:9 - Consequences

| Consequence | Benefit | Cost |
|---|---|---|
| Architecture optimization gets declared criteria. | C.32 and C.32.MLAO can use multi-criteria language without unnamed criteria. | A synthesis or optimization claim that relies on a criterion needs its admitted binding; candidate exploration can help resolve an incomplete draft. |
| The project can narrow the indicators while preserving what the comparison must distinguish (§4.2, step 5). | Broad catalogues inform the project without serving as the project criteria set. | Check all omissions together. Keep every constraint and all the information needed to interpret the result. |
| Anti-Goodhart guardrails are explicit. | Optimization can protect functional adequacy and other architecture concerns. | A single convenient score cannot govern choice by itself. |
| Measurement and eval remain distinct from criteria. | C.16 and ACE keep readings, eval programs, and eval results separate from criteria. | Some eval programs require additional receiving-pattern work before they can drive action. |
| Q-Bundle structure is preserved. | Composite quality families keep their C.25 structure. | ACS cannot shortcut a composite family into one scalar row. |

### C.32.ACS:10 - Rationale

Architecture optimization is meaningful only after the criteria are named. ACS supplies a project criteria set that can guide synthesis, residual reduction and repeated improvement.

The pattern stays holonic by allowing starter heads to recur across holon families while requiring bearer and scale rebinding. Select indicators for the choices at hand. Retain guardrails and the information needed for interpretation.

### C.32.ACS:11 - SoTA-Echoing

These rows document how source practice contributes to criteria-row fields, use-class rules, and receiving-pattern boundaries in C.32.ACS.

| Source to inspect | Why this source is load-bearing here | Transfer into ACS | Blocked overread |
|---|---|---|---|
| Anatoly Levenchuk, *A Mistake Is Not an Alternative!* (Russian seminar, 22 March 2026), slides 3–4 and 10 | Distinguish hard limits, improvement goals and risk signals. The seminar suggests focusing on one to three goals for the cycle. | In §§4.2–4.3 separate the uses even for one quantity. Drop an indicator only after checking what its loss could conceal. | A small number of goals sets no limit on the evidence or safeguards needed. |
| ISO/IEC 25010:2023 (`https://www.iso.org/standard/78176.html`) and SQuaRE quality-model practice | Standard source for product quality vocabulary and measurement context. | Use standards as source catalogue material that must be rebound to the described holon, bearer, scale, and use class. | A standard quality-model characteristic is not automatically an FPF project criterion, scale row, eval program, or holon ontology. |
| Richards and Ford, `Fundamentals of Software Architecture`, 2nd ed. (`https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/`) | Practitioner treatment of architecture characteristics as criteria for success, trade-off analysis, scope, and governance. | A synthesis, optimization, measurement or governance claim that relies on a criterion requires its binding. Candidate construction can help expose which draft criterion needs further work. | A broad architecture-characteristic list is not a project criteria set. |
| Ford, Richards, Sadalage, and Dehghani, `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Mature practitioner line for least-worst trade-offs among competing architecture characteristics. | Keep explicit protected losses; explicit comparison belongs to `A.19.CPM` when comparison is being made. | No single criterion or local gain may dominate without naming the losses it can hide. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`), `Software Architecture Metrics` (`https://www.oreilly.com/library/view/software-architecture-metrics/9781098112226/`), and `C.32.ACE` | Practitioner treatment of guided change and repeatable eval over architecture characteristics. | Identify what the source calls a fitness function. When evaluation is needed, use [C.32.ACE](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) to relate the operation to the declared criterion or Q-Bundle slot. | An eval program or metric is not a characteristic kind, project criterion, selected architecture, or decision. |
| Current FPF `C.25` and `E.13` | Local receiving law for composite quality families and proxy-for-value drift. | Keep Q-Bundle structure and proxy repair outside ACS while carrying the needed links. | A composite quality family is not one scalar row, and a convenient indicator is not the declared architecture concern. |
| [ATAM](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/) and [ATRAF, §5.1.4](https://arxiv.org/abs/2505.00688) | Trace the effects of architectural choices in scenarios. An element with a strong effect on one quality may also affect another. | In §§4.1–4.2 follow the same change into both criteria and identify the losses to protect. | An effect in a scenario needs grounds for extension to other uses or designs. |

For the role-to-result construction in §4.2, Crawley, Cameron and Selva, *System Architecture*, Global Edition (2016), chapter 11, supplies a developed systems treatment of beneficiary, operator and supplier interests, benefits, goals and constraints. **Adapt:** recover these distinct interests before selecting structure and observation. Richards and Ford, *Fundamentals of Software Architecture*, second edition (2025), chapters 4–6, supplies the software branch of structural relevance; its non-domain criterion is not generalized to all bearers. In *Software Architecture Metrics* (2022), see chapters 7 and 10. In chapter 10, Michael Keeling connects goals and questions to measures and then to data. We use his comparison of signal, collection cost and reuse in §4.2, step 8. Together these contributions support §4.1’s test of relevance. They establish neither a universal catalogue nor arithmetic over ordinal preferences. Reopen the transfer when the target bearer, domain or decision cannot be represented by that connection.

**Source-currentness boundary.** Use each source row only for the ACS field, use-class rule, or receiving-pattern boundary named in that row. Recheck the row when a named standard, book edition, source presentation, FPF pattern for the next question, or current architecture-evaluation line changes the transferred move. If the project wants measurement, eval-program design, comparison, selection, selected-set result declaration, actual publication, local choice, evidence, assurance, or decision use, leave ACS and open the pattern for the next question.

### C.32.ACS:12 - Relations

- **Builds on:** `C.32.HCS`, `A.17`, `A.18`, `A.2.6`, `A.19`, `C.16`, `C.16.P`, `C.25`, `C.30`, `C.30.P`, `C.31`, `C.31.ASAP`, `E.13`, `E.22`, and `E.23`; uses A.1.1 only when a selected `BoundedModelUseStructure` changes one row's interpretation.
- **Receiving uses:** `C.32.P2S` problem-to-structure architecturing flow, `C.32` candidate synthesis, `C.32.MLAO` candidates for resolving conflicts across scales or scopes, `C.32.CONWAY` correspondence frames, `C.32.FAIL` repair cues, `C.32.ACE` eval programs, `A.19.CPM` comparison inputs, `A.19.SelectorMechanism` selection inputs, `C.11` local choice inputs, inputs for selected-set result declaration under `G.5`, source-backed publication-face and source-return inputs under `E.17`, publication-occurrence and audience-availability inputs under `E.24.PUB`, and architecture-decision inputs for `C.32.PAD`.
- **Starter-pack boundary:** Use `C.32.HCS` when the project needs a holon-family starting set before criteria rows exist.
- **Q-Bundle boundary:** Use `C.25` when the architecture characteristic is a composite quality family with several measures, scope slots, mechanisms, statuses, qualification windows, or evidence.
- **Scale-preference boundary:** Use `C.31.ASAP` when a project claims that one architecture alternative is preferable over another under a declared scale window; the ACS row supplies a criterion, not that preference.
- **Eval boundary:** Use `C.32.ACE` when a project wants eval-program framing over declared rows, Q-Bundle slots, candidates, or selected-structure changes; state each typed result separately under the pattern that defines and tests its kind and exact predicate or constraint.
- **Measurement boundary:** Use `C.16` for measurement, units and direct comparability, `C.16` §5.5.1 for interpreting readings and `A.19.USCM` for scoring. A threshold in a criterion need not come from a measurement.
- **Structural-information boundary:** Use `C.33` or `C.34` to establish which connections a description reveals, what facts or changes you can infer across a correspondence and whether that suffices for the proposed use. To make recoverability a project criterion, use C.32.ACS to specify which facts, connections or changes the recipient must be able to identify from the description and how to test that use. Use `C.35` only for kind restoration and architecture-use adequacy of a generated or discovered result before C.32 or ACS uses a criteria-bearing claim based on that result.
- **Proxy boundary:** Use `E.13` when an optimization indicator, score, eval result, or dashboard state begins to replace the declared architecture concern.
- **Synthesis boundary:** Use C.32 when characteristic pressure is recoverable and the next useful work is to synthesize candidate structures. Retain missing criterion bindings as unresolved; do not treat an exploratory candidate as an established improvement.
- **Decision and publication boundary:** Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for selection, `C.11` for choice, `G.5` for selected-set result declaration, and `C.32.PAD` for an architecture decision. For publication, use `E.24.PUB` for the publication occurrence and audience availability, and E.17 when a source-backed face and source return are needed.

### C.32.ACS:End
