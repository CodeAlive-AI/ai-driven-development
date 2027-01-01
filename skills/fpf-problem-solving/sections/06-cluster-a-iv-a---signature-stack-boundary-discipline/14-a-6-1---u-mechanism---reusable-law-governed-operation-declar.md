## A.6.1 - U.Mechanism - Reusable Law-Governed Operation Declaration

> **Status:** Stable

**Pattern kind.** Ontic declaration pattern.

**Builds on.** A.6.0 for signature identity and content, C.2.1 for episteme identity, and A.2.6 for claim scope.


### A.6.1:1 - Problem frame

When different applications rely on one family of operations, declare the typed argument and result positions, the laws the operations preserve and the conditions under which each is admitted. Physical modeling, clinical calculation, selection and normalization can each require a declaration of this kind.

Use this pattern when the working question is:

> What operation family is being declared, which laws govern it, and under which claim scope, time and mechanism conditions may its operations be used, including a selected `CHR:ReferencePlane` when that distinction is current?

**Primary governed object.** One claim-bearing episteme being identified as `U.Mechanism`. Inside that episteme's C.2.1 identity, its `EntityOfConcernRef` identifies the declared operation family. `U.Mechanism` is a dependent durable U-kind governed through the `U.Signature` identity and content settlement; it adds operation and admission semantics to the reusable declaration.

The episteme and the declared operation family remain distinct: the episteme carries the declaration, while `EntityOfConcernRef` identifies the family.

**Primary working reader and concern.** When reusing or comparing an operation declaration, identify what the declaration itself fixes. The method that uses it, the entity that realizes it, the work that evaluates it and a publication that presents it each support different claims.

To find a common operation, trace what each caller can supply. Work back from each caller’s next step to a response or effect that would enable it. For uses that must share a response or cannot be distinguished in time, seek a response that serves them all. If none works, could callers supply a distinguishing input or select separate operations in time (§4.8)? Vary the proposed response or effect, including refusal where possible. Where a use would fail, trace the failure to the condition that use requires. Compare the proposal with the declaration if one exists (§§4.2, 4.6). Name the declared operation family, its `SubjectKind`, and its family-level `RangedValueKind`, then state its `OperationAlgebra`, `LawSet`, `AdmissibilityConditions`, and Applicability. Add a family-level `ResultKind` only when one distinct result kind is current.

For each reused operation, point to the argument or result meaning that carries the `SubjectKind`, `RangedValueKind`, or `ResultKind` meaning, then declare every additional argument and result meaning and ValueKind. Also state the operation's `ApplicationPredicate`, `ApplicationExtentRule`, and `ApplicationIdentityRule`. `ApplicationExtentRule` maps the facts at one independently grounded application locus to the semantically relevant boundary or interval over which that operation's predicate obtains; it is not the signature-level `ExtentRule` that determines kind membership at a selected context slice.

Open an actual operation-application binding only when one application has been independently identified and a downstream claim says which value that application used or returned.

Test the removal of a provider’s term or law under the chosen interpretation [and any proposed removals together](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6045---declare-dependencies). Add a dependency manifest only where interpretation or law replay depends on the named contribution. Shared wording or a background citation alone establishes no dependency.

What goes wrong if this pattern is missed: implementation behavior, method instructions, evaluation outcomes, and publication metadata enter the declaration as if they were operation laws. A later user cannot tell whether the declaration changed, one realization failed, or only the evidence became stale.

What this buys: the declaration can remain stable while methods, realizers, evaluations, descriptions, and publications evolve under their own patterns.

Do not use this pattern merely because prose contains words such as mechanism, algorithm, process, or workflow. Recover the current object first. Use A.3.1 when the current object is a semantic way of doing, A.15.1 when it is performed work, and the direct system or episteme pattern when it is a physical assembly or a model description.

### A.6.1:2 - Problem

FPF needs reusable operation declarations for scope, normalization, selection, comparison, physical modeling, and other domains. Without a common definition of this kind of declaration:

1. an operation name does not reveal its typed arguments or result;
2. declared laws are mixed with admission predicates and evaluation outcomes;
3. applicability is hidden behind an unexplained context label;
4. a realization is confused with the declaration it realizes;
5. mathematical notation or imperative prose is overread as an executable sequence;
6. descriptions, publications, methods, and dated work acquire mechanism identity by proximity.

Make the distinctions below explicit as the receiving use requires.

### A.6.1:3 - Forces

| Force | Tension |
|---|---|
| Reuse and semantic locality | Reusers need stable operation meaning, while every use has an effective `ReferenceScheme` and bounded Applicability. |
| Law and admission | Laws state reusable regularities; admission predicates decide whether one proposed operation use is admissible. |
| Declaration and realization | A declaration can have several realizers; changing one realizer does not by itself change declaration identity. |
| Light use and typed reuse | One readable operation sentence is often enough, while repeated use may need argument and result declarations; a receiving claim about one use may additionally need a particular application and its bindings. |
| Domain breadth and kind precision | The same form serves physical engineering, medicine, learning, and software without treating code or documents as the default object. |
| Mathematical precision and ontology | Algebraic notation can expose preservation claims, but a mathematical lens does not decide the FPF kind by form. |
| Recall and conditional structure | A short mantra helps a reader remember the distinctions; use A.22.CGUS when available continuations and their conditions need clarification. |

### A.6.1:4 - Solution

Use `U.Mechanism` as the dependent durable U-kind for a reusable law-governed operation declaration episteme. Identify it through C.2.1. Put operation vocabulary, typed argument and result declarations, application rules, laws, admission conditions, and applicability in its content.

Keep each actual application and binding, realizing entity and realization occurrence, method, Work, evaluation, evidence, description, representation, and publication as its own object or relation. Section 4.7 handles each question under the pattern that can identify it.

**Local mechanism mantra.** *Name the operation family and subject. Declare arguments, results, application rules, laws, admission conditions, and applicability. Bind actual values only in one independently identified application. State a realization relation only when a named realizer provides the operations, enforces admission and preserves the laws in scope. Keep method, work, evidence, description, and publication separate.*

This mantra is Plain recall wording. Its imperatives summarize the distinctions; any prescribed order of performed work belongs to the direct method-description or work-plan pattern.

When a receiving question concerns available continuations and their conditions, use A.22.CGUS's ordinary branch. Continue to formal qualification only when a named later use needs structure identity or replayable results; then identify the A.22 structure, its local loci and at least two potential continuations under the selected relations and constraints. A post-qualification presentation may show one traversal as a separate `DemonstrativeUnfoldingSlice@Context`.

#### A.6.1:4.1 - Admit and identify U.Mechanism

`U.Mechanism` is a dependent durable U-kind governed through `U.Signature` and therefore through `U.Episteme`. To compare identities, resolve `EntityOfConcernRef` and compare the subjects it designates. Two differently written references can identify the same operation family. The three terms below stand for the interpreted content, that subject and the effective interpretation rules.

```text
<content, EntityOfConcernRef, effectiveReferenceScheme>
```

The dependence reuses the `U.Signature` identity settlement and subject pattern. It is not parthood and does not make `U.Mechanism` a root beside `U.Episteme`.

Use this early object-and-relation guide:

| Current object | Reading |
|---|---|
| `U.Mechanism` | The reusable declaration episteme governed here. |
| declared operation family | The subject identified by `EntityOfConcernRef`; its direct kind is preserved. |
| realizing entity | The entity claimed to realize the declaration; it keeps its own direct kind. |
| mechanism-realization relation | The direct relation between the mechanism episteme and a realizing entity under stated scope and time. |
| mechanism description | A C.2.1 episteme about the `U.Mechanism` episteme when such meta-description is needed. |
| mechanism publication | An E.24.PUB use that presents the episteme without changing its identity. |

A part that performs an operation retains its own kind. [Which description could several evaluations reuse?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6157---recognition-evaluation-pump-37)

#### A.6.1:4.2 - State mechanism content

The following is a conceptual content outline, not a mandatory record or publication layout.

```text
U.Mechanism content:
  EntityOfConcernRef
  effectiveReferenceScheme
  SubjectKind
  RangedValueKind
  ResultKind?
  SliceSet?
  ExtentRule?
  OperationAlgebra:
    OperationDeclaration*:
      operationDesignator
      ArgumentDeclaration*:
        argumentDesignator
        argumentMeaning
        ValueKind
        bindingDesignationRule
        bindingPredicate
        cardinality?
      ResultDeclaration*:
        resultDesignator
        resultMeaning
        ValueKind
        bindingDesignationRule
        bindingPredicate
        cardinality?
      ApplicationPredicate
      ApplicationIdentityRule
      ApplicationExtentRule
  LawSet
  AdmissibilityConditions
  Applicability
  SignatureManifest?
```

The content components have distinct jobs:

