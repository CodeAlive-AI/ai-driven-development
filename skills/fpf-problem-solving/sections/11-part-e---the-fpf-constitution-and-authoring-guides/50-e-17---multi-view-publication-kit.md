## E.17 - Multi‑View Publication Kit
> **Status:** Stable
> **Type:** Part E publication pattern
> **Normativity:** Normative unless marked informative

**At a glance.** Use `E.17` when you need to publish one already accepted engineering account in one or more readable faces for different readers without changing its claims.

**Use this when.** The source account is already accepted for the present work, but a reader needs a plain explanation, technical card, interoperability card, or evidence-facing lane. The publication task is to expose the same account for that reader, not to create a new engineering claim or establish performed Work, gate passage, or assurance by presentation.

**What goes wrong if missed.** A readable face can silently add, widen, or hide claims. Authors can also make a four-face kit, a newly authored viewpoint or bundle, and an assurance dossier prerequisites for every publication even when one small face would answer the reader's question.

**What this buys.** Each reader with a current need gets a usable account, the source remains recoverable, omitted detail and bounded use stay visible, and stronger identity or assurance apparatus is added only for a downstream use that needs it.

**First action.** Point to the current source account and the engineering object or relation it describes, name the reader and what that reader must be able to understand or do, and choose only the face or faces needed for that use. Resolve an existing viewpoint when one already fits; do not author a new viewpoint or bundle merely to start publication.

**First output.** A publication for the named uses, in one or more forms, that identifies the source, intended reader/use, what it preserves or omits, and how to return to the source. No ClaimGraph, formal profile, viewpoint bundle, evidence package, or four-face completion is required for this ordinary result.

**Working publication move.** Try one expression of the current source for the intended uses. Split where a shared expression would hide a condition, demand too much work or fail at the point of use. Copy or conservatively arrange only source-backed claims. Try the work each reader is meant to do using the face and the sources available in time. For a choice, test what the reader can distinguish before acting (§5.6). If the source supplies only part of the commissioned answer, identify the supported contribution and look for the missing grounds in the available records. If a further judgement is needed, make it when entrusted and equipped to do so. Otherwise seek it from whoever can bring the necessary grounds and authority to bear. Distinguish any such judgement from the source account. Publish that contribution on its own when a permitted partial delivery serves the reader. For a commission on the complete set, identify any missing grounds and withhold the claim of completeness until every required contribution is supported. If a face will carry safety, release, evidence, cross-context, or other consequential reliance, strengthen only that face with the relations and records that the reliance needs.

**Ordinary formality rule.** A source pointer, reader/use line, readable face and visible omissions can suffice for ordinary publication. For source-finding, follow the pointer with the access and time the recipient has. For explanation, derive the answer from the claims and connections available there and on the face, allowing the stated preparation (§5.6). Add formal identities only when the use depends on them.

**When reliance changes the engineering move.** Identify the source edition. Resolve `publicationViewpointRef` for `U.View` membership or a formal operation depending on P. Establish E.17.0 conformance for membership. Identify the E.24.PUB publication occurrence, form, carrier, and bounded use when their identities matter. Cite the concrete evidence, gate, release, provenance, or assurance record that carries the downstream claim. These additions do not turn the face into that record.

**Stop condition.** Stop as soon as readers can carry out each intended use, including any joint work, from the faces and what they can consult in time (§5.6). Preserve the claims they need and a usable return to source. Do not create unused faces, fields, viewpoints, bundles, or assurance records for kit completeness.

| Publication case | Useful result | Overread to block |
| --- | --- | --- |
| A project lead needs a plain account and an integrator needs the corresponding typed details from one accepted interface account. | Try a plain account with accessible typed details. If the integrator needs a separate card, cite the source and mark omissions in both. | The two faces are treated as different engineering claims or as a mandatory four-face bundle. |
| A release or safety decision will rely on one face. | Strengthen that face with the source edition, any material viewpoint conformance, publication identity, and the separate gate, evidence, or assurance references. | The readable face or `AssuranceLane` is treated as the gate, evidence, assurance result, or release permission. |
| A card is labelled `PlainView`, `TechCard`, or carries `viewpointRef`. | Treat the label or reference as publication metadata until the E.17.0 conformance relation for the selected episteme obtains. | A face label, readable layout, or packaged reference is taken to establish `U.View` membership. |
| A skill pack or callable access service exposes a framework face or pattern card. | Use it for access, source-finding, and bounded orientation with edition and source return visible. | Protocol availability is treated as framework architecture, source evidence, permission, performed work, gate authority, or release authority. |
| A README, preface, front matter, or other publication carrier states scope, edition, intended use, or source pointers. | Use it for orientation, source-finding, and edition awareness. | Publication appearance is treated as truth, currentness proof, authorization, assurance, gate passage, or work readiness. |

**When a face carries another claim.** Use `E.17:5.1d` only when a publication-facing unit begins to carry a distinct work, evidence, gate, approval, status, explanation, comparison, or reduced-use claim. Ordinary publication of a source-backed face does not require that boundary map.

On the first screen, let readers recognise the use and reach what they need to begin it. Identify the current source, reader and use, selected forms, material omissions and return to source.

**Not this pattern when.** Use `A.15.1` for a performed-work claim, `A.10` for an evidence or provenance path, `B.3` for assurance or engineering justification, `A.20`/`A.21` for constraint or gate decisions, `A.7` when carrier, publication, and Work are conflated, and the relevant release or authority rule when that is the problem. E.17 only publishes the already accepted account and keeps those downstream claims separate.

> **Tech-name:** `MultiViewPublicationKit` (**MVPK**)

> **General publication-face form:** In E.17, `MVPK face` refers by default to the reusable publication-form rules F. A constructed face expression X follows those rules and supplies content. Name X when identifying what was rendered, compared or made available. The selected source episteme, any separately constructed receiving episteme, the bounded-use declaration, the publication occurrence and the carrier remain different objects. Name the one you mean. A face is not a U-kind and does not become a `U.View`, evidence, assurance, gate decision, work occurrence, authority, or release permission by its label or readability. Source-edition, viewpoint, scope, occurrence, form, carrier, pin, or downstream-record identities are stated when they change the receiving use.
> **USM binding (overview):** when publication-scope identity must travel, `U.PublicationScope` under A.2.6 carries that bound; an ordinary bounded-use line can precede that record. See §5.0.
> **Episteme-side view position.** MVPK can publish an already recognized `U.View`, or it can publish another selected episteme without claiming view membership. When `U.View` membership is material, E.17.0 tests that same episteme against the `U.Viewpoint` episteme resolved from `publicationViewpointRef`; `PublicationVPId` is the viewpoint episteme's designator, not the reference. A.6.3 construction, E.17.0 conformance, E.24.PUB publication occurrence/expression/form/carrier, and C.29 mathematical representation remain separate relations.

### E.17:1 - Intent

Let a practitioner publish the few readable faces that current readers need from one accepted engineering account, without adding claims or turning publication metadata into engineering authority. The optional morphism profile keeps the earlier compositional publication tests for uses that publish morphisms. Ordinary publication does not require this profile.

### E.17:2 - Problem frame

* Different readers often need different parts or presentations of the same accepted account. One or two faces can suffice for a current task.
* Informal renderings can change the meaning, hide omissions, or sever the return to source. Composite morphisms can also lose traceability when their publication claims are used compositionally.
* `PlainView`, `AssuranceLane`, and a packaged `viewpointRef` are easy to overread as `U.View` membership, assurance, or conformance even though none establishes those claims by itself.
* Publication identity, pins, carrier relations, and evidence references matter for some receiving uses, but putting all of them before the first readable face makes ordinary publication unnecessarily hard.

**MVPK** therefore starts from the current source, reader/use, and a sufficient choice of forms. It then adds viewpoint conformance, E.24.PUB occurrence/expression/form/carrier identity, pins, bridge records, evidence, or assurance only when a named use depends on those distinctions.

The optional morphism profile retains the functorial publication discipline for epistemes used as descriptions, including those admitted for specification use. **Part E is conceptual:** no machine-exchange formats are specified here.

### E.17:3 - Problem

1. **Semantic drift in publication.** Unchecked presentations introduce claims not present in the C.2.1 source epistemes, including those about the arrow in the optional morphism profile. Each such episteme, including one admitted for specification use, keeps its claim content, EntityOfConcern, and effective `ReferenceScheme`. Publication form, viewpoint reference, scope, or carrier supplies none of those identity discriminators.
2. **Non‑compositionality in the morphism profile.** Publishing `g∘f` yields faces that do not match composing the faces of `f` and `g`.
3. **View, viewpoint, and face confusion.** A template or publication face is called a viewpoint although its subject, concerns or conformance rules have yet to be fixed. A rendered description is called a view even though its conformance to the selected viewpoint has yet to be established.
4. **Unpinned numbers.** Numeric claims lack unit, scale, reference‑plane, and **edition pins** from Part F or Part G, undermining auditability.

### E.17:4 - Forces

| Force | Tension |
| --- | --- |
| **Compositionality vs legibility** | Preserve arrow invariants across faces ↔ keep each face didactic and audience‑appropriate. |
| **Neutral naming vs domain idioms** | Use vocabulary stable across domains ↔ allow local templates (SOPs, APIs, checklists). |
| **Publication-face independence (A.7)** | Publication preserves EntityOfConcern, episteme, and specification-use boundaries ↔ authors expect rich presentations. |
| **Evidence discipline** | Faces cite CG-Spec and CHR references when numeric or comparable claims are exposed ↔ authors want compact cards. |

### E.17:5 - Solution — the **MVPK Kit**

#### E.17:5.0 - Publication-scope and face-profile binding (normative)

* **Ordinary selection.** Check how readers can consult the source account. One expression can serve several readers. One reader may need both a printable field sheet and an interactive model. Try reusing a form or dropping a duplicate while preserving the required uses. To claim the fewest forms, show why no smaller feasible set serves them.
* **Bounded use before exact scope.** Alongside each selected publication form, state the separate bounded-use declaration in ordinary prose. Identify the applicable `U.PublicationScope` under A.2.6 when scope identity must travel across publication, comparison, exchange, dispute, or reliance. The scope establishes neither `U.View` membership nor permission, evidence, work, assurance, or release, and it encodes neither the selected source, viewpoint, publication-form profile, Publication Characteristics, nor carrier.
* **Resolve before authoring.** Reuse an existing viewpoint when its concerns and rules fit the reader/use. Author a new reusable viewpoint, or create a project-local family declaration under E.17.1, only when the current need cannot be served truthfully by an existing viewpoint or a simple bounded publication face. E.17.0 tests viewpoint conformance. Use E.17.1 to identify the catalogue edition, ordinary family designator, local declaration claim block, and needed `U.ViewpointRef` subset.
* **Optional profile.** A formal MVPK profile fixes the publication-form designators, any declared partial order, Publication Characteristics and pins, and any cross-context or reference-plane constraints. These fields apply only to the optional formal or load-bearing branch, not to the ordinary first result.
* **Canonical labels.** `PlainView`, `TechCard`, `InteropCard`, and `AssuranceLane` are MVPK face designators. None identifies a `U.View`, `U.Viewpoint`, evidence object, assurance result, or gate. Use only the designators needed by the current readers. MVPK-Max is the optional profile in which all four have a use.

#### E.17:5.1 - Terminology (normative)

