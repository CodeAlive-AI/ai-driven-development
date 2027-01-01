## E.17.0 - Viewpoint and View Recognition for Multi-View Describing
> **Status:** Stable

**At a glance.** A viewpoint specifies what descriptions made for a purpose must cover. To choose one, start from what the reader needs to decide or explain (§4.8). To recognize an existing view, test the identified account against the specified viewpoint’s rules (§§4.1–4.5). Its label, layout, generation history or place in a bundle can help locate the account.

**Use this when.** Someone needs to choose or construct a viewpoint for a description, or needs to know whether a particular description, model slice, query result, diagram or other claim-bearing episteme qualifies as a view under a given viewpoint.

**What goes wrong if missed.** A `viewpointRef`, familiar face name, generated table, or readable diagram is accepted as a view without testing the viewpoint's concerns and rules. The opposite failure is to rebuild a viewpoint convention, bundle, evaluation package, and publication dossier before an ordinary reuse can proceed.

**What this buys.** A description can be planned before its first instance exists. The author can select an adequate viewpoint or fix the concerns and rules for a new one. Once an episteme E is proposed as a view, the same fixed conformance test applies to a directly authored or derived E. The viewpoint and description retain their own identities.

**First action.** For selection, try answering the reader’s question with the information available to them. Look for changes that would affect the answer or its grounds yet leave that information unchanged. Use §4.8 to decide what the description must distinguish. Use §4.6 if a needed convention must be authored or revised. For recognition, recover candidate E through C.2.1, resolve the existing `U.ViewpointRef` to P, and read the rules fixed by P. The first result of that test is the conformance judgment below.

**Result for the commission.** Select an existing viewpoint whose distinctions serve the use. An answer from an adequate description may suffice. When constructing a viewpoint, give its reference and fix the test a later author can apply. For recognition, identify episteme E and viewpoint edition P. If all P’s required conditions hold, E conforms to P and that same E is a `U.View`. Name any failed requirement that rules out this P. Preserve established conformance to other viewpoints. If the pair is unclear or the available interpretation settles neither result, report what remains unresolved.

**Ordinary stop.** If the next work needs only view recognition, stop after that judgment. Add an occurrence designator, explicit result ValueKind, evaluation package, source-viewing relation, correspondence model, collection or structure, publication occurrence, form, or carrier only when a named receiving use depends on it.

> **Tech-name:** `MultiViewDescribing`
> **Plain-name:** recognizing viewpoints and views in multi-view describing

`MultiViewDescribing` names this pattern's method. It is not a public U-kind, a family record, or an extra entity beside the epistemes and relations recovered below.

**Builds on:** C.2.1 for episteme identity; C.13 for collections; A.22 for selected structures; A.6.5 for relation-signature participant SlotSpecs; A.6.3 for an optional source-to-view construction relation; C.2.1:6 for description and specification use, with E.10.D2 for naming; E.24.PUB for publication; A.6.3.RT/A.6.3.RT.OE for expression construction and C.29 for mathematical representation.

**Used by:** E.17 publication, E.17.1 viewpoint bundles, E.17.2 TEVB, E.18 transformation-flow descriptions, and domain patterns that compare several views.

### E.17.0:1 - Problem frame

Several accounts of one entity can serve different decisions. A viewpoint specifies which concerns and rules a description must satisfy for its intended use. For example, accounts of the same system can describe its function, safety, maintenance or allocation. Accounts of a method, structure or occurrence of work can likewise serve different concerns. One episteme may also be constructed from another by a query or projection, rendered in several forms, published several times, or compared with another view.

Those uses involve different objects and relations:

1. the EntityOfConcern of each episteme;
2. the episteme itself, identified under C.2.1;
3. a `U.Viewpoint` episteme carrying fixed concerns and conformance rules;
4. an obtaining `EpistemeViewpointConformanceRelation` occurrence;
5. dependent `U.View` membership of the same episteme individual;
6. an optional A.6.3 viewing relation recording how one episteme was constructed from another;
7. an optional viewpoint selected for one current describing use when it changes what that use reads or checks or may conclude;
8. exact correspondence relations and epistemes that assert or describe them;
9. publication occurrences, forms, carriers, and representations.

Use the list to choose the distinctions your task needs. Ordinary positive recognition needs items 1 through 5; failure under this P settles nothing about another P. Construction, selection, correspondence, and publication stay outside unless the receiving use calls for them.

### E.17.0:2 - Problem

What warrants using a particular account as a view under a specified viewpoint? Identify the episteme and test the relation between its content and the viewpoint’s requirements. A label, query, diagram or publication can help find the account on which to perform that test.

A common error is using the wrong object to justify the next action. For example, an engineer may accept a table as a view because it was generated, accept a published diagram because it is readable, or treat a `viewpointRef` as proof of conformance. Calling a package of documents a multi-view model without recovering a cross-view relation makes the same mistake.

### E.17.0:3 - Forces

| Force | Tension |
|---|---|
| Lightweight use vs inspectable assurance | Most uses need one readable conformance judgment; contested use needs exact participants, predicate, occurrence identity, evaluation, and warrant. |
| Stable kind membership vs changing use | An episteme can remain a view after a reading, project, publication, or selected-use episode ends. |
| Direct authoring vs derivation | Some views are authored directly; others are constructed through a query or projection. Construction history must not define view membership. |
| Self-contained viewpoint vs reusable convention structure | One P can carry a fixed test. A separate C/Q/S structure can matter when the answer depends on how independently identified conventions work together (§4.6.2). |
| Several views vs one invented container | Multi-view work needs organization and correspondence, but a package, graph, or shared heading does not establish either. |
| Readable domain language vs ontological precision | Practitioners need `functional view` and `safety view`; load-bearing use still needs exact epistemes and direct relations. |
| Correspondence vs consistency repair | A correspondence can obtain while later evaluation finds an inconsistency or while repair work is still pending. |
| View vs publication | A view can be unpublished, and one view can be published repeatedly through different forms and carriers. |

### E.17.0:4 - Solution

**Recognition test.** Identify the candidate episteme. Resolve the existing viewpoint episteme. Test their fixed conformance predicate. If it obtains, recognize the same episteme as a view. If a rule fails, name it and stop or repair. If the pair is unclear or the test remains inconclusive, say what is missing (§4.4). Add construction, selection, correspondence, evaluation, or publication only for the current use.

When the question concerns choosing what each account must show, use §4.8 before selecting a convention. If available conventions omit a needed distinction, §4.6 governs creating or revising one. For the question whether a particular account conforms to an already specified viewpoint, apply the following recognition test.

See §§4.1–4.11 for the object distinctions, obtaining rules and stopping conditions behind this reminder.

#### E.17.0:4.1 - Identify the candidate episteme before calling it a view

Recover candidate `E : U.Episteme` through C.2.1:

- claim content;
- EntityOfConcern `T`;
- effective `ReferenceScheme`.

These three discriminators identify E. A layout, file, query run, `viewpointRef`, selected project context, publication form, or carrier does not add another episteme identity discriminator.

Recover a diagram element or graph node under the chosen representation and its correspondence, adding C.29 when a mathematical lens is used. Recover a publication form or carrier under E.24.PUB. Do not promote it to an episteme or view by appearance.

#### E.17.0:4.2 - Resolve one exact viewpoint episteme

`U.Viewpoint` is a same-individual dependent durable kind under `U.Episteme`. One viewpoint P is the same individual as a C.2.1 episteme.

P has one C.2.1 EntityOfConcern. In the ordinary self-contained branch it is the exact independently admitted durable or local target kind whose membership criterion P uses. For a local kind, recover which candidates it can classify, what intended members must satisfy, what separates relevant non-members, and when a changed declaration still describes the same kind. A practice or source boundary helps find and compare that membership rule; it does not decide kind identity.

In a new viewpoint use the selected `S_viewpoint : U.Structure` as subject only under §4.6.2. Neither branch introduces a new public kind or organization record.

**Existing-P route.** Resolve one current `U.ViewpointRef` to P and inspect P's fixed target criterion, admitted kinds, concern coverage, semantic-form, completeness, consistency, and omission rules. Do not reconstruct P's constituent collection or authoring history merely to use the already admitted edition.

#### E.17.0:4.3 - Run the ordinary E/P route contiguously

1. Identify the candidate episteme E under C.2.1.
2. Resolve the existing viewpoint edition P and its fixed rules.
3. Apply the five-condition test in §4.4 to fixed `<E,P>`.
4. If either identity is missing, say which. For an identified pair, report conformance, the failed rule or what still prevents a verdict.
5. Stop unless a named receiving use triggers exact occurrence designation, warrant, new-viewpoint authoring, evaluation, selection, construction history, multi-view organization, or publication detail.