| Content component | Meaning and use |
|---|---|
| `EntityOfConcernRef` | Identifies the declared operation family. |
| effective `ReferenceScheme` | The operative rule collection, a C.2.1:4.1.2 `EpistemeInterpretationScheme` value, interprets this declaration's content. Its rules, domains and semantic dependencies must cover that content; a changed collection changes episteme identity. |
| `SubjectKind`, `RangedValueKind`, and optional `ResultKind` | Name the declared subject and value range, plus a distinct result kind when current. |
| optional `SliceSet` and `ExtentRule` | Use only when membership of the same `SubjectKind` can differ across selected `U.ContextSlice` values. `SliceSet` names those slices; `ExtentRule` determines `Extension(SubjectKind, slice)` by stating the membership rule. Time intervals, measurement series, application extents, value/result ranges and changing datasets retain their own meanings. A mathematical set representation uses its representation pattern; C.29 applies only for a mathematical-lens use. |
| `OperationAlgebra` | Contains one `OperationDeclaration` for every reused operation. Each argument and result declaration gives a declaration-local designator, semantic meaning, ValueKind, binding designation rule, binding predicate, and any semantic cardinality. The application predicate says what applying that operation means; the extent and identity rules distinguish its applications. |
| `LawSet` | States equations, invariants, closure conditions, and other reusable regularities of the declared operations. |
| `AdmissibilityConditions` | States predicates that decide whether one proposed operation application is admitted under current values and conditions. |
| Applicability | Delimits declaration use by `U.ClaimScope`, selected time value, selected `CHR:ReferencePlane` when current, and mechanism-specific conditions. Cite `GammaTimePolicy` only when the temporal selection rule matters. When the selected `CHR:ReferencePlane` value is `world`, `WorldRegime in {prep, live}` may distinguish preparation from live use. |
| `SignatureManifest` | Names imported and provided declaration content when interpretation or law replay depends on it, under A.6.0. It is distinct from a publication manifest. |

Choose the three headline fields before listing operation positions. In plain terms: name the common kind of thing this operation family is about in `SubjectKind`, and name the common value domain over which the family ranges in `RangedValueKind`. Add `ResultKind` only when one distinct family-level result kind is current.

For every operation, point to the argument or result meaning that realizes each current family-level declaration; extra arguments and results keep their own ValueKinds. A collection or reference wrapper likewise keeps its own ValueKind and must state how it refers to or contains the family-level kind.

If the operations do not share one truthful subject-and-range pair, do not hide that fact in a union, `Any`, or an input or output list: split the declaration or stop. If several result kinds are only operation-local, omit the singular family-level `ResultKind` and keep them in their `ResultDeclaration`s.

`OperationDeclaration`, `ArgumentDeclaration`, and `ResultDeclaration` name parts of the declaration content. A `bindingDesignationRule` says whether a binding carries the value itself or one governed reference that resolves to it; a stored token or compatible reference does not establish a binding. An operation index may be derived from the operation designators for retrieval, but it is not another semantic content group.

A.6.5 SlotSpecs declare participant meanings only inside a `RelationSignature` for an already governed direct relation kind. A.6.1 argument and result declarations govern the named values of an operation application. Mathematical operand order remains representation-local. Use A.6.3.RT for a same-EntityOfConcern representation transition and C.29 only for a mathematical-lens use; state a correspondence when the representation must preserve the independently declared operation meanings.

Keep neighboring facts outside mechanism identity-bearing content. Cite an F.9 Bridge only when two `SchemeSenseCell` values are being related across semantic contexts and its predicate obtains. Cite an actual application binding only when the downstream claim asserts which value the application used or returned. Evaluation, subject participation, evidence use, and realization each require their own obtaining predicate.

**What does each call determine?** When laws constrain several values together, fix what is supplied, impose all the laws and find which assignments of values remain. For finite ranges, try the combinations allowed by the supplied values and discard each that breaks a law. In equations, substitute known values and try expressing one unknown in terms of the others and substituting that expression. Keep every admissible branch, including cases in which the step would be invalid. If a factor could be zero, treat that case before dividing by it. Check that some assignment exists. To claim that the laws determine a particular result, the result must be defined and the same in every such assignment. Other values may still vary. A rule that chooses among possible results needs its own grounds. The order of equations alone supplies no such rule. [What does a connection determine?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6151---physical-modeling-thermal-connector-operations)

When a bound depends on argument values, retain each bound with its conditions. For several operations check which values can arise together, including dependencies on earlier results. For additive costs sum the applicable bounds along each possible execution. A common allowance covering all those sums suffices for those costs. For a completion deadline, follow the work through to completion, including any waiting and other work that could delay it. To prove that less cannot suffice, establish attainable costs or costs approaching the limit. [How much comparison time should we allow?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6153---manufacturing-fixture-selection)

A new neighboring occurrence or binding does not change `U.Mechanism` identity unless it reveals changed semantic content.

A stable designator can refer to a mechanism episteme; file path, publication state, release label, and layout do not enter episteme identity merely because a tool stores them beside the content.

#### A.6.1:4.3 - State meaning and applicability without a generic context slot

Meaning and applicability answer different questions:

- the effective `ReferenceScheme` determines how the declaration content is interpreted;
- `U.ClaimScope` specifies the conditions under which the use claim applies. Identify the entities and relations the claim concerns separately. To use the claim in one case, test its `U.ContextSlice` for membership in that scope.
- the applicability interval states when that use is claimed;
- the selected `CHR:ReferencePlane` states the world, conceptual, or epistemic referent mode when that distinction is current;
- mechanism-specific conditions state assumptions that affect operation admission;
- optional `modelUseStructureRef : SelectedStructureReference` cites one selected `BoundedModelUseStructure` only when its relations delimit or change mechanism use.

Do not replace these values with one generic context field. Do not add `modelUseStructureRef` merely to preserve an old context column.

When one proposed receiving use spans different local senses, take these steps.

First, use F.9 only to test the `SchemeSenseCell` correspondence and identify an obtaining Bridge.

Second, state a separate current C.2.1 claim about whether that Bridge suits this use, in this direction, under this correspondence rule, and within this loss tolerance; give the claim affirmative or negative polarity.

Third, choose the reliance branch from the consequence of the proposed use:

- for ordinary reliance with no actual assurance claim, use A.10. Name the evidence-provenance relation, bounded use, window and reopen or stop condition; proceed only with `RelianceDisposition=pass`. State an unsupported stronger use only when F.19's independent-ground, plausible-reader and contribution tests require that guard;
- when an actual named assurance claim about this use is current, use B.3 and require its result for that same bounded assurance use. Whether a direct domain rule requires the assurance claim or it is otherwise current, identify it independently under B.3.

A.6.1 `AdmissibilityConditions` decide whether the proposed operation application is admitted. Its actual application and bindings remain under A.6.1, while dated Work remains under A.15.1; the Bridge, bounded-use claim, and reliance result retain only their own predicates and results.

Stop before reliance when the correspondence fails for the intended use or direction, or when the loss exceeds the tolerance. [Can the Bridge hold while this use fails?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6152---clinical-work-dose-adjustment-operations)

Stop also when the bounded-use claim is absent or negative, when A.10 does not return `RelianceDisposition=pass` for an ordinary bounded use, or, when an actual named assurance claim is current, when B.3 has no `AssuranceResult` for the same use with `disposition=supported-for-use`.

None of those outcomes makes the Bridge cease to obtain or makes an operation application admitted or actual.

A changed effective `ReferenceScheme` identifies another mechanism episteme through C.2.1. A changed selected `CHR:ReferencePlane` reopens the CHR assertion; a changed `BoundedModelUseStructure` requires A.1.1/A.22 assertions.

If the project also claims that a plane transition or model-use change relation occurred, name its admitted predicate and participants or stop that claim.

For any comparison or change relation claimed, name its source and target objects, the comparison or relation asserted, and which inputs, operations, conditions or conclusions have counterparts there. Identify the participants and relations on which the conclusion depends. Trace their counterparts and check which differences the other account can still express. Where inputs are available, follow one to the possible results in each account. Establish which conclusions carry over, in which direction and over what range. Any reliability claim, including its Formality and Guarantee, remains under its direct reliability relation.

Use A.19 and the applicable measurement and scale patterns for numeric comparison or aggregation. Identify the permitted operations and any order they require before use, make units compatible where the operation requires it, and identify the governing scalarization relation for a reduction to one score.

#### A.6.1:4.4 - Separate laws, admission, evaluation, and evidence

`LawSet` states regularities of the declared operations. `AdmissibilityConditions` decide whether one proposed application may proceed under current values and declared conditions. If a mechanism uses `admit`, `degrade`, or `abstain`, those are declared application dispositions with declared effects; they are not automatically the operation's result algebra.

**Does admission depend on what happened earlier?** Hold the proposed arguments fixed. Vary the preceding operations and their outcomes within the claimed scope. If the next call is admissible in one history and barred in another, put the decisive prior condition in the admission rule and state how the realizer can establish it in time. If a condition restricts the joint behavior of calls already admitted, state the law over those calls. When the participant who must act cannot tell which choice to make, [check the exchange among participants](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed).

A recognition-evaluation operation declares the finite result-value domain `true | false | unknown`. It returns `true` when its governed bound argument values determine that the candidate satisfies the selected world-side criterion, `false` when they determine that the candidate fails it, and `unknown` when missing evidence or an unavailable dependency prevents either determination. When deciding this by possible cases (§4.2), first establish that at least one fits. If none does, check the inputs and the declared treatment of inconsistent evidence. Agreement across an empty list establishes neither verdict. With cases left on both sides, the governed values determine neither satisfaction nor failure. The application may still be admitted and return `unknown`. Candidate status and any receiving-work disposition remain separately governed.

World-side satisfaction or failure follows the direct criterion and candidate facts whether or not the project can currently determine them. Measurements, evidence, and assurance may support or warrant claims about those facts or about the returned judgment.