* **View** (`U.View`): the same C.2.1 episteme individual for which `EpistemeViewpointConformanceRelation(E,P)` obtains under E.17.0 for the `U.Viewpoint` episteme `P`. A publication-form label, `viewpointRef`, direct authoring, A.6.3 construction, or publication occurrence does not establish that membership. An ordinary publication form exposes its current source reference and separate reader/use declaration; add `publicationViewpointRef`, conformance relation, scope, occurrence, carrier, or pins only when those identities change publication or reliance.
* **Publication vs expression vs bearing vs presentation vs rendering vs representation (guard):**
    * **Publication occurrence** = the E.24.PUB relation among E, audience declaration A, bounded-use declaration U, expression X and independently identified carrier C. Recover their identities when availability, recurrence, exchange or reliance depends on them. Preparing an ordinary face can stop with its useful expression; source construction and viewpoint conformance retain their own predicates.
    * **Expression** X. In `PublicationExpressionRelation(E,X,U)`, X conveys the required claims of E for U. A selected reusable form F constrains X through `PublicationFormConformanceRelation(X,F)`. `PublicationFormExpressionRelation(E,F,U)` states that an adequate X conforming to F exists. That three-participant occurrence can continue when the witness X changes.
    * **Carrier bearing** = `PublicationExpressionBearingRelation(C,X)`: an actual state or realization of independently identified C yields X. `PublicationFormBearingRelation(C,F)` states that C bears an X conforming to F. Form-mediated availability requires the same X to witness expression, bearing and conformance.
    * **Presentation** = the order, grouping and emphasis arranged for a recipient in an expression. In a source-preserving MVPK publication, these choices must preserve the required source claims and their qualifications. A different arrangement can change X while preserving E.
    * **Rendering** produces or displays an expression through a carrier. Name the rendered construction when comparing X and the system-performed Work when its production matters. Its decoding, layout or graphical choices can affect recoverability and need the preservation test for the selected use.
    * **Representation** relates an independently identified construction to its subject through a recoverable correspondence. A.6.3.RT and A.6.3.RT.OE govern constructing and using that expression; C.29 supplies the mathematical-lens branch. What can be carried back depends on that correspondence and the operation used. To apply a result, follow the definitions or construction rules from the subject to the representation and work out how the reader can identify the corresponding terms. Where the match is uncertain, try another and look for a difference in the premises, equipment, work or records. If several matches remain, check what follows under each. State what the operation on the entries then tells that reader and which cases it leaves open.
* **Architecture-description mapping note.** An architecture **viewpoint** maps to one `U.Viewpoint` episteme. `PublicationVPId` or `EngineeringVPId` designates it and a `U.ViewpointRef` resolves it. An architecture **view** maps to one episteme that passes E.17.0 conformance. An MVPK face is the separate publication form through which that episteme may be exposed for a separately declared bounded use and, when material, in an exact publication occurrence.
* **Publication work.** A System providing a service can prepare and deliver a face as one Work, several Systems can contribute to that Work, and further parties can use its results in separate Works. Where attribution matters, use A.13 for the actual contributing Systems at the claimed scale and A.15.1 for each relevant Work, its Method, time and containing System. Apply F.6 to a particular performer's contribution and its own obtaining assignment when the claim needs that attribution. Missing F.6 alone leaves independently admitted Work intact. Identify the carrier relation when the claim or downstream use depends on it.
* **Viewpoint (`U.Viewpoint`)** - a claim-bearing episteme edition recognized under E.17.0's dependent-kind rule. Resolve an existing viewpoint when it already states the relevant concerns and conformance rules. Author a new reusable viewpoint, or create an E.17.1 local family declaration inside an identified catalogue episteme edition, only when the current reader/use cannot be served truthfully without that separate result. The declaration packages `U.ViewpointRef` values. The declaration is not another bundle entity. `PublicationVPId` designates the viewpoint episteme. `U.ViewpointRef` resolves it.
* **Explanation-use profile values.** An existing publication form can be paired with a bounded explanation-use profile value such as `SourcePinnedExplanation`, `SourceLinkedExplanationReconstruction`, `DidacticRetelling`, or `SpeculativeRetelling`. The profile value is neither the form nor a new face, explanation, or carrier-rendering kind. Pins, provenance references, and no-new-A.6.B-boundary-claims discipline apply only when the source, transformation, or receiving use makes them material.

#### E.17:5.1a - Episteme-publication relation-position binding  *(normative)*

For functional-description publications, E.17 covers only the publication relation.

**Publication relation position.** A principle scheme, functional diagram, comparison table, screen, export, scenario, explanation, or code-like method description can help interpretation, source-finding, comparison, selected-method inspection, or work-planning preparation.

**Unsupported neighboring claims.** The publication does not by itself assert performed `U.Work`, a work claim, gate passage, evidence, assurance, engineering justification, supervisory relation or control relation, authority, release permission, or a new transformation-flow kind.

**Interface and protocol proximity.** When interface, protocol, schema, boundary, or API wording appears beside a functional-flow description, keep that operational claim with its project claim set and exact reference. Apply the boundary, interface, protocol, or transformation rules in `A.6.B`, `A.6.C`, or `E.18` as the concrete claim requires; do not absorb it into the publication by layout proximity.

**Has the subject changed?** Ask what each account describes. To identify the same system in a drawing of its parts and in a description of its functioning, trace both to the system they designate and apply its identity rule. If the system is the same, check which claims each account warrants about it. When the representation changes, trace the needed result through the change (`A.6.3.RT`). Which distinctions can the recipient still recover? Does the construction supply the required function under the conditions of use? Where several constructions could do so, the function alone will not tell you which one is installed. If a claim about the component is to support a conclusion about a different whole, identify both subjects and establish what that use preserves (`A.6.4`). Use `E.18` for claims about the transformation flow.

**Source recovery.** When a requested use requires a project-side object or relation beyond the publication face, look for a reference in the entry, the governing rule or the records for that object and occasion. Trace how the entry was produced where that helps. Recover the reference that carries the claim if there is one. If the project has yet to record it, use the grounds available under the applicable rule (§5.1a, **No backdating**). The entries below are separate checks. Listing them here establishes neither a single route nor a generic relation between the patterns. Choose those that apply to the claim at issue:

- source wording, publication construction, carrier-relation construction, source relation, project-side reference, or explicit non-use disposition under `C.2.P`;
- appearance-based reliance repair under `A.15.4`;
- project `U.Method`, `U.WorkPlan`, or work-result record under `A.15`;
- evidence and provenance path under `A.10`;
- engineering-justification record under `B.3`;
- constraint or gate decision under `A.20` or `A.21`;
- supervisor-subholon feedback record under `B.2.5`, control-structure-view record under `C.30.LCA`, or a record of the architecture claim under `C.30` or selected-structure claim under `A.22`, as applicable;
- carrier, export, OCR, or front-end distinction under `A.7`, followed by the applicable carrier, front-end, or Work pattern;
- same-entity textual relation under `A.6.3.CR`;
- representation relation under `A.6.3.RT`;
- reduced-use-rendering relation under `A.6.3.CSC`.

**No backdating.** Recover the grounds for the claimed earlier object or relation from the available sources. A present account may establish what happened earlier without claiming that its record already existed then. Do not invent an earlier source, permission, decision, or relation. If the required grounds cannot be recovered, retain the specific gap and withhold only the dependent claim or effect. A prospective repair, decision, or work-plan request can then supply the next action.

Ordinary orientation and source-finding can stay as an inline note.

**Functional-description guard (`CC-MVPK-FD`).** A functional-description publication separates the source `U.Episteme` or episteme-side `U.View`, the particular expression and the reusable publication form (the MVPK face), any present carrier or rendering work, the separate bounded-use declaration, and unsupported neighboring use. The guard applies only when a functional-description face is present. It is not the first universal MVPK conformance gate.

MVPK inherits the distinction among `U.Episteme`, contingent published-episteme use, publication occurrence, particular expression, reusable publication form, `U.View`, carrier, and authority-reference relation. It introduces no durable published-episteme kind or other generic semio kind. A publication face does not define another relation's claim, supply authority, or become the source claim merely by being published. Use the source or authority relation when one is current.

When a morphism publication is encountered or reused, name only the relation positions needed by the current use:

* the selected source `U.Episteme`, `D` episteme, or `S` episteme edition and the claims the publication exposes from that source. Identify its ClaimGraph only when claim identity must travel;
* the `PublicationExpressionRelation` occurrence among that selected episteme, expression X and bounded-use declaration, with form conformance when the use depends on F;
* the `PublicationExpressionBearingRelation` occurrence between independently identified C and X; use the form-mediated predicates when that quantified granularity answers the receiving question;
* the five-participant `EpistemePublicationRelation` occurrence when that selected edition is available to the declared audience for the bounded use;
* the selected episteme's independent E.17.0 `U.View` membership when the publication use calls it a view, plus any separate A.6.3 construction history when current;
* the actual carrier or rendering Work at the claimed scale, any A.10 evidence/provenance path or G.6 path citation needed to replay it; and any G.11 currentness result, only when those neighboring facts are current; and
* the project-side object, reference, or authority relation when the next work or reliance claim depends on it.

Changed claim content, EntityOfConcern or effective reference scheme identifies another episteme under C.2.1. A later-edition claim also requires its source and continuity rule.

Re-evaluate expression, bearing and form conformance when their participants or predicates change. Changing any fixed E/A/U/X/C participant identifies another exact publication. For form-mediated availability, retain the common expression witness.

For broader continuous availability, retain the permitted alternatives under E.24.PUB:4.2.1: changing one expression or losing one copy need not interrupt the broader availability. A file rename alone does not decide carrier identity.

Across these cases, a reader can recover which object or relation is available for reliance: the episteme claim, the published form, the view, the carrier, the typed project-side FPF kind and reference named by value, or the authority-reference relation.

A dashboard tile, generated explanation, card face, credential view, or carrier can guide source-finding, but it does not by itself establish the source claim or effect, gate decision, evidence relation, assurance claim, local system-role kind, separate System-classification judgment, assignment occurrence or state, direct status predicate, responsibility or authority predicate, Work occurrence, or permission.

If its source uses *role or status* without making one of those claims clear, treat that phrase as unresolved recognition wording and ask what the labelled agent, equipment or record is said to do or qualify for. Use `E.10.ROLE` for *role* and `E.10:0.2c.25` for *status* or *ready*. Then use the recovered direct pattern or say which governing rule is missing.

**Source-exposure rule.** A publication-facing unit or its carrier exposes a project-side object only when that object and its direct relation are recoverable. Appearance or production history alone establishes neither. If a `SpeechAct`, `GateDecision`, evidence path, credential or status source, `U.Work` occurrence, `U.Episteme`, or publication occurrence is recoverable, check what its content, scope and grounds warrant. Otherwise withhold the dependent use. Orientation or source-finding can remain available.

#### E.17:5.1b - Shared source-relation and bounded-use vocabulary

Use this vocabulary when a publication face, rendering, generated text, comparison note, narrower-use rendering, source-finding cue, or authority-looking display can be overinterpreted as carrying a wider source relation or bounded-use permission than it carries. The vocabulary names the source relation or bounded-use value for one claim or use. It does not instantiate evidence, gate, assurance, work, commitment, speech act, decision, release, or authority.

