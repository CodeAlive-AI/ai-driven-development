## A.2.6 - Unified Scope Mechanism (USM): Test Scope Membership and Combine Scopes
> **Status:** Stable
> **Type:** Ontic pattern


> **One-line summary.** Test which conditions a claim, capability or publication covers. Membership of a `U.ContextSlice` is true or false even when the evaluation returns `unknown`. It creates no `U.Relation` occurrence. To combine scopes, distinguish conditions on one input, successive stages and arguments covering different cases (§§7.1–7.3).

**Use this pattern when** you need to decide whether a claim, capability or publication covers a proposed use, establish where a combination applies or compare coverage before and after a change. The answer can depend on standards, environment, local senses, platform, cohort or time.

**First useful move.** What would you rely on for the proposed job? Identify which jobs, settings or uses the report, qualification or publication covers. Compare those limits with what is known about the proposed job, for example by inspecting the installed version where one exists. For a new declaration see §16.2. If you cannot yet tell which `U.ContextSlice` describes the job, use §7.1. Use `U.ClaimScope` for a claim, `U.WorkScope` for the work conditions covered by a qualified ability claim, and `U.PublicationScope` for use of a publication. Test the slice against the selected scope. A `false` result rules out relying on that coverage. On `unknown`, obtain the missing input, use the grounds available for a narrower conclusion, or leave the membership question open. Add a result episteme or table only when the receiving use needs one. If exact local senses must be translated, follow §7.5: name the obtaining F.9 Bridge and separate affirmative C.2.1 claim for this translation, then establish the A.10 evidence basis and applicable reliance condition before using the translated scope.

**What does membership settle?** A scope containing even one slice tells us where something applies. It leaves open which objects qualify as members of a kind and which method to use. Compare each applicable method's result and the means it requires with what the job calls for and what is available. If an applicable rule prescribes a method that cannot do the job, take the conflict to those who can resolve it. Where the choice is open, use the comparison to choose among suitable methods. Establish what was actually used separately.

**What goes wrong if missed.** Teams infer coverage from a document, table, “current context” label, or selected structure; treat an unevaluated slice as excluded; or mint `ScopeDelimitationRelation` occurrences for included and excluded slices. Those moves collapse predicate truth, evaluation, representation, and structure.

**What this buys.** One set-valued scope algebra supports exact membership, intersection, supported union, translation, widening, narrowing, and refit while keeping claim content, evaluation work, result epistemes, model-applicability relations, and selected structures separate.

**When a direct domain calculation is enough.** A standalone mathematical applicability question may be settled by its stated conditions and calculation. When a receiving FPF rule requires scope membership, identify the required scope and slice and apply that guard; capability gating requires `U.WorkScope` (§10.3). A result record remains optional unless the receiving use needs one. Section 20 explains the additional value of reusable scopes.

**Vocabulary boundary.** Use these scope names in live FPF wording:


* For epistemes, the only **scope type** is **`U.ClaimScope`** (nick **G** in F–G–R).
* For system capabilities, the only **scope type** is **`U.WorkScope`**.
* For publication views or forms, the only **scope type** is **`U.PublicationScope`**.
* The abstract architectural notion is **`U.Scope`** — a durable scope value identified extensionally through one exact `ContextSliceSet` value under the effective reference scheme. Intersection, SpanUnion, translation, widening, and narrowing operate on those extensions; refit changes an expression without changing the extension. `U.Scope` is **not** a `U.Characteristic` and MUST NOT appear in any `CharacteristicSpace`.

In “every team signed”, the teams are the domain of the quantifier. Which teams signed is part of the content of the claim. In USM, a `U.ClaimScope` specifies the context slices where that claim applies. A single slice may include a claim about many teams. Checking that a slice belongs to the scope leaves the signatures to be established. To interpret “every” in an utterance, use C.39.QR:4.1.1.

**When a promise concerns a share of the work**, establish the conditions under which the promise applies. Then identify the unit that its terms count (A.2.3 §7). For example, ten requests can have the same context slice. If each eligible request counts, the set of distinct slices loses the number of requests. For your own acceptance rule, F.12 §6.2 shows how to judge a share when eligibility is still open for some cases.

Use source terms such as *applicability*, *envelope*, *generality*, and *capability envelope* with their domain meanings. When they designate an FPF scope value, identify its kind through the names above.

**Cross‑references.**
- **C.2.3** (Formality assessment **F**) and **C.2.2** (F–G–R): this pattern **defines G** as `U.ClaimScope`.
- **A.2.2** (Capabilities): capability gating **SHALL** use `U.WorkScope`.
- **F.9** (Bridges): use an exact obtaining Bridge only when membership content must be translated across exact local senses; a different label or reference scheme alone does not trigger translation. F.9 supplies the direct semantic relation only. The separate C.2.1 claim states the exact translation use, direction, rule, tolerance, and polarity; A.10 or B.3 governs reliance on that claim.
- **Part E** (Publication discipline; e.g., **E.17 MVPK**): publication views, cards, and lanes MAY declare `U.PublicationScope` to bound **where** a publication is admissible; `U.PublicationScope` MUST NOT widen the underlying `U.ClaimScope`/`U.WorkScope`. (USM supplies the scope calculus; Part E supplies publication discipline.)

### A.2.6:1 - Problem frame - Purpose and Audience

The common starting question is *does this slice belong to the scope needed by this use?* To establish coverage beyond one slice, trace the dependencies between conditions and the arguments for the cases you need (§7). The same set operations apply to claim, work and publication scopes.

A claim-bearing episteme designates a `U.ClaimScope`. A qualified claim about a holder’s ability designates a `U.WorkScope`. A publication view or form can designate a `U.PublicationScope`. The membership predicate, evaluation work, result episteme, gate, and evidence claim also remain separate.

With USM, a practitioner can:

* declare exact slice selectors and an exact scope predicate;
* evaluate membership as true, false, or currently unknown;
* combine conditions on a common slice, trace conditions through successive stages, or establish the cases over which a claim holds;
* translate only when exact local senses require an obtaining F.9 Bridge, a separate affirmative C.2.1 claim about this translation, and the current A.10 or B.3 reliance branch.

A.2.6 defines the scope values, membership predicate, mathematical scope algebra, reusable A.6.1 operation declarations, and use boundaries. Use A.15.1 for evaluation work, A.10 for evidence, A.21 for gate decisions, and A.22 for structure selection. The practitioner decides whether and which claim to widen for the receiving use.

### A.2.6:2 - Context

#### A.2.6:2.1 - Cross‑disciplinary pressures

A project may combine formal specifications, data-driven models, safety cases and operational playbooks. To rely on a claim from one of them, the practitioner needs its conditions of applicability. Their vocabularies can describe different aspects of those conditions:

* Standards and specs often say *applicability* or *scope*.
* Modeling communities say *envelope*.
* Safety and performance documents speak about *capability envelope*.
* Knowledge patterns have used *generality* (G) as if it were “more abstract,” when we need “**where the statement holds**.”

#### A.2.6:2.2 - Slice-bounded reasoning

`U.ContextSlice` is an addressable value identified by its exact declared selector schema and selector values under the effective reference scheme: for example local senses, named standard editions, environmental values, platform or cohort selectors, and a time selector when that selector belongs to the declared schema. One scope predicate may inspect only a projection of those selectors, but that projection does not reidentify the slice.

The practical question is therefore concrete: *does this slice belong to this scope?* A phrase such as “inside the current context,” a project label, or a selected `U.Structure` does not answer it.

#### A.2.6:2.3 - Minimal, composable trust math

In **F–G–R**:

* **F** (formality) is “how strictly a claim is expressed” (C.2.3).
* **G** must be “**where it holds**,” not “how abstract it sounds.”
* **R** describes how strongly the claim is warranted by its evidence under the declared scope and use conditions (C.2.2). Observed semantic mismatch or loss may be evidence about a proposed translation, while the permitted-loss tolerance belongs to the separate C.2.1 claim about that use.

For set-valued **G**, conditions that must hold on the same slice intersect. Where one operation feeds another, identify which outcomes of the first operation the next can use. For a promised result, establish that the chain delivers it throughout the stated scope, by any promised deadline. To cover several cases, establish the same conclusion throughout each case. A claim of independent support has the additional conditions in §7.3.

### A.2.6:3 - Problem

1. **Unresolved scope wording.** Labels such as *applicability*, *envelope*, *generality* and *capability envelope* can hide different predicates or receiving uses. Recover the intended conditions before applying the common scope algebra.
2. **Abstraction confusion.** Calling G “generality” invited teams to treat “more abstract wording” as “broader scope,” silently masking unstated assumptions.
3. **Split mechanics.** Claims and capabilities need different use conditions, but their scopes share the set algebra. Separate those conditions without duplicating the algebra.
4. **Translation opacity.** Exact local-sense translation was confused with ordinary designation resolution, causing automatic Bridge use and hidden changes to the supported slice set.
5. **Overloaded words.** A phrase such as *validity* can mean a scope condition or an assurance judgment; *operation* can name an operation application or performed Work. Recover the intended object before applying the scope rule.

### A.2.6:4 - Forces

| Force                                             | Tension to resolve                                                                                                                                               |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **One mechanism vs two worlds**                   | We must serve both **knowledge about the world** (claims) and **doing work in the world** (capabilities) **without** duplicating concepts.                       |
| **Exact local interpretation vs interoperability** | Scope membership must stay checkable under its effective reference scheme. Cross-scheme translation needs an obtaining F.9 Bridge for the direct semantic relation, a separate C.2.1 claim for the proposed translation, and current A.10 or B.3 reliance, without redefining membership truth. |
| **Expressivity vs minimal vocabulary**            | Teams need to capture rich conditions (time windows, environment, versions) but not explode the lexicon into variants such as “envelope”, “applicability”, or “generality”.                |
| **Static content vs operational change**          | Claims may hold broadly while current operations are narrow (or vice versa). The mechanism must keep “what is true” and “what can be done” aligned yet distinct. |
| **Open‑world exploration vs closed‑world gating** | Exploration benefits from permissive drafts; **gates** require crisp, observable checks. The same scope object must support both.                                |

### A.2.6:5 - Solution - Overview

USM keeps the following things distinct:

* **`U.ContextSlice`** - one addressable value identified independently of the predicate that later inspects it;
* **`ContextSliceSet`** - the mathematical ValueKind `Set[U.ContextSlice]`, used for scope extensions and finite target sets;
* **`U.Scope`** - one durable scope value whose extension is one exact `ContextSliceSet` value;
* **`U.ClaimScope`**, **`U.WorkScope`**, and **`U.PublicationScope`** - C.3 specializations for claim, capability, and publication uses;
* **membership semantics, mathematical scope algebra, and reusable operations** - three separate layers: the bivalent predicate, its C.29 set representations, and the exact A.6.1 declarations used only when a receiving use needs an actual application and binding.

The primitive claim-scope question is `member(x, S)` for exact slice `x` and exact scope `S`. Intersect conditions expressed on the same slice. For successive stages, establish what can reach each stage and whether execution through the last stage delivers what was claimed (§7.2). A case argument may cover several areas under a common premise. Use `spanUnion` for a claim about independently supported areas (§7.3). `widen` and `narrow` change the extension; `refit` preserves it while changing only a scope expression or parameterization. `translate` is used only when exact local-sense content must cross an obtaining F.9 Bridge and a separate affirmative C.2.1 claim names this translation's direction, rule, and tolerance.

A receiving guard relies on that claim through a passing A.10 disposition or, when an actual named assurance claim is current, a B.3 `AssuranceResult` for the same use with `disposition=supported-for-use`; a different label or reference scheme alone selects none of these.

One exact `U.ClaimScope` may participate in a `ModelApplicabilityRelation`. That relation, its actual obtaining extent, a selected A.22 structure, a membership evaluation, and a table displaying members remain separate.

**Scope names.** Use **Claim scope (G)**, **Work scope**, and **Publication scope** when identifying the corresponding FPF scope kinds. Domain wording retains its source meaning; a synonym alone establishes neither a scope kind nor an equivalent scope.

### A.2.6:6 - Normative Definitions

#### A.2.6:6.0 - Predicate semantics, mathematical algebra, and A.6.1 operations

Keep three layers explicit:

1. **Scope semantics.** `member(x,S)` is a bivalent predicate over one exact `U.ContextSlice` and one exact `U.Scope`.
2. **Mathematical representation.** The formulae below represent membership and set operations under C.29. Use the declarations and bindings below for an actual operation application.
3. **Reusable actual operations.** When a receiving use needs one identified calculation or evaluation application and its bound result, use one of the A.6.1 `OperationDeclaration`s below. These are argument and result declarations, never A.6.5 SlotSpecs.

**Mathematical semantics.**

```text
member(x, S)                        : Bool
scopeSubset(S1, S2)                 := for every x, member(x,S1) implies member(x,S2)
coversSet(S, T)                     := for every x in T, member(x,S)
extension(intersect(F))             := intersection of extension(S) for S in F
extension(SpanUnion(F))             := union of extension(S) for S in F
extension(translate(B,C_use,S,RS))  := the target-slice image of extension(S) selected by C_use's rule and tolerance over Bridge B under RS
widen(S0,S1)                        := extension(S0) proper-subset extension(S1)
narrow(S0,S1)                       := extension(S1) proper-subset extension(S0)
refit(E0,E1,S)                      := expressions E0 and E1 both designate exact scope S
```

Here `T : ContextSliceSet` is a finite target set, `F : Set[U.Scope]` is a finite scope family, `B` is an exact obtaining F.9 Bridge, `C_use` is the exact current C.2.1 claim with `B` as EntityOfConcern and affirmative polarity for this named scope-translation use, and `RS` is the exact target reference scheme. The claim's content names the direction, scope-correspondence rule, and permitted-loss tolerance used to select the target image; its effective ReferenceScheme makes those designations interpretable.

`scopeSubset`, `coversSet`, `widen`, `narrow`, and `refit` are mathematical predicates or comparison classifications, not actual A.6.1 operations. The formula represents the claim's proposed mapping but proves neither the claim nor reliance on it and declares no operation application. Work that authors or compares scope declarations remains separately governed.

**A.6.1 declaration A — `ScopeMembershipEvaluationMechanism`.**

- `EntityOfConcernRef`: operation family `ScopeMembershipEvaluationOperationFamily = {evaluateMembership}`.
- effective reference scheme: the scheme under which this mechanism's argument, result, and application meanings are interpreted.
- `SubjectKind`: `U.Scope`.
- `RangedValueKind`: `U.ContextSlice`.
- `ResultKind`: declaration-local finite `U.Kind` `MembershipEvaluationValue = {true, false, unknown}` under C.3. Its membership rule admits exactly those three values. It is not a world-side third truth value, public U-kind, gate decision, or result episteme.
- `SliceSet` and `ExtentRule`: absent; membership of the kind `U.Scope` is not slice-dependent in the A.6.0 sense.