If an evidence or interpretation-basis episteme is also a declared operation argument, its actual binding relates the application to that episteme as used under the declared argument meaning. Criterion satisfaction, evidence support or warrant, and candidate identity remain independently governed.

A separately materialized evaluation-result or classification-assertion episteme remains under C.2.1. Its claim content may state the returned value, while evidence and assurance relations govern support or warrant and G.11 governs edition currentness. For this three-valued operation, neither the separately materialized episteme nor its currentness is the returned value itself.

Thus a mechanism realization may obtain while current evidence is insufficient to rely on it, and an evaluation may return a value without changing mechanism identity.

#### A.6.1:4.5 - Bind one actual operation application

Use the readable direct forms first:

```text
During application P of declared operation O, value V is bound under argument declaration a.
Application P returns value R under result declaration r.
```

An application is an occurrence of the `ApplicationPredicate` declared for operation O. Use the declared identity and extent rules and the domain facts that delimit the application. Identify where it occurs, what starts it, what counts as its end if it terminates and how to distinguish another application, including one that overlaps it. [When does the evaluation end?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6157---recognition-evaluation-pump-37)

The phrase *operation application* admits no universal application relation kind or work record. A trace identifier may designate the occurrence, but storage convention alone supplies no identity rule.

If the declaration lacks the predicate, extent rule or identity rule needed at the receiving claim's granularity, leave that application claim unestablished and name the missing rule; a method name, plan row, log or nearby result cannot supply it by proximity.

An *operation-application binding* is an occurrence of one declaration-local binding predicate under that application. Its direct participants are the application occurrence and the bound entity or value. The mechanism episteme and the named argument or result declaration govern the predicate; they are not substituted for the actual value.

To investigate a binding, trace the value from the caller to the point where the operation could use it. Check for replacement, defaulting or reuse of a prior result. For a return, establish what left this application. If receipt matters or a display is your evidence, trace what reached the recipient and what could have intervened (§4.5.1). An argument binding obtains only when the value participates in P under the declared argument meaning, resolves under the binding designation rule, satisfies the declared ValueKind and cardinality, and lies within P's governed extent.

A result binding obtains only when P returns that value under the declared result meaning; type compatibility, a planned filling, a method-description field, a stored reference, or a matching token establishes neither binding.

One binding occurrence is identified by `<exactApplicationOccurrence, exactMechanismEpisteme, operationDesignator, argumentOrResultDesignator, exactBoundValue, maximalContinuousBindingExtent>`. The extent lies within the application extent; a result-binding extent cannot begin before that result is returned. Repeated applications remain distinct through their independently governed application identities, and the same value bound under two declaration-local meanings yields two distinct bindings. A declaration may state a different cardinality or binding-continuity rule only when that semantics is part of the operation declaration.

The controlled phrase *operation-application binding* names only this family of declaration-local binding occurrences. Public work-participant, input, output, result, evidence, and production relations remain with their direct patterns. A result binding relates the application to the value it returned. Production or entity-identity inception, a result episteme, and later reliance each require their own governing claims.

Treat a claim about dated Work separately from the application and its bindings. When that Work claim is current, recover each performer under A.13 and establish Work admission under A.15.1. Use F.6 through the same obtaining A.13 assignment only when this account or its receiving use needs precise assignment-bound attribution. Missing or failed F.6 alone leaves independently admitted Work intact; recheck an admission premise only when the same finding questions it.

Any additional enactment, participation, resource-use, continuity or Work-mereology claim needs its own obtaining predicate. For the claimed participation at the required granularity, distinguish a missing subject-relation or declaration-local binding rule, a known predicate failure and missing case facts.

##### A.6.1:4.5.1 - Did the selector consider the missing candidate?

Which candidates did the team need to consider? Find what was being compared and for what use. Establish which candidates belonged in that comparison from the task, any request and the rules in force at the time. For a question about submissions, recover the original proposals. Look for grounds independent of the shortlist. If the comparison covers every feasible candidate, try to construct one that the way candidates are found or generated could miss (C.40 §4.2). For a claim about submitted proposals, match the submissions to the candidates used for comparison. Trace a missing candidate through the admission tests to the inputs of the operation. Work back from the reported result as well. What did the operation return? Which part did the recipient get in time to choose? At which step did the candidate first disappear?

If the candidate reached the comparison, check whether the results justify its exclusion under the rule applied there. To explain a past rejection, establish what led to it at the time. A valid reason discovered later can justify a new decision. If the candidate never reached the comparison, check how the proposals were generated, filtered and passed on.

To find out whether an omission mattered, reconstruct the answer with and without the candidate under the original conditions, where the evidence allows. Compare what each calculation determines or leaves open for the decision. If the rule gives the same unique answer either way, that answer is independent of this omission under those conditions. Could both calculations give the reported answer? Then the answer alone cannot show whether the candidate was considered. For that question seek evidence of the inputs actually used (§5.3). Check the actual return before attributing the reported set to this invocation. Trace the origin of a reused result as well as the current application.

**Who made each choice?** The designer may have fixed the rule, a service may have applied it and another participant may have chosen among the returned options. At each choice, identify what the participant could still vary. If a service had already narrowed the list, who set that filter? Look for the instruction or setting in force and what that participant actually did with the result while the choice was open. When attributing a revision, recover the developer’s first proposal and what the developer had already received. Helping a developer locate the omission can change which discovery you can credit to that developer (C.39.QR §4.6).

#### A.6.1:4.6 - State realization as a direct relation

Use the readable direct form first:

```text
Entity E realizes U.Mechanism M for ClaimScope S during interval T.
```

The relation has these positions when typed reuse needs them:

| Relation position | Value kind | Meaning |
|---|---|---|
| declared mechanism | `U.Mechanism` | The declaration whose operations and laws are current. |
| realizing entity | `U.Entity` or a narrower direct kind | The entity claimed to realize the declaration; its direct kind remains unchanged. |
| realization scope | `U.ClaimScope` | Set of context slices for which the claim that this entity realizes this mechanism is made. |
| derived realization extent | temporal interval | The maximal continuous interval over which the realization predicate obtains; this is an identity contribution, not a writable participant. |

Within the stated scope and interval the realizing entity must provide the declared operations, enforce the admission rule on proposed uses and preserve the laws on admitted uses. Together these conditions establish realization. Check also the proposals the rule excludes. A correct result on every admissible input can conceal an invalid admission.