#### E.17.0:4.4 - Test the direct conformance relation and state the result

`EpistemeViewpointConformanceRelation` is a direct species of `U.Relation`. Plainly: **the episteme conforms to this exact viewpoint**.

Its only two participants are independently identified before the test:

- candidate episteme `E : U.Episteme`;
- viewpoint episteme `P : U.Viewpoint`.

`EpistemeViewpointConformanceRelation(E,P)` obtains exactly when:

1. E is one independently identified episteme and P is one independently admitted viewpoint episteme;
2. `T := EntityOfConcern(E)` is recovered only from E's C.2.1 constitution;
3. T satisfies P's fixed `EntityOfConcernKindCriterion` through the cited public durable-kind membership rule or the direct identity and membership rule of one exact independently admitted local kind; an exact C.3.2 `KindSignature` edition and one exact `U.ContextSlice` are separate test inputs only when P's local membership test needs them;
4. E has at least one independently admitted episteme kind referenced by P's admitted-kind claims, excluding `U.View` and every kind whose membership depends on this same conformance; and
5. E's fixed claim content, interpreted under its effective reference scheme, satisfies P's fixed concern-coverage, semantic-form and consistency rules, including each completeness rule and each admitted omission or loss condition named by P.

T is recovered from E, not guessed from a use qualifier, topic, P, label, reference spelling, or evaluator input, and it is not a hidden third participant. Changing T changes E.

Changing P's target criterion, admitted target kind or cited membership rule, any exact `KindSignature` edition or `U.ContextSlice` named as a separate test input, admitted-kind claims, or conformance rules changes P.

First establish the identities of E and P. Report one result:

- **positive:** all five conditions hold, so the pair-determined positive relation occurrence obtains and the same E is a `U.View` relative to P;
- **negative:** for that pair one established failure suffices even if another test remains open; name that condition, do not mint a negative relation occurrence, and do not claim `U.View` membership through P;
- **unresolved:** the pair is unclear, or no failure is established and a required test cannot be settled. Identify the missing identity, kind criterion, local sense, interpretation or evidence.

**Ordinary stopping rule.** Stop with that readable result when the next work needs neither an exact occurrence designator nor warrant. Add an occurrence designator, assertion episteme, evaluation episteme or local result value, evidence path, work record, or decision-use episteme only for the named receiving need. A readable assertion is distinct from occurrence identity.

For fixed E and P, one positive occurrence is participant-determined by `<E,P>`. Discovering, warranting, or using the judgment may involve a classifier, evaluation work, assertion, evidence path, result value, operational state, publication, audience, current use, or newly selected slice; none adds a participant or identity discriminator to the conformance occurrence.

If conformance could change while E and P remain fixed because another current object changed, route that condition to a separately identified adequacy or evaluation claim or reopen the relation architecture.

Conformance covers E's semantic content relative to P's fixed convention claims. Truth about T, decision fitness, stakeholder satisfaction, evidence-backed adequacy, publication usefulness, and operational usefulness remain separate evaluations. Evaluation never makes the direct predicate obtain or produces another occurrence for the same fixed pair.

##### E.17.0:4.4.1 - Exact declaration and public designation of conformance

`EpistemeViewpointConformanceRelationSignature` is a separate RelationSignature episteme about the direct kind and declares exactly:

| SlotSpec | ValueKind | RefKind |
|---|---|---|
| `CandidateEpistemeSlot` | `U.Episteme` | `U.EpistemeRef` |
| `ViewpointEpistemeSlot` | `U.Viewpoint` | `U.ViewpointRef` |

The declaration, SlotSpecs, references, and relation-participant designations alone do not establish that the relation obtains. Its positive occurrence is identified by the E/P pair under the fixed predicate. P remains the ordinary episteme about its C.2.1 EntityOfConcern; P is not this signature.

The F.18 NameCard for the direct conformance kind identifies its naming settlement and current F.17 public row:

| Field | Exact value or rule |
|---|---|
| `NameCardId` | `NameCard.EpistemeViewpointConformanceRelation.FPFPublic`; card identity only |
| `GovernedValueRef` | exact direct kind `EpistemeViewpointConformanceRelation`, not a source line, card, signature, token, phrase, occurrence, or reference |
| `GovernedValueKindRef` | `U.Kind`; this is the kind of the governed value, not another value reference |
| `SubjectPatternLocator` | `E.17.0`, locating the exact defining and occurrence-identity claims; F.18 separately constrains naming, A.6.5 declares SlotSpecs, and E.24.UK admits the dependent kinds |
| `ReferenceScheme` | exact by-value `FPFCoreReferenceScheme` |
| `ClaimContent` | `NameCard.EpistemeViewpointConformanceRelation.FPFPublic.ClaimGraph`, constituted by all identity-bearing naming-settlement claims in this table |
| `LocalSenseCellRef` | `SenseCell.EpistemeViewpointConformanceRelation.FPFCore.2026-08-02` |
| `LocalSenseBasisRelationRef` | `LocalSenseBasisRelation.EpistemeViewpointConformanceRelation.FPFCore.2026-08-02` |
| `TechLabel` | `EpistemeViewpointConformanceRelation` |
| `PlainLabel` | `the episteme conforms to this exact viewpoint` |
| `CandidateSet` | selected label, `EpistemeConformsToViewpointRelation`, `ViewpointConformanceRelation`, `ViewConformanceRelation`, `EpistemeViewpointGovernanceRelation`, `ViewpointGovernanceRelation`, `ViewMembershipRelation`, `viewpoint-to-description relation` |
| `RejectedCandidates` | `EpistemeConformsToViewpointRelation` names the same two participants and direction. Retain one public spelling for this predicate. Shorter conformance names hide a participant or assume view membership. The term governance collapses selection with semantic conformance; membership names the derived classification; the description placeholder narrows arbitrary episteme and omits the predicate. None is an alias. |
| `SelectionRationale` | the selected Tech label names both participant kinds and the obtaining predicate without presupposing that E is already a `U.View` |
| `BridgeRefs` | none; this naming settlement makes no semantic-correspondence or substitution claim |
| `PublicRowStatus` | `current` |
| `UnifiedTermRowRef` | `UTS.EpistemeViewpointConformanceRelation.FPFCore.2026-08-02` |
| `LineageEntries` | the selected name replaces `viewpoint-to-description relation` without admitting that placeholder as a synonym or second public designation |
| `RefreshCondition` | reopen only when either participant kind, the conformance predicate, direct occurrence identity, exact scheme/cell/basis/row reference, or repeated reader evidence changes, or a permitted reading of the name in use points to a different participant or predicate (§4.4). A spelling preference, a reaction alone, layout or repackaging leaves the settlement in place |

The card, label, candidate list, and former placeholder are naming evidence only. None is relation admission, occurrence identity, or proof of obtaining.

#### E.17.0:4.5 - Recognize the same episteme individual as `U.View`

An episteme is a `U.View` exactly when `EpistemeViewpointConformanceRelation(E,P)` obtains for at least one viewpoint P. This is same-individual dependent-kind membership of E under `U.Episteme`, not a second view individual, wrapper, form, carrier, result value, or identity discriminator.

One unchanged E may conform to zero, one, or several viewpoint editions through different pair-determined occurrences while remaining one episteme.

Direct authoring and A.6.3 construction—including identity viewing—are separate histories: either may be present or absent, and neither grants membership. Selection, transformation, bundling, naming, rendering, publication, audience, or current use also grants none.

Membership survives the end of reading, selection, use, evaluation, bundle membership, or publication.

`P_old` and `P_new` are different C.2.1 epistemes when they differ in fixed claims, effective scheme, or exact EntityOfConcern—the target kind in the self-contained branch or selected S in the structured branch; an obtaining `EpistemeEditionRelation` relates them but transfers no conformance. A current use may select `P_new` while unchanged E still conforms to `P_old`; adequacy and conformance for `<E,P_new>` are judged separately.

If E's claim content, EntityOfConcern, or effective scheme changes, C.2.1 identifies another episteme and its membership is judged anew.

#### E.17.0:4.6 - Author or revise a reusable viewpoint only when existing P cannot serve

For either form of a new viewpoint, derive the rules from what readers need to decide or explain. Test what they could still establish with all the omissions allowed together in each case (§4.6.1). To state these rules, use one self-contained viewpoint episteme P by default. Use the test in §4.6.2 for a convention structure. Continue to use an adequate existing P without reissuing it.

**Two viewpoint-authoring tasks.**

