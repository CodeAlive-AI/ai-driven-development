## C.23 - Use Evidence to Admit a Method Family for a Task (Method‑SoS‑LOG)


> **Status:** Stable

*LOG (logic) for deductive shells for admissibility*

**SoS‑LOG** means **Science‑of‑Science LOG**.

**Registration boundary.** A `MethodFamily` is registered by one exact G.5 registry row and registry edition. That record names the family, its admitted A.3.1 Method members and grouping basis, and intended selector use. Establish evidence, claim scope, validity, and the decision result under their respective rules.

### C.23:1 - Problem frame

**Use this when** you must decide whether a registered method family may be used for a task, may be used only under stated restrictions, or cannot be admitted for the proposed use. Give the G.5 selector the `TaskSignature` and state what work the family would do. State whether you need a particular member, a way to choose a suitable member in time or the freedom to substitute any of several members. Apply the rule to the facts and evidence for that use. To develop the rule or check what the evidence must cover, start at §4.2. Record which branch the rule took and why. G.4 defines any admission threshold in an AcceptanceClause.

An ordinary application of a sufficient domain Method needs no MethodFamily admission record. Use C.11 for a local choice when no selector-facing family admission is required.

### C.23:2 - Problem

Unstructured “readiness” stories and undisciplined evidence lead to:

* (i) **Illicit scalarisation** across mixed scale types,
* (ii) ambiguous gating conditions that a dispatcher cannot apply,
* (iii) reuse after the family, evidence profile, claim scope, qualification window, or comparison basis changed, or reliance on an unstated source-local, kind, or plane relation, and
* (iv) a family entering production on the strength of tests that covered a different use.

We need a **notation‑independent LOG layer** whose **executable rules** use **TaskSignature (S2)** + **EvidenceProfiles** to return *admit / degrade / abstain*, retaining relation losses and any justified assurance consequences under R4.

### C.23:3 - Forces

* **Pluralism vs. dispatchability.** Competing Traditions expose different invariants; selection must compare **without semantic flattening**.
* **Opportunity and operating risk.** A limited trial may be permissible while evidence for production use is still missing. Specify the trial conditions, budget and guards.
* **Unknowns (tri‑state).** A supported bound that the rule accepts may settle a comparison. A live S2 `unknown` follows U2. Where a required value is missing and `unknown` is forbidden, withhold use and request the missing input.
* **Meaning and implementation.** Keep the family, its description, rule and evaluation result distinct. A particular notation or software implementation must preserve the same admission conditions.

### C.23:4 - Solution — **Method‑SoS‑LOG**: deductive shells over Eligibility & Evidence

#### C.23:4.1 - Objects & heads (LEX/I‑D‑S)

- **`MethodFamily`** (registered in G.5) carries **Eligibility** and artefact identity.
- **`MethodFamily.AdmissionEvidenceDescription`** states what the evidence establishes about a family for a particular use (§4.3). A rule can cite the evidence directly. Publish a separate description when a recipient needs to cite or reuse that account.
- **`SoS‑LOG.Rule`** (this pattern) is an executable rule schema.

Evaluating a rule returns one of `{Admit | Degrade(mode) | Abstain}` for a `(TaskSignature, MethodFamily)` pair under the specified use, conditions, evidence and policies. Fix those inputs for each evaluation of the rule below (§4.5, W2).

A qualifying description episteme uses `…Description`; `…Spec` names that same episteme only after the E.10.D2 specification-use gate grants the named use.

#### C.23:4.2 - Rule schema (normative)

Apply the existing rule set for the registered family when it covers the task, intended use and current conditions. When you must write or revise a rule, start from the work the family is being admitted to do. Follow the result into the recipient's work. What could a wrong, incomplete or late result prevent them from doing? Check which rules and promises already govern the use. Trace a possible failure back through the method (§4.3). Do the method and the available evidence rule it out, establish that it can occur or leave the question open? For an open question, identify what a limited trial could reveal that would change the decision to allow, restrict or rule out that use. Keep any trial called for by the applicable terms. Derive the task facts, evidence and governing acceptance clauses needed to distinguish those results. A permitted bound may settle a threshold while the exact value is unknown. If the applicable rule calls for the exact value or a particular item of evidence, retain that clause. Identify how to obtain what it calls for or report the gap under §4.2.1. Express the resulting conditions as an executable rule set for `MethodFamily` **f**.

```
LOG.Deduce_f(TaskSignature S2) → {Admit | Degrade(mode) | Abstain}
```

with the following **branch obligations**:

**What the family claim covers.** State which tasks the claim covers and what it promises about the registered members. Evidence that one member works on one task can support that use. A claim that every task has a suitable member allows the member to vary with the task. Promising one fixed member throughout requires evidence for that member throughout. Permitting arbitrary substitution requires the promised performance from each permitted member on each task where it may be used. When the work requires several methods together, identify what each supplies to the joint result and the conditions under which their contributions fit. B.1.5.CM supplies the construction of a composite Method. A registered member that already provides this whole can be evaluated directly for that use. Membership or separate admission of its constituents leaves their compatibility to be established.