**What can a test distinguish?** Start from [the behavior expected in use](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Take the admission rule and the declared effects in turn. Trace what each depends on, including earlier calls (§4.4). Vary arguments or histories within scope, together if necessary. Look for a pair of cases the declaration treats differently. Also try a change that should leave the effect unchanged. Use whichever comparisons the declaration admits. Compare what the proposed realizer permits and produces with what the declaration allows. Where the realizer’s rules and operating conditions determine the answer, derive it. For a question about actual behavior, use adequate records first. Test a remaining difference when observing it could change the finding. One counterexample within scope can refute realization. Passing the selected tests warrants a general conclusion only with grounds covering the remaining uses.

If an operation temporarily changes which actions are possible, follow what happens within its scope and what resumes outside it. Which actions or resources must cease to be available on exit? Which earlier choices must survive? Check early exits and work passed on for later execution. When a returned value can cause further work, establish which conditions apply when that work actually runs. [What could a deferred comparison change?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6153---manufacturing-fixture-selection)

A refined mechanism declaration may narrow Applicability or strengthen laws or admission conditions only with the preserved and changed semantic content stated explicitly. The realizing entity realizes the mechanism episteme named in the relation. Any refinement or edition relation is a separate claim under its direct predicate.

If a claimed realization relaxes a declared law, bypasses an admission condition, or relies on undeclared operation meanings, return to the realization predicate. State that the relation does not obtain when that predicate is known false; leave the claim unresolved when required meanings or case facts are unavailable.

The non-derived participants are the declared mechanism, realizing entity, and realization scope. When a later use needs one occurrence distinguished from another, its direct identity is `<declaredMechanism, realizingEntity, realizationScope, maximalContinuousRealizationInterval>`. The interval is derived as the maximal continuous interval over which the realization predicate obtains. When realization ceases and later resumes, there are two occurrences. A new evaluation window leaves their boundaries unchanged. A gap in the evidence can leave the number of occurrences open.

Ordinary use stops at the readable sentence. If another claim must refer to or compare one realization occurrence, the direct relation pattern and A.6.REL govern explicit occurrence identity. Evidence, evaluation, application, and binding occurrences remain supporting or use-side neighbors rather than realization participants.

#### A.6.1:4.7 - Keep mechanism, application, method, work, and description questions separate

One project concern can need several linked values. Recover each by its working question:

| Working question | Governing object and pattern |
|---|---|
| What reusable operation declaration is current? | `U.Mechanism` under A.6.1. |
| What operation application and actual argument or result values are current? | The declaration-local application and operation-application binding occurrences under A.6.1. |
| What semantic way of doing is selected? | `U.Method` under A.3.1. |
| What episteme describes that method? | `U.MethodDescription` under A.3.2. |
| What work is intended? | `U.WorkPlan` under A.15.2. |
| What dated work occurred? | One Work occurrence admitted under `U.Work` by A.15.1. |
| What entity realizes the mechanism? | The entity's direct kind plus the mechanism-realization relation in A.6.1. |
| What supports a claim about admission, application, result, or realization? | Domain-local evaluation, measurement, evidence, assurance, and currentness relations under their direct patterns. |
| How is the mechanism represented or published? | A.6.3, A.6.3.RT, and E.24.PUB. |

A MethodDescription may cite a mechanism without selecting a Method. For a selection, check the actual result binding under the declared rule. An operation taking or returning a `U.Method` must respect its declared argument or result meaning. In A.19.SelectorMechanism §4.1 a completed `Select` returns a **set** in `SelectionSlot`. On abstention there is no such binding. Check for a single member before reporting a sole choice. To tell which Method anyone used, follow the choice into the work. A direct constraint relation can separately constrain the Method.

**Who narrowed the choice?** Work back from the options the performer could see and use in time. Compare them with what the operation returned, what it received and what the job required it to consider. At each difference, recover who applied which rule or what prevented delivery. Under a fixed strict partial order, removing a dominated option leaves the Pareto front of a finite list unchanged. Anything it dominated is also dominated by an option that dominates it. Would that exclusion still hold if the alternative that displaced it became unavailable? [Recover the grounds for the earlier exclusions](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18441---which-exclusions-survive-a-change-of-candidates) before recalculating the front. Check which options actually entered each comparison. The performer may have reused a previous result.

Planned assignment and actual `enactsMethod` remain separate claims. For a dated Work that uses the application, apply the A.13/A.15.1 conditions and conditional same-assignment F.6 in §4.5. Add resource use, affected referents, continuity and consequences only when asserted and independently established.

#### A.6.1:4.8 - State comparison claims among mechanism declarations

State a mechanism-declaration comparison only when its predicate is defined and the case facts satisfy it. To propose a correspondence, take the same job to both declarations. Match what the callers supply and what they need back, following wrappers and references to what they designate. Try a call close to an admission limit and a repetition of that call. Where do the permitted inputs, the possible returns or the number of applications differ? Test the proposed mapping over the scope of the claim. A relation label alone admits neither a relation kind nor an occurrence.

| Current comparison claim | Preservation test |
|---|---|
| refinement | Preserves the inherited operation, argument, result, application, and binding meanings selected by the claim; states every narrowed Applicability or strengthened law or admission condition; and makes no substitution claim outside the retained applicability. |
| conservative extension | Adds operation declarations or declared optional arguments or results while preserving the meanings, application predicates, identity and extent rules, laws, and admitted uses of inherited operations. |
| equivalence | Supplies an explicit mapping that preserves and reflects the selected operation declarations, argument and result meanings, binding meanings, application predicates, identity and extent rules, and law and admission structure. |

These rows test declaration content; they do not admit a relation kind or occurrence.

If the declarations serve as models of possible applications, a strengthened condition can leave no admissible application at all. For model refinement, establish a feasible application of the later declaration and why each application it admits satisfies the earlier assertions under the selected interpretation. Which answer to the practitioner's question does the changed condition exclude? It may exclude a binding while leaving all answers to that question available. The distinction matters when deciding what the declared mechanism can still be used for. See B.5.MR:4.2.

**Can a client still get the required result?** Start from the jobs the replacement must serve. Which inputs can the client still choose and supply in time? For each, apply the revised admission conditions and follow the possible returns through the receiving work. Include abstention or no reply by the deadline where possible. Another input might recover a lost result, yet require a fact the client will learn only after making the request.

When the job requires an admitted request followed by one choice, group situations by what the client can tell before the request. Try one input per group, available and admitted throughout it. At the next decision, group the histories possible under that assignment again by what the client can tell then, including any reply. The client may have lost earlier information. [Find one way to continue successfully in each new group](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions). If any group has none, reconsider the initial inputs together. A different request can change both the reply and what the client can do next. For finite lists, try the possible assignments of inputs to groups. This covers every rule using only the information available at the first choice. A successful assignment and its continuations give the client a rule for both choices. If the job allows a request to be refused and a refusal can help the client, include the requests allowed to elicit it and test what the client could do with each possible reply or silence. [What could the machinist still ask for?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6153---manufacturing-fixture-selection)

A separate promise to honour every earlier call requires checking each call as made ([A.6 §4.7](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change)). Finding another way to get the result can support a change of service even when an earlier call would fail.

If the corpus already admits the comparison relation, use its direct pattern. If one case-specific comparison claim is enough, use A.6.RCD disposition 2 only after its claim subject, constructor, endpoint facts, and preservation facts are recoverable; otherwise preserve the applicable A.6.RCD result, distinguishing missing case information from a missing governor or derivation substrate and from a factually unsupported claim.

When the same predicate must be reused across cases, apply A.6.RCD's reusable predicate-definition branch.

If a downstream use instead needs comparison occurrences with their own identity and no relation kind has been admitted, return `missing-governor[mechanism-comparison-occurrence]`; a label such as *refinement* or the adjective *direct* does not fill that gap.

In every branch, identify the endpoint mechanism epistemes, their effective `ReferenceScheme` values, claim scope, comparison predicate, and preserved and changed semantic content. Changed C.2.1 identity discriminators identify another episteme. If historical continuation matters to the comparison or receiving use, test the separate `EpistemeEditionRelation(earlierMechanismEpisteme, laterMechanismEpisteme)` under C.2.1. The two endpoint epistemes remain distinct participants; refinement, extension, equivalence, a shared name, or a later date establishes neither that relation nor one continuing episteme.

A change to the declaration raises two independent questions. What can the new declaration still provide under the comparison above? Does it continue the earlier declaration under [§4.11](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a61411---change-the-object-that-changed)?

Check each new application or realization against the declaration actually claimed. Earlier evaluations help where their conditions and tested predicates still hold.

A replacement may serve the intended use even when historical continuity fails. [Compare both decisions](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6153---manufacturing-fixture-selection).

`transport` is not a generic A.6.1 mechanism relation. If the current question is cross-context `SchemeSenseCell` correspondence, identify the two F.17 cells, test the direct F.9 predicate, and cite a Bridge only when it obtains; infer neither mechanism identity nor equivalence from it. A changed effective reference scheme identifies another episteme; changed `CHR:ReferencePlane` or model-use organization requires its subject pattern. Compare mechanism content only after those endpoints and relations have been recovered.

When a quotient, product, categorical morphism or similar construction serves as a mathematical lens, use C.29. Trace a change in the input through the construction. For a quotient, take inputs represented by the same class. To assign one output class to an input class where the operation must always work, establish that every input admits the operation, that a result is assured and that all possible results lie in that output class. If rejection or silence is allowed, account for it too (§4.8). Check separately whether the caller needs the particular result returned. A formal construction or notation in its own subject domain retains that domain's rules; its mere presence does not establish a lens use, application, binding, realization occurrence or mechanism kind.

#### A.6.1:4.9 - Keep description, representation, and publication separate

`U.Mechanism` is already an episteme. A second episteme that explains, summarizes, or compares it is a C.2.1 meta-description whose `EntityOfConcernRef` identifies the mechanism episteme. A diagram, equation set, program, or table is a representation governed by A.6.3 and A.6.3.RT when representation transition matters.

An E.24.PUB publication occurrence makes one selected episteme edition available for its declared audience and use. An independently identified physical or digital carrier bears the expression under `PublicationExpressionBearingRelation`. When that expression conforms to a selected reusable publication form, it also witnesses `PublicationFormBearingRelation`; the same expression must witness any form-mediated expression claim used with it to establish availability.

A grouping of several mechanism epistemes and realizations may be selected as a `U.Structure` or shown through a `U.View` when that structure or view is current.

#### A.6.1:4.10 - Use progressive explicitness

Choose the explicitness needed by the current question:

- A direct sentence names one operation and its condition clearly enough for present work.
- A `U.Signature` is identified when reusable vocabulary, laws, or applicability matter.
- A `U.Mechanism` is identified when reusable operation and admission semantics matter.
- One application and its argument or result bindings are identified only when a downstream claim asserts that the application occurred or that one value participated or was returned.
- A mechanism-realization relation occurrence is explicitly individuated only when another claim relies on that occurrence identity.

These conditions govern different objects. If the receiving question concerns available continuations and their conditions, use the ordinary branch of A.22.CGUS. Continue to formal qualification only when the receiving use needs structure identity or replayable results.

#### A.6.1:4.11 - Change the object that changed

When content, the `EntityOfConcern` designated by `EntityOfConcernRef` or the effective `ReferenceScheme` changes, C.2.1 identifies the resulting episteme. Judge its `U.Signature` and `U.Mechanism` membership from its own declaration content. A changed operation, argument or result declaration, application predicate, identity or extent rule, law, admission predicate, applicability claim or dependency changes episteme identity when its semantic content changes.

Call that later episteme an edition of an earlier mechanism only when the C.2.1 `EpistemeEditionRelation` obtains. G.11 may then follow the lineage, while a use of the later declaration must satisfy its own conditions. Without an established edition relation, assess the later declaration independently; leave historical continuation unresolved when the needed facts are missing. A shared label, refinement claim, later publication or changed filename alone supplies no continuity.

Treat a new application or binding, new realizer, failed evaluation, new evidence item, changed Work occurrence, returned value, or new publication as a change to that neighboring object and its affected relation. Reconsider the mechanism declaration only when the change overturns relied-on mechanism-content semantics.

Use E.20 when introducing a new mechanism declaration or changing the governing assignment of mechanism semantics. Use G.11 when the question is currentness, freshness, selection of a continuing later episteme, or decay of a relied-on declaration or cited source episteme.

### A.6.1:5 - Archetypal Grounding

#### A.6.1:5.1 - Physical modeling: thermal connector operations

A physical-modeling team repeatedly uses a thermal connector operation family. The mechanism episteme declares named temperature and heat-flow argument and result meanings with their ValueKinds, connection operations, equality and conservation laws, application identity and extent rules, and admission conditions for unit compatibility and steady-state conduction. Applicability names a `U.ClaimScope` over the modeled systems, the use interval, selected `CHR:ReferencePlane = conceptual` for these model-side connector claims, and the steady-state conduction condition; a component port is a modeled participant or locus, not a `CHR:ReferencePlane` value.

Take three ports at one ideal junction, with compatible units and positive flow into the junction. In the model the three temperatures must agree and the signed heat flows must sum to zero. With no other constraints and one temperature supplied, all three temperatures are determined. A flow of 12 W into the junction fixes the sum of the other two flows at −12 W. It leaves their split open. If the second flow is −5 W, the third must be −7 W. If the third is also fixed, at −8 W, no assignment fits. Return to the [result the operation has to supply](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6142---state-mechanism-content) before choosing a solver.

One equation-based model can realize that declaration for simulation use. Compare a second model against the same operations and junction laws even if its equations appear in another order or it uses another solver. The model remains distinct from the physical heater and pipe systems it represents. Solver Work, validation measurements and a connection diagram retain their own Work, measurement, evidence-use and representation relations.

For sizing at equilibrium, a steady heat balance can suffice. To predict how long warming will take, check whether the component descriptions include energy storage and whether initial conditions and inputs are available. Two bodies can have the same heat loss at the target temperature and store different amounts of energy on the way there. Which junction laws still apply during warm-up? An ideal junction with no storage may still satisfy both laws while the connected bodies store heat. Revise the steady-state restriction before using the declaration for that interval. What evidence would justify relying on the prediction? If that calls for a heating test on the assembly, compare the predicted and measured times under matching conditions.

#### A.6.1:5.2 - Clinical work: dose-adjustment operations

A clinical team declares a dose-adjustment mechanism over one common patient subject and one common dose-value domain. The headline fields and the heterogeneous operation positions connect as follows; every named ValueKind must already resolve under the effective reference scheme.

| Declaration locus | Filled value and connection |
|---|---|
| `SubjectKind` | `Patient`; required argument `patient` has `ValueKind = Patient` and identifies the patient for whom one calculation is proposed. |
| `RangedValueKind` | `DoseValue`; required argument `currentDose` has `ValueKind = DoseValue`, and the LawSet states the dose bounds and unit-preserving rules over that domain. |
| optional `ResultKind` | `DoseRange`; result `proposedDoseRange` has `ValueKind = DoseRange`. This field is present because the returned range is not one `DoseValue`. If the operation instead returned one `DoseValue`, omit the separate `ResultKind`; if several operations returned unrelated local kinds, keep those kinds in their own result declarations rather than forming a union. |
| other operation-local arguments | `drug : Drug`, `patientMass : MassValue`, and `renalFunction : RenalFunctionMeasure`; these ValueKinds constrain this operation but do not replace or widen the family-level subject and range. |

Admission conditions state which measurements and qualification intervals make one calculation admissible. Applicability names the patient-population `U.ClaimScope`, qualification interval, selected `CHR:ReferencePlane` (normally `world` for the patient-side use claim), and clinical conditions under which the declaration is used.

A claim-bearing clinical-protocol episteme is a `U.MethodDescription` only when it describes one admitted `U.Method` and satisfies A.3.2; its publication form and carrier remain separate.

One clinician's treatment occurrence is work only when the A.15.1 occurrence basis obtains. Laboratory measurement values may be bound as arguments of one admitted calculation application, while the measurement and evidence relations that warrant their use remain separate.

The dose-range result binding relates the application to the range it returned. A prescription and any materialized result episteme require their own governing claims.

Let `BridgeDoseTerms-7` be the obtaining F.9 Bridge between cells `WardDoseValueCell` and `ProtocolDoseValueCell` under its `BridgePredicateProfile`. The separate C.2.1 claim for reusing the protocol mechanism in the ward-to-protocol prescribing direction is negative because the use rule cannot meet the ward's zero tolerance for changing the dose unit or scale. That reuse stops before reliance ([§4.3](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6143---state-meaning-and-applicability-without-a-generic-context-slot)).

Practical payoff: protocol presentation, one treatment occurrence, and the declared calculation laws can change independently.

#### A.6.1:5.3 - Manufacturing: fixture selection

A machining team declares a fixture-selection mechanism. Its operations filter candidate fixtures, compare admissible loading envelopes, and return a non-dominated candidate set. Laws preserve units and the partial order over constraints. The admission predicate evaluates true only when current workpiece geometry, machine envelope, and measurement qualification interval are available.

The machinist's setup method and the dated setup work remain separate. A fixture is a system. A selector implementation may realize the mechanism for a stated scope and interval.

**Positive realization in plain terms.** `FixtureSelectorRuntime-12-E3` realizes mechanism episteme `FixtureSelectionMechanism-E3` for `Cell7FixtureSelection-Q3` during `[2026-07-01T08:00Z, 2026-07-19T14:32Z)`. During that interval the independently identified runtime provided `filterCandidates`, `compareLoadingEnvelopes`, and `returnNonDominatedSet`. It admitted exactly the proposals satisfying the declared entry rule, checking current workpiece geometry, machine envelope and measurement qualification. Its results preserved the declared unit and constraint-partial-order laws.

| Realization position or test | Filled value |
|---|---|
| declared mechanism | `FixtureSelectionMechanism-E3 : U.Mechanism`, the mechanism episteme containing those operations, laws, admission conditions, and Applicability |
| realizing entity | `FixtureSelectorRuntime-12-E3 : U.System`; the runtime keeps its system kind |
| realization scope | `Cell7FixtureSelection-Q3 : U.ClaimScope`, covering fixture selection for machining cell 7 including proposals with expired measurement qualifications |
| realization predicate | the runtime provides all three declared operations, enforces `GeometryCurrent`, `MachineEnvelopeCurrent`, and `MeasurementQualificationCurrent` before an application is admitted, and preserves `UnitPreservationLaw` and `ConstraintPartialOrderLaw` in returned candidate sets |
| derived extent | the maximal continuous interval `[2026-07-01T08:00Z, 2026-07-19T14:32Z)` over which those facts obtain |

If a later claim needs this positive realization occurrence, its identity is `<FixtureSelectionMechanism-E3, FixtureSelectorRuntime-12-E3, Cell7FixtureSelection-Q3, [2026-07-01T08:00Z, 2026-07-19T14:32Z)>`. The interval is derived, not a fourth writable participant.

**Runtime contrast.** `FixtureSelectorRuntime-12-FastPath-E4 : U.System` exposes the same three operation names but accepts a loading-envelope comparison when `MeasurementQualificationCurrent` is false. It therefore bypasses one declared admission condition and does not realize `FixtureSelectionMechanism-E3` for that scope, even if its returned candidate set happens to match E3 in one run.

A missing audit-log segment for E3 instead reopens evidence and warrant under A.10. Without demonstrated cessation or bypass, that gap does not make the world-side realization predicate false or split its occurrence, although the project may have to withhold its positive assertion until warrant recovers. If the runtime ceased to realize the mechanism and later resumed, the second interval would belong to a new realization occurrence.

**Did the team compare every proposed fixture?** Suppose the cell needs to accommodate several load cases. Among otherwise eligible fixtures, one dominates another if it accommodates every case the other does and at least one more. The team requests every nondominated fixture among three eligible proposals. X covers cases a, b and c. Y covers b, c and d. Z covers a and b. The service reports X and Y.

X dominates Z. The same return would follow if the service received only X and Y. To establish whether the team compared Z, check which fixtures entered each comparison. The filter could have removed Z from an initial list of three. If a previous comparison of X and Z was available for reuse, did this calculation use it? Distinguish using that result again from comparing the fixtures again. A failed call might even have left the previous result on display. [Check the input and return bindings](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a61451---did-the-selector-consider-the-missing-candidate).

Now suppose X becomes unavailable. Y and Z each cover a case the other cannot, so both belong on the revised front. Rerunning the calculation on the former result alone would lose Z. C.18 §4.4.1 shows which exclusions to reconsider. If the planning service displays only Y, the machinist can accept Y without ever seeing the choice between Y and Z. Who set that display rule? To learn who decided what to install, compare the instructions with what each participant saw and did.

**What if the selector defers comparison?** Suppose measurement qualification must hold when the selector compares loading envelopes. One selector checks qualification on submission, returns a request identifier and postpones comparison until the machinist asks for the result. Submit before expiry and ask after it, with no renewal. Proceeding on the original check fails [§4.6](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6146---state-realization-as-a-direct-relation). A selector that compares before expiry and later displays its answer meets this timing condition. Whether the result may still guide setup is a further question.

For n eligible fixtures, comparing every pair once takes n(n−1)/2 comparisons. Each fixture has n−1 partners and we counted each pair twice. At most two seconds per comparison means at most six seconds of sequential comparison for X, Y and Z, two for Y and Z. To promise completion before expiry allow for other work and waiting too. An unrestricted wait defeats the promise even for one pair ([§4.2](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6142---state-mechanism-content)).

**Which request can the machinist make?** A new service accepts one request naming two fixtures. At evaluation it omits unavailable ones and certifies all nondominated members of the remaining set. The machinist needs certification of the entire front for the three proposals and no other fixtures. Only X may be unavailable. Assume all other conditions for timely comparison hold. With X available only {X, Y} works. Without X only {Y, Z} works. No single pair works before the news arrives. If the machinist learns about X in time to submit and finish setup, choosing the pair then restores this use. The earlier three-fixture call remains unavailable ([§4.8](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6148---state-comparison-claims-among-mechanism-declarations)).

**Is this an edition?** Suppose the team changes `FixtureSelectionMechanism-R1` to allow only a pair. The revised declaration `FixtureSelectionMechanism-R2` is another episteme. Suppose the continuity rule permits this change while requiring the same operation family, constraint order and interpretation of loading envelopes. Recover the source use and revision work. If all the rule’s conditions hold, `EpistemeEditionRelation(FixtureSelectionMechanism-R1, FixtureSelectionMechanism-R2)` lets G.11 follow the lineage. Keep earlier evaluations tied to R1. Test proposals and realizations against R2 on its own terms.

An independent `FixtureSelectionMechanism-Alt1` that fails the continuity rule can still serve the machinist who knows about X in time. Check its own admission rule and certification conditions. For an unresolved history, leave continuity open ([§4.11](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a61411---change-the-object-that-changed)).

**Back to the declaration.** The team can replace the implementation while preserving the partial-order law. It can reject an implementation that bypasses admission even when the returned set looks right. Establishing coverage of the proposals in one run also requires the link from those proposals to the inputs used in that run.

#### A.6.1:5.4 - FPF scope and normalization declarations

A.2.6 scope operations and A.19 normalization operations may use the `U.Mechanism` declaration shape when their direct patterns need reusable operations, laws, admission conditions, and typed results. A.2.6 and A.19 retain their domain semantics. A.6.1 supplies the declaration and realization distinctions; it does not redefine scope or comparison.

Practical payoff: A.2.6 and A.19 remain the governing loci for scope and normalization meaning while reusing the mechanism declaration form.

#### A.6.1:5.5 - Publication operations

E.24.PUB may cite a mechanism declaration for operations that assemble, validate, and expose a publication package. The mechanism episteme declares those operations, laws, and admission conditions. The dated publication work, resulting publication use, information carrier, evidence, and currentness relations remain with their direct patterns.

Practical payoff: the declaration captures reusable publication-operation semantics while the released package and carrier retain their direct kinds.

#### A.6.1:5.6 - Reduced ordinary use

An engineer states, "this conversion is admitted only for values in the calibrated interval." No later claim reuses an operation family, compares declarations, identifies an actual application, or refers to a realization occurrence. The direct sentence and its governing characteristic and measurement patterns are enough. No mechanism episteme is opened.

#### A.6.1:5.7 - Recognition evaluation: Pump #37

An engineer calls Pump #37 a mechanism. The assembly is the candidate for recognition as a `U.System`. The reusable `U.Mechanism` declares the operation used for the evaluation. [What will a different evaluation use again?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6141---admit-and-identify-umechanism) Here one bounded act applies the selected A.1 holon-recognition criterion to Pump #37, returning `true`, `false` or `unknown`.

For this replay, resolving `HolonRecognitionMechanism-E1_Ref` under its effective reference scheme returns mechanism episteme `HolonRecognitionMechanism-E1`; neither label nor suffix establishes an edition relation. That episteme has `SubjectKind = U.Entity`, `RangedValueKind = RecognitionJudgmentValue`, no separate `ResultKind`, and operation `recognizeAdmittedHolonCandidate`.

`RecognitionJudgmentValue` is one local finite `U.Kind` under C.3, used here as the operation's `RangedValueKind`; its membership rule admits exactly `true`, `false`, and `unknown`. It is an operation-local kind, not a public U-kind or universal claim-status algebra. Candidate facts, evidence status, episteme-currentness values, and receiving-work dispositions use their direct kinds. The argument and result rows are A.6.1 declarations, not A.6.5 SlotSpecs.

For this mechanism episteme, the declaration-local designation, cardinality, and binding predicates are:

| Member | ValueKind and designation rule | Cardinality | Declaration-local binding predicate |
|---|---|---:|---|
| `candidate` | `U.Entity`; a `U.EntityRef` must resolve to the entity | exactly one | `recognitionCandidateBound(P, E)` holds only when application `P` evaluates `E` as its candidate |
| `admittedHolonKind` | one already identified C.3 `U.Kind` value for an admitted holon kind, carried by value; that holon kind's direct pattern supplies any kind-specific condition | exactly one | `recognitionKindBound(P, K)` holds only when `P` evaluates the candidate against admitted kind `K` |
| `recognitionCriterion` | `U.Episteme`; a `U.EpistemeRef` must resolve to the selected criterion-bearing episteme | exactly one | `recognitionCriterionBound(P, C)` holds only when `P` applies the claims in `C` as its recognition criterion |
| `criterionParameter[constructionFacts]` | `U.Episteme` (the ValueKind of this separately declared `criterionParameter` argument); a `U.EpistemeRef` resolves to the candidate-facts episteme used by the evaluation | exactly one | `recognitionParameterBound(P, constructionFacts, V)` holds only when `P` uses `V` under that meaning |
| `criterionParameter[reidentificationRule]` | `U.Episteme` (the ValueKind of this separately declared `criterionParameter` argument); a `U.EpistemeRef` resolves to the reidentification-rule episteme used by the evaluation | exactly one | `recognitionParameterBound(P, reidentificationRule, V)` holds only when `P` uses `V` under that meaning |
| `interpretationBasis` | `U.Episteme`; a `U.EpistemeRef` must resolve to the selected basis episteme | exactly one | `recognitionBasisBound(P, B)` holds only when `P` uses `B` as its interpretation basis |
| `recognitionJudgment` | `RecognitionJudgmentValue`, carried by value | exactly one | `recognitionJudgmentReturned(P, J)` holds only when `P` returns `J` under this result meaning |

These predicate names are local to `HolonRecognitionMechanism-E1`; they do not admit public binding relation kinds. `Pump_37_Ref` can be type-correct without a binding: the candidate predicate is current only when the application uses its resolved referent under the `candidate` meaning. The same rule applies to each argument, and a result predicate is current only after the application returns that value.

For this mechanism episteme, `ApplicationPredicate(P)` holds only when bounded evaluation act `P` fixes exactly one value for every required argument above, applies `recognizeAdmittedHolonCandidate` from `HolonRecognitionMechanism-E1`, and returns exactly one `RecognitionJudgmentValue`. Its `ApplicationExtentRule` sets the maximal extent from the moment all required argument bindings are fixed and evaluation begins through the terminal judgment return.

Its `ApplicationIdentityRule` reidentifies one application by `<HolonRecognitionMechanism-E1, recognizeAdmittedHolonCandidate, independently grounded evaluation-act locus, maximal application extent>`. A later invocation is another application even with the same bound values. A trace token or reused work label can designate an act but cannot merge the two.

For the worked case, `Pump37RecognitionApplication-2026-07-21T100000Z` designates the evaluation act that began at 10:00:00 and returned at 10:00:04. It used `Pump_37_Ref -> Pump_37 : U.Entity`, admitted kind `U.System`, `A1-Holons-Criterion-E1_Ref`, `Pump37-Construction-Facts-E1_Ref`, `Pump37-Reidentification-Rule-E1_Ref`, and `Pump37-Interpretation-Basis-E1_Ref`. The six argument-binding predicates have maximal continuous extents from 10:00:00 through the terminal return.

Suppose the criterion here requires a particular fastening for the claimed assembly, with no other way to meet that condition. Unlike the full account in A.1 §5.1, the inputs to this evaluation establish the other conditions for recognising the assembly but leave both a qualifying and a disqualifying fastening possible. The bound values therefore determined neither satisfaction nor failure. The act returned `unknown`; the extent of `recognitionJudgmentReturned(Pump37RecognitionApplication-2026-07-21T100000Z, unknown)` is the terminal return event at 10:00:04 and does not begin earlier.

The evaluation record establishes that the application returned `unknown` at 10:00:04. To settle Pump #37’s classification for the required time, recover the fastening facts at that time and apply the recognition criterion. A work-admission decision can then use that result under its own rule.

If the project also claims dated classification Work, recover each performer under A.13 and establish Work admission under A.15.1. Use F.6 through the same obtaining A.13 assignment only when this claim or its receiving use needs precise assignment-bound attribution. Missing or failed F.6 alone leaves independently admitted Work intact; recheck an admission premise only when the same finding questions it.

The candidate application binding above can establish Pump #37's participation in the application; add a separate work-to-candidate or resource-use claim only when its declared predicate obtains, and add `workContinuityPolicyRef` only when an identity or segmentation question needs it.

Any materialized classification-assertion or evaluation-result episteme remains under C.2.1. Evidence and assurance support or warrant its claim content through their own relations, and G.11 tests edition currentness. The result binding relates this application to the judgment it returned. Work and episteme identity, evidence and warrant, world-side criterion satisfaction, and B.2 whole reidentification each remain independently governed.

The team can reuse the operation with a different candidate or evidence. An evaluation that lacks a decisive fact may return `unknown` even when a previous evaluation settled the question. Losing the record after an evaluation can instead leave the team unsure what it returned. In this example the first evaluation returned `unknown` at 10:00:04, whatever the team discovers later.

### A.6.1:6 - Bias-Annotation

**Scope declaration:** Universal across FPF-governed domains.

- **Gov.** Favors one direct governing declaration for operation meaning. Counter-risk: every operation becomes a mechanism card. Mitigation: choose the explicitness needed by the current question.
- **Arch.** Favors separate declaration, realization, method, work, and publication relations. Counter-risk: too many linked objects. Mitigation: make an object's identity or a relation's obtaining explicit only when the current assertion or receiving use needs it.
- **Onto-Epist.** Favors `U.Mechanism` as declaration episteme and preserves the direct kind of its subject and realizer. Counter-risk: the familiar word mechanism is overread as a machine part. Mitigation: the early object-and-relation guide and heterogeneous cases expose the distinction.
- **Prag.** Favors explicit argument and result declarations, application rules, laws, admission conditions, and applicability. Counter-risk: formal apparatus outruns value. Mitigation: ordinary direct statements remain admissible, and an actual binding opens only when a downstream claim asserts which value participated or was returned.
- **Did.** Favors a short mantra and concrete cases. Counter-risk: readers treat imperative recall as execution order. Mitigation: use A.22.CGUS for a question about continuation conditions, and keep actual Work or Transformation separate.

### A.6.1:7 - Conformance Checklist

1. **Mechanism episteme.** One `U.Mechanism` episteme and its `EntityOfConcernRef` are recoverable.
2. **Identity.** Content, EntityOfConcern, and effective `ReferenceScheme` remain recoverable.
3. **Signature dependence and family-level anchors.** The mechanism uses A.6.0 signature content and adds operation and admission semantics without becoming a second root beside `U.Episteme`. One truthful family-level `SubjectKind` and `RangedValueKind` pair is connected to the argument or result meanings that realize those declarations; optional `ResultKind` is present only for one distinct family-level result kind. Additional operation-local ValueKinds remain local. If no common pair exists, split the declaration or stop instead of using a union or generic input or output list.
4. **Typed operation declarations.** Every reused operation has declaration-local argument and result meanings, ValueKinds, binding designation rules, and semantic cardinalities when needed. None is an A.6.5 SlotSpec.
5. **Application semantics.** Every claimed application has an application predicate, identity rule, extent rule, and recoverable occurrence boundary.
6. **Actual bindings.** Every claimed actual argument or returned result has an obtaining declaration-local binding with the application and bound value. A record can establish the binding when it identifies this application and the argument used or value returned under the declaration. For a coverage claim, account for proposals that could have gone missing before the operation (§4.5.1). A planned filling, compatible type or matching token alone leaves the actual binding open.
7. **Binding identity.** The application, mechanism episteme, operation designator, argument or result designator, bound value, and maximal continuous binding extent distinguish the binding occurrence.
8. **Recognition result.** A recognition-evaluation declaration uses `true | false | unknown` with the A.1 meanings; `unknown` records that the governed evaluation determined neither satisfaction nor failure. The application and candidate facts remain separately governed; candidate state, evidence status, episteme currentness, and receiving-work disposition use their direct kinds.
9. **Law and admission split.** Reusable laws, proposed-application admission predicates, and the operation's own returned value remain distinct.
10. **Applicability.** `U.ClaimScope`, time, selected `CHR:ReferencePlane` when current, and mechanism-specific conditions replace generic context wording.
11. **Optional structure.** A model-use structure is cited only when its selected relations delimit or change the receiving mechanism use; it does not replace the effective reference scheme or claim scope.
12. **Dependency truth.** SignatureManifest content names actual imported and provided terms or laws when interpretation or law replay depends on them; apply A.6.0's dependency predicates.
13. **Realization relation.** A realizer keeps its direct kind; the direct relation declares its participants, obtaining predicate (including enforcement of admission on proposed uses), and maximal-continuous-interval identity rule.
14. **Evaluation and evidence boundary.** Evidence availability can change evaluation or warrant without changing world-side satisfaction; an argument binding establishes use, not truth or warrant.
15. **Method and work boundary.** Method, method description, work plan, dated work, actual application, and binding remain separately identifiable. A.6.1 defines neither dated-work identity nor work mereology.
16. **Result boundary.** A result binding relates the application to the value it returned. Production or entity-identity inception uses A.15.PROD; a materialized result episteme uses C.2.1.
17. **Mechanism comparison claims.** Every refinement, conservative-extension, or equivalence claim names endpoint mechanism epistemes, reference schemes, scope, predicate, and preserved and changed content. Historical continuation is stated only through a separately obtaining C.2.1 `EpistemeEditionRelation`; a comparison or shared label supplies none. The claim uses an already admitted direct relation, the applicable A.6.RCD branch, or the missing-governor stop. Generic mechanism `transport` is absent; cross-context `SchemeSenseCell` correspondence requires F.9.
18. **Mathematical-lens boundary.** C.29 governs use of a mathematical object to represent the operation or its conditions. Identify the operation in that representation, which inferences it warrants about the subject and what it no longer distinguishes (§4.8). Mathematical notation or operand order alone does not open that use; a same-EntityOfConcern representation transition uses A.6.3.RT.
19. **Progressive explicitness.** One-off direct use is not forced into a mechanism declaration or application-binding apparatus.
20. **CGUS boundary.** Use the ordinary branch for a question about continuation conditions; continue to formal qualification only when a named later use needs structure identity or replayable results. Mnemonic imperatives remain recall wording.
21. **Changed object.** Declaration, application, binding, realization, evaluation, evidence, work, representation, and publication changes return to the object that changed.

### A.6.1:8 - Common Failure Modes and Repairs

| Failure | Ontological diagnosis | Correct action |
|---|---|---|
| A mechanism is identified by its document or file. | Publication or representation has taken the episteme position. | Recover `<content, EntityOfConcernRef, effectiveReferenceScheme>`, compare the subjects the references resolve to and state publication separately. |
| One implementation defines the mechanism. | Realizer and declaration are collapsed. | Recover the operations, admission conditions and laws from the declared use (§4.2). Check even the calls that must be rejected before asserting realization (§4.6). Keep implementation identity with its direct kind. |
| Operation arguments or results are written as A.6.5 SlotSpecs. | Direct-relation participant declaration and operation declaration are collapsed. | Declare argument and result meanings inside the A.6.1 `OperationDeclaration`; reserve SlotSpecs for one `RelationSignature`. |
| A planned value, method-description field, compatible kind, reference, or matching token is treated as an actual binding. | Declaration or representation is substituted for an obtaining application-side relation. | Identify the application occurrence and assess the binding under its declared predicate, extent, and identity. Retain the missing-governor blocker when a required governing rule is absent; otherwise state the known failure or the missing case facts that prevent the participation claim. |
| Admission tests are written as laws or as the operation's returned result. | Proposed-application disposition is confused with reusable regularity or domain result. | Put the admission predicate in `AdmissibilityConditions`, invariants in `LawSet`, and returned values in the result declaration. |
| `unknown` means that the candidate fails or that the application did not occur. | Evaluation uncertainty is collapsed with world-side failure or occurrence. | Keep the application and its result binding; use `unknown` only when the available governed argument values and dependencies cannot determine satisfaction or failure. |
| Evidence bound as an argument makes the criterion true. | Actual evidence use is confused with world-side satisfaction and warrant. | Keep the binding as an application-use fact; evaluate the direct criterion from governed candidate facts and state evidence or assurance relations separately. |
| A returned value is called the entity produced by work. | Operation result binding is confused with production or entity-identity inception. | State only the returned-value binding; use A.15.PROD and the subject identity rule when production or inception is separately current. |
| Applicability says only "in this context." | Reference scheme, claim scope, time, selected `CHR:ReferencePlane`, and conditions are hidden. | Recover each current value under its subject pattern and add a model-use structure only when its relations matter. |
| F.9 is used for every reference-scheme, `CHR:ReferencePlane`, or model-use change. | Cross-context sense correspondence is collapsed with episteme identity and independently governed applicability or structure changes. | Apply the three-step split in 4.3: F.9 supplies only the `SchemeSenseCell` correspondence; a separate C.2.1 claim states whether that Bridge suits the named bounded use; then apply the ordinary A.10 or assurance-bearing B.3 branch selected there. Use C.2.1 for reference-scheme identity, the applicable CHR pattern for the selected plane, and A.1.1/A.22 for model-use organization. If an actual transition or use relation is asserted, name its predicate and participants or stop that claim. |
| A graph or imperative list is called the executable mechanism. | Representation order is overread as condition-governed continuation. | Recover the declaration, realization, Method or WorkPlan, Work, or representation claim under §4.7. If available continuations or their conditions remain unclear, use A.22.CGUS's ordinary branch; continue to formal qualification only when the receiving use needs structure identity or replayable results. |
| An evaluation result changes mechanism identity. | Support for a claim is confused with declaration content. | Repair evaluation, binding, or evidence; revise the mechanism only when semantic content changed. |
| A comparison returns one score from incomparable values. | Scalarization has replaced the declared order and scale relations. | Use a justified reduction only where scale and comparison conditions hold (§4.3). Otherwise return what the declared order requires (e.g. the non-dominated set) or withhold the unsupported score. |
| A declaration materializes every optional component and neighboring relation before a receiving use needs them. | Apparatus completeness is substituting for use-value and blurring the mechanism boundary. | Add only the content needed to define the reusable operation family. Add a neighboring application, binding, dependency, Bridge, evaluation, evidence-use, or realization claim only when that occurrence or dependency is asserted and its own rule passes. |

### A.6.1:9 - Consequences

**Benefits.**

- Mechanism declarations can remain stable while realizers and work change.
- Physical, clinical, manufacturing, epistemic, and software cases use one declaration discipline without one domain becoming the default ontology.
- Admission, evaluation, and evidence claims become independently inspectable.
- Independently governed cross-reference-scheme, cross-`CHR:ReferencePlane`, and cross-model-use comparisons expose preserved and lost meaning without one generic transport relation.
- A reader can stop at a direct sentence when durable mechanism identity has no receiving use.

**Costs and trade-offs.**

- Authors recover the declared subject, effective reference scheme, and applicability rather than relying on one context label.
- A realization claim may need a separate relation and evidence-use statement.
- Mechanism comparison may require explicit mappings among operation argument and result declarations and a C.29 lens.
- Some familiar single-score or implicit-latest practices become unusable until their scale, scorer, or time policy is stated.

### A.6.1:10 - Rationale

`U.Mechanism` earns a dependent durable name because many later patterns rely on one reusable declaration of operations, laws, admission predicates, and applicability. Treating that declaration as only a table format loses identity. Treating it as the realizing system or method makes every implementation change look like a law change.

The declaration uses the `U.Signature` identity and content settlement because its reusable vocabulary, laws, applicability, and dependencies have the same episteme discipline. It remains a separate dependent U-kind because operation algebra and admission semantics create recurring action-facing claims that an ordinary signature does not govern. This dependence does not assert a C.3 subkind relation by itself.

The actual application and each binding are separate because the stable declaration can be reused with different actual values, and the same value can participate under different declaration-local meanings. Application and binding predicates, extents, and identities distinguish actual participation from a plan, description, reference, compatible type, or result record and keep work-input and work-result relations domain-specific.

The realization relation is separate because several entities can realize the same declaration and one entity can realize it only for a bounded scope and interval. Evidence can change without changing that world-side or semantic relation. This keeps mechanism evolution local and makes failure diagnosis practical.

The practitioner begins with the operation question and adds typed content when reuse needs it. The mantra summarizes these distinctions. A.22.CGUS can clarify continuation conditions; formal qualification is conditional on a later use needing structure identity or replayable results. An enabled continuation, a Work occurrence and an actual Transformation remain separate.

### A.6.1:11 - SoTA-Echoing

| Source line | Source refs | Contribution and boundary | Effect in this pattern |
|---|---|---|---|
| What must a replacement preserve? | Satoshi Kura, ["On Complete Categorical Semantics for Effect Handlers"](https://arxiv.org/abs/2602.03275), 2026, Theorems 6.14 and 6.15. | **Adapt** the separation of equations and models. Both free models and continuation-passing semantics are available in the study. | In §§4.2 and 4.6 test the declared laws and admissions. Requiring the first implementation would exclude other realizations. The paper's completeness result concerns its calculus. |
| Does one allowance cover all arguments? | Kura, Gaboardi, Sekiyama, and Unno, ["A Category-Theoretic Framework for Dependent Effect Systems"](https://arxiv.org/abs/2601.14846), 2026, §6.1, Corollary 31. | **Adapt** the bound conditional on the argument values. A bound uniform over all values can overstate what a particular request needs. | In §4.2 keep dependencies through composition. Recheck after a change to the inputs or the set of possible calls. The program analysis supplies no measured times for §5.3. |
| What does the connector fix? | [Modelica 3.7, connection equations](https://specification.modelica.org/master/MLS.pdf#page=137) and JuliaHub, [Connectors and Networks](https://help.juliahub.com/dyad/stable/manual/language/connectors.html), “Every flow field needs a component equation”, and [One Model, Two Analyses](https://juliahub.com/blog/one-model-two-analyses-steady-state-sizing-transient-simulation). | **Adopt** signed balance with consistent port orientation and distinguish it from the component equations needed in §5.1. **Adapt** the comparison of equilibrium and transient analyses. | §4.2 tests which values the laws determine together. Recheck when the requested result changes. Flow balance does not supply a calculation order or a prediction of the assembled system’s performance. |
| Which effects end on exit? | Bosman, van den Berg, Tang, and Schrijvers, ["A Calculus for Scoped Effects and Handlers"](https://arxiv.org/abs/2304.09697), LMCS 20(4), 2024, §7.1, and Matache, Lindley, Moss, Staton, Wu, and Yang, ["Scoped Effects as Parameterized Algebraic Theories"](https://arxiv.org/abs/2402.03103), 2024, equations 32–34. | **Adapt** the distinction between work inside a scope and the continuation outside. Bosman et al. show a choice escaping its intended scope when work is deferred. | §§4.4 and 4.6 check what remains possible on exit. The extra check matters when forwarding, cancellation or delayed execution could change the effect. Use [A.6 §4.7](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change) for changing an interaction protocol. The work in §5.3 has its own timing rule. |

### A.6.1:12 - Relations

- **Builds on:** A.6.0, C.2.1, and A.2.6.
- **Governs:** reusable `U.Mechanism` declaration epistemes, their mechanism-specific content, declaration-local application and binding semantics, operation applications and bindings when current, and direct realization claims.
- **Coordinates with:** A.6.REL for occurrence identity; A.6.RCD for compound comparison claims and missing-relation stops; A.6.5 for RelationSignature SlotSpec discipline; C.3 for operation ValueKinds; A.1 for recognition criteria; A.3.1 and A.3.2 for Method and Method description; A.15.2 and A.15.1 for planned and performed Work; C.2.1 for mechanism epistemes, editions, result epistemes, and bounded Bridge-use claims; A.19 for comparison; F.9 for cross-scheme sense correspondence; A.10 for ordinary reliance; B.3 only for an actual named assurance claim; CHR for selected reference planes; A.1.1 and A.22 for selected model-use structure; C.29 for mathematical-lens use; E.20 for introduction; E.24.PUB for publication; A.22.CGUS for potential-continuation structure and case results; and G.11 for currentness.
- **Described and published through:** C.2.1, A.6.3, A.6.3.RT, and E.24.PUB.
- **Uses for precision restoration:** E.10, E.10.ARCH, and F.18 after the current object and relation positions have been recovered.

#### A.6.1:12.1 - Transformation-flow use

When an E.18.1 question concerns a mechanism, use A.6.1 to obtain the needed declaration, application, binding or realization result, or its stop. Return that result or stop to the receiving decision or use; select any further question from what remains needed there. Method selection, performed Work, evaluation and evidence, and gate passage retain their direct governors.

When selected relations and applied constraints connect signature, mechanism, method, Work, and evaluation constituents into one independently identified A.22 structure with local loci and at least two potential continuations, apply A.22.CGUS to that structure. A presentation of one traversal through a qualified CGUS is a separate demonstrative slice. The local mechanism mantra remains Plain mnemonic wording unless that wider structure qualifies and the later presentation is about it.

#### A.6.1:12.2 - Claim dispositions and return conditions

For a `U.Mechanism` identification, state that its defining predicate is not satisfied when a required condition is known false; leave the identification unresolved when the text cannot recover a declared operation family, typed argument and result meanings, application rules, laws, admission conditions, and Applicability.

For an actual application or binding, retain the §4.5 missing-governor blocker when a required declaration-local predicate, extent rule, or identity rule is absent. When those rules are present, state any known predicate failure or the missing participants and case facts that leave the claim unresolved.

Failure to provide a required operation, enforce admission or preserve a law on admitted uses refutes realization in that scope and interval. Leave it open if missing facts prevent a verdict.

Return to the smallest changed object:

- changed content, EntityOfConcern or effective reference scheme identifies another C.2.1 episteme; judge its mechanism membership from the new content and historical continuation through the separate edition predicate. Missing continuity facts leave that claim unresolved, while assessment of the declaration can proceed independently;
- cross-context `SchemeSenseCell` correspondence requires F.9; a selected `CHR:ReferencePlane` change requires CHR, and a model-use-structure change requires A.1.1/A.22. An asserted transition or use relation must name its predicate and participants or stop; none becomes a generic mechanism-transport claim;
- an application or binding returns to its declaration-local predicate, extent, and identity rules; if a required rule is absent for the claimed actual use at its required granularity, retain the missing-governor blocker rather than widen A.6.1 into a universal work-participant relation;
- realizer capability or realization scope returns to the direct realization relation;
- evaluation and evidence currentness require their predicates and G.11 when currentness is the claim;
- method and work changes require A.3.1, A.15.2, or A.15.1;
- representation and publication changes require A.6.3, A.6.3.RT, or E.24.PUB;
- a changed governing-definition assignment requires E.20.

### A.6.1:End
