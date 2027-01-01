## A.6.0 - U.Signature - Reusable Law-Governed Declaration Episteme
> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Pattern kind.** Ontic declaration pattern.

**Builds on.** A.7 for strict distinction, C.2.1 for episteme identity, C.3 for kinds, A.2.6 for claim scope, and A.6.5 for relation-slot discipline.

**Coordinates with.** A.6.REL for relation occurrences, A.6.1 for mechanisms, C.29 for mathematical-lens use, E.24.UK for durable U-kind admission, and E.24.PUB for publication.

### A.6.0:1 - Problem frame

Different accounts may rely on the same terms and laws. To reuse their meaning across models, method descriptions or patterns, identify which declaration fixes it and under which conditions its laws apply. For example, a physical-modeling team needs one stable declaration of connector variables and conservation laws; a clinical team may need one stable definition of a dose-response predicate and its applicability without assuming that a dose-response relation kind has been admitted; and a formal-methods team needs one stable declaration of terms, inference forms, and invariants.

Use this pattern only when the thing being written or reused is itself a reusable declaration. A description, rule, policy, work plan, or specification does not qualify merely because it contains terms or constraints that recur elsewhere.

To find what needs a shared declaration, try using the term or law in another account. Which inference would change if a term had a different meaning there or the law were used outside its conditions? Work back to what both users must be able to establish. When a rule changes, which earlier findings still settle the question? Use §4.10.1.

> What subject does this declaration cover? What values or results does it speak about? Which terms and laws may another use rely on? Where do those laws apply?

In FPF terms, the declaration is about one independently governed `EntityOfConcern`; `SubjectKind` and `RangedValueKind` name its declared subject and value range; `ResultKind` is added when a distinct result kind is current; and `Vocabulary`, `Laws`, and `Applicability` answer the remaining three questions.

`U.Signature` is the episteme that carries this declaration. For a relation kind, use `RelationSignature`. For a mechanism family or formal calculus, use the corresponding A.6.1 or FormalSubstrate declaration. A.3.1 gives the identity of a repeatable method. To define a kind of methods or judge whether a method meets its criterion, use C.3 and C.3.2.

**Primary working reader and concern.** When you author or reuse a declaration, specify the meaning, applicability and types on which another account relies. Add the rules for identifying individual occurrences when that use requires them.

For the lightest useful declaration, name that subject through `SubjectKind` and `RangedValueKind`, add `ResultKind` when the result has another kind, and state `Vocabulary`, `Laws`, and `Applicability`. Add `SliceSet` and `ExtentRule` only when the same declared kind can have different members at different `U.ContextSlice` values and one named reuse needs that difference. Add A.6.5 SlotSpecs that declare the direct relation's participant meanings only inside a reusable `RelationSignature`; add operation argument and result declarations under A.6.1 when a mechanism declaration needs them. Add dependency declarations only when another signature relies on provided names or laws.

What goes wrong if this pattern is missed: content about later realization, evaluation, and publication accumulates inside the declaration. A later user cannot tell which names and laws are reusable, where they apply, or whether a changed implementation has changed the declaration.

What this buys: one identifiable declaration can be reused while later realizations and uses change under their own subject patterns.

Do not use this pattern merely to state that a direct relation obtains or that one work occurrence produced a result. State that claim directly. A maintenance work plan may reuse the words `connector` and `conservation law` while scheduling tasks; it remains a work plan unless its own claim content performs the reusable declaration job above. Construct a signature only when reusable declaration content is the current object.

### A.6.0:2 - Problem

FPF uses a signature when the episteme itself performs the reusable declaration job above: it identifies the declared subject and value or result range, supplies terms and laws another use may rely on, and says where those laws apply. Current non-exhaustive declaration families include theory or `A.3.3 U.Dynamics` epistemes, mechanism or `A.19.SelectorMechanism` declarations, method-kind declarations, formal substrates, and direct relation-kind declarations. Without an ontic definition of the declaration episteme:

1. the signature is confused with the entity it describes;
2. a relation declaration is confused with an obtaining relation occurrence;
3. applicability is reduced to an unexplained context label;
4. every declaration is forced into one rigid table-shaped publication form, even when a readable sentence is enough;
5. imported names and exported names remain implicit, so dependent declarations cannot be replayed safely.

The central problem is failure to keep the declaration episteme, its declared subject, the subject's occurrences, and later uses of the declaration as different objects.

### A.6.0:3 - Forces

| Force | Tension |
|---|---|
| Reuse and locality | Reusers need stable names and laws, but those claims are meaningful only under an effective reference scheme and bounded applicability. |
| Light first use and typed reuse | An ordinary receiving use starts from a direct assertion, while repeated use may need relation SlotSpecs under A.6.5, operation declarations under A.6.1, direct relation occurrence-identity rules, and independently governed dependencies. |
| Declaration and realization | Reusers need to assess a realization against declared laws, while the declaration, realizing entity, evaluation work, result episteme, and evidential reliance retain separate identities and direct relations. |
| Stable identity and evolution | Reusers need to know whether the same signature remains current, while a change in a realization alone leaves the signature unchanged. |
| Transdomain form and domain meaning | The same declaration form serves physical engineering, medicine, learning, and formal work while preserving their domain objects. |

### A.6.0:4 - Solution

Use `U.Signature` as the dependent durable U-kind for a reusable law-governed declaration episteme. Identify the episteme through its content, `EntityOfConcernRef`, and effective `ReferenceScheme`. Let the declaration state its vocabulary, laws, and applicability. Keep the declared subject and every later realization under their direct kinds and relations.

**Local signature mantra.** *Name the subject and value or result range. State the reusable terms, laws and applicability. Add participant declarations, operation parameters, slice-dependent membership or dependencies when a receiving use needs them. Distinguish the declared rules from applications, evaluations, Work and publication.*

In FPF terms, the subject is identified by `EntityOfConcernRef`; `SubjectKind`, `RangedValueKind`, and optional `ResultKind` state the declared subject and range; and `Vocabulary`, `Laws`, and `Applicability` state the reusable terms, regularities, and use boundary. Add A.6.5 SlotSpecs only when a reusable `RelationSignature` must preserve the same participant meanings and types. Add A.6.1 operation arguments or results only for a current mechanism declaration. Add `SliceSet` and `ExtentRule` only when the same declared kind can have different members at selected context slices. Declare a dependency only when another signature relies on imported or provided names or laws.

Try the intended reuse without each optional addition in turn. Before leaving several out, try it without all of them together. Could two meanings, results or applications that must be distinguished now fit the same account? Keep what is needed to settle the difference.

Mechanism implementations and realizations remain under A.6.1, evaluations under their direct evaluation patterns, work under A.15.1, and publication under E.24.PUB.

The mantra is Plain recall wording. When a receiving question concerns available continuations and their conditions, use A.22.CGUS's ordinary branch. Continue to formal qualification only when a named later use needs structure identity or replayable results; then identify the A.22 structure, its local loci and at least two potential continuations under the selected relations and constraints.

#### A.6.0:4.1 - Admit and identify U.Signature

`U.Signature` is a same-individual dependent durable U-kind under `U.Episteme`. C.2.1 first identifies one episteme through one `EpistemeConstitutionRelation` by its complete claim content, independently governed `EntityOfConcern`, and effective `ReferenceScheme`. The claim graph and reference scheme are epistemic constituents; the `EntityOfConcern` is not. A.6.0 adds a stable membership condition and practitioner-facing declaration use to that already identified individual. It adds no second constitution relation, identity discriminator, assembly, composition rule, or holon test.

An already identified episteme is a `U.Signature` exactly when, under its effective `ReferenceScheme`, its complete identity-bearing claim content carries a reusable law-governed declaration about its `EntityOfConcern` and includes all of the following with substantive meaning:

- direct `SubjectKind` and `RangedValueKind` declarations that identify the declared subject and value range;
- `Vocabulary` that supplies the designators needed to reuse the declaration;
- `Laws` that state the reusable predicates, equations, invariants, closure conditions, or other declared regularities;
- `Applicability` that bounds where those claims are used;
- `ResultKind`, `SliceSet`, `ExtentRule`, and dependency, import, or provided-name declarations only when those distinctions are current for the declaration.

Resolve the complete interpreted claim content and operative rules under C.2.1:4.1.1; C.2.1:4.1.2 supplies `NonemptyClaimContent` and `EpistemeInterpretationScheme` when a typed consumer needs those ranges. Signature membership additionally requires the substantive declaration content above. Judge that complete content, not a selected subset or the presence of field names.

A minimal directly authored signature may carry the declaration content required by the A.6.0 membership predicate in one claim graph without citing any smaller episteme.

A signature may instead cite separately identified source or dependency epistemes, provided its own claim graph names the dependency relation and the declaration meaning thereby reused. Those source epistemes remain separate individuals connected through their governing dependency, source-use, edition, or other direct relations; they are not components assembled into the signature, and their citation alone does not establish signature membership.

E.24.UK governs the one-time public admission of the dependent kind.

In project work, authoring a new declaration candidate, or revising a declaration so that its claim content, `EntityOfConcern`, or effective `ReferenceScheme` changes, yields a resulting C.2.1 discriminator triple. When the one `EpistemeConstitutionRelation` for that triple obtains, C.2.1 identifies the resulting episteme; A.6.0 then judges whether that already identified individual satisfies the `U.Signature` membership predicate, without adding a second constitution occurrence or identity discriminator.