| Smallest useful authoring task | Self-contained P | C/Q/S/A.22 branch | What difference does the structure make? |
|---|---|---|---|
| A maintenance lead needs a viewpoint for short pump-status descriptions: the candidate must concern an admitted Pump, state operating state and observation time, cite the source reading, and may omit maintenance history. | One P about the admitted Pump kind carries those fixed concerns, allowed episteme kinds, completeness rule, admitted omission, and use frame. The lead can issue `U.ViewpointRef(P)` and immediately test candidate E. | Splitting the same four rules into constituent epistemes, C, Q, selected relations, and S adds objects and selection work but changes no reuse, comparison, maintenance, or conformance action. | The lead can check the description directly. No rule needs separate upkeep here. Use self-contained P without C, Q, S or A.22 selection. |
| Several viewpoint editions reuse separately versioned measurement, reference-plane, and safety-terminology convention epistemes. A base-edition change must identify every dependent P requiring comparison or maintenance. | Copying those conventions into each P hides shared edition dependence and makes change-impact comparison manual. | Exact constituent editions, obtaining dependency relations, Q, and selected S make the shared organization and affected-P query recoverable. | The independently varying base edition changes the maintenance and comparison action; this is a valid convention-structure trigger. |

One viewpoint can carry the entire test in the first row. In the second, check which interpretations or comparisons could change when a shared convention changes (§4.7). Formality, assurance, or the wish to make a diagram does not trigger the second branch.

##### E.17.0:4.6.1 - Author the smallest self-contained viewpoint episteme

Start from what a reader must be able to decide or explain from a description made under P. Which subjects can that question concern? Work back from the reader’s question through a rule, observation or argument that could answer it. Which facts or connections does the reader need, even for an unchanged conclusion? Use those needs to choose the target and concerns. Draft the content rules from the differences the reader needs to recognise. Allow for alternative ways to provide the grounds. For each account these rules allow, what situations still fit what the reader can learn from it and other sources in time? Test allowed combinations of omissions together, including ones that leave different situations looking alike. Where the reader needs an exact answer, show how to recover it throughout the group. Where any suitable action will do, find one the reader can take that serves throughout (§4.8, E.17.2 §4.3). Use the result to justify which omissions to allow (C.39.SA:4). Identify the independently admitted target kind `K_target` that the candidate epistemes' EntitiesOfConcern must satisfy. For a local kind, recover its candidate domain, operative membership condition, intended member/non-member boundary, and continuity rule. Use a practice or source boundary only to find or compare that membership rule. Use an exact C.3.2 `KindSignature` edition and `U.ContextSlice` only as separate inputs when the membership test needs them.

Constitute P under C.2.1 as `<ClaimGraph(P), K_target, ReferenceScheme(P)>`; the target kind is P's EntityOfConcern because P states how epistemes about members of that kind are to be read. P's fixed ClaimGraph:

1. states the target-kind criterion and cites its direct authority;
2. names stakeholder or audience referents only when they change the concerns, and states the concerns;
3. names the independently admitted episteme kinds allowed for candidate E;
4. states fixed concern-coverage, semantic-form, completeness, consistency, omission, and conformance rules without circular use of `U.View`; and
5. states the describing-use frame and fixed applicability qualifiers needed to interpret those rules.

The same episteme P is admitted as `U.Viewpoint` when those five claim-content conditions hold under its effective scheme. No parent `U.Signature`, C.13 collection, Q, selected S, A.22 work, organization record, or evaluation result is required. Changed P claim content, target-kind EntityOfConcern, or effective scheme identifies another P edition; packaging, publication, evaluation, representation, or current-use selection does not.

##### E.17.0:4.6.2 - “Add a viewpoint-convention structure only when it changes action”?

A conclusion can depend on the structure even if the action stays the same. Use the structured branch only when at least two convention components remain independently identified or versioned and their dependencies or organization affect what the reader can establish or must do in a particular reuse, comparison, update or joint interpretation. Check that the claimed dependencies or organization actually hold. Mere decomposition, citation, co-membership, a graph, or future possibility is insufficient.

Construct `C_viewpoint` under C.13 from the exact constituent episteme editions. The collection may be heterogeneous: its invariant is exact constituent identity, not uniform declaration power. Give each constituent the least-powerful independently admitted kind that carries its claims.

| Constituent | Admit it when | Exact subject and practical job | Do not collapse it with |
|---|---|---|---|
| `E_target` | A target-kind criterion is current. | One C.2.1 episteme whose EntityOfConcern is the admitted target kind and whose claims cite the direct identity and membership rule. For a local target, those claims state which candidates it can classify, what intended members must satisfy, what separates relevant non-members, and when a changed declaration still describes the same kind. A practice or source boundary only helps find or compare that membership rule. An exact C.3.2 `KindSignature` edition and `U.ContextSlice` remain separate test inputs when the receiving membership judgment needs them. Use another `U.Signature` only when the criterion is itself a reused declaration with vocabulary, laws, and applicability. | a raw kind reference, target mention as membership proof, a local KindSignature or ContextSlice substituted for the target kind, or a wrapper Signature around a local declaration |
| `E_stakeholder.system[i]` | The concern names one stakeholder system. | One C.2.1 episteme whose EntityOfConcern is the independently admitted `U.System`. | system mention, stakeholder-family typing, a current system-role assignment, or the episteme substituted for the System |
| `E_stakeholder.systemRoleKind[i]` | The concern addresses Systems classified under one exact local system-role kind. | One C.2.1 episteme whose EntityOfConcern is that local `U.Kind`; its claims state which admitted Systems are candidates, what work-facing condition intended members must satisfy, what separates relevant non-members, and when a changed declaration still describes the same kind. A practice or source boundary only helps find or compare that membership rule. They may cite the current `KindSignature` edition and `U.ContextSlice` as separate classification-test inputs when the receiving use needs them. A reusable reference field ends in `...SystemRoleKindRef` and is typed by `U.KindRef`. Classification judgments and actual assignments remain separate. | bare *role* spelling, `KindSignature`, classification judgment, holder reference, assignment occurrence, or responsibility |
| `E_stakeholder.systemRoleAssignment[i]` | One exact obtaining assignment occurrence changes the concern. | One C.2.1 episteme whose EntityOfConcern is that occurrence under a directly declared species of `U.SystemRoleAssignment`. A reusable reference field ends in `...SystemRoleAssignmentRef` and is typed by `U.RelationRef constrained to U.SystemRoleAssignment`. | local kind, holder System, assertion or description of the assignment, assignment spelling, or responsibility |
| `E_stakeholder.collection[i]` | Several exact Systems jointly form the concern referent. | One C.2.1 episteme whose EntityOfConcern is the independently identified C.13 collection-as-whole. | list adjacency, one System, local system-role kind or assignment, the member plurality, or a description substituted for the collection whole |
| `E_stakeholder.localKind[i]` | The concern quantifies over one exact local kind. | One C.2.1 episteme whose EntityOfConcern is the independently admitted local kind. Its claims state which candidates it can classify, what intended members must satisfy, what separates relevant non-members, and when a changed declaration still describes the same kind. A practice or source boundary only helps find or compare that membership rule. An exact C.3.2 `KindSignature` edition and `U.ContextSlice` remain separate inputs only when a classification judgment is current. If the concern later relates this kind to another exact local kind, ask the C.3.3 relation question separately. | a wrapper Signature, raw class spelling, KindSignature or ContextSlice substituted for the kind, silent public-kind promotion, or a local extension treated as universal |
| `E_concern[i]` | One question or concern claim is needed. | Ordinarily one C.2.1 episteme about one independently identified entity. It states what a conforming episteme must address. Promote it to `U.Signature` only when the concern predicate itself is a reused declaration with vocabulary, laws, and applicability. | a public `U.Concern`, unresolved EntityOfConcern, one-use question inflated into a Signature, or a concern label |
| `E_admittedKind[i]` | One independently admitted episteme kind may enter conformance. | One C.2.1 episteme that cites the exact kind and the rule that admits its members; an exact local `KindSignature` may itself be the constituent. | a raw label or reference, admission by citation, a local wrapper, circular `U.View` admission, or the reference substituted for the membership rule |
| `E_rule[i]` | A construction, interpretation, coverage, semantic-form, completeness, consistency, or omission constraint is current. | Ordinarily one C.2.1 episteme stating the constraint about its EntityOfConcern. Use `U.Signature` only for reusable declaration content with vocabulary, laws, and applicability; use `U.MethodDescription` only when the claims describe one independently admitted method as a way of doing. | every rule coerced to Signature, procedural appearance as method-description admission, missing exact subject, or one-use constraint inflated with declaration fields |
| `D_method[i]` | A method-based convention is current. | One A.3.2 `U.MethodDescription` whose EntityOfConcern `M_method[i]` independently passes A.3.1. The description supplies the convention; the raw method stays outside `C_viewpoint`. | method mention as membership, raw method as constituent, several descriptions inferred to form one workflow, or description as performed work |