`OperationDeclaration evaluateMembership`:

| Declaration-local item | Meaning | ValueKind | Binding designation rule | Binding predicate | Cardinality |
| --- | --- | --- | --- | --- | --- |
| argument `targetSlice` | exact independently identified slice being tested | `U.ContextSlice` | `ByValue` | this application evaluates the bound slice | exactly 1 |
| argument `scope` | exact extensional scope against which membership is tested | `U.Scope` | `ByValue` | this application evaluates against the bound scope | exactly 1 |
| argument `interpretationBasis` | exact separately identified episteme containing the scope expression, available selector resolutions, and any translation input used by this application | `U.Episteme` | `ByGovernedReference` | the reference resolves to the exact basis used; citation or availability alone is insufficient | exactly 1 |
| result `membershipJudgment` | what the application could determine about the bivalent predicate | `MembershipEvaluationValue` | `ByValue` | this application returns this value | exactly 1 |

`ApplicationPredicate`: with those bindings, evaluate `member(targetSlice, scope)` under the bound interpretation basis; return `true` or `false` when the basis determines the predicate and `unknown` when a missing interpretation input leaves membership undecided. The application leaves the target slice and scope unchanged.

`ApplicationIdentityRule`: one application is one independently bounded evaluation invocation selected by the current calculation or evaluation-work locus. Repeating the evaluation with the same arguments is another application when another invocation occurs; argument equality alone does not merge them.

`ApplicationExtentRule`: the application begins when its exact argument bindings and interpretation basis are fixed for the invocation and ends when `membershipJudgment` is returned or the invocation stops without a result. A result binding cannot begin before the value is returned.

**`ScopeMembershipEvaluationMechanism` LawSet.** With the same exact argument bindings, interpretation basis, and effective reference scheme, evaluation is deterministic. `true` reports that the basis determines `member(targetSlice, scope)`; `false` reports that it determines non-membership; `unknown` reports only that it cannot determine either result.

**`ScopeMembershipEvaluationMechanism` AdmissibilityConditions.** Admit an application only after the exact slice, exact scope, and exact interpretation basis are bound. `unknown` is admitted when that basis lacks a selector or designation resolution or translation input still needed to decide membership. A missing exact scope, slice, or basis blocks the application.

**`ScopeMembershipEvaluationMechanism` Applicability.** Use this declaration only for evaluating exact `U.ContextSlice` and `U.Scope` values under its effective reference scheme. The receiving use names its exact `U.ClaimScope`, selected evaluation time when current, selected `CHR:ReferencePlane` only when the use is plane-dependent, and any mechanism-specific condition.

**`ScopeMembershipEvaluationMechanism` SignatureManifest (optional).** When dependency replay needs it, name the imported or provided declarations for `U.ContextSlice`, `U.Scope`, and the local `MembershipEvaluationValue`.

**`ScopeMembershipEvaluationMechanism` neighboring objects.** An evaluation application can occur within dated work governed by A.15.1. A separately persisted result episteme remains optional under C.2.1; A.15.PROD enters only for a current claim that work first constituted that episteme. Evidence-use and gate occurrences stay under A.10 and A.21. None of those objects, nor another evaluation invocation, reidentifies this mechanism unless it reveals changed declaration content.

**`ScopeMembershipEvaluationMechanism` refinement or conservative extension.** A refinement preserves `evaluateMembership`, its argument and result meanings, binding rules, application predicate, identity and extent, and the bivalent-truth boundary while stating every strengthened law or admission condition. A conservative extension adds optional arguments, results, or operations without changing those inherited meanings or admitted uses.

**A.6.1 declaration B — `ScopeDerivationMechanism`.**

- `EntityOfConcernRef`: operation family `ScopeDerivationOperationFamily = {deriveIntersectionScope, deriveSpanUnionScope, deriveTranslatedScope}`.
- effective reference scheme: the scheme under which this mechanism's operation meanings and returned scopes are interpreted.
- `SubjectKind`: `U.Scope`.
- `RangedValueKind`: `U.Scope`; each derivation operation still returns a `U.Scope`, so no distinct mechanism-level `ResultKind` is current.
- `SliceSet` and `ExtentRule`: absent for the same A.6.0 reason stated above.

| Operation | Declaration-local item | Meaning | ValueKind | Binding designation rule | Binding predicate | Cardinality |
| --- | --- | --- | --- | --- | --- | --- |
| `deriveIntersectionScope` | argument `scopeFamily` | exact finite family whose scope extensions are intersected | `Set[U.Scope]` | `ByValue` | this application uses the bound set value, containing at least two exact scopes | exactly 1 set value |
|  | result `derivedScope` | exact extensional scope returned for the intersection | `U.Scope` | `ByValue` | this application returns this independently identifiable scope value | exactly 1 |
| `deriveSpanUnionScope` | argument `scopeFamily` | exact finite family whose independently supported extensions are united by the established `SpanUnion` operation | `Set[U.Scope]` | `ByValue` | this application uses the bound set value, containing at least two exact scopes | exactly 1 set value |
|  | argument `independenceBasis` | exact episteme stating the support lines and their required independence | `U.Episteme` | `ByGovernedReference` | the reference resolves to the exact basis used by this application | exactly 1 |
|  | result `derivedScope` | exact extensional scope returned for `SpanUnion(scopeFamily)` | `U.Scope` | `ByValue` | this application returns this independently identifiable scope value | exactly 1 |
| `deriveTranslatedScope` | argument `sourceScope` | exact source scope whose extension is mapped | `U.Scope` | `ByValue` | this application maps the bound scope value | exactly 1 |
|  | argument `bridgeOccurrence` | exact obtaining F.9 Bridge whose direct semantic relation is used | `U.Relation` | `ByGovernedReference` | the reference resolves to the exact obtaining occurrence used by this application; it carries no use-specific rule, tolerance, or reliance | exactly 1 |
|  | argument `scopeTranslationClaim` | exact current C.2.1 claim that says the bound Bridge is suitable for this named scope translation | `U.Episteme` | `ByGovernedReference` | the reference resolves to the exact affirmative claim whose EntityOfConcern is the bound Bridge and whose content names this use, direction, rule, and tolerance | exactly 1 |
|  | argument `targetReferenceScheme` | exact scheme under which target slices and their local senses are interpreted | `EpistemeInterpretationScheme` (C.2.1:4.1.2) | `ByValue` | this application interprets the returned target-slice extension under the bound scheme | exactly 1 |
|  | result `derivedScope` | exact extensional scope returned for the target image selected by the claim's rule and tolerance | `U.Scope` | `ByValue` | this application returns this independently identifiable scope value | exactly 1 |

The target scheme is the exact rule collection classified by C.2.1:4.1.2, including the rules needed to read the target slices and local senses. A scheme can pass that range test while the proposed translation lacks its required mapping or bounded-use basis. Apply the translated-scope law to the bound value; range membership supplies neither that mapping nor any additional scope support.

**ApplicationPredicate rules.** `deriveIntersectionScope` returns the scope represented under C.29 by `intersection of extension(S) for S in scopeFamily`. `deriveSpanUnionScope` implements the already established `SpanUnion`: it is admitted only when `independenceBasis` establishes the section 7.3 independence condition and returns the scope represented by `SpanUnion(scopeFamily)`. `deriveTranslatedScope` is admitted only when the bound Bridge obtains and the bound C.2.1 claim has that Bridge as EntityOfConcern, affirmative polarity, and content naming this scope-translation use, its direction, rule, and tolerance. The application applies that rule within that tolerance and returns the scope represented by `translate(bridgeOccurrence, scopeTranslationClaim, sourceScope, targetReferenceScheme)`. The formulae and claim alone declare no application or result binding.

For every governed-reference argument, record presence, citation, or a compatible token is insufficient: the reference must resolve to the exact value used. For every result row, the result binding obtains only when this application returns the independently identifiable extensional scope.

`ApplicationIdentityRule`: each derivation application is one independently bounded calculation invocation identified through its exact invocation boundary, mechanism edition, and operation designator rather than the argument tuple alone. Repeated calculations with equal arguments remain distinct applications.

`ApplicationExtentRule`: the application begins after every required argument is bound for that invocation and ends when the derived-scope value is returned or the invocation stops without a result. A result-binding extent cannot begin before that scope value is returned.

**`ScopeDerivationMechanism` LawSet.** Intersection keeps the original slices on which all the contributing claims apply. First express downstream applicability for the original inputs. `SpanUnion` combines the areas of independently supported lines under §7.3. A case argument with a shared premise can establish ordinary coverage separately. Translation returns only the target-slice image selected by the bound claim's rule and tolerance over the bound obtaining F.9 Bridge. No derivation operation widens support by itself.

**`ScopeDerivationMechanism` AdmissibilityConditions.** Intersection and `SpanUnion` require at least two exact scopes. `deriveSpanUnionScope` additionally requires the bound independence basis to meet section 7.3. `deriveTranslatedScope` requires both an exact obtaining Bridge and the exact affirmative C.2.1 claim whose named rule and tolerance select the claimed target image. A missing or non-obtaining Bridge or a missing or non-affirmative claim blocks that positive derivation application; the latter does not negate an otherwise obtaining Bridge.

**`ScopeDerivationMechanism` Applicability.** Name the exact source scopes and reference schemes required by the selected derivation. For translation, also name the bound Bridge and separate C.2.1 claim. Before a receiving guard, assertion, publication, or structure selection relies on the returned scope, require the exact A.10 evidence-provenance relation for this bounded use. For ordinary reliance, require `RelianceDisposition=pass`. If an actual named assurance claim about that use is current, require its B.3 `AssuranceResult` for the same bounded use with `disposition=supported-for-use`. A direct domain rule may require such a claim, but neither scope translation nor consequence creates it.

A missing or non-affirmative use claim or a non-passing A.10 disposition stops ordinary reliance without changing membership truth or the Bridge. When an actual named assurance claim is current, a B.3 `AssuranceResult` with `disposition=narrowed` supports only its stated narrower use; `abstain`, `evidence-needed`, `reopen`, or `blocked` stops the attempted use. A.10 `pass` or B.3 `supported-for-use` supports only the named use. Neither is legal, policy, or deontic authorization, and neither proves that a derivation application or another receiving object occurred. Any required authorization remains under its direct pattern.

The receiving use also names its exact `U.ClaimScope`, selected time when current, selected `CHR:ReferencePlane` only when plane-dependent, and derivation-specific conditions. `GammaTimePolicy` enters only when time changes membership; `ReferencePlane` is absent from ordinary set algebra.

**`ScopeDerivationMechanism` SignatureManifest (optional).** When dependency replay needs it, name the imported or provided declarations for `U.Scope` and, for translation, the exact F.9 Bridge declaration and C.2.1 claim identity rules. The independence basis, particular Bridge, and particular scope-translation claim are application arguments, not declaration-manifest entries by adjacency. `scopeTranslationClaim` is only this declaration's argument label; it names no public claim kind. A.10 and B.3 reliance objects remain under their subject patterns rather than becoming a common mechanism signature.

**`ScopeDerivationMechanism` neighboring objects.** A derivation can occur within dated calculation work under A.15.1. Its bound independence-basis episteme, Bridge, and C.2.1 scope-translation claim retain their own identities and direct patterns. The exact A.10 relation and disposition, or the exact B.3 `AssuranceResult` when an actual named assurance claim is current, states whether the use has the needed evidence or assurance support; neither is a mechanism argument or result.

The returned `U.Scope` is independently identified by its extension. Evidence, publication, gate, assurance, and any downstream Work, assertion, relation, or publication occurrence remain with their direct patterns. None of those objects, nor another derivation invocation, reidentifies this mechanism unless it reveals changed declaration content.

**`ScopeDerivationMechanism` refinement or conservative extension.** A refinement preserves the inherited derivation operations, argument and result meanings, binding rules, application predicates, identity and extent, and the intersection, `SpanUnion`, and translation semantics while stating every strengthened law or admission condition. A conservative extension adds optional arguments, results, or operations without changing those inherited meanings or admitted uses.

**Relation between the declarations.** These are two independently identified `U.Mechanism` epistemes. They coordinate by value: a later `evaluateMembership` application may bind a scope returned by one derivation application. If a receiving claim needs a refinement, extension, equivalence, or other direct relation between exact mechanism editions, state its endpoints, predicate, scope, and preserved and changed content under A.6.1.

#### A.2.6:6.1 - `U.ContextSlice` - exact membership target

`U.ContextSlice` is an addressable durable value formed from one exact declared selector schema and one value for every selector present in that schema. A scope predicate may inspect a declared projection of the slice, but it does not determine the slice's identity. A minimal slice declaration contains:

```text
ContextSlice:
  effectiveReferenceScheme:
  declaredSelectorSchema:
  exactLocalSenseRefs?, when included by that schema:
  standardOrInterfaceEditionRefs?, when included by that schema:
  environmentOrPlatformSelectors?:
  cohortOrJurisdictionSelectors?:
  gammaTime?, when included by that schema:
  otherDeclaredSelectors?:
```

The slice is one value. A finite target is one value of mathematical ValueKind `ContextSliceSet`. Two slice designators resolve to the same `U.ContextSlice` exactly when their declared selector schemas match and every declared selector resolves to the same value under the effective reference scheme. A predicate's current argument projection, missing evaluation input, or receiving action cannot merge or split slice identity.

For example, `slice_A` and `slice_B` may share substrate `Al6061`, temperature `140 °C`, and rig edition `Calib-v3` while carrying different declared cohort selectors. A temperature-only scope predicate can return the same result for both slices, but the slices remain distinct; a cohort-sensitive predicate can distinguish them without reidentifying either one.

Do not write an implicit “current” or “latest” selector. If time changes membership, name the exact point, interval, or policy. If time does not change membership, do not add a temporal field merely to complete the tuple.

#### A.2.6:6.2 - `U.Scope` - set-valued scope

`U.Scope` is a durable value with one exact extension of mathematical ValueKind `ContextSliceSet`. `U.ClaimScope`, `U.WorkScope`, and `U.PublicationScope` are its C.3 specializations for receiving uses; the specialization does not copy the extension or add another identity discriminator.

For exact scope `S` and exact slice `x`, the primitive delimitation semantics is:

```text
member(x, S)
```