An optional separately reviewable membership judgment is another classification-assertion episteme whose `EntityOfConcern` is the candidate. For citation, comparison, reuse, or membership judgment with unchanged C.2.1 discriminators, the candidate episteme and its constitution occurrence remain the same.

The signature keeps the C.2.1 identity of the same episteme. Two designations resolve to that same individual only while the complete claim content, `EntityOfConcern`, and effective `ReferenceScheme` are unchanged. Changing any discriminator identifies another `U.Episteme`; call that new individual a `U.Signature` only if it independently satisfies the membership predicate above. State an edition, refinement, or supersession relation only when its own direct predicate obtains.

The declared subject remains the independently governed `EntityOfConcern`, not the signature. A realization of the declaration remains under its direct pattern. A description whose `EntityOfConcern` is the signature is another episteme.

Publication occurrence, independently identified expression, any selected reusable publication form, physical or digital carrier, and representations remain separate objects and relations under their direct patterns; publication or visible form establishes neither identity nor membership.

G.11 currentness and every later work or use likewise remain neighboring judgments and relations rather than signature identity components.

#### A.6.0:4.2 - Write the minimum declaration content

Start from the inference or operation that another use must be able to repeat (§1). Trace it back to the things it concerns, the values that can enter and the results that can follow. Which meanings and rules justify each step? For a first use, try stating a rule that would let the recipient derive the result from the proposed inputs. Trace each premise to what the recipient can establish in the intended use. Try changing the inputs or circumstances, including changes that can occur together. Where would the step lose its grounds? Use the answer to delimit the proposed declaration and check it against the governing account. The four content groups are semantic components, not a mandatory visual table. A publication form may present them as paragraphs, a table, formal declarations, or another representation. A publication occurrence makes a selected episteme edition available through that form without changing its content.

| Content group | Content and use |
|---|---|
| `SubjectKind`, `RangedValueKind`, optional `ResultKind`, `SliceSet`, and `ExtentRule` | Name the declared subject and value range, plus a distinct result kind when current. When membership of the same `SubjectKind` can differ across context slices, `SliceSet` names the addressable `U.ContextSlice` values to consider and `ExtentRule` states how membership is judged at one selected slice, thereby determining `Extension(SubjectKind, slice)`. |
| `Vocabulary` | Declares the public designators for value kinds, relation kinds, operators, and other independently identified declared objects. A `RelationSignature` may include SlotSpecs under A.6.5; each SlotSpec gives a declaration-local SlotKind name and the participant ValueKind and designation mode. A mechanism may include operation argument and result declarations under A.6.1. E.24.UK governs public U-kind admission. |
| `Laws` | States semantic predicates, equations, invariants, closure conditions and other declared regularities. An operation-entry predicate belongs to A.6.1. Use A.3.1 for a separate Method claim. If a particular dated Work is asserted, use A.13 for its actual performer and A.15.1 for independent Work admission. Add F.6 only when precise assignment-bound attribution through the same obtaining assignment is consumed; failure of that link alone leaves independently established Work intact. Reassess Work if the same finding defeats a premise for its performer or performance. |
| `Applicability` | States the `U.ClaimScope` and any other use qualifiers current for this declaration, such as a relevant time interval or selected `CHR:ReferencePlane`. Cite an optional `modelUseStructureRef : SelectedStructureReference` only when an independently selected model-use structure changes interpretation. |

`SubjectKind` and `RangedValueKind` are declaration-content components. C.3 governs the declared kinds; E.24.UK governs public U-kind admission. A.2.6 supplies addressable `U.ContextSlice` values; C.3.2 governs the membership judgment and any optional materialized `KindExtension` representation.

`SliceSet` is not a generic space, time interval, numeric or result range, or changing dataset. `ExtentRule` tells how the declared kind's members are determined at one named slice.

A time selector may be part of a `U.ContextSlice`; a value or result range stays in `RangedValueKind` or `ResultKind`; changing data stays with its subject pattern; and a claim-bearing mathematical set representation opens C.29 only for a mathematical-lens use. Leave both fields out unless membership of the same declared kind can differ across the named slices.

Applicability and meaning remain distinct. The effective `ReferenceScheme` is part of episteme identity. The `U.ClaimScope` delimits use; when current for the declaration, a relevant time interval, selected `CHR:ReferencePlane`, or selected `BoundedModelUseStructure : U.Structure` further delimits or organizes applicability. Retain both the effective `ReferenceScheme` and `U.ClaimScope` when adding these applicability qualifiers.

#### A.6.0:4.3 - Use RelationSignature for reusable relation declaration

`RelationSignature` is the relation-facing use of one `U.Signature`. It is not a second U-kind.

Its `EntityOfConcernRef` identifies one already admitted direct relation kind. If `A.6.RCD` settles a derived relation kind, that kind counts here only after its direct subject settlement states the participant meanings, exact base-definition and named-substrate dependencies, obtaining and applicability laws, and a direct occurrence-identity rule.

The derivation or predicate definition may be cited as a dependency, but a predicate-definition episteme whose `EntityOfConcern` is the reusable predicate definition rather than the admitted relation kind is not a `RelationSignature`.

A `RelationSignature` declares:

- the relation-kind designator;
- one `SlotSpec` for each world-side participant meaning that needs reusable typed declaration;
- the direct pattern's obtaining predicate and declared laws, restated for reuse without claiming that the predicate is satisfied;
- applicability of those claims;
- the occurrence-identity rule supplied by the direct relation pattern, restated for reuse without applying it to any occurrence;
- for an admitted derived relation kind, the exact base relation definitions, named substrate and authorized derivation operation, and applicability dependencies already established by the direct subject settlement.

The direct relation pattern remains authoritative for when the relation obtains and how an individuated occurrence keeps identity. The signature declares those rules for reuse.

To judge whether the relation holds, identify the entities meant in each position and apply the direct pattern’s predicate within its scope. They are actual participants if it holds. You can designate them even in a negative assertion or while the answer remains open (A.6.REL §4). The relation can hold before anyone writes a signature. To decide whether two assertions concern the same occurrence, apply the direct occurrence-identity rule. If another claim needs to refer to that occurrence, [identify it explicitly](12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel4---solution). §4.8 distinguishes these uses from sharing the declaration itself. [Compare the uses of one assignment](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6056---which-assignment-covered-the-inspection).

#### A.6.0:4.4 - Declare participant meanings and operation parameters under different specializations

For each world-side participant meaning whose reusable declaration is current, a `RelationSignature` declares one A.6.5 SlotSpec. The following code sketch is a compact representation of that declaration:

```text
SlotSpec := <SlotKind, ValueKind, refMode>
refMode := ByValue | RefKind
```

| Component | Meaning in a RelationSignature |
|---|---|
| `SlotKind` | The declaration-local name by which this `RelationSignature` distinguishes one participant meaning of its EntityOfConcern relation kind. It is not a participant, system-role kind, or mathematical operand. |
| `ValueKind` | The world-side kind admitted for the relation participant. |
| `refMode` | How a receiving episteme, such as an assertion, description, or occurrence record, carries a participant designation: by value or through one governed RefKind. The designation identifies the entity meant under that participant meaning. The occurrence record and the relation occurrence are distinct. |

Under A.6.5, ask which participant meaning the declaration fixes, which kind of value can fill that position and how the assertion designates the entity meant in that position. [Which of these can another assertion reuse?](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6056---which-assignment-covered-the-inspection)

For a [more specific kind of system-role assignment](../05-part-a---kernel-architecture-cluster/09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2142---a-stronger-species-retains-its-real-participants), declare all and only those additional participants whose values can change whether the predicate holds or which assignment it is. A taxonomy, reference scheme, interval description or general context can help interpret an assertion without being a participant. A one-off assertion needs no SlotSpecs unless someone needs to use the typed declaration.

A formal or mechanism declaration may instead need named operation arguments and a result. A.6.1 governs that `OperationAlgebra`. A representation may use a mathematical operand order, product, function, or tuple. A.6.3.RT governs a same-EntityOfConcern representation transition; C.29 governs only a mathematical-lens use.

Those operation parameters do not become `RelationSignature` SlotSpecs or SlotKinds merely because the same notation uses angle brackets or numbered arguments. When a relation claim consumes a mathematical representation, state an explicit correspondence between the representation's operands and the independently declared SlotSpecs.

#### A.6.0:4.5 - Declare dependencies

Trace the justification of a law back through the terms and other laws it uses. Where does this declaration first rely on another for their meaning? When several sources could supply a premise, distinguish proposing a declaration from recovering one already used. For a proposal, try an admissible provider for a needed premise. Trace that provider’s own dependencies. If the choices conflict, revisit them. One consistent set that supplies all the premises under SM-1 to SM-4 below suffices to exhibit a proposal. For an existing declaration identify which provider the reference scheme selects. Test removal with the remaining declarations and their meanings fixed, including any combination of removals proposed. Switching to an alternative may require a new declaration (§4.10). Open a `SignatureManifest` only after this test. Add an import when removing one named provider would leave this declaration unable to interpret a required non-local term or unable to replay one of its stated laws; name the provider and the exact required term or law.