Preserve every exact edition. A concern question, kind citation, or one-use rule acquires none of `SubjectKind`, `RangedValueKind`, Vocabulary, Laws, or Applicability merely to fit a common table. Conversely, a constituent that independently is a reusable relation declaration, kind declaration, or method description keeps that stronger admitted kind. Collection position grants no convention job and no stronger membership.

For this branch:

1. identify the least-powerful constituents above;
2. construct `C_viewpoint` from those editions under C.13;
3. recover each selected direct relation occurrence using the pattern that defines its obtaining test and occurrence identity;
4. identify ordinary constraint episteme `Q_org` about `C_viewpoint` and the admissible describing-use frame;
5. have an exact system use the applicable A.22 selection method over C, selected obtaining occurrences, applied Q constraints, and the use frame, yielding exact `S_viewpoint`; and
6. constitute P under C.2.1 with `EntityOfConcern(P)=S_viewpoint` and the same five fixed claim-content conditions from §4.6.1.

In this branch, changed P claim content, S, or effective scheme identifies another P edition. S is not `U.Viewpoint`; P is the claim-bearing individual. No viewpoint record, wrapper, organization object, context entity, bundle position, package ID, publication grouping, or parent `U.Signature` grants membership.

Reuse an adequate admitted P even after the need to manage C/Q/S separately ends. If authoring anew, use the self-contained form unless that need arises again.

##### E.17.0:4.6.3 - Keep explicit evaluation values optional

The fixed `E17ViewpointSemanticsSlice@FPFEdition` selects the exact FPF and E.17.0 declaration editions, effective `ReferenceScheme`, and `Γ_time`. In that slice the admission predicates defined here permit exactly two optional C.3.2 local ValueKinds, each carried by its own C.2.1 KindSignature episteme:

| Local ValueKind | Exact extension | Admit an explicit value only when |
|---|---|---|
| `KS.ViewpointConformanceValue.E17`, carrying `KindSignature(ViewpointConformanceValue@E17)` | the two values designated `conforms` and `doesNotConform` | an actual conformance evaluation, on its own or within other Work, supplies this value and a named A.21 gate or C.11 comparison/selection decision consumes it |
| `KS.ViewpointOrganizationSatisfactionValue.E17`, carrying `KindSignature(ViewpointOrganizationSatisfactionValue@E17)` | the two values designated `satisfiesOrganization` and `doesNotSatisfyOrganization` | an actual candidate-structure evaluation, on its own or within other Work, supplies this value and a named C.11 comparison or selection decision consumes it |

The four values remain distinct from their designators. Each KindSignature declaration states its admitted value domain and exact-equality predicate with a fixed interpretation under C.2.3. That predicate determines membership. We assert no inclusion between these two kinds, and definedness fails closed. When the available evidence settles neither result, leave the optional evaluation unsupported or undefined. There is no third `unknown` member.

Omit both local values from P, direct relation obtaining, and—when the structured branch is active—Q_org and structure identity unless the named consumer needs one. Without such a consumer, state the direct conformance judgment or the structured branch's Q_org constraint judgment.

##### E.17.0:4.6.4 - In the structured branch, state Q_org and select S without hidden organization

`Q_org` is one ordinary C.2.1 constraint episteme with `EntityOfConcern(Q_org)=C_viewpoint`. Its ClaimGraph carries the applied semantic constraints under its effective reference scheme and the named admissible describing-use frame. Q is not C, a selected relation occurrence, S, P, a result value, Signature, MethodDescription, organization record, actor, or method.

When the structured branch is triggered, Q carries these eight organization constraints by value:

1. **One target criterion.** Select exactly one `E_target` by its claim content and cited target-kind membership rule; a raw kind label, viewpoint name, or collection position proves neither selection nor membership.
2. **Concerns depend on the target.** Every `E_concern[i]` depends on `E_target`. When stakeholder attribution changes the concern, cite one exact stakeholder referent recovered as an independently identified System, local system-role kind, obtaining system-role assignment, collection-as-whole, or another exact local kind whose members are the concern referents. A responsibility claim remains a separately defined direct relation and never follows from the kind or assignment.
3. **Coverage depends on the concerns and claim families it evaluates.** Each coverage constraint depends on the concern constituents and claim families it evaluates; a heading, graph edge, unresolved family label, or coverage result is neither the dependency nor proof of coverage.
4. **Semantic form depends on the admitted kind.** Each semantic-form constraint depends on the independently admitted-kind constituent to which it applies; notation, form, or a raw kind reference grants no admission or dependence.
5. **Method conventions depend on the method descriptions they use.** Each method-based convention depends on one `D_method[i]` whose EntityOfConcern is an independently admitted A.3.1 method. The raw method remains outside C, and description, method, dependence, and performed work remain distinct.
6. **Completeness, consistency, and omission name their subjects.** Each such constraint depends on the concern or claim components it constrains and names any admitted omission condition by value; a bare status or whole-P label is insufficient.
7. **Resolution does not establish a relation.** Resolve every designation and reference under the effective scheme, while keeping spelling equality, lookup, graph adjacency, compatible schemes, token presence, and reference resolution from counting as direct-relation obtaining.
8. **No circular view admission.** No admitted-kind constituent may depend on `U.View` membership or the same conformance judgment being established. Every mutually dependent group needs one named joint-interpretation method or fixed-point criterion.

Replay mutually dependent groups through stratified or witnessed joint/fixed-point semantics. Without that witness, the candidate fails the A.22 selection criterion for the named use. A graph, strongly connected component, iteration syntax, or fixed-point diagram is at most a C.29 representation of already judged occurrences and semantics; it is not the witness, criterion, or selected structure.

For a cycle, write the condition that each participant must satisfy given the others. [Solve the conditions together](../09-part-c---kernel-extension-specifications/102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm42---test-the-joint-conclusion). Substitute a proposed solution back into every condition and check it against the selected semantics. If none qualifies, revisit the conflicting conditions or the interpretation. If several qualify, retain a conclusion common to all when it suffices. Identifying the solution actually used requires evidence of that choice.

An identified System uses the applicable A.22 structure-selection method over C, the obtaining occurrences `r_1,...,r_n`, the applied Q constraints, and the admissible-use frame. The symbols `r_1,...,r_n` are local notation, not an O object or collection kind. The selection yields S under A.22; C remains the C.13 collection, and each r retains the predicate and occurrence identity defined by its relation pattern.

Identity and change stay local:

- Q changes only with its claim content, C as its EntityOfConcern, or effective reference scheme; another graph, form, carrier, representation, or publication leaves the same Q edition unchanged.
- Replacing a selected obtaining occurrence changes the organization used to identify S. Replacing only its assertion, occurrence description, D, J, result, production or use relation, provenance, or graph leaves that occurrence unchanged, although use-specific admissibility may need reevaluation.
- S changes when C, any selected obtaining occurrence, the applied semantic constraint set, or the admissible-use frame changes. Replacing only Q while those discriminators remain semantically unchanged leaves S unchanged.
- In the structured branch, P changes only with its fixed claim content, S as its EntityOfConcern, or effective reference scheme. In the self-contained branch, the target kind replaces S as that discriminator. P is neither its EntityOfConcern, a reference, a bundle position, a publication object, nor an evaluation result.

Resolve P's target criterion, admitted kinds, coverage, semantic-form, completeness, consistency, and omission rules through exact constituent claims and selected obtaining occurrences cited by P. Do not leave them as untyped fields, mandatory Signature constituents, or graph edges treated as occurrences.

In the structured branch the selected public individual is episteme P about S. These nearby alternatives remain rejected:

- S is not `U.Viewpoint`: consumers require the claim-bearing edition P, while `EntityOfConcern(P)=S`.
- An episteme about one method is a neighboring `U.MethodDescription` only when M and that description independently pass A.3.1 and A.3.2; it is not the viewpoint genus. A method-description constituent does not retarget P from S to M.
- No viewpoint record, wrapper, organization object, context entity, or non-entity value is needed; P, S, C, and selected relation occurrences already exhaust the identity-bearing objects.
- A catalogue or local family-declaration position, catalogue edition, package ID, or publication grouping does not constitute P or grant membership.
- P requires no parent `U.Signature`, is not a public C.3 local kind, and is not `EpistemeViewpointConformanceRelationSignature`. A reusable kind declaration, a local-kind classification judgment, and a direct-relation declaration are different jobs with different subjects.

`U.Viewpoint` is therefore the same P under the complete positive predicate above.

##### E.17.0:4.6.5 - Author progressively and stop at the needed assurance