| Source-relation or bounded-use value | Meaning for the local claim or use |
| --- | --- |
| `source-pointer-only` | The publication-facing unit points to a possible source but does not show that the source is available, was used, or makes the claim recoverable. |
| `source-relation-unknown` | The publication-facing unit does not yet show whether the needed source relation exists or makes the local claim recoverable. This blocks the downstream use until checked. It does not show that the underlying world claim is false. |
| `source-relation-not-needed` | No operative work, reliance, evidence, gate, assurance, bridge, source-dispute, release, or durable-naming claim is present for this publication-facing unit. Orientation, learning, source-finding, review, or planning preparation can proceed without inventing a source relation. |
| `source-not-recoverable-here` | The needed source relation can exist elsewhere, but it is not recoverable from this publication-facing unit or its stated source refs. Reopen the source for that claim. Keep supported uses, including source-finding. |
| `source-relation-absent` | The needed source relation is known absent from the current publication-facing unit and available source set for the stated use. Block that use; do not infer that the underlying world claim is false merely from this absence. |
| `source-available` | The cited source can be recovered or inspected for the current use. Availability does not establish that the rendering used the source correctly. |
| `source-retrieved` | The cited source has been recovered for the current check. Retrieval does not show that it was used correctly or makes the local claim recoverable. |
| `source-used` | The named source, rather than only similar background, was used in the generation, rewrite, rendering, comparison, work, or reliance linked by the inspectable source relation. If that relation is unavailable, leave the corresponding source-use claim unresolved and block only use that requires it. Retain independently established claim support and uses for which the available grounds still suffice. |
| `source-faithful` | The publication-facing unit stays within the source claim relation for the stated use. Omissions, declared source-loss modes, and additions are visible enough to inspect. |
| `claim-recoverable-from-source` | The local claim is recoverable from the source, declared correspondence relation, or required typed project-side FPF kind and reference named by value for the stated use. |
| `claim-not-recoverable-from-source` | The local claim is not recoverable from the source relation currently available. |
| `claim-conflicts-with-source` | The local claim conflicts with the available source relation. |
| `claim-plausible-only` | The claim can sound reasonable, but the source relation currently available does not carry it. |
| `source-omitted` | Relevant source claim, source passage, qualifier, condition, alternative, caveat, or uncertainty is missing from the publication-facing unit. |
| `source-loss-declared` | The publication-facing unit declares a source-loss mode such as omitted-detail, qualifier-loss, redaction, aggregation, scope-narrowing, recoverability-loss, or representation-factor-loss for the local source-to-rendering relation. |
| `claim-widened` | The publication-facing unit turns a source possibility, hypothesis, bounded condition, low-confidence statement, narrower permission, or source-finding cue into a wider claim or use. |
| `added-linkage` | The publication-facing unit adds a causal, explanatory, bridge, comparison, work, evidence, gate, or authority relation not already carried by the source relation. |
| `independent-verification-present` | The result or evidence basis of an independent check of the local claim is recoverable under the pattern that defines or tests that result, together with the outcome, applicable qualifications, and named bounded use. One example is an `A.20` `ConstraintValidityResult` with `evaluationState=evaluated` and `outcome=satisfied` for a named applicable constraint, subject, case, and evaluation window, with its witness. An existing qualifying result suffices. Source availability alone does not establish verification. |
| `admissible-for-this-use` | The face is usable for the named bounded purpose only. Wider work, evidence, decision, bridge, gate, release, or assurance use requires the separate object and relation that carry that claim. |
| `downstream-use-forbidden` | Do not rely on the unit for the named downstream claim or effect when a loss, contradiction, omission or scope limit defeats that use. What someone actually relied on is a separate question. |
| `reopen-trigger-present` | A stated change, dispute, use escalation, source update, context shift, missing source relation, or contradiction requires return to the source-bearing side or recheck of the concrete claim, predicate, definition, constraint, or downstream record. Add assertion or ClaimGraph identity only when that identity is material. |

Patterns can use shorter local field names such as `sourceRelationStatus`, `explanationSourceStatus`, or `representationValidityStatus` when the local object is clear. Comparative patterns split source-relation status from comparative-relation status instead of using one overloaded field. The local field remains interpretable through the vocabulary above, and the bounded use is named beside it when downstream reliance could change.

For ordinary use, name only the status distinction that changes the next bounded use. The common light states are `source-pointer-only`, `source-relation-unknown`, `source-relation-not-needed`, `source-not-recoverable-here`, `admissible-for-this-use`, `downstream-use-forbidden`, and `reopen-trigger-present`.

The vocabulary is neither an ordered source-stage scale nor a source-record or authority taxonomy, and it does not substitute for evidence, assurance, gate, or work records. A missing source relation blocks only the unsupported use. It does not prove the underlying world claim false. If `independent-verification-present` is relied on, name the separate evidence, assurance, decision, work, or bridge record that supplies the independent basis.

#### E.17:5.1c - Shared use-boundary terms

Use these terms when a publication face, rendering, narrower-use rendering, explanation, comparison note, source-finding cue, or authority-looking display can be interpreted beyond its named source relation. Define these terms once, in this section. In local patterns, use the same terms and link here.

| Term | Meaning for FPF use |
| --- | --- |
| `orientation use` | The publication-facing unit helps a reader find, inspect, triage, compare, teach, discuss, or prepare planning while the unit does not carry a downstream work, reliance, claim, or effect. |
| `reliance use` | The publication-facing unit is used as the source relation for an engineering claim or effect that changes a next work occurrence or reliance use, such as method choice, work plan, performed-work claim, release, gate, approval, reliance on an unresolved *role* or *status* label (§5.1a), a recovered classification, assignment, assignment-state or direct-status claim, evidence, assurance, or external-impact action. |
| `work, reliance, claim, or effect` | A claim or instituted effect about method selection, selected method, `U.WorkPlan`, performed `U.Work`, work result, gate or release, reliance on an unresolved *role* or *status* label (§5.1a), a recovered local system-role-kind classification, assignment occurrence, assignment state or direct status predicate, evidence, assurance, boundary or policy effect, or another typed project-side FPF kind and reference named by value. |
| `operative claim` | A claim whose acceptance would change the next bounded work occurrence or reliance use, the typed project-side FPF kind and reference named by value to recover, or the cross-context use of the publication-facing unit. Explanatory prose, examples, and source-finding cues are not operative claims unless they are used that way. |
| `non-admissible downstream use` | A wider use that the current source relation does not carry. Narrow the use, return to the source-bearing side, recover the missing relation, or apply the concrete work, evidence, decision, bridge, gate, release, or assurance rule that carries the wider claim. |
| `reopen trigger` | A dispute, use escalation, missing, stale, or contradictory source relation, source update, context or window change, or wider claim that requires source refresh, re-expansion, or application of the concrete rule or test carrying that claim. |
| `authority-looking case` | A recognition phrase for a publication-facing unit that can be overread as permission, approval, evidence, gate passage, assurance, responsibility, authority, release, or an unresolved *role or status* claim. It is not a U-kind or authority record. For an unresolved *role* or *status* label, follow §5.1a. Then recover the current result: a local system-role kind and classification, an assignment, assignment state, another participant or status predicate, responsibility or authority, Work whose performer is recovered through A.13 and which A.15.1 admits independently, optional precise F.6 attribution when expressly consumed, ordinary non-use, or the missing governing rule for that use. |

#### E.17:5.1d - Compact boundary aid for the present claim or effect

When a publication-facing unit, publication face, rendering, narrower-use rendering, explanation, comparison note, dashboard tile, credential view, status view, carrier, or generated unit creates more than one possible interpretation, separate the claim being made or effect being used now and cite the source relation that makes that claim recoverable. Apply the aid to the present claim or effect. It does not classify the whole unit. The same unit can expose several typed records. Trace each claim or effect to its own grounds. If the reader must use several together, establish how their subjects, conditions and times must match. For a decision about one installation, check that they apply together to that installation. Two current approvals may cover different configurations.

**Mixed-case precedence.** When several publication-use patterns appear possible, repair the smallest unstable interpretation that changes the current bounded use before applying a neighboring pattern whose claim or effect is present:

1. If one local head is the only unstable part, apply `E.17.AUD.LHR` or `C.2.P` to restore the local kind, relation and bounded use. Then answer any remaining question about the claim.
2. If the bounded `PublicationUnit` or the interpretation of its primary subject is unstable, apply `E.17.AUD` or `E.17.AUD.OOTD` before using `E.17.ID.CR` or `E.17.EFP`. Use `EntityOfConcern(E)` for that subject only when the unit carries one identified claim-bearing episteme `E` and both name the same entity.
3. If the unit is stable and the present problem is comparison overread, apply `E.17.ID.CR`; use `F.9`, `C.11`, `A.20`, or `A.21` only for an equivalence, recommendation, selection, decision, gate, or release claim.
4. If the unit is stable and the present problem is explanation overread, apply `E.17.EFP`; use `A.10`, `B.3`, `A.20`, `A.21`, or `A.15.4` only for an evidence, engineering-justification, gate, release, work, or reliance claim.
5. If the present problem is a durable reusable name, UTS row, Core-facing term, or cross-context naming relation, apply `F.18`; otherwise keep the lighter local repair pattern.

| Present claim or effect question | Apply or recover |
| --- | --- |
| Is the face being used to guide work or reliance by appearance while the acting user still lacks the concrete project-side relation? | Use `A.15.4` to repair appearance-based reliance, then recover the `A.15`, `A.15.1`, `A.10`, `B.3`, `A.20`, `A.21`, `A.2.8`, `A.2.9`, `A.6.B`, or other project-side reference needed by that use. If that relation is already the live question, use it directly. |
| Is the publication-facing unit being used as evidence, provenance, attestation, currentness, freshness, or a claim-bound evidence relation? | Use `A.10` when the evidence/provenance source-to-use account is implicit or must remain replayable. When currentness or freshness is claimed, cite the G.11 result and let A.10 represent only the bounded source-to-use path. |
| Is the publication-facing unit being used as engineering justification or assurance, including the confidence and limits of that claim? | Use `B.3` for the assurance or engineering-justification claim, with its evidence, limits and currentness explicit. |
| Is the publication-facing unit being used as work-entry readiness? | Use `A.15.5` for the result about the WorkPlan and PlanItem, readiness criterion, checking Work, current inputs, reliance window and stop or recheck condition. A gate or permission remains a separate result. |
| Is the publication-facing unit being used as gate passage, constraint validity, adjudication, or release decision source? | Recover the `A.20` constraint result or `A.21` gate result and the applicable rule, subject, source results, scope, window, and action consequence. Add a log, replay witness, freshness result, or evidence path only when the governing rule or receiving use requires it. A release claim also retains its own decision or authority basis. |
| Is it the same EntityOfConcern with textual restatement only? | `A.6.3.CR Conservative Retextualization`. |
| Does an operation on the same EntityOfConcern depend on changing the representation language or reasoning medium? | `A.6.3.RT Representation Transition`. |
| Is it deliberately reduced-use and useful only under narrower bounded use, `non-admissible downstream use`, and source-bearing reopen? | `A.6.3.CSC Controlled Semantic Coarsening`. |
| Is the primary issue explanation-facing rendering class on an existing MVPK face? | `E.17.EFP ExplanationFaithfulnessProfile`. |
| Is the primary issue one bounded comparative review unit over sources? | `E.17.ID.CR ComparativeReviewUnit`. |
| Did the subject change, perhaps along with the terms, categories or records? | Identify what each account concerns under its own conventions (`C.2.1`). For the same subject, compare the claims and what each permits you to infer (§5.1a). If the work requires carrying a claim between representations, use `A.6.3.RT`. For different subjects, check the proposed use across them (`A.6.4`). If identity remains open, what can you still justify on every remaining reading? |
| Is the publication-facing unit being used as bridge, substitution, equivalence, "same", "equivalent", "align", or "map" wording, or cross-context comparison relation? | Use Part F and `A.6.9` to repair the wording. Use F.9 for the obtaining Bridge, bounded-use claim, optional `CL`, evidence and loss boundaries, and optional Card. Use F.9.1 only for a separate stance note about that claim. Comparison alone is not a Bridge, and a publication face is neither the Bridge nor the note. |
| Is the live question carrier, export, OCR, screen, front-end behavior, or work on carriers? | Use `A.7` to repair a conflated relation position; recover the carrier or front-end relation under its direct pattern, and use `A.15.1` for a dated Work claim. |

**Evidence-path boundary.** An `A.10` evidence/provenance path, including one that cites attestation, freshness, or a G.11 currentness result, carries only the claim it instantiates, identified by value. It does not approve or authorize work, pass a gate, perform work, supply release permission, or raise assurance or engineering-justification use unless the typed project-side FPF kind and reference named by value that carries that downstream claim is also instantiated, such as `A.15.4`, `A.15`, `A.20`, `A.21`, or `B.3`.

**Gate-display boundary.** A dashboard tile, status view, or release screen exposes a gate decision only when the `GateDecisionResult` is recoverable with its decision subject, bounded action, profile application, check-application references, decision, action consequence, scope, window, and recheck condition under A.21.

Add evidence, currentness, replay, or audit references only when the applicable rule or receiving use requires them. Withhold only conclusions that lack their required grounds. Color, label, layout, or proximity establishes neither gate passage, release permission, nor performed Work.