Add a provide entry when this declaration introduces a named term or law and one named dependent declaration relies on it. A background citation, similar vocabulary, shared publication, list membership, or convenient replay order is not a dependency.

The `SignatureManifest` heading co-locates entries with three functions: `id` is an identity-neutral display designator; `signatureRef` and its optional `.edition` pin form a governed reference to an already recoverable signature episteme; and `imports` and `provides` may carry or represent dependency and name-or-law introduction claims in the signature's claim content.

The `SignatureManifest` section may carry entries with these functions:

| Entry | Meaning |
|---|---|
| `id : SignatureId` | An identity-neutral display designator or representation metadata for one already independently identified signature episteme. It is not a governed reference and does not enter the C.2.1 identity triple. |
| `signatureRef : U.EpistemeRef` | A governed reference resolving to the already identified signature episteme selected for replay. Changing its serialization preserves the referent only while resolution returns that same episteme under the effective reference scheme. |
| `signatureRef.edition` | An optional edition pin on `signatureRef` for one already recoverable episteme edition. The pin neither enters the C.2.1 identity triple nor establishes that an `EpistemeEditionRelation` obtains. |
| `imports` | When the signature's claim content states that interpretation requires a named term or that replay requires an exact law claim from a named provider declaration, this entry carries that claim content or visibly represents it. Name both provider and required term or law. The designators, governed references, or list membership alone establish no dependency or source-use occurrence. |
| `provides` | When the signature's claim content states that it introduces a public term or law on which a named dependent declaration relies, this entry carries that claim content or visibly represents it. Public SlotKinds and RefKinds can be named terms. Being listed establishes no consumer dependency by itself. |

A change confined to the spelling of `id` or the serialization of `signatureRef` preserves episteme identity only when the reference still resolves to the same episteme and its claim content, EntityOfConcern, and effective `ReferenceScheme` remain unchanged.

Changing `signatureRef.edition` selects another already recoverable edition; it does not by itself establish an edition relation, historical continuity, or `U.Signature` membership for the referent. If a C.2.1 identity discriminator changes, A.6.0:4.10 governs the resulting identity.

Use these dependency-manifest predicates:

- **SM-1 Term-and-law resolution.** Every required non-local term or exact law claim resolves under the effective reference scheme to the one named provider declaration that supplies it.
- **SM-2 No redeclaration and legal direction.** A provided term or law is not also supplied by a transitive import under the same effective reference scheme, and the claimed provider-to-consumer direction matches the predicate of the dependency or source-use relation rather than a drawn arrow or list order.
- **SM-3 Imports, replay order and cycles.** Explicit `imports` **MUST** form an acyclic graph and respect E.5.3's dependency direction. A cycle in those imports violates that rule and also prevents a one-pass provider-to-consumer replay. Recover the claims responsible for the cycle before repairing the declaration; do not silently delete an edge or invent an order. Other semantic relations retain their own governing predicates: the imports restriction is not a verdict on every possible relation cycle. Keep the graph representation and ordering separate from the semantic claims; use C.29 only for a mathematical-lens use.
- **SM-4 Export boundary.** A dependent declaration relies on provided names and cited laws, not on private publication layout or implementation detail.

The remove-the-provider test above identifies a candidate dependency. State the dependency or source-use relation only after its direct predicate is satisfied for the named provider, consumer, term or law, and use. A citation, manifest entry, list membership, or replay result can support an assertion about that relation.

A provider or provider-edition change may require resolution, replay, or currentness review; it changes the consumer signature's identity only when the consumer's own claim content, EntityOfConcern, or effective reference scheme changes.

A governed reference to a separately identified object is not an exported vocabulary name merely because that reference appears in the signature.

#### A.6.0:4.6 - Specialize declaration use without minting another root kind

A signature profile is a constrained use of the same `U.Signature` kind. The profile states which content is current and which neighboring patterns define or constrain later use.

**`profile = FormalSubstrate`.** Declare vocabulary and terms, inference kinds, formal laws, applicability, and the declaration dependencies carried in the signature's claim content. A.6.1 separately governs `OperationAlgebra`, operation designators, typed argument and result positions, admission conditions, application, and realization. An A.6.1 declaration may cite the FormalSubstrate signature. When a mathematical object is selected as a lens for another entity, C.29 governs the lens-use claim.

**`profile = PrincipleFrame`.** State the postulates and invariants. For each, identify what it constrains and under which conditions. Trace the quantities or relations it constrains to readings, records or observations of the subjects involved. Name the comparison they would allow. Could a violation and a conforming case within those conditions yield the same observation? Use the difference between them to identify what else to observe or compare. State what the observations leave open. Cite a separately identified characteristic or measurement declaration when needed to state or check the observable distinction between compliance and violation; units, scales, `CHR:ReferencePlane` values, comparators, and normalizations remain under A.17, A.18, C.16, CHR, A.19.CPM, and A.19.UNM.

If the text decides whether a proposed operation application, run, or gate may proceed, move that decision to A.6.1 or the direct evaluation and gate pattern, including A.21 for the gate. Use C.11 for a separate choice among options. A PrincipleFrame may state what a decision must respect, but it is not that admission decision.

For ordinary reuse, apply the frame's Applicability and the direct subject rules for any reference-plane or model-use-structure question.

When the receiving claim needs a semantic relation between two local senses whose interpretation bases differ, first recover the two F.17 local senses; cite an F.9 Bridge only if its direct predicate obtains and state the bounded-use claim, direction, preservation, loss, and any required reliance separately. Cited declarations remain independently identified objects, not extra PrincipleFrame identity components.

State a relation between two signatures directly as refinement, conservative extension, equivalence, or another independently governed relation only when that relation's own predicate obtains.

Before using the refinement label, compare all three reusable content duties: `Vocabulary`, `Laws`, and `Applicability`. Name the terms preserved, added, or removed; the laws preserved, strengthened, or changed; and whether the population, time, `CHR:ReferencePlane`, and claim scope stay the same, narrow, or widen. An unexplained applicability widening fails the refinement claim; use another direct relation whose predicate explicitly permits the widening instead of hiding it under `refinement`. Use a C.29 morphism only when a mathematical structure-preservation claim is current.

#### A.6.0:4.6a - Rule-content actual-use predicate declaration

`RuleContentBasisFindingDefinition@R7` is one ordinary `U.Signature` for two reusable predicates over claim content. Its EntityOfConcern is the reusable predicate definition; both `SubjectKind` and `RangedValueKind` are `NonemptyClaimContent` under C.2.1:4.1.2. No distinct result kind is current because an ordinary C.2.1 assertion states whether a predicate obtains. The declaration is not a `RelationSignature`: `dependentContent` and `baseContent` are semantic parameters, not world-side relation participants or A.6.5 SlotSpecs.

The C.2.1 range criterion identifies eligible semantic inputs; it establishes neither actual use nor candidate sufficiency. This range declaration leaves an earlier exact episteme-edition pin at its original source. Before reusing an earlier assertion with the present declaration, compare its exact dependent and base values, interpretation and applicable predicate law; carry forward only the conclusion that this comparison supports. The names R7 and R8 alone do not identify an unchanged declaration episteme or transfer acceptance.

Its vocabulary includes `SelectedRuleContentSubgraphDesignation@RuleContentBasisFindingDefinition-R7`, `derivedUsingRuleContent@RuleContentBasisFindingDefinition-R7`, and `evaluatedAgainstRuleContent@RuleContentBasisFindingDefinition-R7`. The designation resolves one exact nonempty base subgraph selected for one identified use. `RuleContentDerivationProfile@R7`, `RuleContentEvaluationProfile@R7`, and `RuleContentBasisFamilyAlgebra@R7` are named subgraphs of this signature's ClaimGraph.

The derivation predicate obtains only when `baseContent` served as a formal premise in the identified derivation of exact `dependentContent` under the declared rule or application. Identify the derivation claim that states this use and establish the actual premise from the derivation.

The evaluation predicate obtains only when exact `baseContent` was selected as the criterion for the identified bounded evaluation concerning `dependentContent`. Identify the criterion-selection claim and establish that selection from the evaluation or the record that governs it. If the question also asks who chose the premise or criterion, establish the contribution of the participant who made that choice.

Definition, constraint, applicability, consultation, citation, influence, provenance, evidence, evaluation Work, result, sufficiency, assurance, reliance, authority, and publication establish neither predicate by themselves.

An assertion names the exact actual-use claim identity and bounded receiving use, and adds scope, temporal policy, scheme interpretation, Bridge/loss, or source/witness qualifications only when each independently changes that assertion. A changed subject, content, mode, use, actual-use claim, scope extension, time policy, or interpreted endpoint identifies a successor assertion under C.2.1 rather than mutating every use of this reusable definition.

R7 is a changed-law successor of historical `RuleContentBasisFindingDefinition@R6`, not identity-continuous reuse. The C.2.1 succession assertion names predecessor, successor, `changeClass = reusable-law-change`, the changed law set—formal-premise/criterion-selection truth split, owner-claim removal, per-question analysis separation, independent candidate axes, pairwise compatibility, temporal-policy identity, and non-permissive reliance—and `inheritedAcceptanceOrUse = none`. A dependency pin selects R6 or R7 explicitly; a pin change reopens dependants rather than silently retargeting them.

#### A.6.0:4.6b - Candidate-basis establishment and family disposition