Use as much of the authoring path as the new viewpoint needs. For self-contained P, identify target kind, constitute P with the five fixed claim-content conditions in §4.6.1, apply the positive viewpoint-membership predicate, and mint or reuse `U.ViewpointRef`. For the structured branch only:

1. identify every constituent edition and state each proposed dependent-to-base claim readably;
2. resolve both endpoint designations, apply the direct obtaining criterion, and construct C from those editions under C.13;
3. add D only for a named A.22 selection-use claim, and J or evaluation only when that receiving use needs the additional assurance;
4. apply the Q constraints and have an identified System use the applicable A.22 selection method over C and the selected obtaining occurrences, producing S; and
5. identify ordinary episteme P about S, apply the positive viewpoint-membership predicate, and only then mint or reuse `U.ViewpointRef`.

Citation, collection membership, graph adjacency, and displayed edges never close step 2. Selection identifies an existing selected object; it does not construct another constituent episteme. Viewpoint authoring requires neither five fixed stages, one composite method, empirical/formal evaluation, nor J.

Identify every cited method under A.3.1 and use B.1.5 when the question is whether methods form a whole or where an operation belongs, including when the contributions may come in either order. Stop as soon as the named receiving use is served; add no assurance artifact merely because a longer path exists.

#### E.17.0:4.7 - Keep viewpoint-convention dependence direct


Use `ViewpointConventionDependencyRelation(E_dependent,E_base)` only when interpreting or replaying the fixed claims of dependent constituent episteme `E_dependent` depends on an exact criterion, law, public name, or method claim carried by base constituent episteme `E_base`, and replacing that base edition or making the content used by the dependent episteme unavailable can change the interpretation or replay. Take a claim in the dependent convention. Trace its interpretation or replay to a term, test or inference in the base convention. Try interpreting or replaying it with and without that contribution. Check whether the dependent convention permits another source of the same grounds. Try a case the old rule admits and a replacement would exclude, or the reverse. An unchanged answer in one example leaves the wider dependency open. It is the A.6.6 base-dependence case specialized to viewpoint-convention constituents.

Citation, co-membership, reference resolution, compatible schemes, or a graph edge alone does not establish this predicate. For fixed endpoint editions, one positive occurrence `r` is participant-determined by `<E_dependent,E_base>`. Scope, time, status, evaluator, evidence, result, use, selection, representation, and publication are neither participants nor occurrence-identity discriminators.

`ViewpointConventionDependencyRelationSignature` is a separate RelationSignature episteme about the direct relation kind. It declares exactly:

| SlotSpec | ValueKind | RefKind |
|---|---|---|
| `DependentConstituentSlot` | `U.Episteme` | `U.EpistemeRef` |
| `BaseConstituentSlot` | `U.Episteme` | `U.EpistemeRef` |

The SlotSpecs declare reusable participant meanings and polarity. Their declaration does not make the relation obtain or identify an occurrence.

The current A.6.6 vocabulary resolution chain is `viewpointConventionDependsOn` -> current vocabulary entry -> `ViewpointConventionDependencyRelationSignature` -> its EntityOfConcern, `ViewpointConventionDependencyRelation`. The NameToken, its separate NameCard, vocabulary entry, signature episteme, direct kind, and occurrence remain distinct; spelling or citation proves none of them equivalent and makes no occurrence obtain.

##### E.17.0:4.7.1 - Local designation of the direct relation kind

Within this pattern, `ViewpointConventionDependencyRelation` designates semantic dependence of one exact viewpoint-convention constituent episteme on one exact base constituent episteme, dependent first. Replacing the base edition or losing its exact used content can change interpretation or replay. The Plain designation is “this viewpoint-convention constituent depends on that exact base constituent.” The signature above retains the participant meanings and polarity.

##### E.17.0:4.7.2 - Add only the neighboring object the receiving use needs

The compact positive statement may stop at “this exact constituent depends on that exact base constituent.” Add the following objects only under their positive trigger; do not flatten them into one witnessed-base record or add their fields to the two-participant relation.

| Object | Positive trigger and exact identity | Boundary |
|---|---|---|
| `A_dependency` | a separately reviewable readable assertion is needed: one C.2.1 assertion episteme whose EntityOfConcern is `E_dependent` and whose claims state the direct predicate for `E_base` | authoring does not make r obtain; A is neither r, an occurrence description, nor a third participant |
| `O_dependency` | an already recoverable r needs a separate description: one C.2.1 description episteme whose EntityOfConcern is r and whose claims may state endpoints and participant-determined identity | the description is not r, and endpoint mention without independently recoverable r is insufficient |
| `D_dependencyUse` | one named A.22 structure-selection judgment needs a reviewable claim that r is admissible: one C.2.1 episteme identified through obtaining `EpistemeConstitutionRelation(G_dependencyUse,r,S_decl)`, where G is its claim content in the `NonemptyClaimContent` range, r is its EntityOfConcern, and `S_decl` is its effective `ReferenceScheme` | D is not G, r, `S_decl`, an assertion, occurrence description, `U.Signature`, RelationSignature, selected structure, actor, or third dependency-relation participant; the participant triple does not constitute itself, and obtaining r does not entail use-specific admissibility |
| `J_dependency` | that named selection judgment needs inspectable inferential support | J is non-constitutive justification content, distinct from G; it carries the inferential account for the obtaining and selection-admissibility claims. Claim truth and r's occurrence identity remain governed by their direct rules |
| empirical or formal evaluation package | a named receiving use needs a tested result or formal conclusion | its actors, work, methods, bases, results, evidence, production, and use relations remain separate from r and D |
| later selection work and C.11 result | accountable selection or project choice is separately current | an identified System performs Work using the selected method; no generic acceptance relation follows |

`D_dependencyUse` is therefore the C.2.1 episteme identified through obtaining `EpistemeConstitutionRelation(G_dependencyUse,r,S_decl)`. The ordered triple names the ClaimGraph, EntityOfConcern, and effective ReferenceScheme participants; it is not a self-constituting card or record and does not make the relation obtain.

When the structured branch is active, `G_dependencyUse` designates r and the receiving A.22 use: `C_viewpoint`, the Q_org constraints applied, and the named admissible-use frame. It carries two separate claim values:

- `c_dependencyObtains`: the direct predicate obtains, independently of use and evidence;
- `c_dependencyAdmissibleForSelection`: r is admissible among candidate organizing occurrences for that named use frame.

Both are claim values in G, not C.2.1 epistemes, occurrences, or decision results. Changing the use frame can change the second claim while r remains unchanged.

Add `U.ClaimScope` or a time qualification to G only when it changes the represented claim; neither becomes a participant. Cite the exact current A.6.6 vocabulary entry and exact RelationSignature as declarations, not as r or proof of r. D is reidentified only when `<G_dependencyUse,r,S_decl>` identifies a different claim graph, relation occurrence or effective reference scheme; a changed claim value changes D only through changed constitutive G.

When J is present, keep separate conclusion nodes for the two claims and at least these distinct premises when the justification relies on them:

1. `E_base` under `S_base` carries the criterion, law, public name, or method claim used to interpret or replay `E_dependent`;
2. the System or Systems performing the interpretation or replay resolve and apply that base content by the admitted Method to `E_dependent` under `S_dep`; and
3. replacing base edition `E_base` or making the base content used by `E_dependent` unavailable can change interpretation or replay of fixed `E_dependent`.

Designation, citation, graph location, co-membership, scheme compatibility, version difference alone, or a failed lookup supplies none of those premises. If the interpretation is method-dependent, cite the exact `U.MethodDescription`, but identify the contributing Systems, enacted Method and Work occurrences needed for the claim separately.

##### E.17.0:4.7.3 - Keep empirical and formal evaluation local

For an empirical conclusion, establish which observations, test conditions and interpretation support the dependency claim. An applicable earlier result may answer the question. A request for a fresh replay still calls for that performance. When reporting a test as performed, identify its actual Work and enacted Method. The System providing a service may perform the whole test, or several Systems may contribute to one test under a joint arrangement. If different tests support the conclusion, identify what each established and why their results together warrant it. The following is the single-performer case:

- `H_dependencyEvaluator : U.System` under A.1 as performer;
- `RA_dependencyEvaluator : DependencyEvaluationWorkAssignment <: U.SystemRoleAssignment` under A.2.1, with `H_dependencyEvaluator` in `HolderSystemSlot`, declaration-local assigned-kind domain `DependencyEvaluatorSystemRoleKindDomain`, and `DependencyEvaluatorSystemRole` as RA's assigned-kind value admitted by that domain; the value, assignment, holder System, and Work remain distinct, and neither the value nor assignment acts;
- `M_dependencyTest : U.Method` under A.3.1 and, when needed, `D_dependencyTest : U.MethodDescription` under A.3.2; D describes M but is neither method, work, RelationSignature, nor OperationAlgebra, and a separate A.6.1 operation declaration is cited only when typed application is current;
- `W_dependencyTest : U.Work`: A.13 first recovers H as the actual performer through the already named obtaining RA; A.15.1 independently admits W as enacting M. Add F.6 only when the receiving claim needs precise attribution of W through that same RA. An attribution failure alone leaves independently admitted W intact; if the finding invalidates a consumed performer or Work-admission premise, recheck that premise and its dependent conclusions;
- `B_dependencyEmpirical`, a C.2.1 episteme identifying the model, calibration, assumptions, and interpretation basis; and
- result episteme `T_dependency = <G_dependencyTestResult,E_dependent,S_test>`, whose ClaimGraph designates `E_base`, predicate, method, conditions, basis, and positive or negative result.

Establish actual participation of `E_dependent`, `E_base`, each parameter, and `B_dependencyEmpirical` during W only through the exact relations that define those participation positions or A.6.1 operation-application bindings. A MethodDescription or compatible SlotSpec establishes no participation. Open a local A.15.PROD claim only when the receiving use needs to say W first constituted T or later completed its declared production; inception, completion, episteme identity, and dependency obtaining remain distinct.

When formal interpretation is current, constitute formal-evidence episteme `E_dependencyProof = <G_dependencyProof,E_dependent,S_proof>` and `B_dependencyFormal` identifying the theory, axiom set, proof semantics, and interpretation basis. Its ClaimGraph designates `E_base`, proof obligation, formal method, basis, and result. Preserve entailment, refutation, malformed input, timeout, and checker failure as different outcomes; neither a refutation nor a checker failure fabricates positive r. The proof episteme is distinct from r and its participants.

If reusable target claims are needed, constitute them separately under C.2.1:

- `C_dependencyObtains` has `c_dependencyObtains` as its principal claim and concerns the exact endpoint pair and predicate;
- `C_dependencyDoesNotObtain` carries a distinct negative principal claim and is not a state of the positive episteme; and
- `C_dependencyAdmissibleForSelection` concerns r under the named use frame and remains distinct from both obtaining claims.

Co-representation in one ClaimGraph does not merge these epistemes. T carries its empirical conclusion locally; `E_dependencyProof` carries its formal conclusion locally. If a target-claim episteme separately represents one conclusion, recover its correspondence to that conclusion; add C.29 when mathematical inference or transfer matters. That correspondence does not establish the conclusion's truth, its use, or r. Mint no duplicate evidence-bearing relation and no new A.10 ontology.

Keep these three cases distinct:

1. r obtains while support for `c_dependencyObtains` is unknown; a selecting system may decline reliance without deleting or reidentifying r;
2. a negative empirical or formal result may support `C_dependencyDoesNotObtain` if it rules out a change of interpretation or replay over the range in question without presupposing r, fabricating D, or becoming a positive occurrence; and
3. T may support the claim that r obtains without supporting use-specific admissibility; a later decision method may consume empirical and formal result epistemes in separate declared premise slots and produce a separate C.11 result.

For historical reliance on a claim or result, recover its obtaining premise, decision-use, reference-use, or operation-argument relation for the named bounded use. Use `A.10` when the source-to-use account is implicit or must remain replayable.

Recover the Work and its enacted Method for a claim about a dated test, a commissioned replay or a conclusion that depends on how the observations were made. Use A.13 for the Systems to which you attribute contributions, A.15.1 for each actual Work and F.6 for a claim about a particular performer's contribution under its obtaining assignment. An independently warranted result remains available for conclusions within its scope.

Storage, inspection, citation, attachment, production, graph membership, or adjacency alone does not establish that use. Keep empirical and formal algebras distinct; keep provenance and assurance with A.10, G.6, and B.3. Retain a missing-governor blocker instead of inventing a generic evidence, use, or acceptance relation.

##### E.17.0:4.7.4 - Schemes, scope, transformation, and change

Recover `S_dep` from `E_dependent`, `S_base` from `E_base`, and `S_decl` from D. They are three uses of existing `ReferenceScheme`, outside r and its RelationSignature. G may designate exact endpoints, claim values, and declared names through those schemes; designation is neither occurrence obtaining, truth, nor historical participation.

When comparing claim scopes under the same local senses, check both directions of inclusion (A.2.6 §7.6). A refit preserves the extension. A change can both add and remove slices. Use `translate` only when scope membership must be expressed between exact local senses: require an obtaining F.9 Bridge between their exact `SchemeSenseCell` values, the separate affirmative claim for that translation's direction, rule, and tolerance, and the current A.10 or B.3 reliance branch. Scheme difference, same spelling, token reuse, or translation intent triggers no Bridge.

Use A.6.3.RT when the dependency use depends on a changed representation language or reasoning medium. Recover exact source and receiving epistemes and their construction, preservation, loss, and admissible use when that reliance-facing use requires them.

When the receiving use depends on the transition occurrence, apply `RepresentationTransitionRelation@Context`. Recover the six participants separately. They are the independently selected `BoundedModelUseStructure : U.Structure`, the preserved EntityOfConcern, source episteme `X`, receiving episteme `Y`, an episteme describing the effective interpretation rules of `X`, and one describing those of `Y`. Establish the actual representation-transformation Work as required by A.6.3.RT:4.1.b. The six participants determine the occurrence’s identity. The Work is part of the test that the occurrence took place. `@Context` is the retrieval label for that A.1.1 use. Apply A.6.3.RT’s conditions for preservation, loss or recoverability. Add a description of the transition only when the receiving use needs it.

Add C.29 only for a current mathematical lens. Use F.9 separately when the claim needs a Bridge between distinct local senses. If interpretation or the proposed dependency use lacks a required basis, name that gap and block only that use; the absence of a six-participant transition occurrence or Bridge by itself blocks neither the direct dependency judgment nor a supported exact construction.

Changing only J, an assertion or occurrence description, evaluation result, basis, provenance, production, later-use relation, or representation leaves r unchanged while its endpoint pair is fixed. It also leaves D unchanged while `<G_dependencyUse,r,S_decl>` is fixed. Unknown support does not make an obtaining r non-obtaining, and support for a negative claim creates no positive r. A changed representation transition invalidates judgments that depended on that transition, but changes r only when an endpoint episteme or the direct predicate also changes.

**Progressive stopping rule.** Add only what the receiving use requires: readable dependency assertion; reusable RelationSignature when declaration reuse matters; D only for a named A.22 selection-use claim; J only for inspectable inference; evaluation work and exact participation only when evaluation is current; local A.15.PROD only for a needed result-inception or completion claim; provenance, assurance, representation transition, mathematical lens, scope translation, and Bridge only at their own triggers. Adding one of these objects does not by itself prove that an underlying relation obtains.

#### E.17.0:4.8 - Keep selection for one describing use separate

For one current describing use, name the question the reader must answer. When you are to choose the viewpoint, try answering from what the reader will have. Where must the reader guess? Vary the subject or working conditions within the question’s scope. What might change the answer, its grounds or the action to take without changing what the reader can see? For each kind of holon whose composition matters, identify the whole and constituents on which that difference depends. At each needed scale, ask which cases the description may treat alike. Choose a viewpoint whose concerns require the necessary distinctions (C.39.SA:4). For a claim that model C strictly refines model A, fix the inquiry and interpretation. Establish that C has an admissible completion and that every such completion, read in A’s terms, satisfies A’s assertions. Also identify an answer admitted by A that no completion of C can give (B.5.MR:4.2).

One description may supply the entire answer. When it takes several, trace each needed conclusion to what the descriptions establish for the original question. Identify what relates their subjects and conditions. If their claims must hold together, establish that they concern compatible objects or situations. If the descriptions express alternative readings, check what follows on each. In a question about joint work, a change in one participant’s choice can alter what another must do for the common result. Follow that dependence through the descriptions the participants can use. A similar label on both pages can leave it invisible. Use C.37.MM:4.1.1 where the inference needs a correspondence. If the commission asks only whether E conforms to a specified P, §§4.1–4.5 give the complete test. Add one singular `viewpointRef : U.ViewpointRef` only when selecting P changes what the use reads or checks or what a relying use may conclude; otherwise omit the reference. When present, resolve it under the effective reference scheme to P. `ViewpointId` is P's designator; designator, reference, episteme, and describing use remain different objects.

When the viewpoint matters, select P only for that describing use. The selection does not establish conformance or `U.View` membership, give E a new C.2.1 identity, reidentify E, or create a universal selection relation, legacy context tuple, bounded-context object, or generic model-use identity field. Another use may select another P while E remains unchanged. When a question requires two viewpoints, identify each by its own reference. Do the descriptions concern the same subject or related subjects? Establish the identity or connection the answer depends on. Use C.13 when the collection, its membership or its edition matters to the answer.