The predicate has the slice and scope as arguments. It is not by itself an explicitly individuated `U.Relation` occurrence. Included slices satisfy it; excluded slices do not. The excluded area is not materialized as an unbounded complement entity.

For effective reference scheme `RS`, define `extension_RS(S) := { x : U.ContextSlice | member(x, S) }`. Two scope designators resolve to the same extensional `U.Scope` value when their extensions contain exactly the same independently identified slices under the same or explicitly reconciled reference scheme. An equivalent predicate expression, unit conversion, factoring, or publication change can preserve that value; a boundary change that adds or removes even one slice identifies another scope value.

A set or predicate expression, table, diagram, or query result can represent or designate a scope or a set of evaluated slices under C.29 and C.2.1.

USM admits `subset`, `intersect`, `spanUnion`, `translate`, `widen`, and `narrow` over exact scope extensions. `refit` is a same-extension normalization: it changes a predicate expression, units, or factoring while preserving `member(x,S)` for every exact slice under the effective reference scheme. A changed expression may require another declaration or claim-bearing episteme edition under its direct governor; it identifies another `U.Scope` only when the extension changes.

Membership alone supplies no independently individuated relation occurrence. A receiving use that needs one requires a direct relation kind admitted under A.6.REL, with participant meanings, obtaining condition, recurrence rule and occurrence identity. A.2.6 admits no `ScopeDelimitationRelation`, `ScopeDelimitationMode`, or `ScopeDelimitationInterval`.

#### A.2.6:6.3 - `U.ClaimScope` (G) and membership evaluation

`U.ClaimScope` is the exact set-valued scope used to say where one claim holds. The claim-bearing `U.Episteme` and the scope value are distinct; the episteme designates the exact scope current for that claim.

An evaluation of `member(x, S)` is also separate:

* the predicate semantics determine membership;
* when a particular dated evaluation Work is asserted, A.13 identifies its actual performer and A.15.1 admits the occurrence independently; add F.6 only if the account must also identify its assignment, and keep the Method and direct evaluation relation or A.6.1 bindings separate;
* a separately current C.2.1 result episteme may state `true`, `false`, or `unknown`;
* evidence and freshness claims remain under A.10 and their direct governors.

`unknown` reports that the evaluation cannot currently decide because a required selector resolution, designation resolution or translation input is unavailable. It does not mean `false`, does not exclude the slice, and does not create a third world-side membership state. A receiving guard abstains, narrows the attempted use, or follows an explicitly governed reliance policy; it does not rewrite the predicate.

One exact `U.ClaimScope` participates in `ModelApplicabilityRelation` when model applicability is current. A declared `ModelApplicabilityInterval` belongs to an assertion or occurrence description. The actual applicability occurrence uses the maximal continuous extent over which its predicate obtains, as governed by A.1.1; the interval is not another direct participant.

A `BoundedModelUseStructure` may be selected over exact model-applicability and other governed relation occurrences under applied constraints that refer to exact claim-scope values. Keep the scope value distinct from the two ways it can affect structure identity. A bare scope, slice, membership outcome, or displayed boundary never enters A.22 identity.

One exact `U.ClaimScope` remains a participant of an independently governed `ModelApplicabilityRelation`; when that exact obtaining occurrence is selected into the structure, the occurrence contributes through A.22's relation-occurrence discriminator. Separately, one exact applied constraint claim may refer to that scope and contribute through A.22's applied-constraint discriminator. Neither route turns the scope into a structure constituent, a membership-relation occurrence, or a second delimiter.

The same scope may participate in differently selected relation occurrences or be referenced by differently identified structures, and a changed structure does not by itself reidentify the scope.

**Expression.** State a Claim scope as an exact predicate or condition block over slice selectors: assumptions, parameter ranges, cohorts, platform or standard editions, exact local senses when current, and time conditions only when they change membership.

**Algebra.** Intersect essential conditions on common slices, tracing the intermediate outcomes of successive stages under §7.2. Establish coverage by cases under §7.3 and use `spanUnion` when its additional independence condition holds. `widen` and `narrow` change the declared set; `refit` preserves it. `translate` uses the section 7.5 Bridge-plus-use-claim branch and keeps reliance separate.

#### A.2.6:6.4 - `U.WorkScope` — scope of doing Work (capability)

**Subject and declared basis.** A qualified A.2.2 ability claim about an independently identified holder System designates its `U.WorkScope`. This is the set-valued work-condition basis of that claim, not a scope carried by a separate capability individual.

**Meaning.** `U.WorkScope` is the set of `U.ContextSlice` values in which the holder's deliverability claim may be evaluated. Membership establishes that the claim covers these work conditions. Whether the holder meets the requested criterion there and whether its grounds are usable for this decision are separate questions.

**Expression.** Express Work scope as conditions over `U.ContextSlice`: environment, versioned standards or platforms, resource regimes, exact local senses when current, and `gammaTime` when time changes membership. A target for the delivered result belongs to WG‑2. A limit on the age of supporting evidence belongs to WG‑3.

**Method–Work gating.** For the proposed `JobSlice`, establish scope coverage, compare the holder's supported performance with the receiving criterion and establish the grounds for relying on the claim at the time of decision. A verified ability to produce the named result can meet a qualitative requirement. Apply numerical bounds or a qualification interval when the receiving rule calls for them. If the decision covers several performances, coverage of each slice licenses those individual comparisons. A.2.2:3 establishes whether the holders and their means can supply the promised results together.

**Composition and Delta-moves.** Work scope uses the same algebra as Claim scope (intersection / `spanUnion` / `translate` / `widen` / `narrow` / `refit`). Section 7.5 selects `translate` only for exact local-sense translation through an obtaining F.9 Bridge plus the separate affirmative C.2.1 claim and its current reliance branch.

**Separation from knowledge.** A Work scope is a set-valued scope. The capability declaration uses it to delimit where a deliverability claim is evaluated. Measurements and monitoring may support that claim through separately governed evidence and reliance judgments.

**Required guard facets (capabilities).**

* **Performance criterion (WG‑2).** Identify the required result, grade or measure and what would satisfy it on this slice. For a quantitative target give its units, direction and tolerated bounds.
* **Current qualification for operational reliance (WG‑3).** Establish why the support for this holder, configuration and use still applies. Apply an inspection, calibration or recertification window at the specified time when the governing policy sets one.

These guard conditions accompany the scope membership test. B.3 applies when an actual named assurance claim is current.

#### A.2.6:6.5 - `U.PublicationScope` — scope of a publication view or publication form
**Carrier.** A publication view or form is rendered on a carrier; the carrier is a separate object.

**Meaning.** The set of `U.ContextSlice` where a **publication** (a view, card, or lane about some object or morphism) is **admissible for use** within its underlying Claim scope or Work scope.

**Relation to other scopes (normative).** Compare scopes on common slices (§7.2). An audience restriction can narrow use on those slices. Adding an audience selector to a schema changes the slices themselves (§6.1).
* For use of **a view relying throughout on claim `c` in episteme `E`**:
  `PublicationScope(view_E) ⊆ ClaimScope(c)`.
* For use of **a view relying throughout on a qualified holder-ability claim `C`** for work admission:
  `PublicationScope(view_C) ⊆ WorkScope(C)`, where `WorkScope(C)` is the work-condition basis designated by that claim. Any relied-on episteme ClaimScope remains a separate constraint; stating the ability in an episteme does not turn its WorkScope into ClaimScope.
* For a view with different grounds for different uses, check each use against the premises it needs. Apply the E.17 §5.2 bounds to the scope of each such use. When publication use requires **all contributing claims or capabilities to apply together on the same slice**, its scope is a subset of their intersection. For a chain, check which outcomes reachable from the original input each later stage can use (§7.2). A case argument can support the union of the cases under their common premises (§7.3). For **independent support lines for the same claim or capability**, establish the supported SpanUnion under §7.3 and bound publication use by that resulting scope. When exact local senses require translation, decide which scope the use depends on (§7.5). For each translation establish which F.9 Bridge relates the two local senses, which separate affirmative C.2.1 claim covers that direction, rule and tolerance, and whether you may rely on it under A.10 and, where applicable, B.3 (§7.5). Combine separately translated scopes where the use requires separate grounds. If the view relies on one conclusion proved by cases in the source, check the translation of the supported scope of that conclusion.

**Expression.** Declare `U.PublicationScope` as an exact predicate over only the `U.ContextSlice` selectors that restrict publication use: for example versioned standards, environment, audience, interface availability, exact local senses, or `gammaTime` when time changes membership. It may be narrower than the resulting supported scope but must not be wider.

**Algebra and Delta-moves.** Publication scope uses the USM algebra. A widened publication scope is admissible only when the resulting set remains a subset of the applicable underlying Claim scope or Work scope, using §7's composition rule when several scopes contribute, and the publication conditions support each added slice; the underlying scope need not change when it was already broader.

**Orthogonality to measurement.** `U.PublicationScope` is a **USM scope object** (set‑valued), not a CHR Characteristic and MUST NOT appear as a slot in a `U.CharacteristicSpace`.

**View refinement (profiles).** When a publication profile or view **refines** another, its `U.PublicationScope` **MUST** be a subset of the scope of the profile or view it refines (for example, a typed card may require additional pins).

### A.2.6:7 - Scope Algebra

#### A.2.6:7.1 - Membership and coverage

For exact slice `x` and scope `S`, evaluate `member(x, S)`.

* `true`: the slice is included and the scope condition for the attempted use passes;
* `false`: the slice is excluded and that use stops or selects another scope;
* `unknown`: the available evaluation cannot decide; the guard abstains or follows an explicitly governed reliance policy without asserting exclusion.

For a finite target set `T : ContextSliceSet`, `coversSet(S,T)` abbreviates `for every x in T, member(x,S)`. Scope-to-scope `scopeSubset(S1,S2)` instead means `for every x, member(x,S1) implies member(x,S2)`. A target set is neither a scope nor a substitute for one. There is no “close enough” membership and no implicit widening.

**What is still unknown?** If you cannot identify the exact slice, find the combinations of selector values consistent with the evidence and the dependencies between selectors. If none fits, stop and resolve or report the conflict. Otherwise coverage follows if all are members, exclusion if all are outside. A bound may settle this for a whole range. Keep undecided cases open. Where answers differ, give them with their conditions or seek the distinguishing fact. For instance, coverage may depend on which of two interface editions an installation used.

This argument by cases can establish coverage. If the receiving rule also requires the actual selector values, establish them separately. Each application of `evaluateMembership` requires one exact slice, scope and interpretation basis (§6.0). The result for a bound slice can be `unknown` if the evaluator lacks a required interpretation input. A missing binding prevents that application.

For a decision about several jobs, follow each unresolved fact through all the jobs it affects. For example, if the installation ran only one edition throughout a shift, identifying the edition used for one job settles that question for every job there during that shift. In your own count of missed jobs, preserve any such dependence (F.12 §6.2).

Membership evaluation work, its inputs and A.6.1 bindings, an optional C.2.1 result episteme, and a C.29 table remain neighboring objects.

#### A.2.6:7.2 - Serial Composition — When to Intersect and How to Trace Successive Stages

**Rule S‑INT (serial).** Identify the original slice and what the chain must deliver. If the descriptions use different selector schemas, identify what each original condition tests. Where a common input determines each local slice, map it to that slice and apply the local test there. Use as the corresponding scope on common inputs exactly those inputs that pass. Justify the mapping, including any claim that extra fields leave applicability unchanged (§7.5 for different local senses). These scopes on common inputs can differ from the originals. When each essential condition `Ci` is already expressed on that same slice, all must hold there. The scope defined by these conditions is

```
Scope_serial = ⋂_{i=1..k} Scope(Ci)
```

When a stage takes the preceding stage’s output as its input, trace the reachable intermediate outcomes for the original slice. To establish conditional compatibility, show that the downstream stage can use the outputs covered by the claim. To establish feasibility, show that an allowed execution can reach the promised result. To guarantee delivery, justify a way of operating the whole chain that the responsible participants can follow with their authority and the information available at each choice. Under that way of operating, every history allowed by the stated conditions must reach the required result, by the deadline if there is one. To devise such a way, work back from the required result. At each choice, group the histories the person or system making it cannot yet tell apart. Seek one permitted move for that group that leaves a workable continuation for every possible response, including silence if a timely reply is uncertain. At the next choice regroup all histories still possible under those moves by what the next performer can tell in time. Check the resulting rules together. If no continuation works across a group, reconsider earlier moves. Include admissible waits, failures and retries. If the rules can keep a permitted execution waiting or retrying forever without delivering, they cannot guarantee delivery. A chain can produce compatible data whenever it finishes and still fail to finish on time. If the order and choices are prescribed, test that order directly. An empty input scope supplies no slice for using the chain.

**Monotonicity.** Adding a necessary condition to the same chain and expressing it on the same original slices can only narrow the scope or leave it unchanged. Inserting a stage that transforms an intermediate result changes the chain. Recompute which original slices can now reach the promised result and under what conditions. A converter may admit an input that the original chain could not handle.

#### A.2.6:7.3 - Parallel Support (SpanUnion)

To establish where the same claim holds, find the slices on which each argument warrants it. The claim holds throughout the union of those supported areas because each included slice is covered by at least one argument. If two cases depend on one calibration, that premise must be justified everywhere the proof uses it. Retain that dependency when the calibration is challenged. Different areas of application do not by themselves give independent evidence for an overlapping case.

**Rule P‑UNION (parallel).** To claim independently supported areas for the **same** claim or capability, establish the required independence of lines `L₁,…,Lₙ` in addition to their respective scopes `S_i`. The publisher may then declare

```
Scope_published = SpanUnion({S_i})  =  ⋃_{i=1..n} S_i
```

**Constraints.**

* Independence MUST be justified (different support lines must not rely on the same weakest link).
* The union MUST NOT exceed the union of supported slices.
* Publishers SHOULD annotate coverage density/heterogeneity (informative) to aid R assessment, but numeric “coverage” is not part of G.
* **Independence criterion.** Support lines in a **SpanUnion** MUST be partitioned so that each line has a set of **essential components** disjoint from the others’ essential components (no shared weakest link). Trace each argument back through the observations and assumptions it needs on its stated area. Where the records differ, check what supplied them. Could loss of one premise defeat more than one argument? If you substitute another argument, check its coverage and dependencies again. The partition (or a certificate thereof) SHALL be referenced in the publication.

#### A.2.6:7.4 - Set-valued scope and scalar reporting