`RuleContentBasisFindingDefinition@R8` is a changed-law successor of R7. It preserves R7's two actual-use predicate tests and adds the following laws to its named `RuleContentBasisFamilyAlgebra@R8` subgraph.

Candidate sufficiency is a separate operation: it asks whether a basis can support the exact derivation or bounded evaluation under named rules, not whether that basis was actually used.

Existing R7 actual-use assertions retain their exact definition and use pins. R8 inherits no acceptance, actual use or reliance merely from succession.

For one analysis question and temporal cell under E.4.PFR §3.6, take a finite candidate universe V and its supported open/closed state. Each candidate is a finite nonempty conjunctive set of semantic-base subgraphs. To propose one, work back from the proposition through a rule that could yield it, or from the evaluation through its required criteria and facts. Seek those premises in the allowed sources. Keep premises needed together in one candidate. Try other rules or sources for alternatives. A successful route alone leaves the search open (E.4.PFR §3.6).

The receiving contract fixes which axes are required before evaluation. Exactness, applicability and sufficiency are always required; acceptance and witness join that conjunction only when the receiving contract requires them. Each axis has an independently supported true/false result or remains unknown.

**Sufficiency.** In derive mode, the named inference rules derive the exact dependent proposition from the candidate basis with no undeclared premises. In evaluate mode, the basis supplies the criteria and facts required by the named evaluation rule to obtain its bounded result. That result may be negative: a supported failing evaluation does not make its basis insufficient. These laws neither establish `derivedUsingRuleContent` nor `evaluatedAgainstRuleContent` without their separate actual-use facts.

**Establishment.** A candidate is established iff all required axes are true. It is decisively defeated iff at least one required axis is false, even when another is unknown. Otherwise its establishment remains unresolved.

Minimality is an additional result: a candidate is inclusion-minimal when no proper sub-basis in the stated comparison domain is sufficient under the same rules. Unknown or false optional minimality does not remove an established candidate. A request for a minimal family qualifies that additional answer separately.

Let F contain all and only established candidates. Keep independently sufficient alternatives even when a required overlapping pair has incompatible consequences. A required pair is an overlapping pair of established candidates whose compatibility can change the cell disposition, a named receiver action, the requested family, its use or the grounds required for either (E.4.PFR §3.6); its result is compatible, established incompatible, or unresolved. Apply conflict precedence, then exactly one row:

| Family and candidate-universe condition | Disposition |
| --- | --- |
| F nonempty and a required pair has established incompatible consequences | `established-conflict` |
| F nonempty, no established conflict, and V open, some candidate establishment unresolved, or some required pair unresolved | `established-with-open-candidates` |
| F nonempty, V closed, every candidate establishment settled, and all required pairs compatible | `established-compatible` |
| F empty and V open or at least one candidate establishment unresolved | `open-no-established` |
| F empty, V closed/nonempty, and every candidate decisively defeated | `closed-insufficient` |
| F empty, V closed/empty, and a supported claim identifies the absent needed content, subject/use and search boundary | `missing-candidates` |
| F empty, V closed/empty, without that supported needed-content claim | `closed-empty-unresolved-need` |

An unknown axis on an already defeated candidate is not unresolved establishment. With fewer than two established candidates, no required pair exists and the all-compatible pair condition is vacuously true. The supported needed-content claim retains its reconsideration condition. A closed empty universe alone proves no missing need. Without a named receiving analysis need, take E.4.PFR's no-analysis exit before this operation.

As in E.4.PFR §3.6, `established-compatible` covers the required pairs. If the next step depends on realizing three or more conditions together, establish that joint possibility separately.

R8's succession claim names R7, R8, `changeClass = reusable-law-change`, the added sufficiency/required-axis/conjunction/minimality/partition laws and `inheritedAcceptanceOrUse = none`. A dependency pin chooses the exact definition edition; R8 does not retarget R7 consumers. The result remains a non-permissive analysis assertion under C.2.1.

#### A.6.0:4.7 - Keep declaration, realization, and use under their direct patterns

| Current object or claim | Subject pattern |
|---|---|
| Constitution and C.2.1 identity of the claim-bearing episteme, including a separately identified relation-occurrence description episteme | C.2.1; the direct object or relation pattern still governs the described EntityOfConcern |
| Reusable declaration episteme and `U.Signature` membership | A.6.0 |
| Relation obtaining and explicitly individuated occurrence | Direct relation pattern and A.6.REL |
| `RelationSignature` SlotSpecs and participant-designation discipline | A.6.5 |
| Mechanism `OperationAlgebra`, typed argument and result positions, admission conditions, application, and realization | A.6.1 |
| Method | A.3.1 |
| Performed work | A.15.1 |
| Optional source-to-receiving-episteme viewing construction | A.6.3 |
| Same-EntityOfConcern representation transition | A.6.3.RT |
| Cross-reference-scheme, cross-plane, or changed model-use-structure use | Use F.9 only when the use relates two F.17 local senses and its direct Bridge predicate obtains; state the bounded-use claim separately. Otherwise use the direct plane or model-use-structure pattern. |
| Numeric comparison, normalization, units, scales, and measurement | A.19.CPM and A.19.UNM, together with A.17, A.18, C.16, and the direct measurement pattern when each object or relation is current |
| Mathematical or diagrammatic lens use, including its operand mapping or correspondence | C.29 |
| Current representation-factor bundle for governed episteme publication positions | C.2.7 |
| Publication-face use and the distinct publication occurrence, form, and carrier relations | E.17 for the publication-face use profile; E.24.PUB for the direct occurrence, form, and carrier relations |
| Evidence-use or status-use relation | A.2.4 |
| Evidence-provenance graph or path | A.10 |
| Named assurance claim and its bounded result | B.3 |
| Operational gate profile and the decision that uses its result | A.21 for the gate, C.11 for a choice among available options |

The rows name the direct patterns that define or constrain these common adjacent objects and claims.

#### A.6.0:4.8 - Add explicit objects only for a named receiving use

Decide what you need to say or do next. Several of these uses can arise together.

1. **State the direct relation and stop.** When asked only whether the predicate holds for these participants under the direct pattern’s conditions, state the affirmative or negative claim under that pattern. Use a governed modal claim when the question calls for one. Add an A.10 or receiving evaluation judgement only when asked whether to rely on the assertion.
2. **Share one declaration.** Reuse or author a signature when a use needs reusable participant meanings, vocabulary, laws or applicability. That need can arise before a second user appears. Which inference would depend on reading a term or applying a law in the same way again? Repetition of a word alone establishes no such need. Apply C.2.1 to identify the episteme and §4.1 to judge signature membership.
3. **Apply the occurrence-identity rule.** For a count, use the direct rule to decide when two reports could refer to the same occurrence. A [lower bound on a count](12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel421---do-the-reports-establish-enough-distinct-occurrences) may suffice while some matches remain open. To compare, qualify or track a particular occurrence, or use it as a participant in another relation, establish which one it was. Ask what could end it and what would constitute another. An entry may identify only an assertion. Use F.18 for stable reference once the occurrence is distinguishable. [Compare counting with attributing work](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6056---which-assignment-covered-the-inspection).

One engineer may need several of these results before being able to identify every occurrence.

Stop once you have the direct assertion, reusable declaration, count or reference you need. Leave any unsupported conclusion open.

Apply C.2.1 to episteme identity and the direct relation pattern to occurrence identity. Selecting or reusing an unchanged episteme leaves its identity unchanged.

When entries, branches, returns, or stops form one reusable structure, apply A.22.CGUS's formal qualification branch only after the A.22 identity, local locus bindings, selected relations and constraints, and potential continuations are recoverable.

#### A.6.0:4.9 - Recover formal-substrate and PrincipleFrame uses by direct governing relation

| Current claim | Direct governed use |
|---|---|
| Author, select, or cite a formal declaration | Use `U.Signature(profile=FormalSubstrate)` with its subject, vocabulary, inference kinds, laws, applicability, and dependencies. |
| Use a mathematical object to reason about a dependency in the work or in another subject | Use C.29 §4.1. Trace the conclusion back to each mathematical object and operation it relies on. Match these to the work, identifying any used only in the calculation. Check that the relation used in each step holds in the work and supports the inference in the required direction. State what the calculation leaves open. |
| Declare, apply, or realize an operation | Use A.6.1 for the `OperationAlgebra`, typed argument and result positions, admission conditions, application, and realization; cite a FormalSubstrate signature only when that named dependency is current. |
| Use a distinction from an accepted problem in later work | Use E.18.1 to show how it affects the question, choice or interpretation. |

The same independently identified formal object or episteme can participate in these different uses while retaining its own identity and kind. State the applicable declaration, dependency, operation or lens. When starting from a problem, identify the claim the next use depends on.

For a `PrincipleFrame`, write one postulate or invariant together with the observable difference that would count for or against it (§4.6). Cite a characteristic, measurement, unit, scale, reference plane, comparator, or normalization declaration only when that declaration is needed to state or check that difference; an informative citation is not a dependency.

Do not put an operation-admission, run-acceptance, or gate-passage verdict into the frame.

For ordinary reuse, apply the frame's Applicability and the direct subject rules for any reference-plane or model-use-structure question.

If the receiving claim needs a semantic relation between two local senses whose interpretation bases differ, recover the two F.17 local senses and test the direct F.9 predicate; cite a Bridge only when it obtains, state preservation and loss in a separate bounded-use claim, and establish any required reliance before use.