The architecture therefore keeps exactly two positive dependent-kind rules—P as `U.Viewpoint` by its fixed self-contained content about an exact target kind or, conditionally, by fixed content about selected S; and E as `U.View` by obtaining conformance—and two direct relation kinds: viewpoint-convention dependence and E/P conformance.

D remains optional for a named A.22 use; the two local explicit-result ValueKinds remain optional for named evaluation consumers. Families carry exact `U.ViewpointRef` values only when a named use needs viewpoint selection. C.2.1 identity, MethodDescription, A.6.3 construction, E.24.PUB publication, C.29 mathematical representation, and unrelated interfaces retain their separate identities and rules.

#### E.17.0:4.9 - Add viewing construction only when its history matters

A.6.3 defines a viewing relation from a source episteme to a separately identified receiving episteme. It preserves the same EntityOfConcern. Claim content and the effective reference scheme may be preserved or changed only within A.6.3's declared construction law. If the EntityOfConcern changes, the move requires A.6.4 rather than counting as viewing construction.

Keep these claims independent:

- **constitution:** C.2.1 identifies the receiving episteme;
- **construction:** A.6.3 states an obtaining source-to-receiving viewing relation when one exists;
- **membership:** E.17.0 states whether the receiving episteme conforms to the identified viewpoint;
- **work:** A system may perform query, authoring, or rendering work;
- **production:** use A.15.PROD only when a local work/change/entity-identity-inception or completion claim about the receiving episteme is current.

Do not infer one claim from the label `generated view`.

#### E.17.0:4.10 - Recover multi-view organization and correspondence only as needed

Several conforming views do not automatically form one new entity. For ordinary comparison, exact view epistemes, exact viewpoint epistemes, and their conformance occurrences can remain a plurality.

When the work depends on the collection as a whole, construct it under C.13. When it depends on an organization among those views, recover the exact direct relation occurrences and select one `U.Structure` under A.22. A package, table, graph, or shared EntityOfConcern is not that structure by appearance.

When cross-view correspondence matters, start with the question the accounts must answer together or the correspondence you were asked to check. In each account follow the relevant operation, item or quantity and match the participants by their identifiers or relations to other identified items. Keep the matches possible together under all the accounts’ constraints. If none fit, revisit the accounts and the matching rule. If several fit, could any two give different answers? Trace a difference to a fact that would distinguish the matches. Where all give the same answer, show why. That can settle the question even if identifying the actual match would take more evidence. Look for the connection in the design or the work itself as the claim requires (§5.6).

1. name the participant epistemes or represented entities;
2. state the direct correspondence, consistency, realization, trace, or change-impact relation that is claimed;
3. apply the concrete pattern that defines and tests that relation, including its obtaining and occurrence-identity rules;
4. identify a C.2.1 assertion or description episteme only when the correspondence claim itself must be reviewed or used;
5. recover the correspondence by which a graph, matrix, or diagram represents those objects and relations; use A.6.3.RT/A.6.3.RT.OE for its construction and C.29 when a mathematical lens is required.

Plain `correspondence model` may describe such a claim-bearing episteme after its EntityOfConcern and direct relations are recoverable. It is not a universal `U.CorrespondenceModel` kind, a substitute for the relations, or proof that they obtain. If no pattern defines and tests the needed direct relation, report the missing definition or test for that relation, or use A.6.RCD; do not close the case with `linked`, `mapped`, or `consistent`.

Temporary inconsistency is represented by exact evaluation claims and, when current, repair work. It does not silently weaken the conformance predicate or erase an obtaining correspondence relation.

#### E.17.0:4.11 - Keep publication and conceptual form outside view identity

E.24.PUB keeps three direct relation occurrences distinct:

- `PublicationExpressionRelation(selectedEdition,expression,boundedUseDeclaration)` states that X conveys the required claims of E for U;
- `PublicationExpressionBearingRelation(presentationCarrier,expression)` states that an actual state or realization of independently identified C yields that same X; and
- `EpistemePublicationRelation(selectedEdition,audienceDeclaration,boundedUseDeclaration,expression,presentationCarrier)` makes E available through X and C to the declared audience for U while expression, bearing and audience access obtain.

Expression has the three named participants, bearing the two named participants, and publication the five named participants. Each occurrence retains its own maximal continuous obtaining or availability interval. Changing a participant identifies another occurrence; an availability gap followed by restoration creates a later publication occurrence. None of those changes reidentifies an otherwise unchanged C.2.1 episteme.

When reusable form F matters, establish X/F conformance. E.24.PUB retains form-mediated expression and bearing with the same-X witness, and broader availability over permitted expressions or carriers. A changed exact publication need not interrupt that broader availability.

Rendering, upload, or carrier manipulation is `U.Work` only when an exact system performs it. A.6.3.RT and A.6.3.RT.OE govern construction and correspondence of expressions; C.29 supplies the additional mathematical-lens conditions. A form, carrier, representation, rendering, or publication occurrence grants no `U.Viewpoint` or `U.View` membership and makes no world-side relation obtain.

In this pattern’s Plain wording, `published view` means an already recognized view episteme participating as the selected edition in an exact publication occurrence. It is not another durable kind. One unchanged view may participate in several publications through different audiences, uses, expressions, carriers, and availability intervals.

### E.17.0:5 - Worked cases

#### E.17.0:5.1 - Directly authored architecture view

A maintenance team must find which valve isolates pump P17 on skid S2. A list of valve names leaves the connections open. For skid systems the team adopts viewpoint P, which admits equipment descriptions and requires a keyed table linking every service isolator to the equipment it isolates.

The directly authored equipment description M (episteme E) concerns S2, a skid system. Its table uses the required keys and gives the equipment links for every service isolator in scope. Under these rules `EpistemeViewpointConformanceRelation(E,P)` obtains. M itself is a maintenance `U.View`, without a source episteme or A.6.3 viewing. Look up P17 in the equipment links. Report V4 alone if that complete table lists P17 under V4 and no other service isolator. For the delivered skid, match the identifiers to the installed equipment and check the connections against current installation evidence, including any other feed that could affect isolation.

#### E.17.0:5.2 - Query output that is not yet a view

A query over source episteme X constructs episteme Y, and A.6.3 records the source-to-Y viewing relation. Y omits a concern component that viewpoint P requires. The construction relation obtains, but conformance does not; Y is not a `U.View` under P. A later repair may create Y2 with different claim content and a new C.2.1 identity.

#### E.17.0:5.3 - One episteme, two viewpoints, one selected use

Unchanged episteme E conforms to safety viewpoint P1 and maintenance viewpoint P2. Two participant-determined conformance occurrences obtain, while the named current review use selects only P1 through one `viewpointRef`. E remains one `U.View`; the selection neither creates the P1 conformance nor removes the P2 conformance.

#### E.17.0:5.4 - Viewpoint revision and library repackaging

Adding a reference to unchanged viewpoint episteme P to another E.17.1 local family declaration, or carrying it in another catalogue edition, changes only the catalogue declaration and provenance; it does not change P. Revising P's conformance rules creates another episteme `P_new`; conformance of E to `P_old` does not imply conformance to `P_new`. An `EpistemeEditionRelation` may relate the P editions, but it is not a conformance occurrence.

#### E.17.0:5.5 - Two publications of one view

View episteme E conforms to P. A web publication uses expression X1 following reusable form F1, borne by carrier K1; a printed publication uses X2, F2 and K2. Expression, bearing and selected form conformance obtain for each. Two exact publications make the same E available under their own audience, bounded-use and maximal availability intervals. E remains one view episteme. Broader availability of E can continue when an alternative expression or carrier replaces one of these exact publications.

#### E.17.0:5.6 - Cross-view correspondence

A functional view of a temperature recorder requires conversion from Celsius to tenths of a degree, rounded to the nearest integer under the agreed tie rule. A structural view places module M opposite that step. To decide which component realizes the conversion, trace the configured data path and inspect the code of the installed edition. Suppose M takes the Celsius value, performs that conversion and writes the resulting integer to the output field. The engineer can attribute the conversion to M in this configuration. If M forwards the reading unchanged to a separate encoder that performs the conversion, attribute it to that encoder instead. The project can state the supported realization relation and record its grounds in an assertion episteme. A traceability matrix can represent that assertion and its subject through an explicit correspondence; use C.29 when the review needs a mathematical lens.

#### E.17.0:5.7 - When a procedural view also describes a Method

A team reads a procedural episteme E about its factory to learn how the factory recovers after a stoppage. E is a `U.View` if it conforms to the selected procedural viewpoint P. E mentions the restart Method in its account of the factory. Its `EntityOfConcern` is the factory.