#### E.17:5.1e - Local review fields are not FPF kinds

Local review fields and values in CR, RT, CSC, EFP, ID.CR, or a neighboring publication-use pattern are local aids for one case. They are not `U.Kind`, `RelationKind`, evidence, gate, authority, work, publication face, or another project-side object unless the pattern that defines that object establishes its membership. When a local field starts carrying such a claim, cite the object and say whether the cited pattern defines it, constrains it, or supplies its test.

#### E.17:5.1f - Shared anti-overread invariants for publication-facing units

Use the FPF pattern that defines, constrains, or tests the claim being made or effect under use. Keep any local review field local, preserve reduced bounded use, and address only the unsupported wider claim or effect through the source relation it requires.

**Source-relation minimality.** Name the smallest direct relation sufficient for the live use. A source reference, publication occurrence, evidence path, engineering-justification record, gate decision, and release decision are different objects or relations. Choosing one licenses none of the others. Do not apply `A.10`, `B.3`, `A.20`, or `A.21` when the use needs only source-finding, orientation, or inspection of an existing source episteme, publication occurrence, or status-register entry.

**Local repair vs publication redesign.** A local epistemic precision repair is enough only when it can preserve the current publication face or `PublicationUnit` while fixing one head, boundary, source relation, bounded use, explanation class, or unsupported downstream claim. If layout, grouping, visual emphasis, comparison arrangement, generated explanation, hidden source limitation, or mixed EntityOfConcern packaging still induces overread after the local relation is repaired, create a redesigned publication face or `PublicationUnit` instead of adding warning text around the misleading form.

**What can the display support?** Read the wording and layout under the conventions available to the intended reader. For each consequential reading they allow, trace the conclusion to the source and the action to the permitted use. Resolve any unsupported inference the unit invites. If the choice of design depends on which reading predominates in practice, look first at records of use. A visible `Approved` head needs a recoverable approval basis under its governing rule, including the gate result when gate passage is claimed, or a different head. Sorted output needs its comparator or sorting relation visible if no recommendation is intended. Generated explanation separates inferred links from pinned source claims by wording, label, or source reference.

**Visual cue claim pressure.** Layout, order, color, prominence, icon, grouping, and proximity can imply evidence, readiness, preference, equivalence, approval, or verification. Green can suggest readiness, top position can imply preference, and grouping can imply equivalence. Proximity to evidence can suggest an evidence relation, a badge can suggest approval, and a lock or checkmark can suggest verification. If the reader could rely on that implication for a conclusion or action, recover the evidence, assurance, gate, decision, recommendation, bridge, approval, or other record or relation that carries it, or redesign the face so the unsupported overread is no longer invited.

**Extraction survival.** Read the excerpt, screenshot, translation or retelling on its own. What can the recipient recover at the point of use? A screenshot may show a whole gate decision or just a colour. A quoted row may omit the comparison rule. A paragraph may lose a source or a boundary of use. Restore what the judgement requires in the extract or through references the reader can follow with the time and permissions available. Recheck the judgement there.

**No-extra-pattern case.** If a publication-facing unit has bounded use only for ordinary orientation, learning, source-finding, review, comparison, or planning preparation, and no operative work or reliance, evidence, gate, assurance, bridge, source-dispute, or release claim is present, keep the existing publication source relation and proceed with ordinary use.

**Pattern-inflation anti-pattern.** Do not apply a neighboring pattern merely because the publication-facing unit resembles a worked example. Use it when the reader needs it to establish the claim, explain its grounds or decide what can be done next.

**Strategic overread invariant.** Apply the same anti-overread rules whether the misleading interpretation is accidental, conventional, incentive-driven, or intentionally induced by publication design.

Green status color without `GateDecisionRef`, reviewed-looking wording without approval, selective source links without operative-claim source relation, comparison ordering without selection decision, hidden caveats behind a source link, or pins for trivial claims beside unpinned causal linkage do not create evidence, gate, decision, assurance, work, release, or bridge relation by design pressure.

**Carrier-travel invariant.** A copied, exported, screenshotted, summarized, generated, translated, or re-rendered face can carry orientation or source-finding cues. It carries no evidence, authority, gate, approval, engineering justification, work, currentness, or release relation unless the corresponding object and relation remain recoverable for that use.

**Derivative-chain decay.** A second-order rendering inherits at most the bounded use that is explicitly carried from the prior source relation. It does not inherit source faithfulness, evidence relation, currentness relation, authority-reference relation, gate decision, work relation, or reliance relation by default.

**Publication-face snapshot and refresh identity.** A face can keep the same layout, name, or carrier while its source pins, data window, source-relation status, currentness, `EditionId`, or bounded use changes. Visual sameness is not source, evidence, or use-boundary sameness.

Beyond orientation, identify the face edition or snapshot, the source pins or data window that still carry the claim, and any changed bounded use. If a basis is missing, retain independently supported uses and reissue the face as needed from the source under E.17 and the concrete downstream rule that the new use needs.

**Claim-level source relation only.** Do not assign one whole-unit source-relation status unless every operative claim in that publication-facing unit has the same source relation named by value for the same use and unsupported downstream uses are explicit.

**Modality and deontic-force preservation.** Publication-facing transformations preserve possibility, obligation, permission, recommendation status, decision status, confidence, scope, and temporal window when those values change the claim or use. If one changes, narrow the bounded use or apply the concrete definition, constraint, decision, evidence, work, gate, or authority rule that carries it.

A comparison can support a recommendation, and a face can communicate a decision. Identify what supports each claim. An explanation may contain the actual warrant or observation the reader needs. Its success as an explanation alone establishes neither permission nor any reported downstream effect. Linking a source leaves its availability for reliance to be established. For a claim that a release passed a required gate, recover the applicable gate result. A link can help readers locate a proposed release before anyone has decided whether to approve it.

This preservation rule also applies across extraction, translation, screenshotting, summary, and generated retelling. A translated permission is not wider permission, a screenshot of approval-looking display is not an approval record, a summary of evidence is not an evidence path, and a generated retelling of a decision is not the decision record unless the source relation that makes the operative claim recoverable by value and source pins survive in the new publication-facing unit.

**Reader position is not a project system-role kind or assignment.** Reader position, audience, target user model, verifier position, review-reader position, and learner position do not become project system-role kinds, `U.SystemRoleAssignment` occurrences, decision authority, gate authority, issuer relations, responsibility relations, or Work contexts by publication.

If any of those values is current, cite its typed project-side reference and direct predicate separately. Otherwise say which governing rule is missing rather than inferring it from a reader label.

**Source-gap states.** When a required source relation is missing, identify the gap. The source may be unnamed, named but unavailable, or available but unused. A used source can be insufficient. A source can also be stale, outside its window, or contradicted. Another possible gap is a mismatch among the source-maintenance System, the relevant maintenance contributions, their actual performers under A.13 and each Work independently admitted under A.15.1, the status register, and a separately established responsibility relation. Add F.6 only when the source-maintenance comparison expressly consumes precise assignment-bound attribution; its failure alone leaves independently admitted maintenance Work intact.

For source-maintenance responsibility or status-register authority, establish the applicable rule or decision and the facts that make it apply to this holder and scope. A rule may attach a duty or authority to an obtaining assignment. Classification has its own grounds. Block only the unsupported effect and keep any reduced bounded use available.

**Measure and display overread.** Before relying on a displayed number, score, percentage, color, rank, confidence, similarity, or status, recover the claim and its source. Retain the characteristic or criterion, scale, scope, window, aggregation rule, calibration, or evidence basis only where the applicable pattern requires it or it changes the value's interpretation. A status or ordinal judgment does not become a measurement by display. If the basis required for the intended use is missing, keep any other use that has sufficient grounds.

Use A.10 when the relied-on source-to-use account is implicit or must remain replayable, B.3 for a named assurance claim, A.20/A.21 for a constraint or gate claim, and F.9 only for a separately claimed Bridge or its bounded use. F.9.1 may add a stance note about an already constituted claim.

**World-contact stop.** When a source update, revocation, policy change, holon-state change, incident, model update, environmental change, or new observation changes a premise required by a downstream use, revalidate that affected use before continuing it. Refresh the source, reissue the publication, or recover a changed project-side result as that use requires. Reuse unaffected results. A changed label or edition alone does not establish changed meaning or invalidate every publication use.

**Functional-description boundary.** A functional, architectural, descriptive, representational, or explanatory fit claim creates no permission, obligation, approval, gate passage, release relation, performed-work evidence, or engineering justification. The explanation can give an argument or identify the actual evidence, authority, decision or Work on which a particular conclusion depends. Evaluate those grounds for the receiving use.

**Mixed bundle no-shared-evidence-relation rule.** A bundle with source-pinned, reduced-use, speculative, didactic, comparison, and evidence-facing parts is not interpreted under one shared evidence relation or use-boundary value borrowed from another member. Each operative claim keeps its own source relation and unsupported downstream use.

**Educational usefulness.** A tutorial can contain a derivation sufficient for an engineering conclusion. A workshop record can show what a participant did. To credit the participant with choosing a model, establish what the exercise, tutor or tool supplied and what the participant selected under those conditions. To report gate passage, approval or release permission, identify the effective decision or act the applicable rule requires, wherever it is recorded.

**Comparison exposes conflict; it does not adjudicate it.** A comparison note can expose contradiction, asymmetry, different foregrounding, or residue. It does not select an option, approve release, pass a gate, or create bridge or substitution relation unless the corresponding `C.11`, `A.20`/`A.21`, `F.9`, or other decision relation carries that result.

**Same unit, different uses.** A green tile can locate a source, expose an `A.10` evidence path and `G.11` currentness result or report an `A.21` decision. A generated comparison may also explain a difference (`E.17.EFP`), summarise earlier work (`A.6.3.CR`) or simply point to it. Establish each use separately.

**Archetypal publication-use cases.** Use examples like these to recognize publication uses:

- **Green dashboard tile.** A tile says `Model ready`. Treat the tile as the `PublicationUnit` when that tile carries the present release overread. To report the displayed text alone no gate analysis is needed. For gate passage recover the A.21 gate result and the source basis required by its profile application. A release claim also needs its own decision or authority basis. Without those, retain only conclusions supported independently. Green color or placement supplies neither result.
- **Generated explanation with source links.** A generated text explains a method and cites sources. The explanation rendering is not source replacement. For an operative claim, rely on a link only when it pins that claim. Retain the subject grounds required by any Work or reliance claim; use `A.10` when its source-to-use account is implicit or must remain replayable. If the required grounds are absent, keep the rendering as reader help. If the rendering is deliberately reduced-use, use `A.6.3.CSC`.
- **Comparison table.** A table compares two methods and places one first. Recover the ordering rule, sources and shared comparison frame. A decision reported beside the ranking needs its own grounds (`C.11`). Without them use the table for the supported comparison. Use F.9 if the comparison needs a semantic correspondence. Establish equivalence only when needed and on its own grounds. F.9.1 may add a stance note about an established bounded use.
- **Unrecovered source wording.** A draft uses source-object wording, undeclared interpretive-view shorthand, or generic unit wording without naming the FPF kind. Recover the FPF kind and relation positions instead of minting source-relation pseudo-kinds or undeclared interpretive-view pseudo-kinds. Use `PublicationUnit` only when a bounded reader-inspected unit inside a publication is present; otherwise use the episteme, view, publication, carrier relation, section of a named non-pattern FPF publication form whose reader-help function and reference are recoverable, `A.6.P` relation claim, or typed project-side FPF kind and reference named by value.
- **Translated tutorial.** A translated tutorial can improve reader access to an FPF pattern. It is a derivative rendering, not the original source. Operative claims need source mapping for reliance, translated heads can need `E.17.AUD.LHR` or `C.2.P`, and `F.18` is present only when durable naming, UTS, Core-facing, or cross-context naming work is intended.