A cited declaration may be superseded, or an independently obtaining dependency relation may cease or be replaced, without retroactively changing the PrincipleFrame's identity.

Changing the PrincipleFrame's own citation or dependency claim changes its claim content and therefore identifies another episteme; the same follows when its EntityOfConcern or effective reference scheme changes. Any edition, refinement, or supersession relation between the two epistemes must independently obtain and must pass the Vocabulary-Laws-Applicability comparison above.

#### A.6.0:4.10 - Change the object that changed

Apply C.2.1 first. Every `U.Episteme` is identified by its complete interpreted claim content (`ClaimGraph`), one EntityOfConcern, and its effective interpretation rules (`ReferenceScheme`). Changing any member of this mandatory triple identifies another episteme. That episteme is a `U.Signature` only when it independently satisfies A.6.0 membership. A changed discriminator, `SignatureId`, or `signatureRef.edition` value does not by itself establish signature membership or historical continuity.

Apply all three tests to a change in `imports` or `provides`. A new provider edition can change the interpretation of unchanged wording. If the consumer episteme is unchanged, recheck only the affected dependencies, source uses, resolution, replay or currentness claims.

Recover the particular relation being claimed between two different epistemes. For historical continuation, test `EpistemeEditionRelation` under C.2.1. For model refinement or abstraction, compare the interpreted assertions under B.5.MR. Supersession or another relation needs its own predicate and grounds. Revision work, shared title, changed identifier, citation, or sequence alone establishes none of these relations.

When a once-current signature becomes stale while its identity remains recoverable, G.11 governs currentness and selection among recoverable editions.

Reopen declaration authoring when a proposed change affects the signature's claim content, EntityOfConcern, effective reference scheme, declared dependency, Vocabulary, Laws, Applicability, or the boundary of a FormalSubstrate, PrincipleFrame, or other admitted profile. If the change alters any of the three identity conditions above, judge the new episteme’s signature membership again. Check any edition, refinement or supersession relation separately under its direct governor. Also reopen the affected declaration element when current problem-owning-domain or formal-method SoTA changes the term, inference form, law shape, applicability condition, or realization boundary being declared.

When a governed kind name, `SubjectKind`, `RangedValueKind`, SlotKind, RefKind, or exported term is renamed, apply F.19 to the changed wording; use E.10 for unresolved lexical questions and F.18 for durable naming. Resolve each use of the old and new names from the declarations, references and conventions available at first use. Carry each supported reading through the inference that calls for the name. Accept the rename only if the same FPF kind, declaration use and practical action remain recoverable without a private explanation and no new reading changes them. Otherwise keep the old name or return the naming defect.

Do not revise the signature merely because a realization, work occurrence, measurement, Bridge use, evidence-use relation, publication, provider currentness, or G.11 selection changed. Update that neighboring object under its subject pattern, and reopen the signature only if its own claim or dependency content must change.

##### A.6.0:4.10.1 - Which earlier findings still settle a question under a revised rule?

Can an earlier finding settle a question under a changed rule, even if you cannot repeat the work? A change can preserve failures and invalidate passes, or the reverse.