**1) G is not an ordinal scale; it is set-valued.**
Under **USM**, `U.ClaimScope` is a **set‑valued** **USM scope object** over `U.ContextSlice`. The only well‑typed primitives are **membership** and **set operations** (`⊆`, `∩`, `⋃`). Imposing ordinal “levels” such as **G0…Gk** violates the type discipline and produces non‑invariant behavior (the **same set** could be “rated” with different numbers under different heuristics). (See also LEX‑CHR‑STRICT.)

**2) G is a set of slices.**
USM already fixes composition: for claims that must hold together, intersect their scopes on the same original slices. Trace downstream applicability back through the possible intermediate outcomes (§7.2). Coverage by cases requires grounds throughout the covered areas. Across independently supported lines the publisher may use **SpanUnion**. Two scopes can each cover jobs the other misses. Choosing either scope by its rating then includes jobs outside the intersection. For scopes nested by inclusion, intersecting two does give the smaller scope, but nesting must first be established. Neither operation calls for averaging ratings.

**3) Identify what an abstraction level compares.**
C.3.5's optional `KindAT` facet describes how a particular kind is intended to be used. Its anchors run from instance-oriented use, such as cataloguing a particular cohort, to treating structures up to isomorphism. To compare the levels of abstraction or refinement of two models, use B.5.MR. To establish where an assertion holds, identify the context slices in its `U.ClaimScope (G)`. These judgements can change independently.

**4) A G ladder breaks locality and Bridge semantics.**
When exact local senses require translation, an obtaining F.9 Bridge establishes their direct semantic relation while a separate C.2.1 claim states the proposed mapping rule and tolerated loss. There is no canonical way to translate an ordinal G level: the mapped area may be narrower or differently factored. USM translates exact sets only through that bounded claim and keeps A.10 or B.3 reliance separate rather than rewriting G.

**5) A G ladder duplicates ESG guards without adding decision power.**
Expression quality and scope coverage answer different questions. C.2.3 governs expression properties. Explicit guards determine scope coverage, include `gammaTime` only when membership varies with time, and check freshness separately when current. A reported G number cannot replace those predicates.

**Normative directive.**
`U.ClaimScope (G)` **SHALL** remain a **set‑valued USM scope object**; **no ordinal or numeric ladder SHALL be defined** for G. If a profile needs scalar reporting, it MAY publish an explicit **report‑only** proxy **`CoverageMetric(G)`**, but **`CoverageMetric(G)` MUST NOT substitute for `G`** in norms, gates, Bridge semantics, bounded-use claims, or reliance decisions. Authoring and gating **SHOULD** use **required expression properties or justified local formality thresholds** (C.2.3) and **explicit guard predicates** (A.2.6) rather than pseudo‑levels of G.

#### A.2.6:7.5 - Translation across exact local senses

Use translation only when ordinary designation resolution cannot settle the exact local senses needed by the target membership predicate. Then proceed in this order:

1. resolve the source and receiving F.17 `SchemeSenseCell` values and name the exact obtaining F.9 Bridge that relates them;
2. state the proposed scope translation separately: name the source scope, target scheme, source-to-receiving direction, scope-correspondence rule, and tolerated loss, then cite the exact current C.2.1 claim with that Bridge as EntityOfConcern and affirmative polarity for this use;
3. before a guard relies on the claim, require the exact A.10 evidence-provenance relation for this bounded use; ordinary reliance requires `RelianceDisposition=pass`; when an actual named assurance claim is current, require its B.3 `AssuranceResult` for that same use with `disposition=supported-for-use`; and
4. use `translate(Bridge, UseClaim, SourceScope, TargetReferenceScheme)` as the C.29 mathematical representation, or invoke `deriveTranslatedScope` with those same four values when one actual calculation and returned scope are needed.

The Bridge establishes the direct semantic correspondence. The separate claim selects this translation's direction, rule, and tolerance. A Bridge profile, Bridge Card, reference-scheme difference, project label, or slice designator cannot supply that claim or its reliance basis. A missing or non-obtaining Bridge blocks the semantic branch. A missing or non-affirmative use claim blocks reliance. A non-passing A.10 disposition blocks ordinary reliance; when an actual named assurance claim is current, a B.3 result other than `supported-for-use` stops or narrows the assurance-bearing use. None of these outcomes makes an otherwise obtaining Bridge false.

An A.10 `pass`, or a B.3 `AssuranceResult` with `disposition=supported-for-use`, supports only the named use; neither authorizes it. A direct domain rule may require an assurance claim, but it must be stated separately.

Observed mismatch, calibration error, and counterexamples are evidence about the use claim. The permitted loss is the tolerance inside that claim. If the rule and tolerance permit translation only for part of the source scope, identify that part and return its target image. Neither the Bridge nor the claim supplies direct support for adding a slice, and neither makes membership true. The exact `deriveTranslatedScope` application remains an A.6.1 operation application; the claim and reliance basis do not prove that it occurred.

**Which receiving conditions keep a guarantee?** Start with a proposed receiving slice. Under the supported correspondence, recover all source slices that could account for it. Keep dependencies between selectors. If no source slice corresponds, seek other grounds. If the receiving rule requires the guarantee in every compatible case, exclude the receiving slice as soon as one compatible source slice falls outside the supported scope. To include it on these grounds, establish coverage of the entire nonempty set. An unresolved correspondence can leave the decision open.