**What else does the reader need?** If the conclusion is unsupported, keep only the uses that still have grounds. A reader can locate a proposed release even when its approval is open, or inspect a comparison without a selection. Follow the references below for questions still open.

- To recover a misnamed source or relation use `C.2.P`. A local wording repair can suffice. `F.18` handles durable or shared names.
- When an extract changes the subject, intended use or boundary of a claim, recover them under `E.17.AUD` and `E.17.AUD.OOTD`. For a change of expression alone use `A.6.3.CR` or `A.6.3.RT`.
- For a comparison check `E.17.ID.CR`. A separate selection, correspondence, evidence or release claim requires its own grounds. Use `F.9` for the relevant cross-context relation.
- For an explanation check `E.17.EFP`. If the new connection is causal, use `C.28` to establish it. Apply `B.3` for a named assurance claim. The readability of an MVPK face settles none of these questions.

**Concrete reopen trigger.** Name the condition and the nearest source-bearing side or the concrete definition, constraint, test, decision, evidence, work, or authority relation to revisit. A vague `reopen if needed` does not preserve the source relation.

#### E.17:5.2 - Declared `publication-face kind` values at Part E

Part E restricts `publication-face kind` values to the literals **publication face/form** and **interop publication form**. `PlainView`, `TechCard`, `InteropCard`, and `AssuranceLane` are face designators, not additional U-kinds or automatic `U.View` memberships.

**USM linkage (normative when exact scope identity is current).** An ordinary face first states its bounded use. When that bound must be cited, exchanged, compared, or relied on independently, identify `U.PublicationScope` under A.2.6.