For each task, identify which members the evidence supports under the promised conditions. To guarantee a usable choice, group the tasks the chooser cannot yet distinguish ([C.22 §5.2](41-c-22---task-typing-and-tasksignature-assignment.md#c2252---tasksignature-declaration-and-assignment)). Within each group, find a member supported throughout and show how to select it in time. If waiting might help, re-form the groups with the information then available and exclude members that would now finish too late. If tasks can arise together or an early choice binds later ones, test whether one permitted course of action meets the promise across all cases still possible at each choice (C.43 §4.3). A gap in support leaves actual performance open.

For a fixed nonempty set of tasks, confirmed successes divided by the total give a lower bound on the success proportion. Include all unresolved tasks as possible successes for an upper bound. To estimate a rate for a future population, give the selection method, the grounds for transfer and the uncertainty. A guarantee for every future task requires the wider argument in §4.3.

**R0 — CG-Spec gate (precondition).** For the exact G.5 registry row and `MethodFamily`, verify the cited `CG-Spec.MinimalEvidence` and EvidenceProfile for every CHR characteristic used by the family's acceptance clauses and flows, under the declared claim scope and selected slices, qualification window, and intended selector use. Failure ⇒ `Abstain` with reasons. Publish the consulted CG-Spec, EvidenceProfile, registry, and policy editions.
*Rationale:* selector legality requires an explicit CG‑Spec gate. Publish associated **ReferencePlane** notes alongside the consulted ids.

**R0.QD — QD pre-gates (when QD is used).** Apply these gates when the TaskSignature enables a QD search or QD illumination use, including an open-ended generator that uses QD. Resolve that use and its fields under C.22:5.1. Retaining evidence under `PortfolioMode=Archive` or emitting a set of alternatives does not activate this branch. For the active QD use, verify:

- (i) **CharacteristicSpaceRef** resolves to the CHR-typed coordinates and dimension required by the declared descriptor and comparison rules, with ReferencePlane wherever interpretation or the receiving contract requires it;
- (ii) **ArchiveConfig** is lawful (topology, resolution, **K**>0, `InsertionPolicyRef`, `DistanceDef` with **edition id** and declared metric/pseudometric status);
- (iii) **EmitterPolicyRef** present (with **edition id**);
- (iv) resolve **DominanceRegime**; if absent, use **default= ParetoOnly**.

Failure of any ⇒ `Abstain` with reasons.

**R1 — Admit.** `Admit` **IFF**

- (a) S2 satisfies **Eligibility** predicates of *f* (tri‑state aware),
- (b) the exact **EvidenceProfile minima** referenced by Acceptance/Flows for *f* are met for the declared claim scope and selected slices, qualification window, and intended selector use (post R0),
- (c) all relevant **CAL.AcceptanceClauses** (G.4) evaluate to true under lawful CHR comparisons,
- (d) any evidence condition used as an admission threshold, including any class specified by contract in an external scheme, is expressed as a G.4 **AcceptanceClause** and referenced here by id,
- (e) the applicable policies allow the proposed use in full. Resolve any overlapping conditions as described below. A live unknown follows U2.

*LOG never sets acceptance thresholds; its rules use and cite Acceptance verdicts.*

**When several conditions apply.** One result for a task and family has to respect all the conditions that govern that use. In designing the rule, derive which conditions can hold together from the task signature and the applicable policies. For each possible combination, ask which actions survive every applicable restriction. A more specific rule can displace a general one only where the governing policy gives it that effect. Preserve gate failures and eligibility exclusions. Cover the combinations by a common argument when one suffices.

To check the scope of a proposed restriction, take any action it permits. Show separately for each rule that whenever the rule applies to such an action the action meets it. The argument then holds for every overlap. To offer a usable mode, also establish that the executor can actually perform a permitted action for the task. An empty scope satisfies every containment test.

For a restricted use, the declared branch has to express a mode and accompanying conditions that keep every action it permits within that joint boundary. If several such branches are available, use the family’s selection rule to obtain one result. If the policy leaves the choice unresolved, apply R3 and refer the conflict to the policy owner. An overlap can change the outcome even when each branch is correct on its own.

**R2 — Degrade.** Apply R0 and, when applicable, R0.QD before any degrade branch, including U2, U3, and R7. Failure returns `Abstain` for the attempted use.

After those gates pass, use a declared family branch for `Degrade(mode)` when the use has to be restricted because of a permitted unknown, an unmet acceptance condition or a restriction imposed by policy, including U3. Check the applicable guards together. When an acceptance condition fails, its CAL failure behavior must allow the proposed restriction. An eligibility violation calls for R3. The modes are `scope-narrow`, `sandbox` and `probe-only`.

Record the exact S2 unknowns, unmet conditions or policy restrictions that led to this branch, narrowed claim scope or execution mode, qualification window, governing policy edition, and result. For a changed use reapply all relevant gates (including R0.QD where applicable), eligibility, acceptance and restrictions. Establish that the permitted work is feasible (§4.2, R1). LOG-Degrade never changes CHR scales or planes or turns a failed CAL verdict into a pass.

**Note (CAL vs LOG).** CAL‑level **`degrade.order`** (fall‑back to order‑only comparisons) is governed by **G.4**/**CG‑Spec** and is **not** a LOG mode. **SoS‑LOG never overrides CAL outcomes**; a LOG branch **only narrows** `Scope(G)` or **execution mode** (e.g., `sandbox`, `probe‑only`), it **does not** alter CHR scales or admissible orders.

`probe-only` MUST cite the applicable probe-budget and Acceptance-bound guards. Cite an E/E-LOG policy when that policy governs exploration over a still-live pool.

**R3 — Abstain.** If S2 violates **Eligibility** or R0 fails, return `Abstain` with the failed rule, reasons, and available policy, evidence-profile, scope, and qualification-window basis. Report missing references and unperformed judgements under §4.2.1. Abstain is mandatory for illegal CHR operations and when a conclusion depends on an F.9 Bridge, kind relation, or plane relation that has not been established. When full use is excluded, also return `Abstain` if no declared branch permits a joint restriction or if the policy leaves the choice between qualifying branches unresolved. Identify the applicable conditions and explain why the rule yields no authorized continuation.

**R4 — Relation and loss routing.** Cite an F.9 Bridge, kind relation, or plane relation only when the admission decision relies on that obtaining relation. Record its participants, direction, receiving use and applicable policy edition. Trace the facts needed by the receiving rule to their source and follow what the transfer conveys about them. Could two cases look alike after transfer but call for different restrictions or grounds? For an exact decision, show how to recover it. For restricted use, group the cases by what the selector can tell in time. In each group, can it apply the family’s rule to select a declared branch that satisfies the conditions throughout that group (§4.2, R2)? Record what carries over and any loss.

When the admission use makes a separate named assurance claim, identify its exact target claim and receiving use under B.3.

Assess loss under the receiving-use rule. A numerical assurance penalty requires an applicable domain model under B.3:4.3–4.4 and affects that model's declared assurance result. Expression properties, claim scope and admission conditions retain their own governing rules.

A changed registry row, evidence profile, claim scope, qualification window, or intended use is not by itself a crossing.

**R5 — Proof hooks.** Every branch **MUST** retain its **A.10 evidence/source basis** for the conclusion it makes. For an early `Abstain`, cite the available basis for the failed prerequisite and name the required evidence that could not be recovered.

Evidence used by a branch retains the lane tags (TA/VA/LA) and freshness windows required by its CG-Spec.MinimalEvidence and EvidenceProfile. Report a missing specification or profile separately from a gap in the evidence it calls for under §4.2.1.

When the decision relies on a Bridge, cite its id and loss notes and make the decision visible in SCR. Identify the A.10 source, the finding the branch used and where the reader can find it. If a G.6 graph already identifies that evidence, cite its `PathId` or `PathSliceId`. A direct source can suffice. Cite the grounds that led to the branch verdict.

**R6 — Retention, source and selector outcome.** Resolve `PortfolioMode` under G.5 `CC-G5.23`; it governs retention of exploration evidence. After `Admit`, a QD archive may supply candidates to G.5, but the archive remains a source. The emitted outcome follows G.5:4.4b–4.4e, with its result family when applicable, exact members, ordering and basis. Retaining an archive supplies neither a new result family nor a QD requirement.

When illumination telemetry is used, it remains report-only unless **CAL** authorises `DominanceRegime=ParetoPlusIllumination` and the **policy id** is recorded in SCR; coverage and regret likewise remain reported telemetry unless their governing policy promotes them.

**R7 — GeneratorFamily branches (open‑ended).** If S2 includes `GeneratorIntent`, SoS‑LOG **MUST**:

- (i) verify **`EnvironmentValidityRegion`** is declared and lawful;
- (ii) resolve **`TransferRulesRef`** as required by C.22. Without it, withhold generator use. If an applicable transfer rule leaves the result `unknown`, follow R2 or R3 (`Degrade(scope‑narrow)` or `Abstain` as policy permits);
- (iii) treat the selection surface as **pairs `{environment, method}`**; publish **coverage and regret** under their declared telemetry policies. When the active branch or receiving use requires **IlluminationSummary**, obtain that retained-set report under C.17:5.1 with its `Diversity_P` measurement policy, Scale, descriptor or feature basis, and distance or covering definition. Generation alone requires no illumination report. These results remain report-only unless their governing policy promotes them under **R6**.

**R8 — Telemetry and refresh hooks.** When an active QD or open-ended generator branch records an illumination increase or changes its search archive, publish the current editions and actual edition increments of the definitions on which the changed use depends.

For QD, these include its characteristic space, descriptor map, distance, insertion and emitter policies under R0.QD and C.22.

For open-ended generation, retain **`TransferRulesRef.edition`** and the applicable validity and telemetry policy ids; add QD definitions only when that branch uses QD.

A separate illumination report retains the measurement basis required by C.17:5.1.

Ordinary retention of selection evidence follows its own retention and source references; it does not require QD definitions. Expose **PathSliceId** for refresh or decay in SCR only when an E.18 path slice is current.

> Admit on the complete R1 basis. Degrade only through a declared narrower-use branch after its prerequisites pass. Abstain when a prerequisite fails or the policy supplies no permitted branch.

##### C.23:4.2.1 - Report the branch actually reached

An early `Abstain` completes the admission result for the attempted use. Keep the failed rule, reasons, known family and registry edition, TaskSignature, intended use, claim scope, qualification window, and available source and policy references. Name any required reference that could not be resolved and the available basis for that finding. For that admission question the report can stop there. Complete any separately required assessment on its own grounds.

Retain each premise or result that was established or validly reused for this branch, with its source edition and the scope, window, evidence profile, and use that make it applicable. Reuse does not require recomputing the result. An earlier result whose applicability is unresolved remains unavailable as a premise for this use.

Distinguish these situations for each affected entry:

| Situation | What the report says | Result value |
| --- | --- | --- |
| A required basis is missing or unavailable | Name the missing profile, reference, or evidence and why it could not support this use. | Leave the dependent judgement value unestablished. |
| A judgement was not evaluated | Name the judgement and the reason; use `not reached after R0` or `not reached after R3` when an earlier rule stopped evaluation. | No judgement result was established or reused for this entry. |
| A live S2 value is the admitted `unknown` | Retain that value under its C.22 value rule and cite the family branch that handles it. Report an absent declaration under U2. | `unknown` remains the supplied value; U2/R2 govern the branch. |
| An evaluated predicate or AcceptanceClause returned `false` | Cite the predicate or clause, its result, and the basis of that evaluation. | Retain the computed `false`; apply R3 or the declared CAL failure behavior as appropriate. |

These descriptions qualify report entries; they do not extend the S2 value sets or the Acceptance verdict domain. An applicable earlier judgement used by the branch is reported as reused, not as unevaluated merely because it was not recomputed. A known result not used by this branch may be cited separately with that limited purpose.

**An unavailable basis and a failed test give different reports.** A registered family resolves, but the evidence profile required by R0 cannot be recovered. Report `Abstain`, the missing profile and available source basis, the evidence judgement as `not evaluated` when no applicable judgement is available, and Acceptance `not reached after R0`. Leave those values unestablished. If R0 passes but Eligibility evaluates to `false`, report that predicate result and R3 `Abstain`; later Acceptance may remain `not reached after R3`. Keep an earlier finding when its scope fits and this branch uses it.

`Admit` still requires the complete R1 evidence, Eligibility, and Acceptance basis. A declared `Degrade(mode)` retains the premises that selected its branch and the evidence findings it used. An unmet Acceptance condition stays unmet when its failure behavior permits a narrower use. Use R2 for the changed use. Failure of R0 or an applicable R0.QD, or an Eligibility violation, still requires `Abstain` for the original attempt.

**How could the decision be reopened?** When the applicant needs a review, start with the reason for the refusal. For a proven violation, identify which members and uses it rules out. What could the developer change and which authorized check would distinguish the revised method? For a gap in support, work back from the first missing ground. Who can obtain a result that bears on that claim and get it to the decision maker? Check where the relevant cases could be generated, which would pass selection and which outcomes anyone would observe. If earlier decisions determined which outcomes became observable ([the selective labels problem](https://doi.org/10.1145/3097983.3098066)), the available record can leave out precisely the cases needed for review.

Can any permitted sequence supply the missing grounds? For a finite set of possible grounds for review, look for a group of findings or other prerequisites with none initially available. If every permitted way to obtain one depends on already having one from that group, no operation can produce the first one. To rule out review on this basis, show why every accepted route to review needs at least one member of the group. Check substitutes and permitted joint production before relying on this argument. If the admission standard itself prevents a review, refer the missing starting condition to whoever can change it. For instance, a new family cannot earn a required service record if only admitted families can enter service and there is no other accepted route. The original decision stands.

Start with evidence and permissions already usable. Find an authorized operation whose prerequisites can hold together ([B.1.1:4.4](../08-part-b---trans-disciplinary-reasoning-cluster/02-b-1-1---dependency-structure-and-relation-grounding.md#b1144---what-can-we-still-produce-conditions-for-graph-tests-and-replacement)). With consumable inputs, check what will still be available at each step. Could the attainable findings together change the conclusion, even if they could only rule the family out? A separate trial needs its own grounds and permission, including R0 and any applicable R0.QD for the proposed use. It cannot turn a failed gate on the original use into `Degrade`. Arrange an authorized return of the finding, even an adverse one, to the developer and admission decision maker in time and in a form each may use. Identify any gap that still prevents review or correction.


#### C.23:4.3 - Evidence for the intended use

What do you need to know about this method family to admit it for the proposed task? Identify the family members and tasks covered, the conditions under which the claim holds and the result the user needs. Record the exact G.5 family row edition, evidence profile, claim scope and selected slices, qualification window and intended use. Give the editions of the source and method, the applicable evidence lanes (TA/VA/LA), freshness windows and reference plane. Cite the source directly, or use `AdmissionEvidenceRef` to cite an applicable `MethodFamily.AdmissionEvidenceDescription`. R5 gives the requirements for the A.10 source and any G.6 evidence path.

**What would let one argument cover the work?** Start with the required result and the range of inputs, actions and working conditions allowed in service. Work back through the method. At each operation, work out what must hold at its start for it to supply what the next operation or the final user needs. Establish that the preceding operations supply these conditions for every allowed start and every permitted choice. For repetition, show what is preserved and how completion is reached when required. Check that the implementation in use enforces the dependencies the argument needs. If a permitted change can break one, obtain the missing grounds or narrow the use.

**What can a run settle?** An admissible failure can refute a guarantee. Derive the expected result independently of the procedure under examination. A pass establishes what happened under the observed conditions. To extend it to a class, show why the relevant result carries over to every member or cover the entire class. For independent reproduction, recover what each evaluator repeated and obtained with what assistance. A comparison on community benchmarks can already be established before that repetition. For an F.9 Bridge identify its direction and loss under R4.

**Where could contrary evidence still be found?** Trace the variation at risk from its origin through selection, execution and reporting. Which permitted inputs could lead to a failure? Work out the result on those inputs from the rule where you can. If a trial is still needed, who could supply it? If the report was lost, check whether the outcome can still be recovered. If a trial was excluded, find out whether its input survives and could pass the filter. If a trial is warranted but the procedure cannot supply the input, revise how it is obtained. For that trial check that the same case can be generated, admitted and observed ([C.40 §4.2.10](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back)). Distinguish recovering an earlier result from observing a new one after a change. To find a revealing order test, look for operations whose effects can depend on which takes place first. Check where the procedure has to settle precedence, including ties. Choose permitted inputs that make the competing effects distinguishable. For any permitted arrival order, how could the operations take effect, including on a tie? Derive what reaches the user. One argument can cover several orders if the remaining differences cannot change that result or its grounds. A single possible failure within the promise rules out the guarantee for that procedure. For a claim about a particular execution, look for traces of that run. If a new run is itself required, observe it. Compare the result with the one derived independently ([§5](45-c-23---use-evidence-to-admit-a-method-family-for-a-task.md#c235---archetypal-grounding)).

Where only a narrower use has support, apply §§4.2 (R2–R3) and 4.4. Report the branch actually reached (§4.2.1).

Keep the original readings and what they qualify. A measured error, a rate with its denominator, a proven bound, an observed handover failure, and a reviewer’s reasoned finding can each decide a different condition. Where several findings bear on one claim, preserve their dependencies. For a QD archive, a claim about stability or improvement uses the applicable insertion and distance definitions, illumination measure and controlled budget. For an open-ended generator, a claim about transfer uses the tested environments and EnvironmentValidityRegion. Require only the tests the claim or its governing clause calls for.

A G.4 AcceptanceClause may require a class under an external scheme. Identify what was assessed, the scheme and its edition, how the class was assigned or certified, who or what it covers, its period of validity and the class required. An applicable certificate can settle the contractual classification question. For a claim about performance in service, check what the evidence establishes about that performance. For “at least”, compare the assessed class with the required class in the direction defined by the scheme. The requirement is met if the assessed class equals or exceeds the required one. Known incomparability fails that test. If the comparison is still unknown, follow the clause’s rule for uncertainty.

Where a single existing test already settles the actual condition, use it. The decision can be complete today. Reopen the affected claim if the work, evidence, conditions or governing clause change, including after the highest class in an external scheme has been recorded. Neither the team’s development priorities nor an organization’s overall capability follow from a method-family admission.

#### C.23:4.4 - Unknowns & Shift classes (tri‑state discipline)

**U1. (LEX).** Declare the closed value set for `Degrade(mode)` and register it at UTS (twin labels). Cite any external classification with its own source edition and value meanings. **Lexical SD** (**E.10**) applies.

**U2.** A live S2 characteristic or predicate admits `unknown` only when its C.22 value rule permits it; `unknown` **MUST** map to a branch (`Degrade` or `Abstain`) declared on the **family** (no coercions). Each branch publishes a **branch‑id** and (where used) a `mode` from a **closed enum** registered at **UTS**. If restrictions can coincide, declare a fallback `Abstain` branch with an id for cases where the rule yields no qualifying continuation or cannot select among them. If a necessary declaration is missing, withhold use under R3 and report the incomplete policy under §4.2.1. An author who finds that defect must supply the missing rule before the policy can be used for that decision.

**U3.** `ShiftClass` semantics follow **C.22**. For a known `ShiftClass ∈ {covariate‑shift, concept‑drift, adversarial}`, the default is `Degrade(scope‑narrow)` unless a CAL.AcceptanceClause explicitly guards the regime. A live `unknown` follows U2 and its declared Degrade or Abstain branch. All these branches remain subject to R0, applicable R0.QD and R2/R3.

#### C.23:4.5 - Publication & wiring

**W1.** Register the SoS-LOG rule ids. Cite the evidence supporting each relied-on claim under §4.3. When a reusable account is needed, publish or cite its `AdmissionEvidenceRef`. Use §4.2.1 when an early stop leaves a judgement unavailable. RSCR tests cover `Admit`, `Degrade`, `Abstain`, and unknown paths, including early reports with missing bases or unperformed judgements. Relation and loss-policy ids appear only where a branch relies on them. Check combinations that can trigger more than one branch. Establish why the returned action satisfies every applicable restriction or why a branch has precedence. Include the case where no declared branch suffices if the task description permits it. Exercise U3 with known inputs and all applicable CAL predicates satisfied when an unguarded shift still restricts use.

**W2. Admissibility Ledger.** Publish an editioned `AdmissibilityLedger`. Each selector-facing row identifies the exact `MethodFamilyId`, G.5 registry edition, TaskSignature, RuleId and rule edition, intended admission use, claim scope, qualification window, decisive branch, and decision result.

Record its evidence findings, EvidenceProfile, AcceptanceClause and policy references, verdicts, evidence paths, DominanceRegime, and PortfolioMode according to §4.2.1: retain established or applicable reused values and explain any required but unresolved reference or unperformed judgement. An explanation of a missing or unperformed result accompanies its unfilled value position; it is not a finding or verdict.

Include obtaining relation and loss-policy ids only when used, and G.6 path ids under R5's condition. UTS registers the row vocabulary; the ledger records the admission result and its basis.

**W3. Strategy composition.** For a selection composition called a strategy, cite its governing G.5 rule. Cite an E/E-LOG policy when the composition uses that policy over a still-live pool.

**W4.** The dispatcher (G.5) consumes the rules and reports each decision with its conditions and grounds. To assign a job, identify an applicable member or an authorized way for the performer to choose one in time. Check the required result, means, authority and execution conditions under A.15. A `probe-only` decision supports the specified probe within its budget and guards.

### C.23:5 - Archetypal Grounding

**Which ordering decision did the trials miss (§4.3)?** Suppose a method processes records in timestamp order. Every trial in the report used distinct timestamps. Increasing the count by repeating those trials would still miss a choice the method must make in service. In service a price change and a bill can carry the same time. The change must apply to this bill. Process the bill first and the customer pays the old price. Reverse the order and the customer pays the new price. How does the method settle ties, and what establishes that it applies the price change in time?

Search for tied records before filtering. If the supplier generated only distinct times, removing a filter cannot recover a tie ([C.40 §4.2.10](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back)). For an authorised replay use different prices and bill one unit. Keep the timestamps equal. Where either record can arrive first, try both orders from the same initial state and observe which price takes effect for the bill.

An old-price bill under the stated conditions would refute the guarantee when the prices differ. Two correct bills settle those runs. To settle the ordering question for all ties, establish that the price change always takes precedence and the bill uses the resulting price throughout the stated use. A separate requirement for a service record still applies.

The following are constructed branch examples. For each later branch, stipulate that the named family and policy editions resolve and R0 passes; the QD case also passes R0.QD. Every Admit below additionally requires the complete R1 Eligibility, evidence and Acceptance basis. If a stipulated prerequisite is missing, use the early-Abstain result in §4.2.1 instead.

**Continuous dynamics (ODE task).**

*S2 excerpt.* `DataShape=ODE; stiff?=unknown; Hamiltonian=unknown; Size≈10^3; Objective={↓error@ratio, ↑throughput@ratio}; Jacobian_sparsity=high; Missingness=MAR`. A declared safety predicate tests the required ordinal safety level.

*Families.* `Implicit‑BDF` vs `Explicit‑RK` vs `Symplectic`.

*Rules.*

- `Implicit‑BDF`: with `Jacobian_sparsity=high`, its declared unknown-handling branch permits `Degrade(probe-only)` under exploration policy `EE-ODE-1` and Acceptance-bound guards `Probe-ODE-1`. The report retains the benchmark result for the tested inputs. It leaves stiffness on the present input open. If later observations establish `stiff?=true` and `Hamiltonian=false`, and the complete R1 basis for the intended use holds, that new input can receive `Admit`; the original unknown is not silently converted to true.
- `Explicit‑RK`: requires `stiff?=false` for ordinary use. Its declared unknown branch permits `Degrade(sandbox)` provided the sandbox meets R2. In this family the fallback branch `RK-stop` returns `Abstain` when no declared restriction can meet all the conditions or when no rule settles the choice.

Suppose the same family’s exploration policy also limits this task to a budgeted probe. A sandbox restricts **where** the method runs. A probe limit restricts **what** can run and at what cost. If the family declares a `probe-only` branch with an enforced sandbox condition and both sets of guards hold, that branch can express the joint restriction. If the only declared `Degrade` branches allow unrestricted work in the sandbox or a probe outside it, neither branch respects both restrictions. Return `Abstain` through `RK-stop` for that use. The set of modes stays the same.
- `Symplectic`: requires `Hamiltonian=true`; its declared branch for the live `unknown` returns `Abstain`, without reporting a false Hamiltonian judgement.



> Rackauckas and Nie (2017) describe **DifferentialEquations.jl** as a common problem-and-solve interface for different differential-equation methods. That interface illustrates how task description can remain stable while solver choice varies. The C.23 admission conditions above are FPF's conditions. ([Journal of Open Research Software][17])

**Planning/scheduling (MIP task).**

*S2 excerpt.* `DataShape=MIP; NoiseModel=deterministic; Objective={↓cost@ratio, ↑service_level@ordinal}; Size≈10^5 vars; convex_relaxation=available`.

*Families.* `MILP (branch‑and‑bound)`, `Constraint‑Programming`, `Heuristic meta‑search`.

*Rules.*

- `MILP`: **Eligibility** requires `convex_relaxation=available`. The cited benchmark establishes the performance condition on the task types covered by this family row. With the remaining stipulated R1 conditions met, the result is `Admit`.
- `Constraint‑Programming`: independent evaluators reproduced the stated result, and the ordinal `service_level≥B` Acceptance predicate is met. Baseline parity is an additional CAL condition, not a missing R0 minimum in this example. Its declared failure behavior permits `Degrade(scope-narrow)` while parity is unresolved, provided the narrowed use passes the applicable checks in R2. If that parity basis were required by R0, the result would be `Abstain`.
- `Heuristic meta‑search`: the available demonstrations explain how to search. There is no evidence yet of a run on the intended tasks. Here the AcceptanceClause requires such a run for ordinary use. R0 does not. The clause and family policy decide between a permitted `Degrade(sandbox)` branch and `Abstain` for the proposed use.

*Using these results.* Hand the dispatcher the admission decision and permitted conditions for each family. `Degrade(sandbox)` establishes eligibility under the stated trial conditions. Establish the authorization and resources the trial needs before committing to run it. To report that the trial occurred, use evidence of its actual performance. Before selecting it for ordinary work, establish its eligibility for that use. A shortlist can retain alternatives eligible for the same intended use. To claim that a member is non-dominated, compare performance on cost and service under the stated order and common conditions (C.18:4.4). The admission results above provide no such comparison.

> Dunning, Huchette and Lubin (2017) describe **JuMP** as a modeling language that separates model expression from optimization-solver choice. This supplies a concrete software example of preserving a problem description while considering different solvers. ([SIAM Review][18])

**QD archive (policy search).**

*S2 excerpt.* `PortfolioMode=Archive; CharacteristicSpaceRef(d=2); ArchiveConfig(CVT, res=1k cells, K=1, DistanceDefRef.edition=v2, InsertionPolicyRef=dyn‑elite); EmitterPolicyRef=v3; DominanceRegime=ParetoOnly`.

*Rules.* After `Admit`, G.5 declares a `Shortlist` drawn from the QD archive, with exact members, ordering and basis under G.5:4.4b–4.4e. The archive remains its source. Illumination is reported separately; changes to `DistanceDef` or the emitter are editioned in SCR; dominance remains **ParetoOnly**.

**Open‑ended GeneratorFamily (POET‑class).**

*S2 excerpt.* `GeneratorIntent{GeneratorFamilyRef=GF‑01, EnvironmentValidityRegion=EVR‑A, TransferRulesRef=TR‑A, CoverageMetric=…}; PortfolioMode=Archive`.

*Rules.* After `Admit`, G.5 declares a `Shortlist` over eligible `{environment, method}` pairs with its source and selection basis. If TR‑A leaves transfer uncertain instead, R7 permits `Degrade(scope-narrow)` only where the policy allows it and the narrower use is feasible. Telemetry publishes the declared **coverage and regret** with their edition and policy basis. This use requires no QD search or illumination report. If a later receiving use needs **IlluminationSummary**, obtain its C.17:5.1 measurement basis and retain the governing policy id on improvements.

[17]: https://openresearchsoftware.metajnl.com/articles/10.5334/jors.151 "DifferentialEquations.jl – A Performant and Feature-Rich … "
[18]: https://mlubin.github.io/pdf/jump-sirev.pdf "JuMP: A Modeling Language for Mathematical Optimization"

### C.23:6 - Bias‑Annotation

Evidence established for one family, scope and use can leave suitability for another open. Distinguish an established failure to meet a criterion for production use from a lack of evidence about whether it is met. In either case, check separately what a declared, limited exploration can establish and whether its own rules and safeguards allow it.

### C.23:7 - Conformance Checklist (normative)

| ID           | Requirement                                                                                                                                                                                | Purpose                                       |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| **CC-C23.1** | Each established or reused finding on which a decision relies SHALL identify its claim, family and registry edition, evidence profile, scope, qualification window, intended use, A.10 sources and applicable freshness conditions. These can be cited directly or through an editioned `AdmissionEvidenceRef`. An early stop SHALL report missing or unevaluated grounds under §4.2.1. Cite a relation and loss note only when the admission claim relies on it. | Makes the actual grounds of the decision auditable. |
| **CC-C23.2** | Each `AdmissibilityLedger` row MUST identify the exact MethodFamilyId and registry edition, S2, rule edition, intended use, claim scope, qualification window, decisive branch, and decision result. It MUST retain the consulted policy editions, established or applicable reused Eligibility, CG-Spec, evidence-profile and Acceptance results, and Γ-fold contributors where used; required missing bases and unperformed judgements are reported under §4.2.1. The A.10 source basis and any G.6 path ids follow R5; relation and loss-policy ids appear only when relied on. | Keeps the premises of each actual branch reconstructable, including early refusal. |
| **CC‑C23.3** | The rule's **Degrade(mode)** values **SHALL** form a closed UTS-registered enumeration with twin labels. | Preserves branch meanings across consumers. |
| **CC‑C23.4** | **Unknowns** in live S2 fields **SHALL** map to `Degrade(mode)` (including `sandbox`) or `Abstain` with explicit **branch‑ids**; no `unknown→0/false` coercions.                                                          | Tri‑state discipline.                          |
| **CC-C23.5** | If a branch relies on an F.9 Bridge, kind relation, or plane relation, it MUST cite that exact obtaining relation, direction, what meaning is preserved and what is lost, receiving use, and applicable loss policy; loss assessment and any assurance penalty follow R4. A changed family, evidence profile, claim scope, qualification window, or use is not by itself a crossing. | Keeps relation, loss, assurance and admission claims separate. |
| **CC‑C23.6** | Admission thresholds **SHALL** be defined in **AcceptanceClauses** (G.4). | Keeps an observation or classification separate from the policy that uses it. |
| **CC‑C23.7** | A comparison **SHALL** use the comparison rule applicable to its evidence or external classification. Different evidence findings can be jointly relevant without a common order. | Preserves admissible comparisons. |
| **CC‑C23.8** | Publish to **UTS** with twin labels. Run **GateCrossing visibility checks** only for a cited crossing of a selected **E.18** transformation-flow structure. Require **CrossingBundle** attestation only when the named receiving use needs it; apply **E.18/F.9/F.17/E.17** under their respective current uses. Apply **LanePurity** and **Lexical SD** (**E.10**); use GateChecks/GateProfile (**A.21**) only when a named gate decision is current. | Publication & crossing visibility. |
| **CC‑C23.9** | Any classification consumed by a rule **SHALL** retain its value meanings, applicable scale and defining edition. | Permits valid reuse of a source-local class. |
| **CC‑C23.10** | **RSCR tests** cover negative/refusal paths (illegal CHR ops; CG‑Spec gate fail; Bridge missing when relied on; **Φ table/policy‑id missing** when that penalty policy is used; **Lexical SD violations (E.10)**); ensure **branch coverage** (Admit/Degrade/Abstain, unknown) and resolve the overlaps the task permits. | |
| **CC‑C23.11** | For an active QD use, **R0.QD MUST** pass: lawful **CharacteristicSpaceRef** (coordinates typed, dimension sufficient for the declared descriptor and comparison rules, planes declared where interpretation or the receiving contract requires them), **ArchiveConfig** (topology, resolution, K, `InsertionPolicyRef`, editioned `DistanceDef`) and **EmitterPolicyRef**. Evidence retention or set-valued selection alone does not activate this gate. | QD requirements apply to the actual QD use. |
| **CC‑C23.12** | **DominanceRegime** **SHALL** default to `ParetoOnly`; switching to `ParetoPlusIllumination` **MUST** be authorised by **CAL** and cited by id in SCR.                                    | Prevents implicit scalarisation.              |
| **CC‑C23.13** | Resolve `PortfolioMode` through G.5 `CC-G5.23`. An archive remains a source; G.5 outcomes follow G.5:4.4b–4.4e after the applicable admission result. When illumination telemetry is used, it remains report-only unless CAL authorises its dominance contribution. | Separates retention, QD construction and selector outcome. |
| **CC‑C23.14** | If `GeneratorIntent` is present, **R7 MUST** verify **EnvironmentValidityRegion** and **TransferRulesRef**. G.5 declares its outcome over **{environment, method}** pairs under G.5:4.4b–4.4e; coverage and regret remain report-only unless their governing policy promotes them under R6. | OEE legality and telemetry. |
| **CC‑C23.15** | For the active QD or generator branch, illumination increases or search-archive changes retain the current definitions, actual edition increments and applicable policy ids under R8. Ordinary evidence retention does not activate QD telemetry fields. | Reproducibility and refresh of the actual use. |

### C.23:8 - Consequences

* **Explainable admission.** A selector can trace *Admit/Degrade/Abstain* to the rule and the grounds actually used, including a missing prerequisite that stopped evaluation. The report distinguishes a permitted unknown, an unevaluated claim and an established failure (§4.2.1). Selector reports are SCR‑linked.
* **Run‑safe pluralism.** Multiple families can co‑exist with **policy‑governed** exploration (E/E‑LOG) and evidence requirements specific to each use.
* **Cross-Tradition reuse.** The account identifies the obtaining relation, its limitations, and any justified assurance penalty under R4.

### C.23:9 - Rationale

For a named admission-assurance claim, B.3 requires each of **F**, **G**, and **R** that the use consumes to have a declared bearer, meaning, and scale. Claim scope and selected USM slices remain explicit; **WLNK** and **Φ(CL)** are used only under an applicable, calibrated aggregation or loss rule. Numeric readings keep their scales, and reported classifications keep the comparison rule of their source.

Separately, locally declared **DesignRunTag** values retain their temporal predicates and C.27 adequacy conditions; cite a **GateCrossing** only when the selected E.18 transformation-flow structure contains it.

### C.23:10 - Relations

**Builds on:** **G.5** (selector consumes these rules), **G.4** (Acceptance & EvidenceProfiles), **C.22** (S2 typing), **C.18 NQD‑CAL**, **C.19 E/E‑LOG**, **B.3** (named assurance claims and declared aggregation, including WLNK only when applicable), **A.10** (evidence basis) and **E.10** (naming). **G.6** supplies EvidenceGraph paths when used; **E.18** applies when a selected structural crossing is current.

**Publishes to:** **UTS** (rule ids and any separately published admission evidence), **SCR/RSCR** (branch coverage; parity hooks).

**Constrains:** **G.8** (package the rules and evidence used), **G.9** (justify the chosen baselines), **G.11** (refresh affected claims when their sources or applicability change), **G.5** (Open‑Ended Family mode for GeneratorFamily).

**Outcome.** For a registered method family and a particular task, the selector can report which use it admits, restricts or declines and why. The SoS-LOG branch uses the applicable CG-Spec conditions, CHR guards and CAL acceptance clauses. Its record identifies the evidence and any restriction, including a permitted `Degrade` mode.

### C.23:End
