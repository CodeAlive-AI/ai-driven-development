## C.3.4 - KindUseAdaptationDeclaration — Tailor the Use of an Existing Kind

> **Summary.** A team can change how it uses a kind while keeping the kind. Identify the added condition or binding. Would an earlier refusal still stand if the local rule no longer called for one of the additional properties (§5)?

**Normativity:** Normative in **Part C**. Identifier **C.3.4**.

> **Status:** Stable
**Audience.** Engineering managers, architects, reviewers, and editors.

### C.3.4:0 - Use This When

Use C.3.4 when a procedure needs a named local way of using an existing kind without claiming another kind. To reconsider an earlier refusal, recover its grounds. To assess a change that drops an extra condition, check whether the remaining conditions hold (§5). New evidence can also settle a condition left open under the same rule. Typical cases include accepting `Vehicle` candidates only when they have ABS, requiring each participant to use the same declared binding of `X-Auth` to `AuthHeader`, or combining a candidate constraint with vocabulary bindings.

Pin the base `KindSignature` and name the local constraints or bindings. For a candidate, establish admissibility under both declarations before evaluating the conditions. Stop when that gives the required result. For a new stable kind use C.3.1.

A free change of spelling needs no adaptation declaration. A procedure that must reproduce a particular binding needs the declaration above. Do not use C.3.4 merely to represent a catalog row, narrow claim scope, or avoid deciding whether another kind is needed. A vocabulary-only change adds no candidate predicate. `not-applicable`, `unknown`, and a guard refusal are different results.

**Depends on.**

- **C.3.1 — U.Kind and U.SubkindOf:** kind identity follows the membership distinction; `U.SubkindOf` facts form a preorder and kinds carry no Scope.
- **C.3.2 — Kind intent, admissibility, judgment, and extension:** `KindSignature` is a declaration episteme; admissibility precedes the three-valued judgment.
- **C.3.3 — KindBridge and CL^k:** a directional correspondence only between independently identified distinct kinds, plus R-only bridge consequences.
- **A.2.6 — Context slices and Scopes:** Claim and Work scope over `U.ContextSlice`.
- **C.2.2 and C.2.3:** F–G–R and formality characterize the episteme being assessed.

**Use boundary.** The declaration specifies a use of the base kind. Kind identity, kind correspondence and claim scope retain their own rules.

### C.3.4:1 - Purpose

A guard can refer to one versioned declaration instead of requiring a new kind for every procedure. This keeps the constraint inspectable and avoids spurious bridges.

### C.3.4:2 - Context

A procedure may tailor use for a product line, a compliance check or a cohort.

Three objects remain distinct:

1. `KindUseAdaptationDeclaration` states one named use of a base kind.
2. `KindUseAdaptationJudgment` is the three-valued result for one admissible candidate under pinned declaration and signature editions.
3. `KindUseAdaptationCorrespondenceDeclaration` records how one exact source declaration corresponds to one exact target declaration when their constraints or vocabulary bindings differ.

The third object is a C.2.1 declaration episteme. Its effective scheme makes source, target, and rule designations interpretable. It is not an executable adapter, mapping Method, representation correspondence, obtaining F.9 relation, `KindBridge`, or target judgment.

### C.3.4:3 - Problem

1. **Kind sprawl.** Teams mint near-duplicates for every procedure.
2. **Hidden constraints.** Informal acceptance rules leak into prose and cannot be replayed.
3. **Scope conflation.** Jurisdiction, API version, or another scope condition is treated as part of kind identity.
4. **Automatic bridge pressure.** A changed source or team is treated as proof of another kind and a bridge.
5. **Collapsed outcomes.** A non-applicable candidate, unsettled admissible candidate, and guard refusal are reported as one `unknown` or `false` result.

### C.3.4:4 - Forces

| Force | Tension to resolve |
| --- | --- |
| Local specialization vs common core | A use needs tailoring without forking the base kind. |
| Expressivity vs determinism | Constraints must remain reproducibly checkable. |
| Applicability vs uncertainty | A candidate or slice outside the declaration receives no judgment. In an admissible case, `unknown` means that the available facts do not settle the combined criterion. |
| Scope vs candidate constraints | Conditions on ClaimScope stay under A.2.6; conditions on the candidate enter classification. |
| Reuse vs proliferation | Stable conceptual distinctions may warrant a separately identified kind, but declaration reuse alone does not. |
| Locality vs identity | A changed locality prompts comparison of membership distinctions, not automatic bridging. |