**Can different arguments supply that coverage?** Under the same correspondence, take each compatible source slice and look for grounds for the same conclusion there (§7.3). If every slice is covered, the conclusion follows whichever slice applies. Translating the separate areas first and then taking their union can lose this result. It asks for one area that covers every compatible slice. If the holder must actually choose how to act, group the possibilities by what the holder will know at that choice. Can one permitted course serve the whole group, and can the holder follow the resulting choices together (§7.2, [A.2.2 §2.1](10-a-2-2---system-capability-conditions-measures-and-fit.md#a2221---method-relative-capability-the-structure-the-holder-can-use))? A different workable action for each hidden case alone gives no such guarantee.

If the receiving process changes, check whether the translated scope covers it. To establish performance separately, trace the reported result back to the quantities and comparisons that determine it. Establish which of them the new process preserves under the receiving conditions. For any that may change, check whether their combined effect can change the decision at the required bound, including equality. A bound that settles the decision can suffice even if the reported value changes.

For a closed source interval `[L,U]`, suppose the source values compatible with reading `t` fill `[t−a,t+b]`, with fixed nonnegative allowances. The lower end must reach at least `L` and the upper end at most `U`. Thus keep exactly `L+a ≤ t ≤ U−b` within the calibrated domain, holding the other conditions fixed. If `a+b > U−L`, no reading qualifies by this rule. If the supplied interval merely encloses the possibilities, fitting it inside the limits suffices. An overhang alone then leaves failure unproved.

#### A.2.6:7.6 - Δ‑Operations (Widen, Narrow, Refit)

**What changes for earlier uses?** Compare the old and proposed scopes on the same interpretation of their slices. Check both directions of inclusion. Which slices would lose coverage? Which would gain it? A single counterexample settles the failure of one inclusion. To establish inclusion you need grounds covering the whole set. If the evidence leaves either inclusion open, say which slices you can decide.

* **ΔG+ (widen).** Monotone expansion: `S proper-subset S-prime`. Every added slice requires direct support under the receiving use; a Bridge and affirmative translation-use claim can define a mapping but supply no such support by themselves.
* **ΔG− (narrow).** Monotone restriction: `S′ ⊂ S`. Often used to remove areas invalidated by new findings.
* **Gains and losses together.** If each scope contains a slice the other lacks, the scopes are incomparable by inclusion. Identify the retained slices, the losses (ΔG−) and the additions (ΔG+). This amounts to narrowing to the intersection and widening from there. The comparison describes the two changes even if no intermediate edition existed. Check which earlier uses lose their grounds and establish direct support for the additions. For retained slices, check whether the claim and its support still hold there.
* **Refit.** A different expression or parameterization designates the same scope after normalization. Refit **MUST preserve membership** on every slice. A change of units can meet that condition.

For a refit, `extension_RS(S_after) = extension_RS(S_before)`. Compare the actual boundary values after unit conversion, rounding or discretization. If even one slice changes membership, use the two inclusion checks above.

**Edition triggers.** A changed extension identifies a different scope value. A changed predicate expression with the same exact extension preserves the scope value but is a content change in the declaration or claim-bearing episteme that carries the expression; its direct governor decides whether another episteme edition is needed.

**Examples of a refit and a loss of coverage.** Under one effective reference scheme, `20 °C <= temperature <= 30 °C` and the exactly converted `293.15 K <= temperature <= 303.15 K` have the same extension and can be related as a refit while designating the same scope. Replacing the inclusive upper boundary with `temperature < 30 °C` removes every slice exactly at `30 °C`; that one membership-boundary change identifies another scope rather than a refit.

**Example of changing both boundaries.** On the same temperature scale, move the supported range from `[20,30]` to `[22,32]` °C, holding the other selectors fixed. A job at 21 °C loses coverage. One at 31 °C needs support for the addition. At 25 °C both scopes cover the job. If the revision also changes the required accuracy, check the performance claim again even there.

**Back to the proposed use.** A change to a claim about a provider's capability can leave the provider's commitments in force. Find out which promised jobs would need a different means of delivery (A.2.2, A.2.8). Conversely, different jobs can arrive under an unchanged scope. To assess delivery, recover the actual cases under the terms for the period (F.12).

#### A.2.6:7.7 - Invariants

* **I-LOCAL.** Interpret membership under the effective reference scheme and exact local senses current to the declaration. Translate only through an obtaining F.9 Bridge plus the separate affirmative C.2.1 claim for that translation; keep A.10 or B.3 reliance outside membership truth.
* **I‑SERIAL.** Intersect essential conditions expressed on the original slice. Adding a necessary condition to a fixed chain can only preserve or narrow its scope.
* **I‑PARALLEL.** A claim supported throughout each of several cases holds throughout their union under the premises used. The additional `SpanUnion` claim requires the independence established in §7.3.
* **I‑WLNK.** **F** describes the required expression properties of the essential constituents and their connecting inferences under C.2:4.3 and C.2.3:15.1. The composition must preserve those properties; a minimum applies only under a justified rule on a shared local ordered scale. **R** follows the justified support-composition model or non-aggregate synthesis under C.2.2:4.3 and B.3:4.4; dependency paths alone supply no default minimum. **G** follows the set rules in A.2.6:7.2 and A.2.6:7.3.
* **I‑IDS.** Idempotence: Intersecting or unioning a set with itself does not change it.
* **I‑EMPTY.** Empty scope is a first‑class value; guards MUST treat it as “not applicable”.

#### A.2.6:7.8 - Empty & Partial Scopes

* **Empty scope (`∅`).** No slice satisfies the declared predicate. A receiving guard stops.
* **Partial scope.** Publishers SHOULD avoid “global” language when actual scope is thin; instead, publish explicit slices and (informatively) coverage hints to guide R assessment.

### A.2.6:8 - Locality, Time & Version Semantics

#### A.2.6:8.1 - Local interpretation without a context container

Interpret a scope predicate under the effective reference scheme and exact local senses named by the claim or scope declaration. Evaluate it against exact `U.ContextSlice` values.

Do not assume that a similarly named selector elsewhere has the same sense. Use ordinary designation resolution when it suffices. Use `translate` only when exact local senses need an obtaining F.9 Bridge and a separate affirmative C.2.1 claim states the proposed translation's direction, rule, and tolerance; establish the current A.10 or B.3 reliance branch before acting on the returned scope.

#### A.2.6:8.2 - Time selector `Γ_time`

When membership depends on time, the scope predicate and target slice name an exact `gammaTime` point, interval, or policy and state which boundary changes a slice from member to non-member or back. Implicit “latest” is forbidden. A time-independent predicate need not inspect `gammaTime`. Keep every selector already declared in the slice schema; do not add a time selector merely to complete a new declaration. Evidence freshness remains a separate R-lane predicate.

#### A.2.6:8.3 - Standards, versions & notations

When a standard, interface, or schema edition affects membership, name the exact edition. A notation change with faithful designation resolution does not change G. If exact local senses require translation, the F.9 Bridge establishes their relation, the separate C.2.1 claim states this translation's rule and tolerance, and A.10 or B.3 governs reliance.

#### A.2.6:8.4 - Determinism of evaluation

For fixed arguments, interpretation basis and rules, a completed membership evaluation gives one reproducible result. A stopped calculation may have no result (§19.3). `false` stops the attempted use. `unknown` cannot establish coverage. Follow §10.1 for the receiving decision.

#### A.2.6:8.5 - Interaction with R (freshness & decay)

For empirical claims and operational capabilities, an evidence-freshness policy can change warranted reliance over time without changing the scope extension. Guards MAY combine “Scope covers” with “Evidence freshness holds” as separate predicates.

### A.2.6:9 - Scope Terminology

**L‑USM‑1 (names).** Use **Claim scope (G)** for epistemes, **Work scope** for capabilities, and **Publication scope** for publication views or forms. Use **Scope** for the common extensional scope value. A scope value is not a characteristic; the source words *applicability*, *envelope*, *generality*, *capability envelope*, or *validity* must be interpreted before selecting either kind.

**L‑USM‑2 (Work and operation).** Use A.15 for performed Work and A.6.1 for operation applications. Use **Work scope** for the set of conditions under which a capability claim is evaluated.

**L‑USM‑3 (Validation).** When a claim concerns Validation Assurance (LA), use its Part B meaning. For a scope object, use the applicable scope name rather than the ambiguous label *validity*.

**L-USM-4 (Domain).** “Domain” is a recognition cue, not a guard input. Name the exact `U.ContextSlice` selectors needed by the membership predicate.

**L-USM-5 (First mention).** On first use in a pattern or working instruction, write “Claim scope (G)” so the F-G-R meaning is recoverable.

### A.2.6:10 - Guard Patterns (ESG & Method–Work)

#### A.2.6:10.1 - Common guard shape

A claim-scope guard starts by evaluating membership:

```text
membershipResult := evaluateMembership(TargetSlice, ClaimScope, InterpretationBasis)
```

Admit the scope condition only when the result is `true`. Stop on `false`. On `unknown`, abstain, obtain the missing input, narrow the attempted use, or apply a separately governed reliance policy. Evaluate any required freshness, formality, time-currentness and assurance conditions separately. The gate decision remains under A.21.

Add a translation branch only when the membership predicate uses exact local senses that ordinary designation resolution cannot align. Require the obtaining F.9 Bridge and the separate affirmative C.2.1 claim for this translation before deriving a scope, then require the current A.10 or B.3 reliance branch before the receiving guard relies on it. A different reference scheme or location label alone is not such a trigger.

#### A.2.6:10.2 - Claim-scope guard family

**EG-1 - Exact membership.**

```text
member(TargetSlice, ClaimScope) = true
```

Name the claim-bearing episteme, `U.ClaimScope`, and target slice. The episteme, scope, and slice remain different values.

**EG-2 - Formality or evidence, only when current.** A receiving state may separately require a C.2.3 condition on expression properties, possibly abbreviated by a justified local threshold, or an A.10 freshness judgment.

**EG-3 - Unknown evaluation.** Bind the exact slice, scope and interpretation basis before invoking the declared operation (§6.0). Where a missing selector resolution, designation resolution or translation input leaves membership undecided, return `unknown` as the result binding of the exact `evaluateMembership` application, or as the result of the directly governed evaluation when no reusable application is current. Abstain or follow the exact receiving reliance policy; do not assert `member = false`. Add a C.2.1 result episteme only when a named receiving use needs the conclusion to persist. Use A.15.PROD only when the current claim is that dated work first constituted that episteme.

**EG-4 - Translation.** When exact local senses differ, require the obtaining F.9 Bridge and the separate affirmative C.2.1 claim naming this scope translation's direction, rule, and tolerance. After the exact A.10 or B.3 branch supports reliance for that use, derive the scope with `deriveTranslatedScope(SourceScope, ExactBridgeOccurrence, ExactUseClaim, TargetReferenceScheme)`, then use that returned scope in `evaluateMembership`. Scheme difference alone does not select this branch.

**EG-5 - Scope-value versus declaration change.** Any change in the extension identifies another `U.ClaimScope`. Check for losses and additions separately (§7.6). A changed predicate expression with the same exact extension is a refit: it preserves the exact scope value and may require another scope declaration or claim-bearing episteme edition under its direct governor. A result-record, table, or selected-structure change alone changes neither the scope value nor its declaration.

#### A.2.6:10.3 - Method–Work guard families (capabilities)

**WG‑1 - WorkScopeCoverage (mandatory).**
Reliance on a holder-ability claim for a Work step requires coverage by the WorkScope that claim designates:

```
WorkScope(holderAbilityClaim) covers JobSlice
```

**WG‑2 - work-measure target set satisfied** (mandatory for deliverables).
Compare the holder's supported performance with the result required on the JobSlice. For a specified number, rate or tolerance, compare compatible measures including the uncertainty that could change the decision. For a named result or grade, apply its success predicate.

```
holder performance on JobSlice satisfies the receiving criterion
```

**WG‑3 - qualification for current reliance** (mandatory for operational use).
Establish whether the grounds for the claim apply at the receiving decision time and to this holder, configuration and work. A governing time window has its own predicate:

```
qualificationWindowHolds(holderAbilityClaim, qualificationWindowPolicy, evaluationTime) = true
```

Where the rule relies on an unchanged configuration or a still-applicable verification, establish that condition. A date limit is needed when the rule makes age or expiry relevant.

**WG-4 - Translation branch for capability use.**

Translate `U.WorkScope` only when its condition predicates use exact local senses that differ from those needed by the job slice. Require the obtaining F.9 Bridge and a separate affirmative C.2.1 claim naming this Work-scope translation's direction, rule, and tolerance; establish the exact A.10 or B.3 reliance branch before the capability guard uses the result. Neither the holder-ability claim nor the job slice supplies a hidden `.Context` field that automatically selects this branch.

Observed mapping loss is evidence about the use claim, and permitted loss is its tolerance. If the claim's rule and tolerance permit translation only for part of the source Work scope, identify that part and return its target image.

**WG‑5 - Δ(WorkScope).**
A wider Work scope admits new conditions for assessing the holder. To rely on deliverability there, establish that the available grounds cover the added conditions. Which operating conditions change in the added jobs? Trace how those conditions affect both what the job requires and what the holder can deliver. An argument that the holder meets the criterion throughout the added range, or an applicable earlier qualification, can cover that range at once. Obtain new evidence where the grounds run out. A membership-preserving refit retains the covered slices.

#### A.2.6:10.4 - Translation guard

Use this branch only after the exact local-sense translation need, the obtaining F.9 Bridge, and the separate affirmative C.2.1 claim for this translation are current. The claim names the source-to-receiving direction, scope-correspondence rule, and tolerated loss. Before the receiving guard relies on it, require the exact passing A.10 branch or, when an actual named assurance claim is current, a B.3 `AssuranceResult` that carries the same bounded use with `disposition=supported-for-use`.

```text
translatedScope := deriveTranslatedScope(SourceScope, ExactBridgeOccurrence, ExactUseClaim, TargetReferenceScheme)
membershipResult := evaluateMembership(TargetSlice, translatedScope, InterpretationBasis)
```

The source claim-bearing episteme designates `SourceScope`. The Bridge relates exact local senses under F.9. The C.2.1 claim supplies this translation's rule and tolerance, and A.10 or B.3 supplies the separate reliance basis. If no exact translated scope was obtained, stop before evaluating membership (§6.0). With a bound scope return `false` if already excluded and `unknown` only if a missing resolution still leaves membership open.

#### A.2.6:10.5 - Time selector

When membership depends on time, name an exact `gammaTime` point, interval, or policy and the boundary that changes membership. Keep every selector already declared in the slice schema, even when this predicate does not inspect it. If a work qualification or evidence-freshness condition varies with time, name its exact evaluation time and interval or policy under that condition's direct governor rather than copying it into scope. For example, `qualificationWindowHolds(holderAbilityClaim, Recertification90d, evaluationTime)` is a separate guard; it is not a scope selector.

Do not write implicit “latest.” Do not add a time selector merely to complete a new slice declaration.

### A.2.6:11 - Archetypal Grounding - Worked Examples

#### A.2.6:11.1 - Claim-scope membership boundary

Claim-bearing episteme `E_adhesive` states that Adhesive X retains at least 85 percent tensile strength on Al6061 throughout a two-hour hold at 120-150 °C, including the 90-minute point, under rig edition `Calib-v3`. It designates claim scope `G_adhesive`.

* `slice_in = {substrate=Al6061, temp=140°C, dwell=90min, rig=Calib-v3}`. `member(slice_in, G_adhesive)` is true.
* `slice_out = {substrate=Al6061, temp=160°C, dwell=90min, rig=Calib-v3}`. Membership is false; the attempted use stops.
* `slice_unknown = slice_in`, evaluated with an interpretation basis whose required rig-edition resolution is unavailable. Evaluation returns `unknown`; it neither excludes the slice nor permits the use.

`LabEvaluator_A` may perform membership-evaluation work through the declared USM operation. When a named audit or replay use needs a judgment to persist, a C.2.1 episteme may record it. A table can display all three rows. If an inference depends on how they represent the scope, check that correspondence (C.29).

The same `G_adhesive` may participate in two independently governed model-applicability relation occurrences and may be referred to by exact applied constraint claims in two A.22 structures. Only a selected obtaining model-applicability occurrence or an exact constraint claim as applied contributes through its corresponding A.22 discriminator; the common scope itself contributes through neither path and neither merges nor identifies the relations or structures. A declared applicability interval in either occurrence description is separate from the actual maximal continuous obtaining extent.

#### A.2.6:11.2 - Translation only when local senses require it

Apply §7.5 to the temperature limit. An assembly use expresses temperature through an exact local calibration sense different from the laboratory sense used in `G_adhesive`. F.9 Bridge `B-lab-assembly-temp` obtains between those two cells under its calibration-correspondence profile; the profile contains no translation-use rule or loss tolerance.

Separate C.2.1 claim `C-adhesive-scope-translation` has that Bridge as EntityOfConcern and affirmative polarity. Its content names use `translate G_adhesive for the assembly membership check`, direction laboratory-to-assembly, the calibration rule for mapping the source interval, and tolerance `no selector-meaning loss and at most 2 °C boundary uncertainty`.

Use that translation only while A.10 relation `EP-adhesive-scope-translation` connects the claim and that bounded use to evidence record `CalibrationComparisonRecord.Calib-v3-to-AssemblyCalibration-v5.2026-07-25`. Provenance edge `CalibrationComparisonRecord.Calib-v3-to-AssemblyCalibration-v5.2026-07-25 --carriedBy--> CalibrationComparisonRegister.Calib-v3-to-AssemblyCalibration-v5.2026-07-25.csv` names its carrier. The window runs from `2026-07-25` through `2026-10-23` and closes earlier if either calibration edition, the mapping rule, or the 2 °C tolerance changes.

Check that the comparison actually supports the correspondence and the 2 °C tolerance for this use. In this case the record does so. If the record, carrier or provenance edge is missing or stale or the window closes, stop and reopen the check. Use the translation only with A.10 `RelianceDisposition=pass` for this bounded use. This path supports neither reverse use, wider mapping, assurance nor a claim that either operation occurred.

For this worked case, let the named calibration rule associate each assembly reading `t` with possible laboratory temperatures in `[t−2,t+2]°C`, throughout the range being considered. Let the acceptance rule require this whole interval to lie within the supported laboratory range `[120,150]°C`. Then `t−2 ≥ 120` and `t+2 ≤ 150`, so the accepted assembly readings are `[122,148]°C`.

These are assumptions of this example; a boundary-uncertainty limit alone does not supply the calibration rule or the acceptance rule. With the other selectors preserved, the actual A.6.1 application `deriveTranslatedScope(G_adhesive, B-lab-assembly-temp, C-adhesive-scope-translation, AssemblyReferenceScheme)` returns the scope with this temperature range. The receiving membership evaluation uses that scope.

If the receiving use merely uses another designation for the same sense under an ordinary resolvable reference scheme, introduce no Bridge, use claim, or translation.

#### A.2.6:11.3 - Capability: robotic weld Work scope

A decision to rely on a capability can turn on two different questions. Do the conditions of the proposed job fall within those covered by the capability claim? Is the evidence still qualified for this decision at the time it is made? Inspect the job for the first question and the applicable qualification rule for the second. In this welding example an unchanged job can receive a different reliance decision as its certificate ages.

* **Context:** `RobotCell‑Weld@2026`.
* **Holder and ability claim:** `WeldRobot_3`; `WeldAbilityClaim` states that this System can weld seam W at bead width 2.5 ± 0.3 mm and cycle ≤ 12 s under the conditions below.
* **Work scope:** `{humidity<60 %, current∈[35,45]A, wire=ER70S‑6, controller=FW‑2.1}`.
* **Job slice:** `{humidity=55 %, current=40A, wire=ER70S‑6, controller=FW‑2.1}`. The job requires seam W with bead width 2.5 ± 0.4 mm and cycle time at most 13 s.
* **Qualification policy:** in this example, `Recertification90d` considers reliance on `WeldAbilityClaim` qualified for 90 days from the certification date recorded in the controller certificate.
* **Qualification evaluation time:** `2026-07-25`, outside the Work-scope tuple.
* **Guards (WG‑1..3):** coverage **true**; measures satisfied; `qualificationWindowHolds(WeldAbilityClaim, Recertification90d, 2026-07-25)` is **true** because certification occurred on `2026-05-26`.
* **Outcome:** the capability-related guards pass for this Work. Authority, assignment state and other required entry conditions remain separate.

Controller certificate age does not change Work-scope membership in this case. When the 90-day qualification condition fails, WG-3 stops operational use without removing the Job slice from the scope.

#### A.2.6:11.4 - Serial intersection (API + dataset compatibility)

* **Claim A (API Standard):** `v2.3` request schema with constraint “idempotent under retry”.
* **Claim B (Dataset cohort):** “metrics valid for cohort K with schema `ds‑14`”.
* **Same-slice question.** Suppose the decision is whether the API and metric claims both apply to one installation. Specify its API version, cohort and dataset edition. Assume the installation conforms to the specified retry rule. The slice `{api=v2.3, cohort=K, schema=ds‑14}` meets the two stated conditions. Changing only the schema to `ds‑15` takes it outside the dataset scope.
* **Successive stages.** Suppose the service must compute a valid metric for each accepted request by noon. For requests from cohort K, suppose the service produces `ds‑15` with the required measurements and permitted retries preserve the intended effect. Idempotence alone leaves the output schema open. A converter that preserves cohort membership and the required measurements and produces `ds‑14` can make that output usable. For the noon promise, establish also that the service can get the compatible dataset to the metric stage and finish the calculation by noon in every allowed history. A bound on the full time, including permitted retries, queueing and conversion, can suffice if the needed resources and choices are available. If retries may continue past noon, compatibility remains warranted. One reachable completed calculation can establish feasibility on its slice. Return the conclusion that answers the commission.

#### A.2.6:11.5 - Parallel support (SpanUnion) in a safety case

Which situations does at least one line of evidence cover, and could one shared error undermine both lines? To answer the first question, find a warranted basis for each case on which the user relies. To assess independence, trace the sources on which those grounds depend. In the braking example, surface and speed delimit the cases, and the calibration records matter to the independence question.

* **Line L1:** tests on **dry asphalt** support braking property; scope `S1={surface=dry, speed≤50 km/h}`.
* **Line L2:** simulations for **wet asphalt**; scope `S2={surface=wet, speed≤40 km/h}`.
* **Independence basis:** partition `P-braking` identifies complete disjoint essential-component sets for this braking claim: L1 uses `DryTrackTestRecord` and `DryRigCalibration`; L2 uses `WetBrakeModel`, `WetValidationRecord`, and `WetRigCalibration`.
* **Published scope:** `SpanUnion({S1,S2})` = `{(dry, ≤50), (wet, ≤40)}`, with reference to `P-braking`.
* **Guard:** allowed; union does **not** include `(wet, 45)` because not supported.

If both lines rely on `CalibrationRecord-Q`, establish that its calibration is valid for each claimed range and that the respective test and simulation warrant the braking property there. Those grounds can establish the property on dry asphalt up to 50 km/h and wet asphalt up to 40 km/h by cases. They leave wet asphalt at 45 km/h outside the supported area. A defect in the shared calibration may undermine both conclusions. The disjointness required for P-UNION fails even when this ordinary coverage argument succeeds.

#### A.2.6:11.6 - ML model deployment with different local feature senses

Can an evaluation made in one setting support a decision in another? Identify what was evaluated, which conditions its result depends on and what the target changes. A translation of an input can preserve its interpretation while the computation using that input changes. Here both the feature sense and the pipeline named by the target differ from those in the training evaluation.

* **Model claim:** “AUC >= 0.92 on cohort K, pipeline P, feature sense `Training.F`.”
* **Claim scope:** `{cohort=K, pipeline=P, exactLocalSense=Training.F}`. No `gammaTime` selector is present because this example does not claim that model applicability changes with the slice time.
* **Target slice:** product `On-Device@v7`, pipeline `P-prime`, feature sense `Device.F-prime`.
* **Translation trigger:** ordinary designation resolution fails because `Training.F` and `Device.F-prime` have different declared semantics, not merely different labels. F.9 Bridge `B-training-device-feature` obtains between those cells under a lossy-subset correspondence profile; the profile carries no device-use rule or tolerance.
* **Bounded translation claim:** current C.2.1 claim `C-device-feature-scope-translation` has that Bridge as EntityOfConcern and affirmative polarity. It names use `translate the training claim scope for the On-Device@v7 membership check`, direction training-to-device, the subset-mapping rule, and tolerance `no feature-kind substitution and no target slice outside the tested mapped subset`.
* **Evidence and reliance:** Before translating, verify that A.10 relation `EP-device-feature-scope-translation` connects claim `C-device-feature-scope-translation` and this bounded use to both records below. Check that the findings support the training claim and the proposed correspondence within the specified loss tolerance.
  * **Mapping evidence:** `MappingTestRecord.TrainingF-to-DeviceFprime.OnDevice-v7.2026-07-25`, with carrier edge `MappingTestRecord.TrainingF-to-DeviceFprime.OnDevice-v7.2026-07-25 --carriedBy--> MappingTestReport.TrainingF-to-DeviceFprime.OnDevice-v7.2026-07-25.json`.
  * **Training evidence:** `TrainingEvaluationEvidence.K-P-TrainingF.2026-07-25`, with carrier edge `TrainingEvaluationEvidence.K-P-TrainingF.2026-07-25 --carriedBy--> TrainingEvaluationReport.K-P-TrainingF.2026-07-25.json`.
  * **Window and stop:** the 180-day window runs from `2026-07-25` up to but excluding `2027-01-21` and closes earlier if pipeline `P` or `P-prime`, either feature-sense edition, or the tested mapped subset changes. If a record, carrier, or edge is missing or stale, the window closes, or a named dependency changes, stop before translation and reopen the check. Proceed only with A.10 `RelianceDisposition=pass` for this bounded use.
  * **Boundary:** the path supports neither feature-kind substitution, a target outside the tested subset, material release or assurance, nor a claim that deployment occurred. No assurance claim is made; a material release use stays with its direct release rule, and an actual assurance claim uses B.3.
* **Guard:** bind `translatedScope := deriveTranslatedScope(G, B-training-device-feature, C-device-feature-scope-translation, ProductReferenceScheme)`, then evaluate `evaluateMembership(TargetSlice, translatedScope, InterpretationBasis)`; separately require the chosen formality predicate. The translated scope covers only the tested mapped subset.
* **Outcome:** admit only a target slice in the returned subset after checking every relevant selector, including the pipeline. A justified mapping from `Training.F` to `Device.F-prime` establishes only the feature part. If the claim requires pipeline P and P-prime falls outside that condition, the target is outside the translated scope. If the question is whether P-prime also attains the performance bound, look for grounds that it preserves the relevant scoring behavior on the specified cohort or for an evaluation of P-prime. For ordinary empirical binary ROC AUC, use the same labelled cases and finite nonnegative weights, with positive total weight in each class. Compare each positive case with each negative one. Count 1 if the positive scores higher, ½ for a tie and 0 otherwise. AUC is the mean of those values weighted by the product of the two case weights. If both pipelines give the same comparison for every pair, they give the same AUC. If any change, recompute or bound the mean and compare it with 0.92. Until grounds for the bound are available, the training result leaves that performance question open.

### A.2.6:12 - Bias-Annotation

USM counters three recurring biases. First, a vague domain phrase can imply universal applicability. Identify the applicable `U.ContextSlice`. Second, readers may mistake an abstraction level or amount of detail for a wider scope. Establish scope by its context slices. Third, publication convenience can suggest permission to widen a claim. `U.PublicationScope` bounds the publication surface, while `U.ClaimScope` and `U.WorkScope` govern their respective uses.

### A.2.6:13 - Conformance Checklist (USM)

| ID | Requirement |
| --- | --- |
| **CC-USM-1 Exact values.** | For each membership test name one exact scope and one exact `U.ContextSlice` (§7.1 for coverage by cases); do not substitute a context label, domain phrase, table, or selected structure. |
| **CC-USM-2 Sole delimitation predicate.** | `member(slice, scope)` is the primitive delimitation semantics. `ScopeDelimitationRelation`, `ScopeDelimitationMode`, and `ScopeDelimitationInterval` are absent. |
| **CC-USM-3 Included, excluded, unknown.** | True admits the scope condition, false stops it, and unknown reports an undecided evaluation rather than exclusion. |
| **CC-USM-4 Evaluation separation.** | The acting system, method, dated evaluation work, direct relation or A.6.1 binding, optional C.2.1 result episteme, and evidence use remain separate from predicate truth. An `unknown` result binding does not require that episteme; A.15.PROD applies only to a separately current identity-inception claim. |
| **CC-USM-5 No membership occurrence by default.** | A.2.6 admits no membership-relation kind. A receiving use requiring occurrence identity needs an independently admitted direct relation with exact participant meanings, obtaining condition, recurrence rule and occurrence identity under A.6.REL. |
| **CC-USM-6 Structure separation.** | A bare scope, slice, membership outcome, or displayed boundary never enters A.22 identity. An exact `U.ClaimScope` remains a participant of its independently governed `ModelApplicabilityRelation`; selecting that exact occurrence contributes through the relation-occurrence discriminator. Separately, an exact applied constraint claim may refer to that scope and contribute through the applied-constraint discriminator. Neither path makes the scope a constituent, a membership occurrence, or a second delimiter. |
| **CC-USM-7 Applicability interval.** | One exact `U.ClaimScope` participates in `ModelApplicabilityRelation`; a declared interval stays in assertion or occurrence-description content, while the actual occurrence extent is derived from maximal continuous obtaining. |
| **CC-USM-8 Set algebra.** | Combine conditions on the same slice. For successive stages establish compatibility of the required intermediate outcomes. For a promised output, apply §7.2 to establish completion and any deadline across the histories allowed by the promise, under the decisions and information available to the performers. Coverage by cases retains shared premises. A claim of independently supported areas through `spanUnion` meets §7.3. Use §7.6 to check both inclusions, including changes with losses and additions. A refit preserves the extension. |
| **CC-USM-9 Translation boundary.** | `translate` uses an exact obtaining F.9 Bridge plus a separate affirmative C.2.1 claim naming the use, direction, rule, and tolerance. A receiving guard requires A.10 `pass` for ordinary reliance or, when an actual named assurance claim is current, a B.3 `AssuranceResult` for the same use with `disposition=supported-for-use`; scheme or label difference, a profile, or a card supplies none of these. |
| **CC-USM-10 Representation boundary.** | A set expression, query, table, graph, or diagram is a C.29 representation of an independently identified scope or evaluation result. |
| **CC-USM-11 Time only when material.** | Name `gammaTime` and its membership boundary when time changes membership; never use implicit “latest.” A time-independent predicate need not inspect `gammaTime`; retain every selector already declared in the slice, and do not add one merely to complete a new declaration. |
| **CC-USM-12 Separate reliance.** | Evaluate any required freshness, formality, time-currentness and assurance conditions separately from membership. The gate decision remains under A.21. A.10 governs ordinary reliance on a cross-scheme translation claim; B.3 applies only to an actual named assurance claim. Either result supports only its named use; neither authorizes that use. `unknown` remains an evaluation result used by the receiving guard; it does not change the scope. |
| **CC-USM-13 Publication and capability specializations.** | `U.WorkScope` and `U.PublicationScope` reuse the same value and membership boundary; their measures, qualification, publication, and carrier relations remain separately governed. |

### A.2.6:14 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it is wrong | Repair |
| --- | --- | --- |
| Context label as membership | A project, room, domain, or model-use label does not supply the exact slice selectors. | Name the exact `U.ContextSlice` and evaluate `member(slice, scope)`. |
| Evaluation-created membership | Performing work or writing a positive result is treated as making membership true. | Keep predicate truth, evaluation work, result episteme, and evidence separate. |
| Unknown as excluded | Missing data is coerced to false. | Bind the required inputs first (§6.0). When evaluation returns `unknown`, abstain, narrow the use, or obtain the missing input. Persist the judgement only when a named receiving use needs a C.2.1 episteme. |
| `ScopeDelimitationRelation` rebound | Included and excluded slices are reified as direct occurrences. | Use the primitive membership predicate; admit no occurrence without the full A.6.REL identity settlement. |
| Unbounded complement object | Every non-member is gathered into an exclusion entity. | State predicate false for the tested slice; do not materialize the complement. |
| Table-created obtaining | A row, edge, query result, or diagram is treated as membership or scope identity. | Check how the row or edge was obtained (C.29). Did the author list every covered case, only jobs inspected, or only successful checks? Where entries exist, trace one to the declaration or evaluation it represents. Before inferring anything from an omission, even from an empty table, establish whether every qualifying case would have appeared. |
| Scope-as-structure | A bare scope, slice, membership outcome, or displayed boundary is treated as an A.22 constituent or identity discriminator. | Keep the exact `U.ClaimScope` as a participant of its independently governed `ModelApplicabilityRelation`: only a selected exact occurrence contributes through the relation-occurrence discriminator. If an exact applied constraint claim refers to that scope, the claim contributes separately through the applied-constraint discriminator. The bare scope contributes through neither path and is never copied as a second delimiter. |
| Interval-as-participant | A declared applicability interval is copied into the direct relation signature. | Keep it in assertion or description content and derive actual extent from continuous obtaining. |
| Silent translation | A different scheme, label, or location automatically invokes a Bridge or lets the Bridge define the receiving use. | Translate only after naming exact local senses, an obtaining F.9 Bridge, a separate affirmative C.2.1 claim for the direction, rule, and tolerance, and the current A.10 or B.3 reliance branch. |
| Implicit “latest” | A time-dependent predicate cannot be reproduced. | Name the temporal selector and its membership boundary when time matters; keep every selector already declared in the slice. |
| Unsupported scope combination | Two local tests are treated as an end-to-end guarantee, or two cases using one premise as independent evidence. | Trace the reachable outputs to the next stage’s conditions. For a delivery guarantee, show that the available way of operating the chain reaches the result on every admissible history within any promised time. For case coverage, justify every included slice and identify shared premises. Use `SpanUnion` for independent lines only under §7.3. |

### A.2.6:15 - Consequences

A correct USM use makes scope checks reproducible: every judgment names an exact scope and slice, and true, false, and unknown evaluation results have different actions. Translation appears only for exact local senses after an obtaining F.9 Bridge, a separate affirmative C.2.1 claim about the proposed translation, and its current A.10 or B.3 reliance branch are distinguished. The cost is naming the selectors, mapping rule, tolerated loss, and evidence that affect the receiving use while keeping membership truth, operation application, result epistemes, representations, model applicability, and structure separate.

### A.2.6:16 - Playbooks (Informative)

#### A.2.6:16.1 - Using a scope

1. **Name the claim and exact scope.** If you have only a label or table, follow it back to the rule that put a job there (§14). Find the claim and its stated limits before judging coverage. If those limits are missing, distinguish any proposed scope from what the author actually claimed.
2. **Identify the possible target slices.** For an uncertain target, establish what holds across the possibilities (§7.1). Identify the actual slice when needed. For each application of `evaluateMembership`, bind one full independently identified slice as `targetSlice` and put the selector resolutions and translation inputs needed by this evaluation in `interpretationBasis`.
3. **Translate only when needed.** Use ordinary designation resolution first. If the membership predicate needs translation between exact local senses, name the obtaining F.9 Bridge and the separate affirmative C.2.1 claim for this translation's direction, rule, and tolerance. Derive the scope for the target reference scheme and establish its A.10 or B.3 reliance branch before using the returned scope.
4. **Evaluate membership.** Use the returned translated scope when step 3 derived one; otherwise use the named scope. True admits the scope condition; false stops it; unknown calls for abstention, obtaining the missing input, or narrowing the attempted use.
5. **Keep other checks separate.** Evaluate any required freshness, formality, time-currentness and assurance conditions separately, along with capability measures and qualification when required. The gate decision remains under A.21.
6. **Persist only what the use needs.** A C.2.1 result episteme may record the judgment when a named receiving use needs it to persist; a C.29 table may display it. Use A.15.PROD only when the current claim is that the work first constituted that episteme.

#### A.2.6:16.2 - Declaring and combining scopes

* **Make membership conditions explicit.** Start with the claim or use you want to cover. Trace the proposed or observed work, the argument for the claim or the intended publication back to the conditions each requires. Include restrictions on who may use the publication (§6.5). Vary conditions together where necessary. Recheck any premise that could fail. Supply other grounds there or limit the claim. Name the parameters, ranges and standard editions that affect membership. Ordinary prose can express the predicate when its meaning is recoverable; name `gammaTime` only when time affects membership.
* **Factor common conditions.** Use Refit to normalize units and factor shared predicates while preserving membership.
* **Combine scopes for the claim you need.** Intersect conditions on the same original slice. Where one stage feeds another, trace reachable outputs and check completion for a promised delivery (§7.2). To cover cases, justify the same conclusion in each, retaining any common premises. For a **SpanUnion** also establish and document independence (§7.3).
* **Publish supported scope.** Identify lost uses and justify every added slice (ΔG+), including in a revision that also removes slices.
* **Prepare needed translations.** When the receiving use needs a translation, establish the F.9 Bridge, then state the proposed use with its direction, mapping rule, tolerated loss and evidence plan. Establish the §7.5 reliance condition before using the mapping.

#### A.2.6:16.3 - Minimal DSL snippet for scope blocks (illustrative)

In the adhesive test, compare the temperature and hold time covered by the claim with the rule about the age of evidence used to assess it. They constrain different decisions.

```
claimScope:
  effectiveReferenceScheme: MaterialsLabScheme@2026
  Standards:
    - rig: Calib-v3
  env:
    substrate: Al6061
    temp: [120, 150] # °C
    dwell: { max: "2h" }
receivingGuards:
  evidenceProvenanceUse:
    relevance_window_days: 365 # A.10/R guard, not Claim scope
```

The specification does not mandate a particular syntax.

#### A.2.6:16.4 - Profiles as Scope configurations (informative)
**Idea.** A **Scope profile** is a **named, editioned configuration** that expands to a concrete `U.Scope` predicate block (over `U.ContextSlice`), used to avoid repetition and to keep declarations consistent across carriers.

**Rules.**
* **P1 (Expansion).** Profiles are macros: guards **MUST** expand them to explicit predicates before evaluating `Scope covers TargetSlice`.
* **P2 (Edition).** Profiles are editioned. A changed predicate expression changes the profile declaration even when the exact scope extension is preserved; a changed extension additionally identifies another scope value.
* **P3 (Explicit widening).** A profile update MUST NOT silently add slices to a published scope. It MUST make the additions (ΔG+) explicit in each affected publication even when the update also removes slices (§7.6).
* **P4 (Translation awareness).** If a profile expands to predicates whose exact local senses require translation, name the obtaining F.9 Bridge and the separate affirmative C.2.1 claim for that translation's direction, rule, and tolerance. The receiving guard must recover the current A.10 or B.3 reliance branch; a different label, scheme, profile, or Bridge Card alone is insufficient.
* **P5 (No hidden context container).** A profile expands to predicates; it is not a context object, scope pattern, or additional scope kind.

**Examples (illustrative).**
- An engineering team defines `Ops-Lab-v3` as a profile pinning standard editions and environment selectors. It leaves `LabEvidenceRelevanceWindow365d` to the receiving A.10/R guard and contains no `gammaTime`, because evidence age does not change scope membership.
- A field team defines `WinterCampaign-v1` with `gammaTime in [2026-11-01, 2027-03-31]` because the scope predicate admits only slices during the declared winter campaign; a slice before or after those boundaries is a non-member.
- A publication stack defines `TechCard‑Lite@Σ` as a profile that **narrows** `U.PublicationScope` to slices where required pins are available.

### A.2.6:17 - Governance Hooks & Audits

#### A.2.6:17.1 - Durable audit evidence, when needed

When a scope-aware decision needs durable audit evidence, its C.2.1 result episteme may name:

* **Using object and exact scope.** The claim-bearing episteme, qualified holder-ability claim, or publication object designates or uses the exact scope.
* **Exact target slice.** Designate the independently identified slice with its complete declared selector schema and values. Bind the full slice as `targetSlice`; put the selector resolutions and translation inputs needed by this evaluation in `interpretationBasis`. Include `gammaTime` in the schema only when that temporal selector is part of the exact slice being evaluated.
* **Evaluation outcome.** Record `true`, `false`, or `unknown`, plus the evaluation method or work occurrence when replay needs it.
* **Separate guard outcomes.** Record work measures, qualification windows, formality, or freshness only when the receiving use checks them; none is membership.
* **Translation evidence, only when triggered.** Name the exact obtaining F.9 Bridge, the separate C.2.1 claim with its polarity, use, direction, rule, and tolerance, and the exact A.10 or B.3 reliance branch. Record any observed loss as evidence rather than a Bridge identity field.
* **Scope change.** Which slices did the revision add or remove? It may have done both. If you report a refit, establish that the extension is unchanged (§7.6).

#### A.2.6:17.2 - Illustrative USM use configurations

The following descriptions identify different uses; select the one needed by the receiving task.

* **USM-Ready.** Exact scope and slice values are declared; use the declarations to determine what belongs. Identify any claim about an evaluation, its evidence, the representation or a selected structure from the additional facts it needs (§6.3).
* **USM-Guarded.** Guards evaluate exact Claim scope or Work scope membership, including `gammaTime` in the scope predicate only when time changes membership. Measures, qualification, and freshness remain separate checks.
* **USM-Auditable.** Durable result epistemes identify the exact scope, slice, and evaluation result. When translation was triggered, they cite the obtaining F.9 Bridge, separate bounded-use claim, and current A.10 or B.3 reliance.
* **USM‑Composed.** Serial intersection and SpanUnion are implemented in composition tooling.

#### A.2.6:17.3 - Audit checklist (informative)

* Does each guard **name** a concrete **TargetSlice**?
* Is **membership** reproducibly evaluable from the exact declared predicate and required inputs?
* Are **freshness** and **coverage** separate predicates?
* When exact local-sense translation was required, are the obtaining F.9 Bridge, separate C.2.1 use claim, direction, rule, tolerance, polarity, and current A.10 or B.3 reliance branch named?
* Which cases cover the requested area, which premises do they share, and does the use call for an independent line of support?

#### A.2.6:17.4 - Risk controls (informative)

* **Silent widening.** Review every addition (ΔG+), including additions masked by losses elsewhere. Flag any added slice without direct support. A Bridge may translate supported conditions but does not supply support.
* **Opaque slices.** Disallow “domain” placeholders; enforce addressable selectors.
* **Time drift.** Require an exact `gammaTime` boundary only when the scope predicate itself changes membership across time; keep qualification, calibration, recertification, data-age, and evidence-freshness windows under their direct guards.

### A.2.6:18 - Extended FAQ (informative)

**Q1. Is “Claim scope” the same as “domain”?**
**No.** “Domain” is descriptive and often fuzzy. Claim scope is addressable: it supplies an exact predicate over the `U.ContextSlice` selectors that determine membership, including `gammaTime` only when the predicate changes membership across time. Guards reference the exact slice, not a generic domain.

**Q2. How do we express partial coverage across different cohorts or platforms?**
Express each cohort or platform as a scope and establish the same conclusion under its actual conditions. Their union describes the covered cases, including overlap, even when a common premise supports several. Retain that premise and exclude slices that no case covers. When the commission also calls for independently supported areas, use **SpanUnion({Sᵢ})** only with the §7.3 independence basis.

**Q3. Can raising F (formalizing) widen G?**
Formalization alone does not widen scope. Widening requires a changed extension and direct support for every added slice under §7.6; changing only the expression can preserve the same scope.

**Q4. What is the difference between Work scope and SLOs?**
**Work scope** names the work conditions covered by the holder's ability claim; **SLO targets** name required performance levels. At use time, check scope coverage and compare the claimed performance bounds with those targets, together with the required qualification check (WG‑1..3).

**Q5. Can we assign numeric coverage to G?**
Not normatively. G is set‑valued. You MAY attach an **informative**, explicitly declared **`CoverageMetric(G)`** (e.g., a proportion under a pinned policy) to aid **R** assessment, but guards use set membership and **`CoverageMetric(G)` MUST NOT replace `G`**.

**Q6. How do we handle “latest data” scopes?**
First decide what “latest” is doing. If 90 days limits the age of the evidence you can rely on, apply that window to the A.10 evidence-provenance path at use time. If the claim itself covers only jobs using input data at most 90 days old, include that condition in its scope. Both limits can apply. Put `gammaTime` in the scope only when claim applicability itself changes with the slice time, and state the membership boundary—for example, slices whose observation time falls outside the declared interval are non-members. The word “latest” alone supplies neither boundary.

**Q7. How do we use a scope with differently named slice selectors?**
First resolve whether the designations refer to the same values under the effective reference scheme. If exact local senses differ and membership must be expressed across them, name the obtaining F.9 Bridge. Then state the separate affirmative C.2.1 claim for the proposed translation's direction, mapping rule, and tolerated loss, establish the exact A.10 or B.3 reliance branch, and evaluate the scope returned by `deriveTranslatedScope`.

**Q8. How do we record abstraction or detail alongside scope?**
Use `KindAT` (C.3.5) for the intended treatment of one local kind, and `Detail (D)` for the chosen detail or resolution. Use B.5.MR when comparing the assertions of two models at different levels of abstraction. Use the set of applicable context slices for Claim scope or Work scope.

**Q9. Can a capability’s Work scope be broader than a predecessor claim’s Claim scope on a dependency path?**
Claim scope bounds where a claim holds. Work scope bounds the work conditions of a qualified ability claim. Express both scopes in terms of the same original slices before taking their intersection. If one stage supplies a later stage’s input, use §7.2 to check which reachable outputs the later stage can use and examine completion when delivery is promised. The extension of one local scope alone leaves the other stage’s applicability open.

**Q10. When does an empty scope make sense?**
No slice satisfies the declared predicate, so the receiving guard stops. This may occur during early drafting or after a refutation.

### A.2.6:19 - Annexes (informative)

#### A.2.6:19.1 - Source wording -> USM dictionary

| Source wording                      | USM term                                                 |
| ----------------------------------- | -------------------------------------------------------- |
| applicability (of a claim)          | **Claim scope (G)**                                      |
| envelope (of a requirement/spec) | **Claim scope** where it delimits the cases to which a particular assertion applies. For a holder’s qualified ability, use **Work scope** for the jobs covered. Keep the performance target separate (§6). |
| generality G                        | **Claim scope (G)**                                      |
| capability envelope                 | **Work scope**                                           |
| validity (when it denotes a scope condition) | **Claim scope** or **Work scope**, according to the receiving use |
| operational applicability | **Work scope** for the jobs covered by a qualified ability claim. For the operating situations to which a statement applies, use **Claim scope**. |
| publication or view applicability      | **Publication scope**                                    |

Interpret these source terms in their own use. In a guard or conformance claim, identify the exact FPF scope kind and membership predicate.

#### A.2.6:19.2 - Minimal data model hints

**ContextSlice tuple (suggested keys):**
`effectiveReferenceScheme`, one exact `declaredSelectorSchema`, the values of every selector in that schema, and optional selector families such as `exactLocalSenseRefs`, `standardOrInterfaceEditions`, `environmentOrPlatformSelectors`, `cohortOrJurisdictionSelectors`, and `gammaTime` when that selector belongs to the declared schema. A scope predicate declares which projection it inspects; it does not define the tuple's identity.

**Claim-scope predicate block:**
`assumptions`, `cohorts`, `platformOrStandardEditions`, `environmentSelectors`, `exactLocalSenseRefs?`, and `gammaTime?` when time changes membership.

**Work-scope predicate block:**
`environmentSelectors`, `platformOrStandardEditions`, `resourceRegimeSelectors`, `exactLocalSenseRefs?`, and `gammaTime?` when time changes membership.

**Publication-scope predicate block:**
the exact audience, interface, availability, and other selectors that restrict publication use, always within the underlying claim or work scope established under the applicable composition rule in §7.

**Separate use-time guard:**
work-measure targets, qualification windows, evidence freshness, and any decision threshold. These are not fields of the scope value.

The specification does not mandate a concrete serialization.

#### A.2.6:19.3 - Pseudocode membership evaluation (illustrative)

```python
def evaluate_membership(scope, target_slice, interpretation_basis):
    known = interpretation_basis.resolved_values_for(scope, target_slice)
    remaining = scope.predicate.simplify(target_slice, known)
    if remaining.is_constant():
        return TRUE if remaining.value else FALSE
    if remaining.needs_missing_resolution():
        return UNKNOWN
    raise IncompleteEvaluation
```

Bind all three arguments first (§6.0). Resolve selector designations and translation inputs under that basis. Simplify with the predicate’s decision rules for this scope and the values obtained. A constant result here means the rules settle the truth value. For a conjunction, one failed requirement returns `FALSE` and joint satisfaction returns `TRUE`. Use any established dependencies too. Use this sketch where the rules can decide the residual conditions or identify which missing resolutions still prevent a decision. Failure to complete a calculation is no membership result. In §11.1 the unresolved rig token matters at 140 °C. At 160 °C temperature alone excludes the slice. The evaluation does not alter the slice or the bivalent membership predicate.

### A.2.6:20 - Rationale

USM expresses the set-valued conditions under which a claim, qualified ability claim or publication may be used. Membership makes those conditions composable while preserving the F/G/R distinction. When local senses require translation, F.9 supplies the Bridge, C.2.1 the separate claim about this use, and A.10 or B.3 the applicable reliance basis; A.2.6 governs the scope calculation and membership question.

A stated domain condition and its calibration calculation can answer a standalone mathematical applicability question. For the adhesive, apply the calibration rule and compare the resulting interval with the supported range. When that result is used by an FPF rule requiring scope membership, identify the condition as the required scope value, identify the target slice and perform the guard. Capability gating uses `U.WorkScope` and the other conditions of §10.3; claim use follows its Claim-scope guard. Neither case requires an additional result record unless the receiving use needs one.

A reusable scope lets later users compare covered slices, intersect conditions for one slice, describe coverage by cases, or translate a result under declared rules. In §11.4 the common-slice question needs one installation with the specified API version, cohort and dataset edition. In the successive-stage case, an adapter can establish compatibility at the handover. The promise to deliver the metric by noon also needs grounds that the whole chain will finish by then under the available operating policy. Each applicability or performance claim and its warrant keeps its own grounds.

#### A.2.6:20.1 - SoTA-Echoing - Source distinctions and scope terminology

> **Intent.** This annex compares **USM** terms with usage in the sources below and explains the **Unified Tech** and **Plain** names used in A.2.6.

##### A.2.6:20.1.1 - Comparison basis

**Compared sources and the passages used here:**

1. [ISO's published scope for ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), *Software, systems and enterprise — Architecture description*.
2. [OMG Essence 1.2](https://www.omg.org/spec/Essence/1.2/PDF), October 2018, §9.3.3.5–9.3.3.7 and §9.3.4.9–9.3.4.11.
3. [NIST AI 100-1, *AI RMF 1.0*](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), January 2023, §3.1 and §5.2/MAP.
4. [FDA, *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*](https://www.fda.gov/media/154985/download), final guidance, 17 November 2023, §IV and §VI.A, including definitions attributed there to ASME V&V 40–2018.
5. [W3C SHACL](https://www.w3.org/TR/2017/REC-shacl-20170720/), Recommendation, 20 July 2017, §2.1.2–2.1.3; [SHACL Advanced Features](https://www.w3.org/TR/2017/NOTE-shacl-af-20170608/), Working Group Note, 8 June 2017, §3.
6. W3C OWL 2 Second Editions, Recommendations, 11 December 2012: [*Direct Semantics*](https://www.w3.org/TR/2012/REC-owl2-direct-semantics-20121211/), §2.2–2.2.3 and §2.3.2–2.3.3; [*Structural Specification and Functional-Style Syntax*](https://www.w3.org/TR/2012/REC-owl2-syntax-20121211/), §3.1–3.4.
7. IETF BCP 14: [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html), March 1997, as clarified by [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html), May 2017, §2.
8. [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf), 21 July 2017, §1, §4, §6, §8 and §10, describing use of RTCA DO-178C, DO-333 and DO-330 (13 December 2011).
9. ISO's published scope summaries for ISO 26262 [Part 1: Vocabulary](https://www.iso.org/standard/68383.html), [Part 3: Concept phase](https://www.iso.org/standard/68385.html) and [Part 9: ASIL-oriented and safety-oriented analyses](https://www.iso.org/standard/68391.html), second editions, December 2018.
10. IEC's [*Overview of IEC 61508 & Functional Safety*](https://assets.iec.ch/public/acos/IEC%2061508%20%26%20Functional%20Safety-2022.pdf), 2022, slides 9–18, alongside its [IEC 61508-1:2010 edition 2 description](https://webstore.iec.ch/en/publication/5515); HSE's older [*Control systems*](https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm), “Proof testing”, for the effect of test intervals on a failure claim.
11. ACM Artifact Review and Badging v1.1 as applied in [SIGSIM PADS 2022](https://sigsim.acm.org/conf/pads/2022/blog/artifact-evaluation/) and [CCS 2025](https://sigsac.hosting.acm.org/ccs/CCS2025/call-for-artifacts/), “Evaluation Criteria and Badges” and “Packaging Artifacts”.
12. Google, [*Site Reliability Engineering*, Chapter 4: “Service Level Objectives”](https://sre.google/sre-book/service-level-objectives/), especially “Standardize Indicators” and “Defining Objectives”.

**Terms compared:** `U.ContextSlice`, generic **Scope** and set algebra, **Claim scope (G)**, **Work scope**, **Bridge plus a separate bounded-use claim and reliance basis**, **Γ\_time**, **widen**, **narrow**, **refit**, **translate**, **SpanUnion**, **serial intersection**, separation from **F** and **R**, and avoidance of overloaded **validity** and **operation** terms.

##### A.2.6:20.1.2 - Source term comparisons

|  # | Context / Source      | Local label(s) (native)                                                     | Closest USM concept                                                                      | Notes on fit & deltas                                                                                                                                                                         |
| -: | ------------------ | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | ISO/IEC/IEEE 42010:2022, published scope | *Architecture description; entity of interest; architecture viewpoints; model kinds* | **Context slice** and **Scope** for a selected applicability question | 42010 specifies the structure and expression of architecture descriptions. A claim recorded in such a description may have a USM scope; construct its slices and predicate from that claim's conditions. A viewpoint does not by itself identify those values. |
| 2 | OMG Essence 1.2 | *Alpha State; Work Product; LevelOfDetail; EntryCriterion; CompletionCriterion* | **D** for information detail; **ESG** for claim-use conditions in state transitions; **A.2.5** for assignment-state conditions used in **RSG**; **Scope** for applicability | Entry and completion criteria test an alpha state or work-product level of detail. Keep the information-detail aspect of LoD with D. Reuse a checklist condition in ESG or RSG only after identifying its claim-use or assignment-state meaning. Scope requires a separate condition delimiting applicable slices. |
| 3 | NIST AI RMF 1.0, §3.1 and §5.2/MAP | *Context of use; targeted application scope; validity, reliability, robustness; monitoring* | **Claim scope (G)** for specified applicability conditions; performance measures and reliance grounds remain distinct | MAP places application scope within purposes, settings, affected people and risks. Extract conditions for the claim's scope predicate; preserve performance/risk assessment and monitoring. Interpret validity-related claims by content, and keep the source's performance reliability distinct from FPF **R**. |
| 4 | FDA final guidance (2023), §IV and §VI.A; ASME V&V 40–2018 definitions reproduced there | *Context of use; model risk; credibility; verification and validation* | **Claim scope (G)** for extracted applicability conditions; **R** for justified reliance | The COU also states the model's role in answering a question and its use with other evidence. Preserve that decision relation when expressing applicability as a scope. Credibility is assessed for that use and its model risk; scope membership alone does not establish it. |
| 5 | W3C SHACL §2.1.2–2.1.3; SHACL-AF §3 | *Shapes; focus nodes; targets (`sh:targetClass`; AF `sh:target`); constraints* | Target selection provides an analogy for delimiting applicability; **F** concerns expression properties | SHACL targets produce RDF terms to validate; constraints determine their conformance. A USM scope contains declared `U.ContextSlice` values. Identify those slices and their membership predicate before using the analogy; target selection alone does not establish that a claim holds. C.2.3 assesses the expression properties. |
| 6 | OWL 2 Direct Semantics and Structural Specification, Second Editions | *Class extension; intersection/union; property domain/range; imports; version IRI* | Set extension as an analogy for scope algebra; ontology editions as selectors or interpretation inputs when applicable | Class extensions supply sets; property domain/range axioms imply membership of property-pair ends in specified classes or data ranges. Construct the corresponding USM slice domain independently. Imports supply ontology dependencies; version IRIs identify editions. An edition enters the slice when claim applicability depends on it; otherwise retain a required edition in the interpretation basis. |
|  7 | [IETF BCP 14: RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html) | *MUST/SHALL/SHOULD; requirements language* | Requirement strength in normative guard statements | BCP 14 defines the special meanings of its uppercase requirement keywords. The observable, deterministic membership conditions are USM requirements; they do not follow from those keywords alone. |
| 8 | FAA AC 20-115D on DO-178C, DO-333 and DO-330 | *Software level; formal-methods supplement; tool qualification level (TQL); life-cycle objectives and evidence* | **F** for expression and proof properties; **R** for justified reliance; scope kind follows the bounded claim or capability | The software level selects applicable objectives; the formal-methods supplement and tool qualification address distinct assurance work. A condition on a software or tool claim can delimit Claim scope, while a capability's operating conditions can delimit Work scope. Neither a level label nor a method name supplies the resulting FPF scope or assurance judgement. |
| 9 | ISO 26262:2018, published scope summaries | *Item definition; hazard analysis and risk assessment; functional safety concept; ASIL-oriented analyses* | **Claim scope** or **Work scope** for stated applicability conditions | An operating situation or mode can supply a selector when it changes applicability of the receiving claim or capability. Item definition and safety analysis also determine domain requirements. Preserve those requirements and their evidence; an ASIL label alone supplies neither a scope nor a measured value of FPF **R**. |
| 10 | IEC functional-safety overview; HSE control-systems explanation | *Safety function; SIL; demand/continuous mode; proof-test interval* | **Claim scope** or **Work scope** for stated operating conditions; performance requirements and reliance grounds remain distinct | SIL specifies safety-integrity requirements. A proof-test interval affects the basis of a failure-probability claim, so it cannot be reduced to evidence age. State which operating or maintenance condition bounds applicability and which support condition must hold before reliance. |
| 11 | ACM artifact badging, PADS 2022 and CCS 2025 | *Available; Evaluated—Functional/Reusable; Results Reproduced/Replicated* | Evidence relevant to **R**; **Context slice** when the evaluated environment is explicitly identified | The badges distinguish availability, artifact assessment and independent result checks. Use the badge criteria, checked claim and environment when assessing support; the badges do not form a single FPF warrant scale. An environment description supplies slice selectors only when their schema and values are made explicit. |
| 12 | Google SRE, “Service Level Objectives” | *SLIs; SLOs; measurement windows; workload classes; error budgets* | Performance **measures**; **Claim scope** or **Work scope** for stated service conditions | Keep metric definitions and aggregation windows with their measures. A workload class or region enters a scope when it changes applicability. In a USM rollout example, `gammaTime` enters scope only when crossing the declared start or end changes membership; an error-budget window alone does not establish that boundary. |

These comparisons suggest two useful questions: which conditions matter to the receiving use, and under which of them the claim or ability applies. A.2.6 answers them with independently identified slices and set-valued scopes. Choose Claim scope or Work scope from what is being bounded; the source term alone does not choose the scope kind. Preserve the source's decision relation, performance measures, safety requirements and evidence where the receiving use depends on them. Any relied-on translation follows §7.5.

##### A.2.6:20.1.3 - Scope names and their use

###### A.2.6:20.1.3.1 - Selected names (normative)

| Concept in A.2.6                | **Unified Tech** (lexicon)                      | **Unified Plain** (manager‑friendly) | Allowed short form   | Avoid / unpack                                                    |
| ------------------------------- | ----------------------------------------------- | ------------------------------------ | -------------------- | --------------------------------------------------------------------- |
| Addressable evaluation context  | **`U.ContextSlice`**                            | **Context slice**                    | *Slice* (when local) | “domain” (as guard input), “latest” time                              |
| Extensional scope value | **`U.Scope`**                                   | **Scope**                            | —                    | “applicability”, “envelope”, “validity” (as characteristic names)     |
| Claim applicability             | **`U.ClaimScope`** (*nick **G**)               | **Claim scope**                      | **G**                | “generality”, “applicability/envelope (of claim)”                     |
| Capability applicability        | **`U.WorkScope`**                               | **Work scope**                       | —                    | “capability envelope”, “operational applicability”, “operation scope” |
| Time selector                   | **`Γ_time`**                                    | **Time selector**                    | —                    | implicit “latest”                                                     |
| Exact local-sense translation | **Obtaining F.9 Bridge + separate affirmative C.2.1 use claim + current A.10 or B.3 reliance** | **Bridge, translation rule and tolerance, checked reliance** | — | automatic Bridge use or treating a loss score as permission |
| Coverage by cases | Set union of supported scopes | Cases covered under the stated premises | — | inferring independent evidence from different cases |
| Independent parallel support | **SpanUnion** | Union of independently supported areas | — | omitting an essential shared premise |
| Joint requirements on a common slice | **Intersection** | Slices meeting all required conditions | — | intersecting the input of one stage with the output of another before relating them |
| Scope edits | **ΔG+ (widen), ΔG− (narrow), Refit, Translate** | **Widen, narrow, refit, translate**. For incomparable scopes name both losses and additions. | — | implicit widening |
| Optional didactics | **`Detail (D)`, `KindAT` for the intended treatment of a kind** | **Detail of the description and intended treatment of the kind** | **D / AT** | establish scope separately from either annotation |

**Naming rationale:**

* **“Scope”.** This name designates the extension over independently identified slices; domain words such as “envelope” or “validity” require interpretation before that designation is warranted.
* **“Claim scope” vs “Work scope”.** These names distinguish claim uses and capability uses of the common set-valued scope notion.
* **G** names **Claim scope** in the F–G–R triple.
* **“Context slice”** keeps the evaluation target addressable through its exact declared selector schema and values; one membership predicate may inspect only a projection without reidentifying the slice.

###### A.2.6:20.1.3.2 - Wording membership and scope changes

* Use **“Claim scope (G) covers TargetSlice”** and **“Work scope covers JobSlice”** in guards.
* When time changes membership, name exact **`gammaTime`** and its membership boundary; never say “latest.” A time-independent predicate need not inspect `gammaTime`, but keep every selector already declared in the slice.
* When combining scopes, say which conditions apply to the same input, which reachable outputs must meet the next conditions, and which cases cover the claimed area. Reserve **SpanUnion** for independently supported lines.
* When exact local-sense translation is current, say: **“through an obtaining F.9 Bridge and a separate affirmative C.2.1 claim for this direction, rule, and tolerance; rely on it only through the current A.10 or B.3 branch, then evaluate membership on the returned scope.”**
* When widening or narrowing, write **“ΔG+”** or **“ΔG−”** respectively. When the scopes are incomparable by inclusion, report both changes (§7.6). If support for the affected slices changed, say what support was gained or lost. Use **“Refit”** for unit or parameter normalization only when the exact scope extension is preserved.

###### A.2.6:20.1.3.3 - Source-phrase comparison summary

Use these conditional paraphrases with the source distinctions in §20.1.2.

| Local source phrase | Use in USM wording |
| --- | --- |
| “Context of use” (NIST, FDA/ASME) | Extract a particular claim's applicability conditions into **G** on stated slices; preserve the wider decision context. |
| “Operating modes/situations” | May supply selectors for **Claim scope** or **Work scope**, according to what is bounded; retain performance and qualification conditions. |
| “Target” (SHACL) | Selects RDF terms for validation. Construct any corresponding slice domain and scope predicate separately. |
| “Class extension; property domain/range; imports/version” (OWL) | Class sets supply an analogy; property axioms, ontology dependencies and edition identity keep their own meanings. Construct the corresponding **Context slices** separately. |
| “Architecture view context” (42010) | Locate the claim and its conditions, then construct the relevant slice and scope; the view's organization does not determine them. |
| “Capability envelope” (safety documents) | **Work scope** when it delimits a capability's job slices, with performance and assurance requirements retained separately. |
| “Domain” (informal) | Unpack the intended conditions into declared selectors and a predicate before using them in a scope guard. |


### A.2.6:21 - Relations - Cross-Pattern Coordination

#### A.2.6:21.1 - With F–G–R (C.2.2)

* **G is Claim scope.** Intersect conditions on the same original slices (§7.2). Take the union for coverage by cases, retaining shared premises. Reserve `SpanUnion` for independently supported areas (§7.3).
* **F** remains the expression rigor (C.2.3); **R** describes warrant strength under the declared scope, evidence and use conditions (C.2.2). Observed loss may bear on the translation-use claim; its permitted-loss tolerance remains in that claim rather than in G or the Bridge profile.
* **Composition.** F follows C.2.3:15.1: the essential content and connecting inferences must provide the expression properties claimed for the whole. R follows the justified support-composition model or non-aggregate synthesis under C.2.2. G follows §7.2–§7.3 (set rules).

#### A.2.6:21.2 - With Formality (C.2.3)

* **No conflation.** Strengthening an expression property changes **G** only when the scope extension changes; a different expression alone can be a refit.
* **Guarding rigor.** ESG may require named expression properties alongside scope coverage. A local ordinal threshold abbreviates them only under its declared C.2.3 scale and mapping.

#### A.2.6:21.3 - With Work & Run (A.15)

* **Work scope** delimits the exact job slices on which a capability's deliverability claim is evaluated.
* Method–Work gates establish Work scope coverage, satisfaction of the required result or measure, and qualification for this use. Apply a qualification window when the governing rule specifies one.

#### A.2.6:21.4 - With exact F.9 Bridge occurrences

* **Translation boundary.** Use an exact F.9 Bridge only for exact local-sense translation. State the translation's direction, rule, tolerated loss, and polarity in a separate C.2.1 claim. Before the receiving use proceeds, require A.10 `pass` for ordinary reliance or, when an actual named assurance claim is current, a B.3 `AssuranceResult` for the same use with `disposition=supported-for-use`.
* **Best practice.** If the bounded-use claim's rule and tolerance permit translation only for part of the source scope, identify that part and return its target image; do not turn observed mapping loss into a Bridge identity field or a generic R penalty.

#### A.2.6:21.5 - With Capability governance (A.2.2)

* For operational capability use, identify the holder's **Work scope**, the **required performance criterion** and the **basis for current reliance**. Apply §10.3 to coverage, target satisfaction and qualification. Use the applicable units, bounds and validity periods where specified. A.2.2:3 governs the further inference from individual fits to the work that can be supplied together.
* Capability refits that preserve the set (unit changes) are **Refit**, not Δ(WorkScope).

### A.2.6:End