**Read the original declaration.** Recover what was tested, the conditions, the [criterion selected](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6046a---rule-content-actual-use-predicate-declaration) and what each entry meant. Which checks [actually took place](27-a-6-rcd---relation-claim-derivation-and-relation-kind-admiss.md#a6rcd45a---reusable-rule-content-predicates-stop-before-relation-kind-admission)? Keep plausible alternatives. A blank can mean no trial. Rejection for lack of evidence cannot establish a failed trial.

**Which rule was used?** If the same identifier points to different instructions, recover what reached the evaluator and what the evaluator applied. Where that remains uncertain, interpret the finding under each still possible rule. Carry forward only what follows across those interpretations.

**Take one earlier finding.** Compare terms, laws and scope (§4.6). Justify any correspondence. Keep the earlier finding within its scope. Could it cover a performance outside the revised scope? If so, establish that the case at hand falls within the revised scope or give a conditional answer for cases in scope. Among those, could two performances consistent with the earlier finding and its conditions yield different revised answers?

* If so, look for a distinguishing observation, condition or correction. Before choosing a record, work out what each possible entry, including a missing observation, would settle across the remaining performances (C.29.1 §4.4).
* If at least one performance fits and all that fit give the same answer, the finding suffices.
* If nothing fits, revisit the premises. If you sampled possibilities, establish why unexamined ones cannot reverse the answer.

**Pass or fail.** On the shared domain, if every new pass would have passed before, an earlier failure excludes a new pass. To retain every earlier pass prove the reverse inclusion. Apply these tests to established outcomes. If a rule can also leave the case open, excluding a pass need not establish a failure. Compare the same performances. A change of population, load or first versus final attempts may break the argument.

**Where does a changed condition enter the decision?** Hold the observations fixed. Follow the changed answer through every rule that uses it. Suppose the only use of an inner verdict is to require a pass. With the rest of the decision unchanged, admitting more cases there preserves earlier passes. If passing that test disqualifies a case, the same change can remove a pass. Where several uses interact, work out their consequences together for each possible performance. To carry over passes or exclude them, prove the corresponding inclusion for the [whole decision](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6057---a-validator-starts-accepting-warnings-could-a-graph-now-fail). A change can also open a branch whose result nobody recorded.

**Another trial?** Reapply the rule when the observations suffice. If the old test influenced what was tried, which help arrived or what happened next, locate the first point where the procedures could produce different behaviour. Which [original responses](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a60531---example-of-revising-the-criterion-for-those-two-diagnoses) can still be established? To say what would have happened under the other procedure, justify why those responses would carry over or establish the consequences of the intervention. A fresh trial observes another performance. [Which earlier steps can you reuse](../13-part-g---discipline-sota-patterns-kit/11-g-9-parity-and-benchmark-harness.md#g943--execution-protocol-runtime--selectoradjacent)? [What must you still try in the intended use](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support)?

Could a withdrawal reopen the verdict (C.29.1 §4.4.2)? E.23 §4.1a separates rescoring from obtaining evidence. For missing trials see C.40 §§4.8.1–4.8.2. To explain the original choice, establish which result reached the chooser in time and how it was used.

### A.6.0:5 - Archetypal Grounding

#### A.6.0:5.1 - Physical modeling: connector-equation FormalSubstrate

A multi-domain modeling team repeatedly uses one connector-and-equation calculus. The `EntityOfConcernRef` of its `U.Signature(profile=FormalSubstrate)` identifies that calculus. `SubjectKind` names the modeled connector declarations governed by the calculus, and `RangedValueKind` names its well-formed terms and equations. Vocabulary names the potential and flow variables. Its inference and equation laws say how a selected connection assertion yields potential equality and the zero-sum flow equation. Applicability states the modeling assumptions and selected `CHR:ReferencePlane`. If those terms or laws cannot be interpreted or replayed without a named quantity declaration, the manifest names that provider and the exact imported term or law; otherwise a background citation stays outside the dependency manifest.

The sentence `ModeledPort_A is connected to ModeledPort_B` is a separate model-side connection assertion. If repeated typed connection claims require a `RelationSignature`, first recover or admit the modeled-connection relation kind, its two connectable-port participant meanings, direct predicate, qualifier laws, Applicability, and occurrence-identity rule; only then may that relation declaration cite this FormalSubstrate when the dependency test passes. A generated equation set and a connector diagram are later result and representation epistemes, not either declaration; use A.6.1 for operations, A.15.1 for Work, and E.24.PUB for publication. Govern each representation and its declared correspondence through the applicable representation pattern, including A.6.3.RT for a same-EntityOfConcern representation transition. Open C.29 only for a mathematical-lens use.

Practical payoff: engineers can compare the connector vocabulary and equation laws across tools.

#### A.6.0:5.2 - Clinical work: dose-response claim before relation-kind admission

A clinician needs the ordinary claim: `During PatientEpisode_8472, Intervention_5mg was associated with OutcomeChange_BPminus10 over ObservationWindow_Days0to28 under the stated dosing and population conditions.` No current direct pattern in this corpus governs a `DoseResponseRelationKind`. For this use, A.6.RCD therefore keeps the sentence as a local compound claim in one C.2.1 episteme; repeated clinical uses may justify a reusable predicate-definition episteme, but neither result is a `RelationSignature` or a relation occurrence.

The local predicate treats the named patient episode, intervention, outcome change, and observation window as its inputs. `ObservationWindow_Days0to28` answers how long this patient's outcome change is aggregated for this assertion. The claim's or reusable definition's Applicability instead states the population, dosing protocol and conditions, and the time and claim scope in which the rule is used. Do not repeat the patient window as Applicability unless a separate applicability claim uses that same interval.

Before any `RelationSignature` can be published, the missing-governor result must name the candidate relation kind, these participant meanings, the direct predicate, Applicability, occurrence-identity rule, and a standalone clinical domain governor; E.24/E.24.UK must admit the result.

A selected assay-result episteme may support or refute the compound assertion. Use A.2.4/A.10 to qualify that evidence use and any intended reliance. When an assay result changes, reassess whether it supports or refutes the same bounded assertion; that assessment may stay the same, change, or be unresolved. The reusable predicate definition remains unchanged. A changed outcome meaning, population, dosing condition, or declared applicability changes the definition's claim content and C.2.1 identity.

Practical payoff: clinicians and analysts can write and compare the bounded claim now, reuse a settled predicate definition when repetition warrants it, and keep patient episodes, evidence epistemes, and evidence-use claims distinct.

#### A.6.0:5.3 - Learning: criterion declaration and evidence use

What can two assessors reuse when they judge different performances? They need a criterion that says which observed response warrants which result under the given task conditions. Consider a practical assessment. During `AssessmentInterval_2026Q2`, learner `Learner_17` correctly diagnoses cavitation in `PumpCase_A` and `PumpCase_B` and selects the stated corrective action. A separate observation episteme, `PerformanceObservation_17A`, states what was observed. After applying the reusable declaration `Criterion_PumpCavitationDiagnosis_v3`, assessor `Assessor_4` makes the separate competence-assertion episteme `CompetenceAssertion_17_Q2`: `Learner_17 met Criterion_PumpCavitationDiagnosis_v3 for diagnosing cavitation and selecting the stated corrective action in PumpCase_A and PumpCase_B during AssessmentInterval_2026Q2.`

`Criterion_PumpCavitationDiagnosis_v3` is the reusable declaration governed here. Its `EntityOfConcernRef` identifies the pump-cavitation diagnosis criterion; `SubjectKind` names assessed pump-cavitation diagnostic performances and `RangedValueKind` names the results `meets` and `does not meet`. Vocabulary defines the cases, diagnosis, and corrective action; Laws say which observable response earns either result; Applicability limits the equipment family, task form, and assessment method. No current direct pattern supplies `DemonstratedCompetenceRelationKind`, so this case asserts neither that relation signature nor a world-side demonstrated-competence occurrence.

For this bounded assessment use, the direct A.2.4/A.10 evidence-use relation names `PerformanceObservation_17A` as `EvidenceEpisteme`, the quoted competence claim as `EvidenceTargetClaim`, the two specified cases as `EvidenceClaimScope`, `supports` as `EvidencePolarity`, and `AssessmentInterval_2026Q2` as `EvidenceRelevanceWindow`. Its A.10 evidence-provenance path identifies the observation work, method, carrier, and assessor's relying context. That relation supports reliance on this competence claim; it does not authorize course progression. A self-report without that observation path, a performance on another task, or a performance outside the named interval does not by itself establish this bounded claim.

Changing the publication form or making another publication occurrence for the unchanged criterion or competence assertion changes neither episteme. Changing the criterion's Vocabulary, Laws, or Applicability changes its claim content and identifies another declaration episteme; any edition or continuity relation must separately obtain. A new performance observation or assessor claim likewise identifies separate evidence or claim content rather than changing the criterion declaration.

Practical payoff: two assessors or curriculum tools can reuse the same declared criterion and its performance-and-result meanings while making separately identified competence claims about separately observed performances.

##### A.6.0:5.3.1 - Example of revising the criterion for those two diagnoses

Suppose the original criterion requires the learner’s final diagnosis and choice of corrective action to be correct in both cases. It permits hints. The assessor can still recover the verdict, but some records of the exercise are missing.

**Keep the same responses.** The revised criterion adds one condition. For each case, the final answer counts only if the learner received no hint about that case before submitting it. An earlier failure on the answers still establishes failure. For a pass such as the one awarded to `Learner_17`, check the delivery times against the submission times. A hint service could have been available throughout and delivered nothing. Delivery before the corresponding submission defeats the added condition, even if the learner ignored the hint. A complete record showing no such delivery establishes that the extra condition was met. If the record is incomplete and both histories fit, leave the result open.

**Change which responses count.** Suppose instead that the assessor must judge the first answers in both cases. In each case the learner was free to revise the first answer and could have changed it from wrong to right or from right to wrong. Neither final verdict determines the new result. Look for the first submissions, including any response that a service replaced. If the entry shows only a service’s correction, establish what the learner actually submitted before crediting the learner. A fresh exercise can test performance now. To recover a lost first answer, look for another record of the original attempt.

**Would the learner have succeeded without the offer of help?** Even a learner who received no hint might have tackled the problem differently if no hints had been available. The record can settle the delivery question while leaving that prediction open. For the next assessment, decide whether to withhold the offer, preserve the first answers or record the times of delivery. Each serves a different question. For other criteria, [find the earlier findings that force an answer](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule) and check whether anyone observed the remaining differences.

#### A.6.0:5.4 - Formal work: length-indexed zero-vector operation

An engineer declares the reusable operation `zeroVector(n)` in ordinary language: give it a natural number `n`; it returns a vector of `n` real-valued entries, every one zero. In the A.6.1 `OperationDeclaration`, argument `lengthIndex` means the requested component count and has ValueKind `NaturalNumber`. Result `zeroVectorResult` means the returned zero vector and has the indexed result family `FiniteVector(RealScalar, n)`. The application predicate says that one application binds one `n` and returns that vector. The dependency law states `length(zeroVector(n)) = n`, and the zero law states that every indexed entry equals scalar zero. Applicability limits this declaration to finite vectors over the declared `RealScalar` field.

The declaration imports the exact type-former `FiniteVector(RealScalar, n)` and its length-index law from FormalSubstrate signature `FiniteVectorSubstrate_v2`. Remove that provider and neither the result declaration can be interpreted nor the length law replayed, so this is a declaration dependency rather than a background citation. The operation argument and result remain A.6.1 declarations; they are not A.6.5 relation SlotSpecs.

A Lean representation may write the result as `Vector Real n`. A proof-carrying record representation may write `entries: List Real` together with `lengthProof: entries.length = n`.

Both types fix length. To preserve the zero law, carry it separately and match entries at each index. This suffices under A.6.3.RT for the same operation declaration. Binder order, implicit elaboration, field order and the location of the proof can differ. No C.29 lens changes this comparison.

If a later comparison uses a named free-module lens to decide algebraic reuse, that changed lens use opens C.29 and must separately state the preserved addition and scalar action and the lost coordinate or layout detail.

Practical payoff: formal-methods engineers can fill and inspect the dependent A.6.1 declaration, test its FormalSubstrate dependency, and compare representations.

#### A.6.0:5.5 - PrincipleFrame: heat-flow balance

A thermal-modeling team writes a `PrincipleFrame` for a selected system boundary and interval. Under the explicit assumption that heat is the only net energy transfer, net heat transferred across that boundary during the interval equals the change in stored energy. The frame distinguishes inward and outward transfer. It cites the heat-flow characteristics, units, selected `CHR:ReferencePlane` and measurement declaration needed to check the balance; Applicability states the modeled systems and conditions under which this assumption and balance hold.

A comparison result may show that the residual is below the chosen tolerance. The comparator and tolerance remain under their direct comparison and measurement patterns; operation admission remains under A.6.1, and A.21 gives the gate verdict. A chooser can use it to compare available options under C.11. If a laboratory measurement sense is proposed for use in a plant-model sense, resolve both F.17 local senses and apply F.9. Cite a Bridge only when its predicate obtains; state the bounded use and any preservation or loss of sign convention, unit, and boundary interpretation separately.

Practical payoff: the physical principle remains reusable while the measurement setup, comparator, run decision, and cross-scheme transport can change or fail independently.

#### A.6.0:5.6 - Which assignment covered the inspection?

`During Shift-17, Robot-7 is assigned as inspector through InspectionAssignment-17.` When the direct `MaintenanceInspectionAssignment` predicate holds for these participants, this A.2.1 assertion about one occurrence of a species of `U.SystemRoleAssignment` suffices to [report the assignment](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6048---add-explicit-objects-only-for-a-named-receiving-use).

If a staffing assertion and an F.6 attribution need the same participant meanings and assignment laws, cite the species’ [RelationSignature](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6043---use-relationsignature-for-reusable-relation-declaration). It declares `HolderSystemSlot` and a local `AssignedSystemRoleKindSlot` with `MaintenanceSystemRoleKindDomain` as ValueKind and `ByValue` as refMode. In this occurrence the holder is `Robot-7` and the assigned-kind value is `InspectorSystemRole`. Supply values for any other participants required by the species. Another assertion can use [the same slots](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6044---declare-participant-meanings-and-operation-parameters-under-different-specializations) with a different holder.

Does a later roster entry for the same robot and role establish reassignment? With all participants unchanged, look for an interruption. Under A.2.1 a later resumption begins another assignment. A row that merely identifies another assertion leaves continuity open. In [A.6.REL §5.1.1](12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel511---example-of-proving-a-minimum-without-identifying-the-episodes) the evidence establishes at least two assignments even though each pair of extracts could concern the same one. To attribute particular inspection work to Robot-7 through `InspectionAssignment-17`, establish which assignment covered that work and the link required by F.6.

#### A.6.0:5.7 - A validator starts accepting warnings. Could a graph now fail?

Use the December 2026 SHACL draft (§11). Validate a single node against one outer shape. The inner shape has no targets of its own. The outer shape’s sole constraint, `sh:not`, reports a `sh:Violation` if the node conforms to the inner shape. Assume validation completes without a processing failure. Under the default rule a warning makes the inner check fail. The outer shape therefore passes if the inner check produces just one `sh:Warning`. It also passes if the inner result is one `sh:Violation`.

Keep the shapes and data fixed in each case. Now let the engine disallow only `sh:Violation`. This setting applies inside the check too. With the warning alone the node now conforms to the inner shape, so the outer shape fails. With the inner violation the outer shape still passes. An old report showing only the outer pass cannot settle the new judgement. Even the old inner verdict was the same. Recover the severity of the inner result or rerun the revised check on the original data and shapes. [Trace how each result enters the decision](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule).

### A.6.0:6 - Bias-Annotation

**Scope declaration:** Universal across FPF-governed domains.

- **Gov.** Favors making the direct governor of declaration membership, declared content, and neighboring claims inspectable, together with explicit dependencies. Counter-risk: declaration administration can grow beyond reuse value. Mitigation: add `SignatureManifest` only for dependency.
- **Arch.** Favors a small declaration core with direct neighboring patterns. Counter-risk: the signature becomes a central container. Mitigation: keep realization, work, evaluation, and publication with their direct patterns.
- **Onto-Epist.** Favors separation of declaration, subject, occurrence, assertion and representation. Counter-risk: excessive explicitness. Mitigation: keep the direct assertion unless the receiving use needs a shared declaration, a count or identification of a particular occurrence.
- **Prag.** Favors reusable named SlotSpecs and laws. Counter-risk: one-off work becomes formal paperwork. Mitigation: ordinary direct sentences remain sufficient.
- **Did.** Favors the four content groups and local mantra. Counter-risk: readers treat the mnemonic order as a required execution order. Mitigation: use A.22.CGUS for a question about continuation conditions; actual execution remains a separate Work or Transformation claim.
- **Context transport.** Interpret the signature's claims under the effective `ReferenceScheme` and use them within their stated scope. Counter-risk: the same label in another context is treated as equivalent or safely substitutable. Mitigation: when a proposed reuse relates two F.17 local senses, test the direct F.9 predicate and cite a Bridge only when it obtains; state direction, rule, tolerated loss, and polarity in a separate bounded-use claim. Without the needed semantic relation and use claim, do not transport the claim by label alone.
- **Comparability.** Two declarations do not become comparable because both expose numbers. Counter-risk: numeric appearance hides incompatible characteristics, measurement procedures, units, scales, comparators, or normalization. Mitigation: apply the current A.17/A.18/C.16 characteristic, measurement, and unit-and-scale patterns and A.19.CPM/A.19.UNM comparison and normalization patterns as the case requires, then state the resulting comparison boundary; keep their detailed legality and result-shape rules with those subject patterns.
- **Register.** Make technical declaration blocks and worked cases readable for their intended use. Counter-risk: a technically correct block remains unusable without private decoding. Mitigation: apply F.19’s connected reading. After a change, follow the declaration from the question it serves through each use that depends on it, including unchanged text and separately issued instructions (§4.6 of F.19). Unpack decisive FPF terms or add an ordinary explanation only when needed to recover the claim or action and its relevant result; preserve the governed object, subject pattern, admissible use, and practical action.

Each worked declaration has its own C.2.1 identity, which remains independent of its publication form.

### A.6.0:7 - Conformance Checklist

1. **Declaration object.** The text identifies one `U.Signature` episteme and one `EntityOfConcernRef`.
2. **Identity.** Content, EntityOfConcern, and effective `ReferenceScheme` remain recoverable.
3. **Minimum content.** `SubjectKind` and `RangedValueKind`, together with Vocabulary, Laws, and Applicability, carry semantic content rather than empty publication rows. `ResultKind`, `SliceSet`, and `ExtentRule` appear only when their declared distinctions are current.
4. **Optional slice-dependent membership.** `SliceSet` names the addressable `U.ContextSlice` values to inspect and `ExtentRule` determines `Extension(SubjectKind, slice)` only when the same declared kind can have different members across those slices; neither field stands for a generic interval, range, changing dataset, or set representation.
5. **Vocabulary boundary.** A declared token is not treated as durable U-kind admission without E.24.UK and its direct pattern.
6. **Relation declaration.** A `RelationSignature` identifies one already admitted direct relation kind. An admitted derived relation kind has direct subject settlement for participant meanings, base-definition and named-substrate dependencies, obtaining, applicability, and occurrence identity. A predicate-definition episteme is not treated as that `RelationSignature`, and the declaration does not assert an occurrence. Every worked case that uses a `RelationSignature` also names the already admitted relation kind, direct governor and predicate, participant meanings, Applicability, occurrence-identity rule, and one ordinary affirmative or negative assertion. A hypothetical domain-local relation kind is labelled and fully settled before the example uses it.
7. **Direct relation-pattern governance.** The direct relation pattern defines or constrains obtaining and occurrence identity.
8. **Typed-declaration boundary.** Reused participant meanings are declared inside a `RelationSignature` by A.6.5 SlotSpecs with SlotKind, ValueKind, and refMode. Operation arguments and results remain A.6.1 declaration content. Mathematical operands and field order remain representation-side under A.6.3.RT; C.29 opens only when a named mathematical lens changes the declared lens use or next comparison action. An operand-to-participant correspondence is stated only for an already governed relation claim.
9. **Semantic locality.** Meaning uses the effective reference scheme; applicability uses the claim scope and only qualifiers current for the declaration, such as a relevant time interval, selected `CHR:ReferencePlane`, or current model-use structure.
10. **Dependency truth.** Every import names the provider and exact term or law without which interpretation or law replay fails; every provide entry names a dependent declaration that relies on the introduced term or law. Citations and list order do not qualify. SM-1 through SM-4 hold, including E.5.3 acyclicity for explicit imports. A cycle in another semantic relation is judged under that relation's own governor.
11. **Realization boundary.** Mechanism behavior and admission conditions remain with A.6.1.
12. **Progressive elaboration.** A direct assertion suffices when the task only asks whether the predicate holds. A signature opens when a receiving use needs reusable declaration content. A count needs the identity rule. Reference to a particular occurrence, comparison, qualification, its history or its participation in another relation can also require identifying it. A log or assertion identifier alone opens none of them.
13. **CGUS boundary.** Use the ordinary branch to clarify continuation conditions; continue to formal qualification only when a named later use needs structure identity or replayable results, using the structure and continuation conditions stated in §4.
14. **Profile boundary.** FormalSubstrate and PrincipleFrame remain profiles of `U.Signature` rather than new root kinds. A PrincipleFrame names its postulates and the observable distinctions needed to check them, leaves operation and gate admission with their subject patterns, and uses F.9 for a relation between two F.17 local senses, citing a Bridge only when its direct predicate obtains.
15. **Changed object.** Changed claim content carried by the ClaimGraph, EntityOfConcern, or effective reference scheme identifies another episteme. Judge A.6.0 membership for that episteme independently, and assert edition, refinement, supersession, or another relation only when its own predicate obtains. A changed use, identifier, publication form, carrier, provider currentness, or G.11 refresh state does none of those things by itself. When reusing an earlier finding, establish what the earlier outcome entails under the revised declaration for the case in question (§4.10.1).
16. **F.19 self-application and reader use.** Apply F.19 by value to every materially changed technical declaration, mantra, checklist instruction, and worked case; revalidate the changed span with its meaning-dependent neighbours. Using only the assumed preparation and the material available on first reading, trace each decisive term to its subject and derive the permitted use and the practical claim or action. Compare with the original under every reading the context allows. Preserve the governed object, subject pattern and any result that affects that use (§4.10). Keep ordinary technical wording when it already carries the needed distinctions; unpack terms or add an explanation only when recovery needs it. Use E.10:11 item 16 when the value-substitution question is selected. State a nearby non-use or contrasting case only when F.19:4's full guard test warrants it. A `Plain` label without that reader-visible recovery does not pass.
17. **Case-level witness.** Each worked case names its EntityOfConcern, the direct pattern that defines or constrains the claim being made, and what the practitioner can now write, decide, or inspect. State the nearest category error it rejects only when F.19:4's full guard test warrants that contrast. A domain label or the presence of several case headings is not evidence of cross-domain fit.

### A.6.0:8 - Common Anti-Patterns and How to Avoid Them

| Failure mode | Why it fails | Repair |
|---|---|---|
| Signature as publication template | Visual rows and publication metadata become signature identity. | Recover the declaration content and C.2.1 identity; govern publication separately. |
| Relation signature as relation occurrence | Declaring participant meanings and laws is treated as evidence that the relation obtains. | Evaluate the direct predicate for the participants, state affirmative or negative assertion polarity under the direct claim family, keep supported, refuted, or unresolved reliance with `A.10` or the receiving evaluation, and use A.6.REL when a count or a particular occurrence matters. |
| Applicability as context label | One undefined context word hides reference scheme, claim scope, time, selected `CHR:ReferencePlane`, and model use. | Try applying the law where one condition differs. Which assumption, reading of a term or measurement basis would you lose? Recover each relevant qualifier under its direct kind or relation (§§4.2, 4.6). |
| Citation as declaration dependency | A bibliography entry, shared term, or manifest row is treated as proof that one declaration depends on another. | Try removing the candidate provider, then all the providers you propose to omit together (§4.5). A citation alone suffices if the dependent declaration can still interpret every required term and justify every law it states. Otherwise name the provider, exact term or law, direct dependency predicate, and named dependent use. |
| Mandatory maximum form | Every sentence receives SlotSpecs, dependencies, editions, and occurrence records. | Name the receiving use and include only the declaration or occurrence-identity objects it needs. |
| Mnemonic as executable sequence | Imperative wording is treated as a runnable continuation structure. | Keep mnemonic wording as Plain recall. Use A.22.CGUS's ordinary branch to clarify continuation conditions; continue to formal qualification only when the receiving use needs structure identity or replayable results. |
| PrincipleFrame as admission verdict | A postulate, invariant, measurement threshold, or comparator result is treated as permission for an operation, run, or gate to proceed. | Keep the postulate and observable distinction in the PrincipleFrame; cite any measurement or comparison declaration needed for that distinction; use A.6.1 for operation admission and A.21 for gate passage. Use C.11 for a separate choice among available options. |
| Realization inside the declaration | Current mechanism behavior or test outcomes become signature laws. | Keep declared laws here; state the mechanism declaration or realization under A.6.1 and the evaluation claim under its direct evaluation pattern. |

### A.6.0:9 - Consequences

**Benefits.**

- Reusable declarations receive one stable episteme identity.
- `RelationSignature` epistemes can expose named typed SlotSpecs without forcing every relation occurrence into a record.
- Meaning becomes inspectable through the reference scheme; applicability becomes inspectable through the claim scope plus any current time interval, selected `CHR:ReferencePlane`, or selected model-use structure.
- In physical-modeling practice, an author can reuse one connector-equation FormalSubstrate while keeping a modeled connection assertion, generated equations, and a diagram separate from that declaration.
- In clinical practice, an author can write the bounded patient-episode, intervention, and outcome assertion now, relate an assay-result episteme to that claim through A.2.4/A.10, and defer a `RelationSignature` until a direct clinical relation governor exists.
- A changed realization, observation, evidence-use relation, or publication can be repaired independently when the declaration's own claim content, EntityOfConcern, and effective reference scheme remain unchanged.

**Costs and trade-offs.**

- Before choosing a form, determine which result the receiving use needs: a direct assertion, a shared declaration, a count or identification of a particular occurrence. One consumer may need a reusable declaration. A single occurrence may already need to be identified.
- Authors must recover the declared subject and effective reference scheme; a familiar label is not enough.
- A `RelationSignature` requires an already admitted relation kind, direct governor and predicate, participant meanings, Applicability and an occurrence-identity rule. Include an ordinary assertion when illustrating its use (§7, item 6). Without that settlement, the author keeps a local claim, predicate definition, or missing-governor blocker instead of inventing SlotSpecs.
- Typed reuse adds authoring effort for A.6.5 relation SlotSpecs or A.6.1 operation declarations, plus A.6.0 dependency declarations only when another signature relies on named terms or laws.
- A change to claim content, EntityOfConcern, or effective reference scheme identifies another episteme even when the publication looks identical; authors must separately judge `U.Signature` membership and any claimed edition, refinement, or supersession relation.

### A.6.0:10 - Rationale

The ontic is needed because the same reusable declaration is cited across work occurrences, publication occurrences, and representations. Treating it as only a table-shaped publication form loses identity; treating it as the declared world-side object collapses episteme and EntityOfConcern.

The declaration components answer four different engineering questions. `SubjectKind`, `RangedValueKind`, and optional `ResultKind` identify the declared subject and value or result range.

When slice-dependent membership is current, `SliceSet` names the addressable context slices and `ExtentRule` says how the members of the same declared kind are determined at one slice.

Vocabulary supplies reusable names and, for a RelationSignature, named participant SlotSpecs; A.6.1 supplies operation arguments and results for a mechanism declaration.

Laws state the reusable regularities. Applicability states where those regularities are used. Their conceptual separation is stable even when publication layout changes.

`RelationSignature` is a use of `U.Signature` because it has the same episteme identity and content duties. Introducing a second root kind would duplicate those duties while leaving obtaining and occurrence identity with direct relation patterns anyway.

A practitioner can begin with a readable relation sentence and add a reusable declaration when reuse creates value.

### A.6.0:11 - SoTA-Echoing

| Source | What it contributes | Use and boundary in this pattern |
|---|---|---|
| JuliaHub Dyad 3.2 component and analysis documentation; Modelica 3.7 as acausal-modeling lineage | Reusable components and connections are separate from selected analyses, solution objects, generated artifacts and schematic presentation. Modelica supplies the older declarative-connection lineage. | Keep connector or relation declarations separate from concrete assertions, analyses, generated equations, solver Work and diagrams. FPF relation-kind admission, participant meanings, predicate, applicability and identity still require their direct governor. |
| Lean Language Reference, edition covering Lean `4.33.0-rc1` | Named structure fields may have types depending on earlier fields; the indexed `Vector Real n` representation makes the result-length dependence inspectable. The entry values still need the zero law. | A.6.1 supplies the argument and result meanings. The comparison with a proof-carrying record stays under A.6.3.RT unless a named mathematical-lens use changes the comparison question. |
| TypeDB 3.x relation declarations | Explicit related role types supply schema-local names for participant positions. | This is a representation precedent. A.6.5 SlotSpecs require an independently governed FPF relation kind and direct rule. |
| [SHACL 1.2 Core, 30 June 2026 draft](https://www.w3.org/TR/2026/WD-shacl12-core-20260630/) and [17 December draft, §§6.8, 6.9.1.2, 6.10.7.1](https://www.w3.org/TR/2026/WD-shacl12-core-20261217/) | Distinguish the shapes graph, data graph, validation and report. The December rules apply the same severity policy to nested checks. An outer report can omit their details. | [§5.7](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a6057---a-validator-starts-accepting-warnings-could-a-graph-now-fail) derives a reversal under those rules for an engine that allows the change. Check the implementation and version actually used. The clinical and learning claims retain their direct FPF governors. |
| [Moodle 5.2, regrading](https://docs.moodle.org/502/en/Quiz_grades_report), [attempt replay](https://github.com/moodle/moodle/blob/MOODLE_502_STABLE/public/question/engine/questionattempt.php#L1312) and [multiple-choice compatibility](https://github.com/moodle/moodle/blob/MOODLE_502_STABLE/public/question/type/multichoice/question.php#L85) | The quiz can select a question version for regrading. Replay uses saved actions. A change in the number of choices can prevent replay. | In [§4.10.1](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule) establish what the saved answer meant. Keeping the number of choices fixed still leaves their meaning to check. |
| gUFO, March 2026 preprint | Reification patterns for relational aspects expose questions about arity, participant dependence and occurrence identity. | Use those questions to examine representation choices; FPF relation-kind admission, predicate and identity remain governed by their direct patterns. Section 4.8 selects declaration or occurrence identity according to the receiving use. |

Sources:

- JuliaHub, [Dyad 3.2 documentation](https://help.juliahub.com/dyad/stable/); Modelica Association, [Connectors and Connections](https://specification.modelica.org/) as historical lineage.
- Lean project, [Inductive Types and Structures](https://lean-lang.org/doc/reference/latest/The-Type-System/Inductive-Types/).
- TypeDB, [`relates` statement](https://typedb.com/docs/typeql-reference/statements/relates/).
- W3C, [SHACL 1.2 Core, latest draft](https://www.w3.org/TR/shacl12-core/). For the behaviour in §5.7 use the dated December text above.
- Almeida, Guizzardi, Sales, and Fonseca, [gUFO: A Gentle Foundational Ontology for Semantic Web Knowledge Graphs](https://arxiv.org/abs/2603.20948).

FPF's constructive ontology, C.2.1 episteme identity, A.6.5 relation-slot discipline, A.6.1 operation declaration, and direct relation patterns remain authoritative for the solution.

### A.6.0:12 - Relations

- **Builds on:** A.7, C.2.1, C.3, A.2.6, and A.6.5.
- **Governs:** reusable `U.Signature` declaration epistemes, including `RelationSignature` use and the FormalSubstrate and PrincipleFrame profiles.
- **Constrained by:** F.19 for the register and usability of materially changed technical declaration blocks, the mantra, checklist instructions, and worked cases. Check what follows from the decisive terms and the preparation assumed on first use (§7, item 16). Add an ordinary explanation only if needed to recover the claim or action and its practical use. Use E.10's compact route and rules for unresolved lexical questions.
- **Coordinates with:** A.6.REL for relation occurrence, A.6.RCD for needed-claim derivation and relation-kind settlement before declaration, A.6.1 for mechanism declaration and realization, A.3.1 for methods, A.15.1 for work, F.9 for explicit bridge use, A.17, A.18, C.16, A.19.CPM, and A.19.UNM for characteristic, scale, comparison, and normalization questions, C.29 for mathematical-lens use, and E.24.UK for durable U-kind admission.
- **Described and published through:** C.2.1, E.17, and E.24.PUB.
- **Evolves with:** G.11 for currentness and explicit direct relations between signature editions.
- **Used by:** C.22 task signatures for A.6.0 declaration identity and content; a changed C.22 discriminator identifies another episteme and establishes an edition only when the direct continuity predicate obtains. Also used by A.19.CPM comparison declarations, A.19.SelectorMechanism selection declarations, C.29 and E.18.1 when their current claim requires a FormalSubstrate declaration, and any pattern that needs reusable vocabulary, laws, applicability, or relation SlotSpecs. Specialized operation declarations remain under A.6.1 rather than A.6.0.

### A.6.0:End