Read the following inclusions on a common description of the circumstances of use. If the descriptions differ, show how each relevant condition can be tested on the corresponding facts in that common description ([A.2.6 §7.2](../05-part-a---kernel-architecture-cluster/14-a-2-6---unified-scope-mechanism-test-scope-membership-and-co.md#a2672---serial-composition--when-to-intersect-and-how-to-trace-successive-stages)). For instance, specifying an audience can restrict which uses a publication supports. Adding an audience field to a record alone leaves open which uses qualify.

For a face whose admissible use relies on claim `c` in episteme `E`, `PublicationScope(face_E) ⊆ ClaimScope(c)`. For a capability-description episteme `E`, the EntityOfConcern is holder System `H` (A.2.2). If the face presents a qualified holder-ability claim `C` about `H` from `E` for work admission, `PublicationScope(face_E) ⊆ WorkScope(C)`, where `WorkScope(C)` is the work-condition basis designated by `C`. Any relied-on `ClaimScope` remains a separate constraint. When both bounds apply, `PublicationScope(face_E) ⊆ ClaimScope(c) ∩ WorkScope(C)`. Establish permission to perform work and any claim of actual performance separately.

A cross-context semantic claim separately retains its F.17 endpoint senses, F.9 Bridge, bounded-use claim, and any current A.10 or B.3 reliance result. An optional F.9 `CL` summarizes evidence strength. It is not a relation or use condition.

**Publication-face naming discipline.**

* The only `publication-face kind` values are **publication face/form** and **interop publication form**.
* Concrete face designators end in **...View**, **...Card**, or **...Lane** only within this family; `-Lite` marks a profile of that form. Neither suffix establishes kind membership.
* `PlainView` is a face designator, not a `U.View` claim. Use `U.View` only for an episteme that passes E.17.0 conformance.
* `AssuranceLane` can expose evidence bindings or pins, but it is not an assurance claim, evidence-sufficiency result, confidence verdict, gate, or release permission.
* **carrier**, **bearer**, and **holder** retain their exact carrier or relation meanings and do not name a view or publication entity.
* Any legacy `ViewFamilyId` token is only the ordinary family designator used to retrieve one local E.17.1 declaration claim block inside the identified catalogue episteme edition. It is not a local id kind, `U.View`, `U.Viewpoint`, bundle-membership rule, or face kind.

**Profiles select only needed faces.**

* **MVPK-Min:** one selected face, normally a `PlainView` or `TechCard-Lite`, for one or more compatible uses. No assurance or interoperability face is implied.
* **MVPK-Lite:** two or more faces serving distinct needs; add `AssuranceLane-Lite` only for an evidence-facing use and `InteropCard` only for an identified external consumer.
* **MVPK-SetReady:** add the faces and pins required for replayable or external interchange; concrete exchange formats remain outside Part E.
* **MVPK-Max:** use all four designators only when all four reader/use obligations are current. It is not the default completeness target.
* A *-Lite* face removes only optional fields and retains every claim. Enrichment adds fields or pins without retracting, widening, or strengthening the source claim.

#### E.17:5.3 - The publication-face kit

The optional morphism-publication profile uses representation-side constructors, not another viewpoint ontology:

1. `FaceObj_s` is the conceptual object component for publication face designator `s`.
2. `F_face` is the finite set of publication-form designators. Its default formality order is `PlainView <= TechCard <= InteropCard`; `AssuranceLane` remains independent.
3. `Emit_s(-) : EpMorphism -> FaceMorph_s` constructs candidate face expression content X under an identified expression domain for `s` when this formal profile is current. If that work also constructs a different claim-bearing episteme, identify that receiving episteme and its source relation separately.
4. The coherence rules in section 6 and the pin policy constrain this representation-side construction.
5. `InteropCard` may carry references that identify the interoperability concerns; concrete exchange schemas remain outside Part E.

`FaceObj_s`, `FaceMorph_s`, and `Emit_s` are local conceptual-form symbols. They are not public U-kinds, `U.Viewpoint` epistemes, `U.View` individuals, publication occurrences, or presentation carriers.

**Result.** `MVPK(f,F_face)` yields a C.13 collection of selected publication forms, each paired with a current source reference and separate bounded-use declaration. The construction also identifies the expression X made under each selected form, with its expression-domain equality and source/use binding.

If publication work constructs a different claim-bearing episteme rather than only an expression of the selected source episteme, identify that receiving episteme and its A.6.3 or other source relation separately; it is not the face.

For each actual publication, E.24.PUB separately tests expression, carrier bearing, selected form conformance and the E/A/U/X/C publication occurrence with its declared audience, bounded use, and recurrence rule. E.17.0 conformance, A.22 organization and any C.29 mathematical representation remain separate and are checked under their own patterns.

If a current use depends on organization among selected forms or among separately identified epistemes, select the `U.Structure` under A.22 from the corresponding collection, obtaining organizing relations, applied constraints, and use frame; the face collection supplies no structure by itself.

`PromoteFace[s->t]` changes publication-form explicitness; it changes neither episteme identity nor viewpoint membership and adds no claims. A change to X changes an exact publication when that X is its fixed participant. An unchanged E can remain continuously available through the permitted alternative expressions or carriers.

#### E.17:5.4 - EntityOfConcern-side input and output vs publication (normative convention)

1. **Input and Output are signature-side declarations.** The **Input and Output** sections of a morphism describe declared input and output data or episteme types under the morphism signature; they do **not** depend on any publication face.
2. **No independent Input/Output specification.** In the optional morphism profile, keep the signature-side declarations authoritative. Provide an accessible return to those declarations, or carry the needed source-attributed declarations and material pins when the face must support use without that access.
3. **Use Signature only for signatures.** Use **Signature** only when the named object is a signature under an applicable signature pattern, such as `U.Signature`. On faces, use **TechName** or **PlainName**.
4. **Comparison and ordering.** A bounded source contrast under E.17.ID.CR retains its shared review frame and row-level comparison criteria. When a face publishes selection or an ordering, preserve the source-defined set or order semantics, make the comparator and any scalarization explicit, and cite `ComparatorSetRef` where that formal comparator family is used.
5. **Bridge and plane references.** A semantic crossing cites its F.9 Bridge and separate bounded-use claim. A plane-dependent value cites its characteristic, selected `ReferencePlane`, and applicable C.16 or A.19.CPM transfer or comparison rule. If B.3 is triggered and its assurance claim depends on an integration relation, retain that relation's B.3 `CL` and `Φ(CL)` reference; infer no penalty from an F.9 Bridge or publication face.
6. **Carrier references and relation positions.** When the use depends on them, name the carrier reference, any A.10 evidence/provenance path or G.6 path citation, and the G.11 currentness result; keep `U.Work` occurrences distinct from epistemic claims via relation positions.
7. **Publication is not execution.** Publication morphisms carry no time or resource semantics; any build, render, or upload work is separate **`U.Work`**.

#### E.17:5.5 - Pins and local publication-profile fields (normative)

**Intent.** Make publication-time numeric, comparison, evidence-reference, and crossing claims explicit and auditable without minting another public kind or importing geometric metaphors. Do not use “axis” as a generic name for a profile field. This is an optional formal branch. An ordinary publication form retains only the source pins needed to interpret claims used from it.

**Reuse existing definitions.** Identify the measured Characteristic, its membership criterion and Scale. For several coordinates, identify the space from its ordered basis and the structure used on it (A.19:5.1.1.1).

**Can the reader recover the quantity after shortening the text?** Remove all the proposed omissions together. Could the same remaining words and accessible references now support two readings that would change the value, comparison or action? Restore a distinguishing condition where the reader needs it. Two expressions can each look dispensable when the other still supplies the unit.

A publication-profile field, abbreviated locally as a **PC field**, is only a field in the selected E.17 formal profile: it points to one of those admitted values or to another value or relation whose meaning is already defined. A PC field is not a `U.` kind, characteristic, evidence relation, comparator, bridge, or viewpoint by being present.

**Initial local fields.** Use only the fields that the selected publication form and receiving use consume:

* **PC.Number** — a displayed numeric or comparable value of a `U.Characteristic`; name the characteristic reference and its unit, scale, reference plane, and edition when they affect interpretation.
* **PC.EvidenceBinding** — a reference to an existing A.10 evidence path, evidence carrier relation, F.9 Bridge occurrence or description, or optional F.9 `CL` note; the field supplies no evidence, relation truth, or use permission.
* **PC.ComparatorSetRef** — a reference to the comparator family used by a declared partial order.
* **PC.CharacteristicSpaceRef?** — an optional reference to the exact space under A.19 when the claim is interpreted in that space.

These are local field names, not members of a catalogue of public kinds. A formal profile may declare another local field only by naming the admitted value or existing reference it carries, the predicate or relation that gives it meaning, the consuming publication use, and any required pins.

**Norms (E17-PC).**

* **E17-PC-1 (Exact grounding).** A numeric or comparable field resolves the `U.Characteristic`, the membership or interpretation predicate or CG-Spec reference that gives the value meaning, and material pins `{unit, scale, reference-plane, edition}`.
* **E17-PC-2 (Lexical discipline).** Use **Characteristic**, **slot**, and **CharacteristicSpace** for those governed objects. Retain literal mathematical or domain terms such as axis, dimension or plane when they name the actual construction; a spatial metaphor must not hide the characteristic or relation being asserted.
* **E17-PC-3 (No hidden arithmetic).** A form does not hide aggregation or normalization. It cites the calculation or normalization definition and edition.
* **E17-PC-4 (Crossing).** For a semantic crossing, cite the F.9 Bridge and separate bounded-use claim. For a plane-dependent value, cite the selected `ReferencePlane` and applicable transfer or comparison rule. Add an F.9 `CL` note or B.3 penalty reference only when the receiving use consumes it. A field manufactures none of these relations or claims.
* **E17-PC-5 (Edition pinning).** Fields that rely on maps, distances, spaces, set semantics or transfer rules pin the applicable editions. Revalidate an affected use when a relied-on meaning or condition may have changed; reissue when that result or an applicable publication requirement calls for it. Preserve supported historical and unaffected uses.
* **E17-PC-6 (Viewpoint conditionality).** The separate bounded-use declaration says why each field is present. Resolve `publicationViewpointRef` only when the selected episteme is claimed as a `U.View` or the formal operation depends on that viewpoint. `PromoteFace[s->t]` may reindex or annotate a form; it adds and widens no claim.

**Publication-form responsibilities when this profile is selected.** `PlainView` may show **PC.Number** only when the characteristic and material pins resolve; otherwise omit the unsupported number. Use qualitative wording only when independently supported and sufficient. `TechCard` may add **PC.ComparatorSetRef** or **PC.CharacteristicSpaceRef?** only for a declared ordering or characteristic use. `AssuranceLane` may carry **PC.EvidenceBinding** only as a pointer to the evidence or policy relation. `InteropCard` remains notation-neutral and points to the references needed by the external consumer.

**Extending the profile.** Give a new local field a plain and technical label, the value or reference it carries, the predicate or relation that gives it meaning and establishes membership or applicability, the identity-relevant edition, pinning rule, and one named consuming use. If the work instead needs a new public ValueKind, return that as a separate kind-settlement and product decision; E.17 does not admit it by declaring a field.

**Adding or changing invariants.**

1. Put a new invariant in the CG-Spec or other specification-use source that defines it; supply the test there.
2. Version any affected characteristic space, comparator, map, distance or transfer rule. Where meanings change, give the correspondence that supports reuse or leave the affected transfer open. Never mutate slots in place.
3. Update an `A.21` gate check only when a gate consumes the invariant. Publication conformance can warn or block only according to the selected profile and bounded use. It does not create an operational gate.
4. State the edition-change and Lean-profile downgrade behavior that the concrete consuming use needs.

#### E.17:5.6 - Author ergonomics (non-normative)

*Quick author steps:*

1. **Name source and reader/use.** Point to the current source account and say what this reader must understand or do.
2. **Choose how to publish.** Can one expression serve the intended uses? If it leaves one unsupported, change the expression or supply a separate one where needed. Retain only source-backed claims and state material omissions.
3. **Try the reader's intended use.** If the reader must explain how the practice works, follow the relation and its grounds through the face. If readers must devise a method or arrangement, try to construct one before supplying a candidate. Start from the face and their own materials. Follow any return to the source with the access and time they will have. For a choice among alternatives, recover what the source gives them for making it. When several readers must act together, check that their faces concern compatible conditions. Trace what each can learn of the others’ actions before choosing. Try to give them instructions they can follow together without relying on distinctions visible only to someone else (C.45 §4). If the reader needs to locate the source, a usable return to it can finish the task. If the reader must decide or act, follow that decision using the face and what the reader can access with the necessary permission and time. Hold that information fixed and vary what the reader cannot yet tell. If one suitable next step suffices, do the source rules support one across those possibilities? If the reader must retain a choice, can the participants keep all the promised options open together until that choice can guide them? Can the reader then identify and exercise each option due to them? Where the answer depends on a distinction, trace how the reader could establish it in time (§8). Give the rule and any necessary route to the facts on the face or make them accessible from it. If facts remain out of reach, state what the reader can still do and what remains open. Stop when the declared use is served. Add viewpoint, scope, occurrence, pin, bridge, evidence, gate or assurance records only where their identities matter.

For the optional morphism profile, declare `F_face`, pin numeric or comparable content once, and establish the composition or promotion claim at its stated extent under §6. A *-Lite* face may omit optional fields and retains the strength and scope of the source claims.

### E.17:6 - Rules and Invariants (normative)

**Local publication-composition test.** For a claim about specified objects, arrows and forms, check the applicable local properties. For a law over a category, use the domain-wide conditions below.

1. `identity`: `Emit_s(id_X)` is the identity face morphism for `FaceObj_s(X)`;
2. `composition witness`: compare the face for `g o f` with the composition of the faces for f and g under the selected equality. A verified match supports this pair. A failed comparison leaves the composition claim unavailable for this pair.
3. `no-new-claim diff`: compare the meaning and conditions of the face with the selected source episteme, including any paraphrase, pin or conservative construction.
4. `monotone promotion`: a richer face adds fields, pins, or typing without retracting or strengthening the source claim;
5. `scope non-widening`: `U.PublicationScope` stays within the claim or work scope used by the selected description.

For the optional formal profile, declare the source objects and arrows in scope, the target face category for each form `s`, and the equality used there. Give the rule that sends each object X to `FaceObj_s(X)` and each source arrow `f : X -> Y` to an arrow `Emit_s(f) : FaceObj_s(X) -> FaceObj_s(Y)`. Specify its action on the information retained by the face. For a function on represented inputs, put two source inputs in the same group exactly when they have the same representation on the face. If the required represented output is constant in each group, send each represented input to that common output. Distinct required outputs in one group defeat this construction (C.29.1:4.4).

**When do the identity and composition laws follow from the construction?** Suppose the objects are sets and the arrows are functions on both sides, with ordinary composition and equality on all inputs. Use one fixed function to represent the values of each source set. Suppose every face value represents at least one source value and the construction works for every arrow. Then the identity leaves each represented input unchanged. For two successive steps choose any source input with the given representation. Applying the first arrow on the face gives the representation of the first source result. The next arrow on the face can use that very source result as representative, so it gives the representation of the composite result. This proves both laws. If the face admits additional inputs, also specify what each total function does there and check the laws there. Other constraints on the arrows need their own checks. The laws alone could hold even if each nonempty source set were represented by a single value. The only function between two such one-value sets preserves all the required compositions while telling the reader nothing about distinctions within either set. Apply §5.6 to the reader’s task.

1. **Functoriality and typing per face.**
   * For each object X in the claimed domain, `Emit_s(id_X) = id_{FaceObj_s(X)}`.
   * For every composable pair `X -f-> Y -g-> Z` in that domain, `Emit_s(g o f) = Emit_s(g) o Emit_s(f)`. Derive the laws from the action on arrows, check the identities and all pairs of a finite domain, or define the action on a generating presentation and show that it respects its defining relations and extends to the specified action. A use concerning one composite can end at its verified equality.
   * If `f : X -> Y`, then `Emit_s(f) : FaceObj_s(X) -> FaceObj_s(Y)` is total in the selected formal substrate. An ill-typed composite blocks that formal claim. Weakening conformance does not repair it.
2. **Face-promotion coherence.**
   * A more explicit form `t` may encode the same claims differently. Before composing arrows for `s <= t`, put both actions in a common target category, directly or via specified functors. Equality below concerns the translated actions. If translation merges outcomes, check that the recipient can treat them alike. To infer equality of the original arrows, show the translation reflects that equality.
   * For a natural promotion give a component `PromoteFace[s->t]_X : FaceObj_s(X) -> FaceObj_t(X)` for every object. For every arrow `f : X -> Y`, establish `PromoteFace[s->t]_Y o Emit_s(f) = Emit_t(f) o PromoteFace[s->t]_X`. Does the conversion supply the fuller card for that very source? Commuting with updates alone leaves this open. If the only update is the identity, every function between the two sets of cards commutes with it. Could one function of the short card alone recover the right fuller card? For the function construction above, group source values that give the same short card. If the fuller cards differ within a group, that conversion needs more information. Going back to the source can supply that information, but then the conversion has an additional input. If each group has one fuller card, send the short card to that common card. On represented inputs either order then gives the fuller card for the source result. To recover the shorter card from the fuller one, reverse the test. If two different full cards produce the same summary, this last recovery can still succeed when exact promotion cannot. For functors on the stated domain, checking the squares on generators suffices when they generate all arrows. For a claim about just one arrow, its square is sufficient.
   * For a coherent family in that common category require identity promotion for `s -> s` and equality of direct promotion `s -> u` with promotion via any admitted `s <= t <= u`. `AssuranceLane` stays outside the default chain.
3. **Source episteme and construction.**
   * Every `Emit_s` use names the source episteme edition. It resolves a `publicationViewpointRef` only when the selected episteme is claimed as a `U.View` or the formal operation's definition depends on that viewpoint.
   * Apply A.6.3 to viewing constructions preserving the EntityOfConcern. Test a change of subject under A.6.4. The face constructor is not a species of `U.EpistemicViewing`, and A.6.3 does not establish `U.View` membership.
   * Changed claim content, EntityOfConcern, or effective reference scheme identifies another episteme under C.2.1. Changed form, carrier, or publication occurrence does not by itself.
4. **Pin discipline.** Numeric or comparable claims used from a face retain the unit, scale, reference-plane, and edition pins required by the applicable characteristic and measurement patterns.
5. **Actual publication Work.** When reporting who built, rendered, uploaded or delivered a face, apply A.13 at the scale of the claimed contribution and A.15.1 to the actual Work. For precise assignment-bound attribution, relate each relevant contribution to that performer's own obtaining assignment under F.6. Missing attribution alone leaves an independently admitted publication Work intact.
6. **Publication and carrier separation.** E.24.PUB identifies the selected episteme edition, publication occurrence, expression, reusable form and carrier separately. A.10 supplies the evidence/provenance source-to-use path, G.6 supplies addressable path citation, slicing, and local refresh, and B.3 supplies any assurance claim.
7. **Cross-context and reference-plane use.** For a semantic crossing, recover the F.17 endpoint senses, F.9 Bridge, and separate bounded-use claim. For a plane-dependent value, retain the characteristic, selected `ReferencePlane`, and applicable transfer or comparison rule. Add A.10 or B.3 only when reliance is current; an optional F.9 `CL` summarizes evidence strength and never grants use. Visual juxtaposition and scheme difference alone establish none of these claims.
8. **PublicationScope discipline.** For a face use v selecting episteme E, `PublicationScope(v)` does not exceed the claim scope on which that publication relies. A capability description may also cite a work scope, but the publication scope does not grant work admissibility. `PromoteFace` does not widen either scope.

The equations are conceptual-form constraints on the optional morphism-publication profile. They do not turn face symbols, formulas, or diagrams into world-side relations, viewpoints, views, publication occurrences, or work.

### E.17:7 - Objects used by the optional formal profile

| Object or symbol | Function | Boundary |
|---|---|---|
| source episteme E | carries the selected claims about its EntityOfConcern | identified under C.2.1 |
| `publicationViewpointRef` (conditional) | resolves publication viewpoint episteme P only for a material `U.View` claim or viewpoint-dependent formal operation | designator and reference remain distinct from P |
| `F_face` | finite C.13 collection of publication-form designators for this profile | not a viewpoint bundle or `U.ViewFamily` |
| `Emit_s`, `FaceObj_s`, `FaceMorph_s`, `PromoteFace` | conceptual-form symbols for constructing and checking publication-form content | defined only in the representation-side formalism; no U-kind membership follows |
| receiving episteme, when separately constructed | its claims are checked against the source and, only for a material `U.View` claim, against P | A.6.3 construction and E.17.0 conformance are independent claims |
| publication occurrence, form, carrier | makes the selected episteme available to a declared audience and use | E.24.PUB identifies these objects and tests whether the publication relations obtain |

In the optional morphism profile, the author selects source E and publication-form profile `F_face`. P is selected only for a material `U.View` claim or a formal operation whose definition depends on that viewpoint. A system performs any authoring, rendering, checking, or publication work. MVPK names the publication method and constraints.

### E.17:8 - Archetypal Grounding (SoTA-aligned Local Tests)

Use these examples to see which invariant to test. Apply §§5–6 to the publication and uses in question. A source’s reputation does not establish that a face passes a test.

**Ordinary two-reader publication.** An accepted interface account already states the service boundary, messages, and failure conditions. A project lead needs a short explanation and an integrator needs the typed details. Suppose the integrator needs a separate card to use with the tools. Publish one `PlainView` and one `TechCard`, both pointing to that same account and stating what they omit. Do not create `InteropCard`, `AssuranceLane`, a new viewpoint bundle, or a formal composition witness unless a later use needs them. The face labels establish neither `U.View` membership nor assurance.

Suppose the interface account permits a retry after an explicit rejection before processing and requires a status inquiry after a lost acknowledgement. A short card for finding the interface account can stop at its reference. For a retry decision, try to tell from the reply or the request history, before the next send, whether the recipient rejected this request before processing. If the display reports only ‘failed’, can the operator check its status under the rule in either case? Give the common instruction if supported. Show which result of that inquiry, if any, would permit a retry. If the rule still leaves the operator unable to decide, identify what must be established before proceeding. An integrator can follow the reference to the identified rule in time. An offline shift can use a checked local copy of that edition too. If the shift has no timely authorized route to the rule, put its operative terms on the card with the source edition, or limit the card to orientation. If the lead must explain why the actions differ, a list of the two instructions can leave the question open. The source may establish that the first request could already have taken effect when an acknowledgement is lost. Carry that ground into the lead’s account. If the source gives only the instructions, publish those and identify the missing ground for the requested explanation.

The remaining examples exercise optional formal or load-bearing branches.

1. **Composite service pipeline (`InteropCard` + `AssuranceLane`).**
    `f: Parse → Normalize`, `g: Normalize → Score`.
    `InteropCard(g∘f)` is an interoperability face whose path claim matches the declared relational composition of the two source claims. `AssuranceLane(g∘f)` cites the A.10 evidence/provenance path and, only when replay needs a stable path address, its G.6 `PathId` or `PathSliceId`. The faces neither establish that composition nor become evidence carriers.
2. **Control loop morphism (`TechCard` + `PlainView`).**
    * Suppose the source specifies `h: Setpoint → Actuation` for a fixed feedback state. Keep that restriction and the material units recoverable in both `TechCard(h)` and `PlainView(h)`. If the same setpoint calls for different commands at different feedback states, omitting that restriction would suggest a mapping that the source cannot supply over those states (§6).
3. **Optics-informed composition witness.**
    * Emit the face for `g∘f`, compose the emitted faces for `f` and `g`, and compare them using the selected equality. This decides the question about the Parse–Normalize–Score pair. If these are the only two generating arrows in a free path category, extending their assigned images by path composition and sending empty paths to identities supplies a functor on it. For a published mapping defined independently, check that its action agrees with that extension. Additional generators or equations change the proof obligation.

4. **Functional-description publication (`PlainView` + `TechCard`).**
    A principle scheme or functional diagram can publish a readable relation from signature or principle episteme content to method-family selection, selected method, `U.WorkPlan`, performed `U.Work`, work-result record, and result measurement. The MVPK faces can help inspect that relation and prepare a work plan, but they do not become work, gate passage, evidence, engineering justification, or control architecture. When one of those claims is current, recover its concrete `A.15`/`A.15.1`, `A.10`, `B.3`, or `A.20`/`A.21` grounds and any record required by the receiving use, or, for control architecture, the grounds for the architecture claim governed by `C.30` and `A.22`. Use `C.30.LCA` for a separately current control-structure-view record and `B.2.5` for a separately current supervisor-subholon feedback record. Recover any earlier object or relation under §5.1a without inventing a prior record or authority. If the required grounds cannot be recovered, withhold the dependent claim and return the specific gap or a prospective repair, decision, or work-plan request.

### E.17:8.1 - Bias-Annotation

E.17 blocks publication-face bias, the mistake of treating the readability or layout of a face, card, view, rendering, source pointer, dashboard tile, or generated explanation as creating the underlying claim, evidence, work, gate, authority, or release relation. It also blocks source-proximity bias. A face can point near source material or a source relation. The operative source relation must still be recoverable by value.

### E.17:9 - Conformance Checklist (normative)

`CC-MVPK-FD` is the functional-description guard in §5.1a. It is conditional on a functional-description publication face and is not a prerequisite for every MVPK publication.

Keep the checks required by the commission or profile. For any additional check, ask whether it can change what the reader can establish or do, prevent an overclaim or preserve a source reference or return condition needed for this use.

#### E.17:9.1 - Core ordinary checks

| ID | Requirement | Practical test |
| --- | --- | --- |
| **CC-MVPK-1 (Source, reader, and use visible)** | Each ordinary publication form points to the current source account and states the bounded reader/use it serves. | Start without the author’s pointers beyond those supplied to a new reader. Follow the source reference with the access available and show how the wording identifies the purpose and the material omissions. For a claimed decision, check that the recipient can recover the rule and establish what it permits or requires with the information the recipient may and can obtain in time (§5.6). |
| **CC-MVPK-1b (`U.View` claim conditional)** | Resolve `publicationViewpointRef` for a `U.View` claim or a formal operation depending on the viewpoint. For membership also cite the obtaining E.17.0 conformance relation. | A form label, layout, or packaged reference alone is rejected as membership evidence. |
| **CC-MVPK-1a (Publication relations explicit when load-bearing)** | When availability, recurrence, dispute, external exchange, or reliance depends on publication identity, name the selected edition, audience, bounded use, expression, selected form, carrier, expression relation, bearing relation, and publication occurrence. | The identified values resolve only for that stronger use; an ordinary face is not rejected for lacking an unused identity dossier. |
| **CC‑MVPK‑3 (No content extension)** | `PlainView`, `TechCard`, and `InteropCard` add **no new claims** beyond the underlying source epistemes, including those admitted for specification use. | Compare the claims, conditions and strength of the face with the source. A faithful paraphrase, a supported consequence or an attributed quotation can preserve them. Recover a ground for each decision-changing assertion. |
| **CC-MVPK-4 (Pins and source references when material)** | Numeric or comparable claims relied on through a publication form retain the units, scale, reference plane, edition, and source references that change their interpretation. For an ordinal-only claim report the comparison the order supports. To check whether the order of the mean codes would survive every common strictly increasing recoding, see G.3 §4.3 S5 for the case of two groups on one finite, totally ordered scale. Keep that calculation separate from the reported values. | Relevant pins are visible, and an ordinal-only face contains no mean or z-score. A qualitative ordinary form carries no irrelevant pin dossier. |
| **CC-MVPK-4j (Publication bound visible)** | Alongside every selected form, the separate bounded-use declaration is visible; identify `U.PublicationScope` when that bound must travel or constrain a stronger use. | The ordinary use line is readable, and any load-bearing scope reference resolves without granting work or reliance. |
| **CC-MVPK-5 (Return and carrier boundary)** | Every selected form retains a return to source. Identify the carrier, the needed A.10 evidence/provenance path or G.6 path citation, and any G.11 currentness result only when carrier identity, carrier work, reliance, evidence, replay, or currentness is material. | Source return is visible. Stronger carrier/provenance references appear only where used. |



#### E.17:9.2 - Conditional checks

| ID | Requirement | Practical test |
| --- | --- | --- |
| **CC-MVPK-0 (Lean conditional guard)** | A Lean face checks only features it carries: the comparison criteria for a bounded source contrast, declared set or order semantics for a selection or ordering, relevant pins for numeric or plane-dependent claims, an F.9 Bridge plus bounded-use claim for a semantic crossing, and a selected `ReferencePlane` plus applicable rule for a plane-dependent value. | No absent selection, ordering, number, semantic crossing, or plane dependency creates a placeholder field or failed check. |
| **CC‑MVPK‑2 (Functoriality)** | The declared action on arrows preserves identities and composition throughout the claimed domain. | Establish the laws by derivation, by a generating presentation with its relations, or by checking the identities and every composable pair in the stated finite domain. A local comparison establishes its specified composite. Which distinctions the recipient can still use is a separate question (§5.6). |
| **CC-MVPK-3b (Boundary claim-set integrity)** | For a published boundary, interface or protocol with an A.6.B claim set (`L-*`, `A-*`, `D-*`, `E-*`), trace the operative terms on a face to that set, preferably by claim ID. | Check the attributed text against the governing edition, including any clauses the recipient must read offline. Correct unsupported clauses and keep the source authoritative. |
| **CC‑MVPK‑4b (Lean evidence-facing lane)** | If `AssuranceLane-Lite` is used, presence bits for evidence or bridge references suffice only to report presence. To rely on a reference, resolve and check it for that use. Full evidence-carrier lists remain with the evidence source. | Presence bits are visible, and no assurance or sufficiency claim is inferred from the lane. |
| **CC-MVPK-4c (Input and Output vs publication)** | When a morphism face exposes input/output information, the signature-side declarations remain authoritative. Provide an accessible return to those declarations or carry the needed source-attributed content for detached use. | The face creates no independent Input/Output specification; its receiving use can recover the needed declarations and material pins. |
| **CC-MVPK-4d (Published comparison and ordering)** | A source contrast keeps its declared comparison criteria. A published selection or ordering keeps its source-defined set or order semantics and comparator, citing **ComparatorSet** when that formal family is used. | No hidden scalarization or decision by display order; an ordinary bounded contrast needs no invented ranking or comparator family. |
| **CC-MVPK-4e (Use Signature for a signature)** | Use **Signature** on a face only for an object that is a signature under its applicable pattern. Use **TechName** or **PlainName** for the face's name. | A cited signature remains identifiable; a face label is not presented as a signature. |
| **CC‑MVPK‑4f (Numeric and optional-PC discipline)** | Numeric or comparable claims retain the source pins that affect interpretation; when the optional PC profile is selected, its PC and CHR/CG references are explicit. | Cards show the material unit, scale, reference-plane, and edition pins; selected PC fields resolve without making PC classification a prerequisite for an ordinary face. |
| **CC‑MVPK‑4g (Characteristic and mathematical meaning)** | Faces name the characteristic, slot, space or mathematical construction. | The terms preserve the source meaning and the interpretation needed by the bounded use; literal mathematical axes, dimensions and planes remain admissible. |
| **CC‑MVPK‑4h (Edition pins on defs)** | Where maps, distances, or spaces are cited, the face pins `DescriptorMapRef.edition` and `DistanceDefRef.edition` as applicable. Identify the space by `CharacteristicSpaceRef`. When the use depends on its exact definition, pin the separate `characteristicSpaceDescriptionRef: U.EpistemeRef` under A.19:5.1.1.1. | Required references resolve. The description supplies the defining components of that same space. |
| **CC‑MVPK‑4i (Crossing references)** | A semantic crossing cites its F.9 Bridge and separate bounded-use claim; a plane-dependent value cites its selected `ReferencePlane` and applicable rule. A B.3 `CL`/`Φ(CL)` reference appears only when the current assurance use consumes that integration relation. | F.9 and plane references resolve; any B.3 penalty belongs to the assurance-bearing integration relation, not to the face. |
| **CC‑MVPK‑4k (Subset‑of underlier)** | A face selecting `E` retains each applicable `ClaimScope` bound. If it presents a qualified holder-ability claim `C` about holder System `H` for work admission, also require `PublicationScope ⊆ WorkScope(C)`; use the intersection when both bounds apply. Reindexing **does not widen** publication scope. | The capability description has EntityOfConcern `H`; `C` designates its work-condition basis. All applicable subset witnesses pass; promotion diff shows no widening. |
| **CC‑MVPK‑6 (Γ‑separation)** | Publication morphisms do not consume cost, time, or data resources. | Any published resource claim retains its accounting subject and measured, estimated or derived basis. A claim about performed Work retains that independently admitted occurrence and its actual resource-use grounds. |
| **CC‑MVPK‑7 (Reindexing monotone)** | For `s ⪯ t`, check that a reader or interface can recover from `Emit_t(x)` what it requires from `Emit_s(x)` under the same conditions. | For `TechCard` ≤ `InteropCard`, trace how to recover each required value and claim from the typed card with the same resources. If two permitted inputs give the same typed information but require different answers, the card alone cannot distinguish them (§10, item 5). Even a natural promotion (§6) can merge them. Where the use permits other information, follow the available route to it. If the inputs still look alike to the recipient when the answer is due, recovery fails (§5.6). Check for excluded inputs too. |
| **CC‑MVPK‑8 (`publication-face kind` discipline)** | Only literal `publication-face kind` values **publication face/form** or **interop publication form** are used; base face names before any `-Lite` suffix end in **...View**, **...Card**, or **...Lane**. | Token scan; no “rendering” or “presentation” as `publication-face kind` values. |
| **CC‑MVPK‑9 (Reindexing naturality)** | Each required `PromoteFace[s->t]` component is total in the selected formal substrate and its naturality square commutes for every arrow of the claimed domain. | Compare the two composites in one category (§6). Check what equality there warrants in the original use. For a family also check identity and intermediate promotions. A domain-wide derivation, complete finite check or sufficient check on generators supports naturality. One square establishes that equality for that arrow. Where the user needs the fuller card for the same source, check the conversion in §6 as well. Test recovery in the other direction under CC‑MVPK‑7. |
| **CC‑MVPK‑10 (Iso‑preservation)** | Isomorphisms in the declared source category remain isomorphisms under each selected `Emit_s`. | Map the two inverse equations using §6. Preservation of composition and identities makes the mapped inverse work in both orders. For a local claim show both composites are identities. |
| **CC‑MVPK‑11 (Typing & totality)** | Ill-typed composites are rejected at `FaceObj_s` rather than weakening the selected conceptual-form rules. | Type-check fails early; no best-effort composition claim appears on cards. |
| **CC‑MVPK‑12 (Crossing distinctions)** | A cross-context semantic face keeps the F.9 Bridge, bounded-use claim, and reliance result distinct; a ReferencePlane-dependent face keeps its characteristic, plane, and transfer or comparison rule distinct. Optional F.9 `CL` and B.3 integration `CL` remain in their own uses. | The face exposes only the references consumed by its bounded use and grants no crossing, reliance, or assurance by display. |

### E.17:10 - Common Anti-Patterns and How to Avoid Them

1. **“Presentation logic” as semantics.**
    *Fix:* Keep every claim in the source ClaimGraph. When a reader needs to know how a claim arose, name the authoring, measurement, observation, model, source-use, representation, or refinement relation. For a question about using the source as a specification, apply the specification-use gate. For the comparisons or aggregations the frame permits, use CG-Spec. For the support obtained by combining or substituting accounts, use KD-CAL. Keep views declarative. Publication adds **zero** claims.
2. **Publishing only endpoint faces.**
    *Fix:* The optional formal profile constructs faces for `g o f`, not only endpoint faces for `FaceObj_s(X)`, `FaceObj_s(Y)`, and `FaceObj_s(Z)`. A system performs the construction work.
3. **Unpinned numbers.**
    *Fix:* Recover the value’s required interpretation and support. Retain the material pins and add CG or CHR references only when the applicable rule or selected profile consumes them. Withhold a numeric use whose required basis remains missing.
4. **Face presented as a view without conformance.**
    *Fix:* Resolve the viewpoint episteme and apply E.17.0 to the candidate episteme; redesign or re-emit the face only after the semantic repair.
5. **`InteropCard` equivalent to `TechCard` duplication.**
    *Fix:* When `InteropCard` adds a type or shape to `TechCard`, check which source values, claims and answers the consuming interface must carry. An integer field can represent counts in its range exactly. If the source admits fractional measurements, establish a conversion that preserves the required answer, change the field, or tell the recipient which use the projection can support.

### E.17:11 - Consequences

| Benefit | Why it matters | Trade-off and mitigation |
| --- | --- | --- |
| **Arrow traceability.** | Readers can compare the published sequence with the source sequence. To trace an actual run, check which output the next stage received and used. | Slight authoring overhead → MVPK templates. |
| **Review-ready faces.** | The reader can recover what the number means. To check its value, follow the measurement or calculation back to its inputs. | Apply the declared publication checks to MVPK claims. Project gates stay with the relevant `OperationalGate(profile)` or `GateDecision` source when the gate claim is present. |
| **Terminology hygiene.** | Clear View vs Viewpoint, Publication vs Presentation. | Check the published face designators against the stated naming rule. |
| **Notation independence.** | Viewpoints talk concerns, not tools. | Provide adapters to local publication toolchains. |

### E.17:11.5 - Rationale

Multi-view publication is needed because one account can serve several concerns without any face becoming the whole account. Source return, bounded use, and material omissions must be visible enough for ordinary reading. Viewpoint, correspondence, currentness, publication, evidence, assurance, decision, architecture, and release relations are added through their concrete defining or checking patterns only when the receiving use needs them.

### E.17:12 - SoTA-Echoing: Adopted And Adapted Invariants And Rejected Shortcuts

**SoTA and local-rationale alignment rule.** Read each external-source row as source idea -> local FPF invariant -> practical local test -> shortcut rejected. A cited source contributes only the idea translated into this pattern. A row deduced from named current FPF patterns is labelled local design rationale and is not presented as external SoTA evidence.

| Current source idea or explicit local design rationale | Local FPF invariant and practical local test | Adopted, adapted, or rejected shortcut |
| --- | --- | --- |
| Joint ISO, IEC, and IEEE 42010:2022 architecture-description practice, used as established practice lineage rather than current architecting SoTA, separates architecture description, stakeholder concern, viewpoint, view, model kind, correspondence, and correspondence rule. | MVPK publishes one source-pinned face over the selected episteme edition; when `U.View` membership is material, it separately resolves the viewpoint episteme and E.17.0 conformance. Publication occurrence, form, carrier work, rendering work, correspondence relation, exchange envelope, and evidence envelope remain distinct and are identified only when the receiving use depends on them; the no-new-claim diff always applies. | Adopt the object distinctions; reject the shortcut where a readable face or standards label becomes a view, evidence, work occurrence, gate passage, release permission, bridge relation, or exchange authority by presentation alone. |
| Pickering, Gibbons, and Wu, *Profunctor Optics: Modular Data Accessors* (*The Art, Science, and Engineering of Programming* 1(2), Article 7, 2017; arXiv [`1703.10857`](https://arxiv.org/abs/1703.10857)), and Clarke et al., *Profunctor Optics, a Categorical Update* (2020; arXiv [`2001.07488`](https://arxiv.org/abs/2001.07488)), used as a research/theory lineage rather than downstream-reliance evidence, provide the concrete compositional-optics source idea. | MVPK adopts only local publication-composition tests: identity, composition witness, no-new-claim diff, monotone promotion, and scope non-widening. | Adopt the five-test publication-composition bundle; reject optics vocabulary as proof by analogy or as a replacement for local witnesses. |
| **Local design rationale, not external SoTA evidence:** FPF `A.17` and `A.18` define characteristics and scales, and `C.16` explains measurement and interpretation; `A.19` defines characteristic spaces and their slots. E.17 reuses those definitions because omitting a material unit, scale, reference plane, or edition can change the value read from a publication form. | A numeric or comparable value exposed through a publication form retains the characteristic reference and every pin that changes interpretation; focused test: consider the proposed omissions together and check whether the required interpretation still follows from what remains. | Adopt the existing characteristic and scale discipline; reject readable numbers and a local PC label as self-validating values or new kinds. |
| **Local design rationale, not external SoTA evidence:** current FPF `E.24.PUB` separates selected episteme, publication form, carrier, bounded use, and publication occurrence. `A.10` supplies source-to-use evidence/provenance paths and bounded reliance, `G.6` supplies addressable path citation, slicing, and local refresh, and `G.11` supplies currentness. E.17 combines only the references needed to stop a reader from mistaking an envelope or carrier for the carried claim. | A publication form may expose an exchange envelope, carrier, evidence pointer, or provenance pointer, but the source or evidence relation remains separately recoverable. Test this by removing the envelope to see that the source claim is unchanged. Removing the source or evidence relation blocks only the use that relied on it. | Adopt the existing object separation and source-return discipline; reject envelope presence as semantic authority, evidence sufficiency, performed work, or gate passage. |

### E.17:13 - Relations
* **Architecture ADR projection boundary:** `C.32.ADR` is the architecture-specific publication projection for `ArchitectureDecisionDescription@Project`. E.17 keeps publication face, source episteme, carrier, scope, and downstream typed value separate for the broader MVPK claim.
  In that name, `@Project` is a compatibility and retrieval cue only. E.17 infers no project entity, composite-work identity, context, authority, viewpoint, or parthood from it. `C.30.AD` and `C.32.ADR` must identify the composite `U.Work` and the direct description-use or publication-use relation when project locality is current.

* **Builds on:** `C.2.1` for selected-edition identity; `E.24.PUB` for expression and bearing, selected form conformance, form-mediated claims and publication availability; `E.17.0` for viewpoint and `U.View` membership; `A.22` for selected structure; `A.6.3.RT`/`A.6.3.RT.OE` for expression construction and `C.29` for a mathematical lens; `A.7` and `E.10.D2` for carrier, front-end, EntityOfConcern, episteme, and specification-use discipline; `A.6.2`-`A.6.3` for optional source-to-candidate construction; `E.8` and `E.10` for authoring and publication-language discipline; and Part F and Part G for bridge, terminology, characteristic, and pin discipline.
* **Constrains:** publication-face-emitting automation and hand-written faces. A.6.3 covers viewing constructions preserving the subject, A.6.4 retargeting to another subject. E.17.0 separately tests viewpoint conformance, and E.24.PUB separately identifies publication occurrence/form/carrier. Readable form creates none of those relations, nor an evidence path, gate decision, work occurrence, assurance record, release source, or bridge declaration.
* **Neighboring-pattern boundary use:** use the compact boundary aid in `E.17:5.1d` when a publication-facing unit starts carrying work, reliance, evidence, assurance, gate, release, bridge, explanation, comparison, retargeting, carrier, or front-end claims beyond ordinary publication use.
* **Part F bridge wording boundary:** when the publication face uses or invites "same", "equivalent", "align", "map", substitutable, interchangeable, attribute, entity, or profile matching, or other Bridge-wording pressure across contexts, use Part F and `A.6.9` to repair the wording. Use F.9 for the Bridge and bounded-use claim, and F.9.1 only for a separate optional stance note about that claim. Neither object follows from a publication face, and no local Bridge taxonomy is introduced here.
* **Coordinates with:** `C.2.P` for source-expression and source-to-use recovery before publication-facing wording is relied on; `A.15.4` for appearance-based reliance repair; C-cluster selection or archive patterns when separately constructed epistemes are selected or retained; CHR and UNM for measurement and normalization semantics; F.9 for Bridge occurrences, bounded-use claims, optional `CL`, evidence and loss boundaries, and optional Cards; F.9.1 for separate optional stance epistemes; and `A.6.9` for sameness wording. Publication faces remain publication forms; their bounded-use declarations, selected or receiving epistemes, occurrences, and carriers remain separate, and face status never establishes `U.View` membership.

### E.17:14 - Minimal authoring template (Part E)

**Ordinary publication**

* **Current source/account:** `<recoverable source and edition or current subject>`
* **Reader and use:** `<the question or choice the reader must be able to handle, alone or with others>`
* **Forms and expressions (MVPK):** `<which expressions carry the source claims and which forms they follow>`
* **Bounded-use declaration for each form:** `<reader, permitted use, and blocked stronger use>`
* **Preserved and omitted:** `<which source claims and connections support that use, and what remains open for the original question>`
* **Return to source:** `<where the reader checks or reopens the source>`
* **Stop:** `<how the selected expressions support each required use>`

**Add only when triggered:** resolve `publicationViewpointRef` for an operation depending on P and check E.17.0 conformance for a `U.View` membership claim; `U.PublicationScope`; E.24.PUB occurrence/expression/form/carrier identities; pins; F.9 Bridge and bounded-use claim; selected `ReferencePlane` and applicable transfer or comparison rule; provenance, evidence, gate, release, or assurance references for the concrete receiving use.

**Optional morphism profile:** declare `F_face` and the source morphism; use `Emit_s` and `PromoteFace` witnesses only for faces that claim compositional publication.

### E.17:15 - Manager’s one‑page review (copy‑paste)

> We publish the expressions current readers need, using the selected forms, each tied to the same recoverable source and a separate bounded-use declaration, with material omissions visible and no added claims. Before issuing them, try what readers must do, separately or together, with what they can consult in time (§5.6). A selected episteme exposed through a face is a `U.View` only through E.17.0 conformance; publication occurrence, form, carrier, work, evidence, gate, assurance, and release remain separate. Exact identities and formal witnesses appear only when the receiving use depends on them.

### E.17:End