In a second case, an engineer writes an episteme M about the admitted restart Method itself. M qualifies as a `U.MethodDescription` when it describes how that Method is carried out under A.3.2. For a view claim, select a procedural viewpoint Q whose target criterion admits the Method and check whether M conforms to Q. When both conditions hold, the same M is a `U.View` under Q and a `U.MethodDescription`. If M omits a recovery branch required by Q, it can still qualify as a MethodDescription. A claim that a crew actually restarted the factory needs evidence of the work.

### E.17.0:6 - Consequences

| Gain | Cost or boundary |
|---|---|
| Directly authored and derived views share one stable membership rule. | A contested view claim requires inspection of one exact viewpoint edition and its fixed rules. |
| One episteme can serve several viewpoints without duplicated view individuals. | Current-use selection must be kept separate from conformance. |
| Viewpoint catalogues package references without redefining viewpoint identity. | A self-contained new P must state its complete fixed test; use §4.6.2 for the C/Q/S decision. |
| Multi-view structures and correspondences become inspectable. | A package or graph cannot substitute for collection, structure, or direct-relation recovery. |
| Publication and rendering can evolve independently of view identity. | Publication users must name the exact occurrence, form, and carrier when those distinctions affect work. |

Reopen the pattern when either conformance participant kind changes, the fixed predicate changes, or a proposed condition makes occurrence identity depend on an object other than E and P. Reopen the affected use when its candidate episteme, viewpoint edition, selected describing use, direct correspondence, or publication occurrence changes.

### E.17.0:7 - Rationale, lineage, and current FPF basis

ISO 42010 supplies vocabulary lineage. The remaining rows explain FPF design choices using its construction, representation, relation, evaluation and work rules. They supply no external state-of-the-art evidence for those choices.

| Source or practice line | Adopted move | Rejected overread | Practical effect |
|---|---|---|---|
| Architecture-description viewpoint practice, including `ISO/IEC/IEEE 42010:2022`, used as established practice lineage rather than current architecting SoTA | Separate concern-bearing viewpoint, view, described entity, correspondence, and publication. | A standards vocabulary does not supply FPF identity, obtaining, or work methods. | Readers can recover familiar distinctions while using FPF direct relations and dependent-kind criteria. |
| **FPF design rationale:** `C.2.1` identifies source and receiving epistemes; use `A.6.3` for viewing under its construction law, `A.6.4` for retargeting to another subject, `A.15.1` for performed query or projection work, A.6.3.RT/A.6.3.RT.OE for expression construction and correspondence, and `C.29` for a mathematical lens. | Treat a query or projection as one possible construction route between separately identified epistemes. | Query execution, a query definition, or a projected form does not grant `U.View` membership or prove claim preservation. | Directly authored and query-produced candidates use the same independent E/P conformance test; construction history is opened only when consumed. |
| **FPF design rationale:** direct-relation patterns define and test correspondence predicates; A.6.3.RT/A.6.3.RT.OE govern expression construction and correspondence, `C.29` adds mathematical-lens conditions, `F.9` defines an exact Bridge between distinct F.17 cells when its predicate obtains, evaluation patterns test consistency, and `A.15.1` identifies repair work. | Keep correspondence, consistency evaluation, and performed repair distinct. | A trace link, graph edge, correspondence episteme, or repair result does not make the subject relation obtain. | Inconsistency and repair can be stated and acted on without collapsing world-side relation, epistemic judgment, representation, and work. |
| **FPF design rationale:** FPF constructive-relation and episteme architecture | Identify E and P independently; identify selected S and convention-dependency occurrences in the structured branch of §4.6.2; derive `U.View` membership from obtaining E/P conformance. | Do not materialize a universal family record, mandatory convention structure, context slot bundle, or correspondence-model kind. | Ordinary authoring can stop at self-contained P, while work on shared conventions can be replayed when that maintenance is undertaken. |

### E.17.0:8 - Relations and contribution boundaries

- **C.2.1** identifies episteme, claim-content, EntityOfConcern, scheme, and edition identity for P, E, D, and any optional assertion, description, result, basis, or target-claim episteme. E.17.0 adds dependent `U.Viewpoint` and `U.View` membership to those same individuals.
- Use **C.13** to construct `C_viewpoint` only for the structured viewpoint in §4.6.2, and any separately needed collection of selected viewpoints or views.
- **A.6.6** defines the reusable `viewpointConventionDependsOn` vocabulary entry; **A.6.5** declares the four SlotSpecs inside the two RelationSignature declarations. E.17.0 defines direct dependency and conformance obtaining tests and positive occurrence identity.
- **C.3.2** governs the declarations of the two optional local result kinds defined here and of local target or stakeholder kinds; their values do not determine direct judgments.
- Use **A.22** to select `S_viewpoint` for a new P under §4.6.2, and to select any separately current multi-view structure. E.17.0 supplies Q and candidate relation occurrences for that branch.
- **A.6.3** defines optional source-to-receiving viewing construction, including identity viewing; it does not define view membership.
- **E.10.D2** defines description epistemes and specification use. A describing use is always named; it selects a viewpoint only when that choice changes reading, checking, or a permitted conclusion. Selection does not establish conformance.
- **F.18** governs the two relation-kind designations. **F.9** applies when a separately needed semantic relation between distinct F.17 `SchemeSenseCell` values is at issue.
- **E.17.1** defines exact catalogue epistemes and local family declarations whose members are exact `U.ViewpointRef` values. **E.17.2** supplies the four-position project-local engineering viewpoint authoring template and, only after local materialization, its four exact bindings. A declaration, template position, or reference grants no viewpoint or view membership.
- **E.24.UK** admits dependent `U.Viewpoint` and `U.View` once for public use; E.17.0 supplies their stable positive membership predicates.
- **E.24.PUB** defines exact expression and bearing, selected form conformance, form-mediated availability and publication recurrence. **A.6.3.RT** and **A.6.3.RT.OE** govern expression construction; **C.29** governs a mathematical lens. Their use retains the independent predicate for any represented subject relation.
- **A.1, A.2, A.2.1, A.3.1, A.3.2, A.15.1, and F.6** distinguish performer Systems, local system-role kinds, exact assignments, Methods, MethodDescriptions, Work, and attribution. Responsibility remains under its direct predicate. Use **A.15.PROD** only for a separately needed local inception or completion claim.
- **A.10, G.6, and B.3** retain provenance and assurance. Use **A.6.RCD** when no pattern defines a needed cross-view or use relation.

### E.17.0:9 - Conformance checklist

1. For a claim that a particular E is a view, E has recoverable C.2.1 claim content, EntityOfConcern, and effective reference scheme.
2. When a viewpoint is selected, constructed for reference or used for a conformance judgment, its `U.ViewpointRef` resolves to one viewpoint episteme P; designator, reference, P, P's exact target-kind or structured EntityOfConcern, and any catalogue position remain distinct.
3. Self-contained P has the exact admitted target kind or exact local-kind subject as EntityOfConcern and carries the complete fixed conformance test in its ClaimGraph. Only the structured branch (§4.6.2) uses an A.22-selected `S_viewpoint` over least-powerful exact constituent editions and obtaining relations, with Q carrying the eight organization constraints.
4. Every dependency occurrence has only the identified dependent and base epistemes as participants; assertion, description, D, J, evaluation, work, scope, time, scheme, representation, publication, and use remain conditional neighbors.
5. `EpistemeViewpointConformanceRelation` has exactly E and P as participants, the fixed five-condition semantic predicate, and pair-determined positive-occurrence identity.
6. `U.View` membership follows only from an obtaining conformance relation, never from authoring, identity viewing, query, selection, packaging, form, carrier, rendering, or publication.
7. The current describing use is named. A singular viewpoint reference selects P only when that choice changes reading, checking, or a permitted conclusion; omission otherwise changes neither episteme identity nor conformance. For several viewpoints, each reference resolves and their connection supports the stated use. A claim about a collection identifies it and its membership under C.13.
8. Optional local result values, evaluation, evidence, occurrence designation, decision-use D, and J exist only for a named receiving work or decision need; unsupported evaluation is not a third or negative value.
9. For every multi-view collection, selected structure, or cross-view relation, apply the pattern that defines its identity or obtaining test; a table, graph, matrix, or shared subject proves none.
10. Exact expression, carrier bearing, optional form conformance, five-participant publication availability and recurrence, rendering work, and mathematical representation under C.29 remain distinct from E, P, view membership, and every represented world-side relation.
11. Selection returns a viewpoint fit for the describing use. Authoring returns P and its reference with its conformance rules fixed. Recognition returns the supported judgment about E and P. Add further structure when the receiving use depends on it.

### E.17.0:End