### C.3.4:5 - Solution — Declaration, Correspondence, and Judgment

A `KindUseAdaptationDeclaration` is a named, versioned C.2.1 declaration episteme about one local use. The base kind is its `EntityOfConcern`; its effective scheme gives meaning to declaration names and predicates. If you need to devise a restriction, try the intended use with members of the base kind. Where could it fail? Trace that failure to a property the procedure can check in time (C.3 §5). See whether requiring it would prevent the failure and which suitable candidates it could exclude. To assess a proposed restriction, look for a case where a member of the base kind lacks the extra property. If the case is possible, trace what the recipient could still do and where the use would fail, if at all. Where a rule already restricts use, recover its exact test and scope. Assessing a proposed revision does not enact it. The declaration’s claim content states:

1. the exact base kind and pinned base `KindSignature` edition;
2. the receiving use and adaptation type: constraint, vocabulary, or composite;
3. additional directly governed candidate conditions, when any;
4. vocabulary or notation bindings;
5. exact candidate and slice applicability plus dependencies;
6. scope expectations routed separately through A.2.6; and
7. intended guard use and this declaration episteme's formality, when the receiving use requires that assessment.

First check the candidate against the base `ValueKind`. Check whether both declarations apply to this candidate and slice before testing the additional properties. Outside applicability return `not-applicable` without judgment. If admissibility remains open, withhold judgement. Only for an admissible candidate and slice use

`J_kindUse(candidate, kind, kindSignatureEdition, adaptationDeclarationEdition, slice) ∈ {true, false, unknown}`

The judgment concerns the conjunction of the base C.3.2 criterion and every added candidate condition. A known false condition settles the conjunction as `false`. Relations between the conditions can also decide it: if both inspectors must have signed and exactly one signed, the conjunction is `false` even while the signer's identity is unknown. Return `true` when the facts establish all required conditions and `unknown` when they leave satisfaction unsettled. A vocabulary-only declaration adds no predicate and preserves the base judgment. A guard may decline use on `not-applicable` or `unknown` without rewriting either.

An optional pinned-edition representation may list admissible candidates judged `true`. It is not `U.EntitySet`, A.14 membership, another kind, or a direct classification relation. Scope conditions stay under A.2.6 rather than becoming kind identity.

**Can a rejected candidate come back?** Consider an admissible candidate with established base membership. Only the extra conditions can be dropped. Their meanings, evidence and applicability stay fixed. For example, when exactly one inspector signed but we cannot tell which, dropping one of the two requirements changes `false` to `unknown`. If a form records only a refusal, ask first whether anyone checked the signatures at all.

For one proposed revision, first check that at least one combination fits the evidence. If so, ask whether the remaining conditions can all hold together and whether any could fail. Only success gives `true`. Only failure gives `false`. If both are possible return `unknown`. [C.29.PO §4.2.4](65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po424---which-properties-of-this-proposal-still-need-checking) gives a direct test for implications and forbidden combinations.

**What if another team chooses the revision later?** Suppose you have a nonempty table covering exactly the possible combinations of outcomes. Write the set of failed conditions in each row, including the empty set for a complete pass. For a choice of at most `k` conditions to drop, save two things in this order.

1. Take the **union** of the failure sets. If larger than `k`, just say so. The result is `true` exactly when the waivers cover the union. If it exceeds the limit, no allowed revision gives `true`.
2. From the original rows keep only failure sets of size at most `k` that contain no smaller failure set from the table. Dropping everything in **any one** of these sets lets that row pass. If the waivers cover none, return `false`. A possible pass short of certainty gives `unknown`.

Each row passes exactly when all its failures are dropped. If every such revision is allowed, the answers themselves identify the saved distinctions. Look for the inclusion-minimal sets of waivers yielding `true` and, separately, those allowing a pass. No `true` means the union exceeds the limit.

For a single query scan the rows once. For repeated use, compare the short rows for inclusion only if the saving warrants up to one comparison per pair. If all you need to know is whether up to `k` waivers could clear a single fixed set of outcomes, stop at `k + 1` distinct failures ([C.29.1 §4.4.2](61-c-29-1---mathematical-result-transfer.md#c291442---how-far-should-i-count-if-results-can-be-withdrawn)). Do not expand a short rule into a table that may double with each new condition.

When exactly `r` conditions fail and **any** set of that size is possible, fewer than `r` waivers leave a failure in every case. With at least `r`, a pass is possible. If `r > 0` and even one condition remains, it could fail. Only dropping all the additional conditions guarantees a pass then. With `r = 0` the candidate already passes.

**What could a skipped check settle?** For a proposed revision still giving `unknown`, find a possible pass and a possible failure. Which condition differs? Look for evidence that could distinguish them at the relevant time. Find out what the examiner can obtain and what can reach the decision maker in time. If the check can change the outcome, trace each possible starting case through the check to what could be reported. For each possible combination of the report and the other information the decision maker could use in time, keep every compatible case. Include silence when a reply may be late. Apply the test to the original or the resulting conditions as the question requires. To settle the answer in every case, no such combination can leave both a pass and a failure. If several checks are available, test what the recipient could learn from them together in time.

The two summaries above suffice for changing waivers **on the same evidence**. When further evidence rules out a row, a discarded larger failure set may become minimal. Keep access to the underlying possibilities or a way to reconstruct them if this matters. If the supplier never sent the candidate, revisit the earlier selection (C.3.3 §7.2). A check now may establish present membership while leaving earlier membership open.

**When the use moves**, compare base kinds first (KUA-09). Even for the same kind, constraints or bindings can differ. A separate `KindUseAdaptationCorrespondenceDeclaration` may record what carries over (§6.3). Establish the receiving classification on its own grounds. Only distinct kinds can call for a `KindBridge`.

A recurring test may distinguish a narrower kind. Identify it by its criterion and use C.3.1 to establish inclusion.

### C.3.4:6 - Norms and Invariants

#### C.3.4:6.1 - Definition and Shape

**KUA-01 (Definition).** A `KindUseAdaptationDeclaration` SHALL be a named, versioned C.2.1 declaration episteme with exact base kind as EntityOfConcern, effective scheme, pinned base signature, receiving use, adaptation type, candidate constraints, vocabulary bindings, applicability, dependencies, intended guard use, and separate scope expectations. Its formality characterizes the episteme.

**KUA-02 (Not a new kind).** A declaration MUST NOT introduce a kind or subkind fact. Claiming a new subkind requires an independently identified kind and the C.3.1 test for inclusion.

**KUA-03 (Admissibility before judgment).** Fixed candidate, kind, base-signature edition, adaptation-declaration edition, and slice must support a finding of `admissible` or `not-applicable`. Leave unresolved applicability open. Only an admissible request yields `true`, `false`, or `unknown`; implicit `latest` and guard-result coercion are forbidden.

**KUA-04 (Adaptation type).** A vocabulary declaration preserves the base judgment. For a constraint or composite declaration, evaluate the combined criterion for the admissible candidate. Return `true` when the grounds establish the conjunction, `false` when they exclude it and `unknown` when they leave it unsettled. Use known individual conditions and any established joint constraints.

#### C.3.4:6.2 - Separation of Channels

**KUA-05 (Scope versus candidate).** Conditions of the candidate may enter the adaptation judgment. Claim- or Work-scope conditions remain under A.2.6. A declaration may cite both, but a guard routes them separately.

**KUA-06 (Guard use).** A guard MAY designate a declaration only when its exact edition, base signature, dependencies, applicability, and candidate conditions are recoverable. For a candidate-bearing use, it checks admissibility before the judgment. It makes its use decision separately.

#### C.3.4:6.3 - Stable Refinement and Catalog Representation

**KUA-07 (Stable refinement).** When repeated uses may require one stable membership distinction, review whether another kind would serve them. If that kind and an obtaining subkind fact are established, retain the adaptation declaration for any remaining local use or retire it. Reuse of a vocabulary binding alone adds no membership distinction. Declaration reuse or labeling performs no kind admission and establishes no subkind fact.

**KUA-08 (Addressability).** Every guard-addressable adaptation declaration resolves to its exact edition, base signature, dependencies, applicability, and intended use. A correspondence declaration also resolves its source declaration as EntityOfConcern, target declaration, direction, deterministic rule, effective scheme, definedness, and loss. A catalog represents those references; it is neither the declaration episteme nor ontology, and consolidation does not merge kind identities.

#### C.3.4:6.4 - Cross-local Use

**KUA-09 (Identity check before bridge).** Compare exact base-kind definitions on a locality change. For the same kind, use the receiving declaration. For distinct kinds establish any `KindBridge` the use depends on. In either case establish any required correspondence between the constraints or bindings. For a candidate, decide what the earlier grounds establish under the receiving conditions. Check additional constraints when they can change the answer. If a separate rule or commission calls for new independent work, establish who must check what and carry it out on those terms. Justified bridge consequences affect R only.

**KUA-10 (Definedness and fail-closed use).** Outside adaptation applicability, return `not-applicable` and form no judgment. For an admissible request, return `unknown` when an unavailable dependency leaves the conjunction unsettled under KUA-04; a known false conjunct still gives `false`. Outside correspondence definedness, the guard declines that cross-local use without rewriting an independently evaluated receiving result.

### C.3.4:7 - Invariants and Non-goals

- A constraint tests the candidate. A vocabulary binding names something locally. Both have declared applicability. A separate claim has its own scope G (A.2.6).
- The base kind remains `k`. For strict model refinement compare the declarations on the same inquiry (B.5.MR). A condition already implied by the base criterion can leave every answer unchanged.
- Neither declaration changes the formality rule (C.2.3) or the justified support composition or non-aggregate synthesis (C.2.2).

### C.3.4:8 - Interactions

#### C.3.4:8.1 - With Kinds and Subkinds

A catalogue link or a history of reuse can prompt the KUA-07 review. Neither establishes inclusion.

#### C.3.4:8.2 - With Judgment and Declarations

- The base `KindSignature` episteme supplies the kind criterion and its own F.
- The separate adaptation declaration supplies additional candidate-feature constraints or vocabulary bindings and may have its own F.
- The `KindUseAdaptationJudgment` pins both editions and preserves `unknown` where the combined criterion is unsettled; neither formality assessment belongs to the kind, candidate, or truth value.
- An optional extension-like result remains only a pinned-edition representation of true adaptation judgments.

#### C.3.4:8.3 - With KindBridge

For the same base kind use KUA-09 directly. For distinct kinds establish the relied-on C.3.3 relation, its assertion, receiving declaration and any needed correspondence between adaptations. Only justified penalties affect R. F, G, admissibility and classification truth stay unchanged.

#### C.3.4:8.4 - With Guards

`Guard_KindUseAdaptation` (C.3.A §4.4) pins both editions, checks admissibility and Scope separately and evaluates the admissible candidate (KUA-06, KUA-10). Compose with the C.3.3 guard only after recovering the distinct-kind bridge and receiving declarations. Apply KUA-09 to earlier evidence and any independent work due.

### C.3.4:9 - Anti-patterns and Repairs

| Anti-pattern | Why it is wrong | Repair |
| --- | --- | --- |
| Adaptation declaration treated as a new type | Duplicates the kind and hides the declaration episteme. | Keep the base kind; when a receiving use needs a distinct kind, identify it and establish any claimed `U.SubkindOf` relation independently. |
| Claim- or Work-scope condition hidden in an adaptation judgment | Conflates the candidate with where a claim or Work applies. | Move the scope condition to A.2.6; keep candidate constraints and declaration applicability explicit. |
| Unversioned or applicability-free declaration used by a guard | Makes evaluation non-replayable. | Give the declaration a designator, pin its edition and dependencies, state applicability, and distinguish `not-applicable` from `unknown`. |
| Locality change treated as automatic bridge | The same kind is split or a source classification used beyond its grounds. | Compare kind definitions. Use the receiving declaration for the same kind. Establish the C.3.3 correspondence when the use relies on one between distinct kinds. |
| Many declarations with the same local meaning | Produces redundant declarations and inconsistent behavior. | Before consolidating, check every affected use, including permitted waivers. Retain distinctions that affect any judgement or available revision. If their receiving uses need one stable membership distinction as a kind, identify it separately and establish any claimed `U.SubkindOf` relation. |
| Declaration name treated as a kind synonym | Hides constraints and invites misuse. | Designate the exact declaration edition and base kind separately in prose and guards. |

### C.3.4:10 - Worked Examples

#### C.3.4:10.1 - `Vehicle@ABSOnly` Constraint Use

`VehicleABSUse-2026` designates `Vehicle`, pins its signature, and adds the governed candidate condition that the vehicle has ABS. For this example, the base signature's candidate domain is physical vehicles. A vehicle in the declared slice is admissible. With a `true` base judgment, the adaptation returns `true` if the vehicle is known to have ABS, `false` if it is known not to have ABS, and `unknown` if that condition is unresolved; a non-vehicle input is `not-applicable`.

Surface, rig, and time conditions used only to bound the claim remain Scope. If ABS becomes a stable classification distinction, recover another kind and test its subkind relation separately.

#### C.3.4:10.2 - `AuthenticatedRequest@Frontend` Vocabulary Use

`FrontendAuthHeaderUse-2026` binds `authHeader` to local spelling `X-Auth` and adds no candidate condition. Its judgment therefore equals the admissible base judgment.

When another team uses the same request kind, establish the classification its declaration requires. The earlier result may still apply to the request. For any further check called for by the receiving rule or commissioned separately, establish who must perform it and on which request (KUA-09). For independently identified distinct kinds, establish any required bridge separately.

#### C.3.4:10.3 - `AdultPatient@Clinic` Composite Use

`ClinicAdultPatientUse-2026` binds `ClinicAdultPatient` to the base kind's `AdultPatient` designator. It pins that signature and adds `ageAt(patient, slice) >= 21` in years. Keep clinic and claim window in the appropriate applicability and scope conditions.

For an admissible person with established base membership, apply the age test from C.3.3 §9.3. The same bounds work here without a second kind. Removing the extra threshold restores the base answer. A separate examination or record expressly required in Jurisdiction Y remains due.

For a change of jurisdiction compare the patient kinds first. If the same kind continues, apply Y's declaration. If the age distinction defines another kind, establish any needed `KindBridge`. Either case may call for a separate comparison of constraints and bindings (§5).

### C.3.4:11 - Authoring and Review Guidance

A card can express either declaration or point to its accessible content. Changing the presentation under C.2.P leaves KUA-01 through KUA-10 in force. Where you can choose the conditions (§5), keep only those needed for the use. Try dropping one at a time. What else would now qualify? Could the recipient use every such candidate? After each proposed removal, check the remaining conditions together and preserve any distinctions needed for later revisions (§9). Continue until no further condition can be dropped. If you need the fewest conditions, consider other permitted sets too. Use a smaller one if it suffices. Claim a minimum only when you can rule out every smaller set.

Reviewer questions:

1. Follow the references available to the recipient to both editions. Work out which clauses test the candidate, which bind names, where each declaration applies and what limits the claim’s scope (§§5–6).
2. Could an earlier refusal stand for a failed condition, insufficient information or an inapplicable request? After dropping one condition, which cases need another inquiry (§5)?
3. Does the change warrant a new kind? If relying on a distinct-kind correspondence, derive the receiving classification from the available grounds or state why it remains open. Trace the bridge, any adaptation correspondence and any justified effect on `R` separately through the references the recipient can use (KUA-08–10).

### C.3.4:12 - Conformance Checklist

| ID | Requirement |
| --- | --- |
| **KUA-01** | The declaration is a C.2.1 episteme with base kind as EntityOfConcern, effective scheme, pinned editions, use, constraints/bindings, applicability, dependencies, and any formality assessment required by the receiving use. |
| **KUA-02** | It creates no kind or subkind fact. |
| **KUA-03** | Admissibility precedes the three-valued judgment; guard refusal is separate. |
| **KUA-04** | Vocabulary preserves the base judgment; constraint/composite uses governed candidate conditions and the three-valued conjunction rule. |
| **KUA-05** | Claim-scope conditions remain under A.2.6 and are not folded into kind identity. |
| **KUA-06** | A guard designates exact editions and checks applicability; for a candidate-bearing use, it evaluates the exact candidate. It makes a separate use decision. |
| **KUA-07** | Stable refinement is independently identified and checked; declaration reuse does not promote it. |
| **KUA-08** | Guard-addressable adaptation and correspondence declarations resolve to their exact editions and all interpretation, dependency, definedness, direction, and loss values required by section 6.3; a catalog remains representation and does not merge kind identities. |
| **KUA-09** | Compare kind identities. For a candidate, identify its receiving classification and the grounds that settle it, or keep it open. Check any differences in constraints or bindings even for the same kind. Distinct-kind correspondence requires an obtaining C.3.3 relation before the proposed bridge use. Carry out any independent examination required by the receiving rule or commission (§6.4). |
| **KUA-10** | Non-applicability forms no judgment. For an admissible request, unavailable dependencies yield `unknown` only when KUA-04 leaves the conjunction unsettled. Correspondence failure blocks that use without rewriting the independent receiving result. |

### C.3.4:End
