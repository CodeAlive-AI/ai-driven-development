## E.10.D2 - EntityOfConcern, Description Episteme, and Specification-Use Discipline
> **Status:** Stable
> **Type:** Definitional pattern
> **Normativity:** Normative, notation-agnostic

### E.10.D2:1 - Problem frame

Use this pattern when one passage names an exact entity and also speaks of a description, specification, view, diagram, publication, file, dashboard, model, evidence item, assurance result, gate result, or decision around it. The wording fails when it makes one of those neighboring objects stand in for the entity, the episteme, or the authority for the next action.

Begin with the receiving use:

1. What exact work, decision, comparison, inquiry, preservation, teaching, publication, or other use needs the description?
2. What is the next unresolved question or choice for that use? Do not invent one for a use that has none.
3. What exact claim content is being used?
4. What exact `U.Entity` is the `EntityOfConcern` of that claim-bearing whole?
5. Which effective `ReferenceScheme` supplies the designation and interpretation rules that make those claims readable about that entity?

The last three answers recover the C.2.1 `EpistemeConstitutionRelation`. A request for that identity can end here. If the recipient needs to decide something else, recover the additional facts on which the decision depends and, where several must hold together, establish that they concern the relevant edition, participants or work.

Not this pattern when the live question is already an exact evidence path, assurance claim, work occurrence, gate decision, commitment, Bridge, publication occurrence, representation correspondence, or state fact. Use its direct governor. Return here only if the wording also obscures which entity is being described or which episteme carries the claims.

The working distinctions are:

* the **EntityOfConcern** is the independently identified entity about which the selected claim-bearing whole makes its claims;
* a **description episteme** is an ordinary `U.Episteme` used to carry descriptive claims about that EntityOfConcern;
* a **describing use** names the receiving use and may select one exact viewpoint when that selection changes what is read or checked; selection changes neither episteme identity nor conformance;
* **specification use** is a checkable use of a description episteme, not a third peer ontology class;
* viewpoint, view, claim scope, model-use structure, grounding, evidence, edition, publication, carrier, and representation remain neighboring objects and relations.

The reader can now say what is described, which claim-bearing episteme is being used, what the receiving use needs next, and where any additional claim is governed. A formal-looking file, card, suffix, approval, or diagram gains no ontological or practical authority by appearance.

### E.10.D2:2 - Problem

1. **Entity-description collapse.** The EntityOfConcern is identified with the episteme, diagram, card, file, dashboard, or work record that says something about it.
2. **Record-shaped constitution.** A local tuple, filled card, context record, or field list is treated as what makes the episteme exist.
3. **Specification inflation.** A description is called a `...Spec` because it looks detailed or official. Check which claims the reader can test and whether the named means can check them for the stated use (§4.1.3).
4. **Neighbor collapse.** Viewpoint, view, claim scope, model-use structure, grounding, evidence, edition, publication, carrier, and representation become fields of one omnibus description object.
5. **Use-free qualification.** Context, scope, structure, currentness, or publication machinery is required without naming the receiving use that needs it.
6. **Agency and authority leakage.** A description, standard, card, approval label, or publication is said to perform work, authorize action, or establish a world-side fact without its direct relation.

### E.10.D2:3 - Forces

| Force | Pressure |
|---|---|
| **Short practitioner move vs recoverable ontology** | Readers need a concise first move, while a load-bearing claim must still recover the exact C.2.1 constitution and any live neighboring relation. |
| **Stable episteme identity vs changing uses** | One episteme can be viewed, checked, published, represented, or used differently without acquiring another identity. |
| **Checkability vs official appearance** | A document can be detailed, approved, or schema-backed without satisfying specification-use conditions. |
| **Useful qualification vs mandatory context record** | A receiving use may need viewpoint, scope, model-use, or publication qualification; imposing all of them on every description recreates an omnibus record. |
| **Recursive description vs a meta-ontology** | An episteme can itself be described, but that case should use ordinary C.2.1 recursion rather than another description layer. |

### E.10.D2:4 - Solution

For the current passage or artifact:

1. **Name the receiving use.** State the exact work, decision, inquiry, comparison, preservation, teaching, publication, or other use and what it needs next.
2. **Recover the episteme constitution.** Identify the exact claim content G, exact EntityOfConcern, and effective `ReferenceScheme`; test whether `EpistemeConstitutionRelation` obtains under C.2.1.
3. **Classify the expression or use.** Decide whether the current object is the claim-bearing description episteme, a specification use of it, an assertion about another object, a publication form, a carrier, or a representation. Do not infer the answer from a suffix or medium.
4. **Open only a needed neighbor.** Add empirical grounding, viewpoint, view, claim scope, model-use structure, evidence, edition, specification evaluation, publication, form, carrier, currentness, or representation only when the named receiving use depends on its direct relation.
5. **Stop at the smallest sufficient result.** Name the receiving use, the recovered episteme and its EntityOfConcern. Add the relations on which the answer depends. Where several grounds are needed, identify what each establishes and compare the subjects, editions and occasions they cover. A mismatch can settle a negative answer. If the scope of a rule is in question, establish what it covers before requiring identity.

A short statement usually suffices.

> For `<receiving use>`, episteme `<E>` carries claims `<G>` about EntityOfConcern `<T>` under scheme `<R>`. `<The additional relation or combination of relations>` supports `<this conclusion>` under `<these conditions>`.

If no neighboring relation is needed, omit the second sentence. If the C.2.1 triple or the required direct governor cannot be recovered, return that exact blocker instead of filling a generic context field.

#### E.10.D2:4.1 - Core recovery discipline

##### E.10.D2:4.1.1 - EntityOfConcern

`EntityOfConcern` is the one exact independently identified `U.Entity` about which the selected claim-bearing whole makes its claims. It may be a system, work occurrence, method, episteme, direct relation occurrence, characteristic, structure, pattern, or another admitted entity. It is neither a universal object bucket nor the authoring target merely because the author is editing it.

A ClaimGraph may designate several other entities as participants in relational, comparative, negative, counterfactual, or modal claims. Those designations do not by themselves create a joint EntityOfConcern. Select a relation occurrence, collection, or structured whole only after its direct pattern independently identifies that entity.

##### E.10.D2:4.1.2 - Description episteme

In “revise the description,” the word description can designate the same `U.Episteme` E identified under C.2.1: its claim content G states claims about its EntityOfConcern T under its effective ReferenceScheme R. The word description supplies no additional kind or identity criterion. When the instruction concerns selected claims, wording, layout or describing work, identify the object of that action. C.2.1:4.0.5 and :6 explain these readings and the specification-use boundary.

Descriptive claims may assign designations, characterize the entity, state criteria, or describe structure or behavior.

For a description meant to teach a method, identify the step or choice the reader must learn. Try to perform the step or make and justify the choice using what the reader knows then and what the description supplies. An account of when to use a method can qualify as a method description while leaving how to do the work open (A.3.2, §11.2).

A diagram may express descriptive claims under the effective scheme and separately serve a representation use under §8.4. Their expression does not by itself establish parts or properties of the EntityOfConcern; recover those subject-side facts under their direct patterns.

For one named describing use, state the exact viewpoint P it selects when that selection changes interpretation or action. Keep the episteme, its EntityOfConcern, the use, and P distinct. The selection is not an episteme identity discriminator and establishes neither viewpoint conformance nor `U.View` membership.

##### E.10.D2:4.1.3 - Specification-use admission

Use a `...Spec` name for a use that meets the conditions in C.2.1:6. Identify the episteme, the checkable claims, the means of checking them and any viewpoint on which reliance depends. For each criterion in use, trace the distinction it makes to what the proposed check can establish. Which observations or deductions would warrant each finding? Try keeping everything the check would show fixed while changing whether the criterion is met. Where several findings are needed together, can the checks be made on the required subject under compatible conditions? Give the basis for combining their results. Where the check leaves that distinction open, limit the use or obtain another check. A proposed specification can guide a trial. To rely on it as binding for a party, identify the agreement, rule or authorized act that makes those criteria apply to that party and use. If the checking conditions are absent, use description for the account and present proposed criteria as proposals.


##### E.10.D2:4.1.4 - Model-use structure

A `BoundedModelUseStructure` is selected only when the receiving assertion, calculation, interpretation, comparison, or other use depends on the organization of admitted model-applicability, model-use, and coherence relations governed by A.1.1. The receiving use designates that exact structure through its direct relation. The structure is never a constituent of description-episteme identity merely because the episteme is used inside it.

If a proposed dependent relation species requires one exact model-use structure as an identity-bearing participant, its own pattern must declare that participant and its obtaining and identity rules. E.10.D2 supplies no generic context relation as a shortcut.

##### E.10.D2:4.1.5 - Episteme about an episteme

When an episteme is described, use C.2.1's ordinary recursion. A review episteme about another episteme has that earlier episteme as its EntityOfConcern and its own ClaimGraph and effective ReferenceScheme. Self-description is also possible when the episteme's identity remains recoverable; then its EntityOfConcern designation resolves to itself. Publication and representation uses remain separately governed, and self-reference supplies no assurance by itself.

### E.10.D2:5 - Naming discipline

**Default suffix.** Use `...Description` when naming a description episteme for a practitioner-facing use.

**Reserved suffix.** Use `...Spec` only when the specification-use conditions above obtain. Do not use it as a synonym for detailed, official, approved, formal-looking, or stored in a schema.

**Entity names.** Name the EntityOfConcern by its independently governed kind and identity: one exact local system-role kind, `Method`, `System`, `ArchitectureRelation`, `Characteristic`, `PromiseContent`, `Work`, `Episteme`, or another exact kind. Append `Description`, `Spec`, `View`, `Publication`, `Form`, `Carrier`, or `Representation` only when that neighboring object is what the name designates.

**Relation language.** Prefer the direct governing verb: a description carries claims about an entity; a publication occurrence makes an edition available; a carrier bears a particular expression; a representation corresponds under a scheme; evidence supports an assertion; an admitted system performs work. Do not turn those verbs into one generic description link.

**Ambiguous role language.** When source wording says that a description, source, standard, clause, evidence item, publication, dashboard, or view “has a role,” identify its actual use, for example as evidence, a source, a standard, a publication, assurance or grounds for a gate decision. For a clause, establish what it states and how someone uses it. A proposed test can guide a trial. If a party is said to be bound, identify the agreement, rule or act that makes the clause apply to them (§4.1.3). For a claimed Work use, name the exact premise, governed reference, decision-use relation, or A.6.1 operation-argument binding and its actual participants.

For a missing relation, try a supported combination under A.6.RCD §4.7. Return `missing-governor` for a predicate or distinction still without a rule. Do not assume a general description-to-Work relation.

Open one exact occurrence of a directly declared `U.SystemRoleAssignment` species only when an independently admitted `U.System` is assigned to one exact local system-role kind for the bounded work; an acting holon is eligible only after that exact entity has independently passed `U.System` admission for this claim.

### E.10.D2:6 - Invariants

**D2-1 (Direct constitution).** Every description episteme is identified through the exact C.2.1 `<ClaimGraph, EntityOfConcern, effective ReferenceScheme>` constitution; no local record or tuple replaces it.

**D2-2 (Entity-description distinction).** Recover the independently identified EntityOfConcern and the claim-bearing episteme without treating a description as its subject merely by appearance. They may be the same episteme in a C.2.1 self-description; different constitution triples identify different epistemes.

**D2-3 (Specification is a use).** A specification use requires checkable claims and a named means capable of checking the claims for the stated use. A measurement relation can suffice when the measured quantity, comparison rule and tolerance settle the criterion (§4.1.3). Preserve or update the selected viewpoint when the named describing use depends on it. Establish adoption under the applicable rule when claiming that these criteria govern acceptance.

**D2-4 (Conditional neighbors).** Grounding, viewpoint, view, claim scope, model-use structure, evidence, edition, publication, carrier, currentness, and representation enter only through their subject patterns when the receiving use depends on them.

**D2-5 (Stable identity across use).** Changed description use, viewpoint selection, harness, evidence, publication, form, carrier, rendering, or representation does not by itself change episteme identity.

**D2-6 (Work and authority separation).** For a claim that a particular Work occurred, establish its performer or performers at the scale claimed under A.15.1. A test result can settle the question about the subject even while the individual operator remains unidentified. Epistemes carry claims and may be used in that Work under independently governed use relations. Permission, acceptance, assurance and world-side claims retain their direct governing rules; a description or display supplies none by label.

**D2-7 (No label-only sameness).** Identical labels across schemes, scopes, viewpoints, model-use structures, or contexts establish neither the same EntityOfConcern nor the same episteme. Use the governing identity and Bridge rules.

**D2-8 (Representation separation).** A tuple, card, graph node, schema field, notation token, file, or UI element may participate in a representation or publication of a recovered object; it is not that object by position or appearance.

**D2-9 (No generic context relation).** E.10.D2 defines no `U.EpistemeSlotRelation`, positive `DescriptionContext` value or tuple, `BoundedContextRef` constituent, mandatory context recursion, or universal description relation. The old names may appear only as explicitly rejected source wording.

### E.10.D2:7 - Recovery decisions

| Current need | Recover | Do not infer |
|---|---|---|
| Identify or cite the claim-bearing description | Exact ClaimGraph, exact EntityOfConcern, effective ReferenceScheme, and obtaining C.2.1 constitution | Identity from title, file, card, context field, or publication |
| Read one episteme for a concern-bearing describing use | The named describing use and the exact viewpoint P it selects when that selection changes the reading | Viewpoint conformance, `U.View` membership, or another episteme identity |
| Rely on description as a specification | Checkable claims and a named means capable of checking them for this use (§4.1.3); preserve or update a selected viewpoint only when reliance depends on it. For a binding use, establish what makes the criteria apply to this party on this occasion | Specification force from suffix, formality, approval, or storage format |
| Use a selected organization of model use | Exact A.1.1 BoundedModelUseStructure designated by the receiving use | Structure as an episteme constituent or generic context |
| Describe an episteme | The C.2.1 episteme whose EntityOfConcern is the described episteme; reuse an adequate existing description, or preserve the permitted self-description case | Mandatory meta-description layer or context recursion |
| Use unchanged content differently | The same episteme when all three identity discriminators remain fixed, plus the changed neighboring use relation | A new episteme merely from changed viewpoint selection, evidence, publication, carrier, or representation |
| Use a changed ClaimGraph, EntityOfConcern, or effective scheme | Another episteme under C.2.1 | Continuity from a retained label or file path |

### E.10.D2:8 - Neighboring use routing

Name the receiving use first. To recover the account itself, you may need to inspect the particular file, display or other source and establish how to read it. Once you know which account you have, pursue further questions about it only as the use requires. The same episteme can participate in several of the uses below. Each use retains its subject pattern, participants, obtaining condition, and identity.

#### E.10.D2:8.1 - Describing use, viewpoint, and view

For one named describing use, state that the use selects one exact `U.Viewpoint` episteme P when that selection changes what is read or checked. This selection says from which concern-bearing viewpoint the already identified episteme is being read for that use.

That selection:

* does not change the C.2.1 identity of the episteme being read;
* does not establish `EpistemeViewpointConformanceRelation`;
* does not admit or remove same-individual `U.View` membership;
* selects no receiving view and performs no A.6.3 viewing construction;
* may change between two describing uses while the episteme remains unchanged.

Call the same episteme a `U.View` only when it conforms to at least one exact `U.Viewpoint` episteme under E.17.0's fixed membership rule. Direct authoring and A.6.3 source-to-receiving construction can produce an episteme but grant no view membership. A rendering, publication form, or carrier-borne display is not a view by appearance.

If one use selects several viewpoints, keep each identified. Use C.13 only when that use depends on the plurality as a collection and A.22 only when it depends on their organization; do not overload one context qualification.

#### E.10.D2:8.2 - Scope, model use, grounding, evidence, and currentness

Use A.2.6 when the receiving use depends on the exact claim scope and its context-slice membership. Use A.1.1 when the receiving use depends on one exact `BoundedModelUseStructure`. Neither scope nor structure becomes a description constituent merely because a table displays it.

Use C.2.1 empirical grounding only when claims must be mapped to exact observation, intervention, measurement, or test relations involving one grounding holon.

Retain an adequate evidence-provenance basis. Use A.10 when the source-to-use path is still implicit or a replayable account is needed. Use B.3 when an assurance claim is made or its material-reliance threshold is met.

Evidence, assurance, or an evaluation result can support an assertion about a description or its specification use; none makes the subject-side claim true, changes the EntityOfConcern, or mutates the description episteme. State the exact validity or reliance window when that receiving use depends on one.

Retain an adequate currentness basis for the description edition, evidence path, harness, viewpoint, publication or other neighbor. Use G.11 when a changed premise or condition may alter that basis and the receiving use needs a refresh decision. A currentness judgment applies to that exact object or relation.

Where claims cross reference schemes, first recover the exact F.17 source and receiving senses and the obtaining F.9 Bridge needed by the direct use. A separate current C.2.1 claim states whether that Bridge is suitable for the named bounded use, direction, correspondence rule, and loss tolerance.

For reliance on that claim, preserve the A.10 evidence-provenance path for that same use. Ordinary evidence reliance requires the applicable local RelianceDisposition, while an actual named assurance claim requires its B.3 result for the same bounded assurance use. A Bridge, profile, card, or shared spelling is neither a licence nor proof that comparison, translation, or work occurred.

#### E.10.D2:8.3 - Edition, publication, form, and carrier

Changed ClaimGraph, EntityOfConcern, or effective ReferenceScheme identifies another episteme under C.2.1. When the receiving use also claims continuity between two epistemes, use the exact C.2.1 edition relation. A version label, file history, publication order, shared name, or collection membership establishes neither another episteme nor edition continuity.

Use E.24.PUB to distinguish these publication-side objects and relations:

| Current object or relation | What it does | What it does not establish |
|---|---|---|
| selected episteme edition | carries the claim content made available | publication occurrence, form, carrier, audience access, or reliance |
| audience-declaration episteme | states the audience criterion | that a concrete receiver obtained, read, understood, or relied on the edition |
| bounded-use-declaration episteme | states supported operations or decisions, conditions, and excluded stronger uses | permission, acceptance, assurance, or actual work by itself |
| particular expression X | conveys the required claims of E for U | carrier identity or availability to an audience |
| reusable publication form F | constrains eligible expressions through its rules | which particular claims an expression contains |
| independently identified carrier C | supplies an actual state or realization from which X can be recovered | episteme identity or truth of the expressed claims |
| publication occurrence | makes expression X of the selected edition available on C to the declared audience for the declared use | who provided access, who read X or who relied on it |

E.24.PUB defines `PublicationExpressionRelation(E,X,U)`, `PublicationExpressionBearingRelation(C,X)` and exact `EpistemePublicationRelation(E,A,U,X,C)`. A selected reusable F adds X/F conformance. Its form-mediated relations preserve their quantified uses with the same X as witness for availability.

Rendering, printing, uploading, indexing or access-control Work remains separately governed. Plain “published episteme” names contingent participation in a publication occurrence.

For an inspection card, distinguish the organized claims that constitute E, the filled expression X, reusable layout rules F and the sheet or file C. A publication occurrence can make E available through X and C to a maintenance team for one bounded use. Recover the object needed by the question and its actual predicate.

#### E.10.D2:8.4 - Representation

For a representation use, recover the identified expression, its correspondence to the subject, and the interpretation and operations supported by that correspondence. A.6.3.RT and A.6.3.RT.OE explain expression construction. C.29 supplies additional grounds for mathematical inference or transfer. To use a result, trace the signs to the rules, design assumptions or observations that supplied them. Identify their counterparts in the proposed or actual work. Check the conditions the inference needs there. Try varying a connection. Could the answer, its grounds or the way to obtain it change? Give the conclusion the verified conditions warrant.

A diagram therefore has distinct branches:

* if its exact ClaimGraph, EntityOfConcern, and effective ReferenceScheme satisfy C.2.1, the selected claim-bearing whole is an episteme;
* if that same episteme conforms to an exact viewpoint, E.17.0 may admit it as a `U.View`;
* its particular signs and arrangement supply expression X; reusable rules can supply F, and representation correspondence is checked for the intended operation;
* a screen, sheet or file can bear X under its selected carrier identity;
* a publication occurrence may make one selected episteme edition available.

No branch follows from visual appearance, generation history, a heading, or a repository path.

#### E.10.D2:8.5 - Work, status, and authority

Only admitted systems perform authoring, evaluation, revision, publication, viewing, query, rendering, and use work under the corresponding work relations. The episteme carries the claims. A carrier may also be a performing System. To attribute an action to it, establish its operation, such as a terminal recalculating a result while displaying its record.

Epistemic and deontic statuses over epistemes are not `SystemRoleAssignmentStateRelation` occurrences, system states, or runtime facts about the EntityOfConcern. A gate verdict, permission, commitment, acceptance, application of a clause, standard use, source use, or Work authorization needs the pattern that defines, constrains, or tests that claim. Neither a description nor its publication grants those effects by label, approval mark, or availability.

### E.10.D2:9 - Archetypal grounding and bias annotation

**System case.** Identify the running payment system under [A.1 §4.4](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a144---usystem) and use it as the EntityOfConcern of an account of its behaviour. Does it complete the payment? Trace the transaction through the operating components (§11.3). A description confined to the interface (§11.4) can settle which messages it prescribes while leaving completion open. A safety viewpoint, a conformance check, publication to operators and a deployment decision each need their own grounds. None enters the identity of the account just by being used with it.

**Episteme case.** To review what the account above claims, identify that episteme by its claims, EntityOfConcern and effective scheme (§4.1.2). It is now the EntityOfConcern of the reviewer’s assessment episteme. If the system changes, the account may cease to be accurate even while all three remain fixed. If the author changes the claim, check which account the review covers (§8.3). Keep the review work, evidence and publication separate (§11.6).

**Card and diagram case.** A filled card or diagram can be a claim-bearing episteme when its C.2.1 constitution is recoverable. Its layout can separately be a publication form or representation, and its file can be a carrier. An entry or display can report a condition. Where the governing terms make an authorized entry operative, making that entry can change an assignment or put a decision into effect. To rely on that change, establish the act and the applicable terms.

The dominant bias is substitution by the most visible object: a reader sees a file, diagram, dashboard, card, label, or status and lets it replace the independently governed entity, episteme, relation occurrence, or authority needed for the decision. Replacing the word leaves that substitution unresolved. Recover the exact object and direct relation for the named receiving use.

### E.10.D2:10 - Anti-patterns and repairs

| Anti-pattern | Symptom | Repair |
|---|---|---|
| **Entity-description collapse** | “The method is the document”; “the architecture is the diagram”; “the role contains the checklist.” | Recover the exact EntityOfConcern and C.2.1 description episteme; handle every subject-side claim under its subject pattern. |
| **Filled-card ontology** | The form of a completed tuple, record, table or schema is taken as sufficient grounds for the existence of the episteme or an asserted relation. | Use the recognition conditions for the object being claimed. If an authorized entry institutes a relation, establish that act and the conditions that give it effect. For a record reporting an existing relation, establish what the record supports. |
| **Spec by name** | Any detailed, approved, or formal-looking write-up is called `...Spec`. | Use `...Description` until the named receiving use, checkable claims, and a means capable of checking them for that use are identified (§4.1.3). Add an exact selected viewpoint only when it changes what that use reads or checks or what a relying use may conclude; otherwise omit it. |
| **Context as identity** | A project, viewpoint selection, or model-use setting is copied into episteme identity. | Keep the C.2.1 identity triple fixed; state only the exact use qualification or neighboring relation the receiver needs. |
| **Describing-use erasure** | A description is read as globally viewpoint-free, or a prior use's selected viewpoint is silently reused. | Name the current receiving use and its exact selected viewpoint when that selection affects the reading; changing the selection alone does not reidentify the episteme. |
| **View by appearance or construction** | A generated table, diagram, query result, or published face is called a `U.View`. | Apply E.17.0 conformance for view membership; use A.6.3 for actual source-to-receiving construction, E.24.PUB for publication, and A.6.3.RT/A.6.3.RT.OE for expression construction and correspondence; add C.29 when the use needs a mathematical lens. |
| **Publication as authority** | A reader infers permission, evidence, assurance, a gate result, a decision or performed work from the mere presence of a mark, card, dashboard or file. | Use the rule governing the claimed result. Establish publication when the rule gives publication effect or the claim concerns publication. An authorized entry may itself institute the assignment or decision. |
| **Carrier identity** | A file path, screen, sheet, or repository entry is treated as the episteme or EntityOfConcern. | Identify the exact carrier and bearing relation while keeping form, publication occurrence, episteme, and EntityOfConcern separate. |
| **Status-state leakage** | The status of evidence, a clause, an approval or a standard becomes an assignment-state relation or runtime value. | Keep status claims on their exact epistemic or deontic subject; use A.2.5 only for one exact `U.SystemRoleAssignment` satisfying one `SystemRoleAssignmentStatePredicate`. |
| **Episteme-role shortcut** | “The standard plays the compliance role”; “the evidence has the approval role”; “the source authorizes work.” | Recover the exact standard-use, evidence-use, source-use, assurance-use, gate-use, or publication-use relation. For a claimed Work use, name the exact premise, governed reference, decision-use relation, or A.6.1 operation-argument binding and its actual participants; try A.6.RCD §4.7 when a direct rule alone is insufficient. Reserve `U.SystemRoleAssignment` for exact assignments of independently admitted systems to local system-role kinds. |

### E.10.D2:11 - Worked examples

Each example begins with a receiving use and stops after the smallest sufficient recovery. The examples require no generic description record.

#### E.10.D2:11.1 - Description of a system-role kind

A method author needs readers to recognize the local kind currently named `ChangeAuthoritySystemRole` before checking any assignment. The kind is recovered through its system-candidate domain, work-facing membership condition, member/non-member boundary, and continuity rule; OperationsReview provenance locates that definition but does not identify the kind. `ChangeAuthoritySystemRoleKindDescription` is a C.2.1 episteme whose exact EntityOfConcern is that independently admitted kind, whose ClaimGraph describes the distinction in readable terms, and whose effective scheme is the selected operations-review reference scheme.

For the named operations-review use, record the exact operations viewpoint only if it changes which work-facing claims the review reads or checks; otherwise name the use and omit viewpoint selection. The ClaimGraph may cite credential criteria, a mandate window, separation-of-duty constraints, capability expectations, and a direct `SystemRoleAssignmentStateRelation` when those neighbors are current. Its claims may state criteria or cite a checklist, graph or assignment. Each cited object retains its own identity. The description admits no holder and creates no `U.SystemRoleAssignment`.

The receiving use needs recognizability, not specification force, so the practitioner stops with the description. For a specification use, identify the checkable claims about the kind and establish how a named check can test them (§4.1.3).

#### E.10.D2:11.2 - Method description

A team wants to teach `BacklogRefinement`, an independently admitted `U.Method`. `BacklogRefinementMethodDescription` is one C.2.1 episteme about that exact method. A.3.2 admits the same episteme as `U.MethodDescription` only when its claims make a substantive statement about the method as a way of doing—for example its applicability, preconditions, effects, bounds, enactment concern, or internal composition. A description of when to refine can qualify. To teach how to split an item, find or supply an instruction the team can use before it has a split. For example, if the aim is earlier use, follow what the recipient plans to do with the full delivery. Try postponing one part. What could the recipient still do? Work back to everything that action requires. Try separating the work that supplies it and check that the recipient could start sooner and the rest could still be finished as promised. If only an earlier delivery is required, check what can be handed over and accepted separately.

The organized claims expressed by a practice card may constitute that episteme. Its filled expression X can follow reusable form F and be borne by sheet or file C; any representation correspondence is established separately.

Classify a calendar session, chat thread, or ticket update from its actual facts as a Work occurrence, assertion or record, publication-side object, or another object whose kind and applicable relation are already known; medium and label do not decide. An assertion or work record whose claim depends on the exact method-description edition may cite that edition through the exact premise, typed reference, or A.6.1 operation-argument binding required by the receiving claim.

A.15.1 separately states the exact relation by which an actual dated Work occurrence enacts the admitted Method; the method-description episteme is not a participant of that relation. Bibliographic metadata, approval, or a method label alone grants neither method-description membership nor specification force.

#### E.10.D2:11.3 - Architecture description and view

An architecture review asks how `PaymentService` is organized for the operations concern. The architecture-description episteme has that exact holon as its EntityOfConcern; its claims identify the selected structure and state whether C.30's `ArchitectureRelation` obtains. The named review use selects the exact operations viewpoint because that concern changes which claims it reads and checks. If it did not change the reading, checking, or permitted conclusion, the use would remain named and the viewpoint selection would be omitted.

The episteme is a `U.View` only if the E.17.0 conformance relation to an exact viewpoint obtains. Distinguish asserted structure in G, a graph expression X representing that structure, and reusable formation rules F. For example, if each arrow denotes an allowed call, a path can suggest how to reach a payment processor. At each step compare what the component receives with the data and permissions needed for its next call under the same operating conditions. For a completed payment, follow the transaction through the corresponding events. Use an adequate mathematical result with its interpretation and subject-side grounds. C.29 applies when a separate choice, transfer or reliance question about that mathematical representation remains. An ADR or dashboard creates no permission, assurance, or work relevance without the corresponding direct claim.

If work uses the description, state the exact premise, reference, decision-use, or operation-argument relation through which the performed work consumes it.

#### E.10.D2:11.4 - Specification use

An integration team needs to decide whether a service-interface description is fit to drive a conformance test. The exact interface is the EntityOfConcern of `PaymentInterfaceDescription`; its ClaimGraph states message, ordering, error, and tolerance claims under the effective interface scheme. Name the current integration-test use. Record an exact integration viewpoint only if it changes which interface claims are read or checked or what the team may conclude from the test; otherwise omit viewpoint selection.

The team may call the episteme `PaymentInterfaceSpec` for this use once it identifies the checkable claims and a named means capable of checking them (§4.1.3). Try the same messages in two possible orders, one allowed and one forbidden. If the harness cannot distinguish the orders, its result alone cannot settle compliance with that sequence rule. Limit its use to the claims it can test, or retain the order and check that rule too. If viewpoint selection affects reliance, preserve or explicitly update the selected viewpoint for the named describing use. The team can run the test against a proposed interface. If the tested behavior is required under the applicable agreement, a sound failing test can establish nonconformance. Apply the governing rule to that finding. It may settle acceptance directly or reserve rejection, acceptance or a waiver to a party with that authority.

Formal notation or an approval signature can help interpret or constrain a neighboring claim, but neither substitutes for those conditions. A changed test result changes the result or reliance claim; it does not reidentify the interface or the episteme.

#### E.10.D2:11.5 - Publication form and carrier

The organized claims expressed by a completed pump-inspection card constitute E when its exact claim content, inspected pump T and effective maintenance scheme R satisfy C.2.1. A particular expression X can follow reusable card-layout rules F and be recoverable from tablet file C. E.24.PUB then tests availability of E through X and C to the declared maintenance audience for its stated use.

The card episteme, layout, file, and availability occurrence retain different identities. Filling, uploading, or opening the card is dated work. Availability establishes neither that a technician read it nor that its claims are true or relied upon.

#### E.10.D2:11.6 - Episteme about an episteme

A reviewer writes an assessment of one exact DRR edition. The DRR episteme is the EntityOfConcern of the assessment episteme; the assessment has its own ClaimGraph and effective scheme. A PDF of either may be a carrier, a publication occurrence may make an edition available, and an evidence path may support the review assertion. None of those neighbors requires a meta-description kind or context recursion.

#### E.10.D2:11.7 - Same content, different use

One unchanged equipment-description episteme is first read under a maintenance viewpoint and later under a training viewpoint. Its ClaimGraph, EntityOfConcern, and effective scheme remain fixed, so C.2.1 identifies the same episteme. The two named describing uses select different viewpoints. The second selection neither creates another episteme nor proves conformance to either viewpoint.

If the training use adds another publication occurrence with another form or carrier, or relies on another evidence path, only those neighboring objects and relations change. If the training edition changes a claim or its effective interpretation scheme, C.2.1 instead identifies another episteme; retained wording or a shared file does not preserve identity.

#### E.10.D2:11.8 - Minimal dashboard repair

A project note says, “The architecture dashboard approves the deployment role.” The operations team needs to know which architecture description it can discuss and whether deployment has been authorized. Suppose the dashboard legend identifies the named description, its claim content, its subject and the scheme in which the team can read it. The team can then recover the following:

* `PaymentServiceArchitectureDescription` is the C.2.1 episteme about the exact `PaymentService` holon; read its claims to establish which structure is described and what, if anything, the description asserts about C.30's `ArchitectureRelation`;
* the receiving use is the operations discussion; record the exact operations viewpoint only if it changes what that discussion reads or checks or may conclude, and otherwise omit viewpoint selection;
* the dashboard may be a publication form, carrier, representation, or view only under the recognition rule for that exact use;
* the legend alone leaves open which claims can be checked and by what means for this use. Keep the description name until the team has that basis for specification use (§4.1.3);
* no gate verdict, permission relation, acting system, system-role assignment, or performed deployment work has been established.

If the operations audience can obtain the selected edition for its discussion from a dashboard expression on the identified display or file, and that same expression follows the dashboard form, state that this publication occurrence makes the edition available for that use. “Approves” and “deployment role” remain non-assertable until their direct governors and case facts are named. That settles which description the team can discuss. For the authority question, consult the release terms and check what grants or decisions cover this deployment and who may carry it out. If the evidence is unavailable, report that gap.

### E.10.D2:12 - Consequences

| Consequence | Cost or boundary |
|---|---|
| Description and specification names have explicit constitution and checkability conditions. | Authors must recover one C.2.1 constitution and the receiving use instead of relying on a suffix, title, or filled context record. |
| One episteme can remain stable across changed viewpoint selections, harnesses, evidence, publications, carriers, and representations. | Each changed neighboring use needs its own subject pattern when it matters to the next action. |
| Publication, evidence, assurance, gate, work, state, and system-role-kind or assignment claims remain independently testable. | Prose can become slightly longer when a source phrase compressed several non-substitutable relations. |
| The ordinary move stays small because optional neighbors are opened conditionally. | Keep a load-bearing neighbor visible even when naming it lengthens the sentence. |
| A local application can return an exact blocker. | Name the missing receiving use, C.2.1 discriminator, direct governor or checkability basis; resume when it can be recovered. |

### E.10.D2:13 - Rationale

The account distinguishes the subject being described from the claim-bearing use of a C.2.1 episteme. Each identity is recovered independently; C.2.1 permits the same episteme to serve both uses in a self-description. Specification is a checkable use of that episteme. Viewpoint selection, view membership, scope, model-use structure, grounding, evidence, assurance, edition, publication, carrier, representation, and work have different reasons to obtain and different identity rules.

Making those neighbors fields of a description tuple would erase those rules and make formality, publication, approval, or a shared context label look constitutive. Requiring all of them for every description would also make ordinary use needlessly heavy. For an identity question the constitution can suffice. For another decision, recover the applicable facts and show how they support it together. Where they concern an edition, establish which edition each fact concerns. Stop when those grounds answer the recipient's question.

### E.10.D2:14 - SoTA-echoing and source use

| Source or practice line | FPF use | Boundary |
|---|---|---|
| ISO/IEC/IEEE 42010 architecture-description practice, retained as established-practice lineage | Preserve the useful separation among described architecture, concern-bearing viewpoint, view, correspondence, and publication when testing architecture cases. | It is neither FPF ontology nor a claim about the current best architecting method; it grants no evidence, assurance, gate, decision, or work authority. |
| ISO/IEC/IEEE 29148:2018 requirements-engineering practice, retained as established specification lineage | Stress that specification use depends on checkable requirements, verification or validation, and a named life-cycle use rather than official appearance. | The standard does not supply C.2.1 identity, E.17.0 describing-use viewpoint selection, or the direct FPF checking relation; detailed prose is not a specification by name. |
| Current FPF C.2.1, E.17.0, E.24.PUB, A.1.1, A.2.6, A.10/B.3, G.11, and C.29 interfaces | Supply the authoritative local identities and direct-use boundaries for episteme, viewpoint/view, publication, model use, scope, reliance, currentness, and representation. | E.10.D2 consumes those interfaces; it does not mint a rival description ontology or copy every neighbor into one pattern. |
| Andrei Rodin, [*Univalence and Constructive Identity*](https://arxiv.org/abs/1206.1769) (2012), used as conceptual lineage | The Venus example connects an identity judgment with its empirical grounds. FPF uses its own identity discriminators when comparing labels or presentations. | This conceptual analogy does not establish C.2.1 identity, an obtaining Bridge or admissible substitution; those require their direct FPF grounds. |

Reopen this source-use synthesis when a cited standard changes the practical distinction, or when the current FPF constitution, viewpoint, publication, specification-use, Bridge, or representation interface changes enough that one of the routed decisions above would be stated differently. A newer source matters here only when it changes the working decision.

### E.10.D2:15 - Relations

**Builds on:**

* **A.7 - Strict Distinction.** Supplies the general discipline for keeping an independently governed entity distinct from epistemic and presentation-side objects around it.
* **C.2.1 - Episteme Identity, Constitution, Grounding, and Edition.** Supplies the exact ClaimGraph, EntityOfConcern, effective ReferenceScheme constitution and the neighboring grounding and edition relations.
* **E.10 - Unified Lexical Rules for FPF.** Supplies subject-first recovery and the rule that a word, field, position, or representation does not create the governed object.

**Coordinates with:**

* **E.17.0, E.17, and E.24.PUB.** Use E.17.0 for a named describing use's viewpoint selection, viewpoint membership, and view membership; use E.17 and E.24.PUB for publication occurrence, publication form, and carrier bearing. None of these changes C.2.1 identity.
* **A.2.6 and A.1.1.** Govern claim scope and bounded model-use structure only when the receiving use depends on them.
* **A.10, B.3, and G.11.** Govern evidence provenance, assurance reliance, and currentness for exact objects and relations.
* **A.6.3.RT / A.6.3.RT.OE** govern expression construction and correspondence; **C.29** supplies the mathematical-lens branch. **A.6.2, A.6.3, A.6.4, and F.9** govern episteme morphing, source-to-receiving construction, retargeting, and cross-scheme Bridge semantics without label-only sameness.
* **A.3.2, F.4, and F.5.** Define method-description membership, system-role-kind-description content, and naming after the exact object and local sense are recovered.
* **A.15.1 and direct receiving-use patterns.** Govern performed work and the exact premise, reference, decision-use, or operation-argument relations through which work uses an episteme.

### E.10.D2:16 - Repair moves

Use these repairs on live prose; retain old spellings only as quoted source-side trigger wording:

1. Start with the exact receiving work, decision, comparison, inquiry, preservation, teaching, or publication use and any question or action still open in that use.
2. For `DescribedEntity*`, `EntityOfInterest`, `EoI`, `EoIClass`, and generic “object under description” wording, establish what the passage designates (E.10.ARCH §2.1). For a claim-bearing whole, identify the exact EntityOfConcern independently. Name a reference, class or publication subject as such when that is what the expression denotes.
3. Replace local episteme-slot, subject-field, tuple, card, or context-record constitution with the exact C.2.1 ClaimGraph, EntityOfConcern, and effective ReferenceScheme test.
4. Replace peer-layer I-D-S wording with EntityOfConcern, description episteme, and admitted specification use; specification is not a third peer kind.
5. Replace a positive source-side `DescriptionContext` with the named describing use and the exact viewpoint it selects when that selection changes the reading. Keep selection outside episteme identity, conformance, and view membership; do not recreate the rejected tuple under another name.
6. For “the role contains a characteristic space, state relation, or checklist”, establish what “role” refers to here (E.10.ROLE). If the passage describes a local system-role kind, name the kind, explain what its description asserts about it and identify the characteristic space, state relation or checklist the description cites. Check the cited item under its own rule.
7. Identify the expression and carrier when the claim requires them. For publication, establish the availability of that expression on that carrier for the audience and use. Check form conformance when a form is selected.
8. Use `...Description` if the claims are uncheckable or the account lacks a named means capable of checking them for the stated use (§4.1.3). Preserve or update the selected viewpoint only when the relying describing use depends on it.
9. Route permission, evidence, assurance, gate, decision, promise, commitment, work, publication, view, Bridge, retargeting, currentness, and representation claims to their exact direct governors.
10. Replace “role of this description, source, standard, evidence, or publication” with the exact typed use relation. Use one exact occurrence of a directly declared `U.SystemRoleAssignment` species only for an independently admitted `U.System` assigned to one exact local system-role kind; an acting holon is eligible only after that exact entity has independently passed `U.System` admission for the claim.
11. Delete mandatory context recursion for descriptions of epistemes; recover the described episteme as EntityOfConcern under C.2.1, including its permitted self-description case.
12. Stop when the constitution and any further relations the question requires support the receiving action or expose the particular missing ground.

### E.10.D2:17 - Conformance checklist

| ID | Check |
|---|---|
| **CC-D2-1** | Before adding qualifications, did you name the exact receiving use and any question or action still open? |
| **CC-D2-2** | Does every description episteme recover the exact C.2.1 ClaimGraph, EntityOfConcern, and effective ReferenceScheme, without a local slot relation or record-shaped constitution? |
| **CC-D2-3** | Are the EntityOfConcern and claim-bearing episteme independently recoverable under C.2.1, with different triples kept distinct and the permitted self-description case preserved? |
| **CC-D2-4** | When one describing use selects a viewpoint, are the use and exact viewpoint named separately from episteme identity, conformance, and `U.View` membership? |
| **CC-D2-5** | Does every `...Spec` use have checkable claims and a named check capable of testing those claims for that use (§4.1.3), with any reliance-relevant viewpoint selection preserved or updated for the named describing use? |
| **CC-D2-6** | Are grounding, view, scope, model-use structure, evidence, assurance, edition, currentness, publication, carrier, and representation opened only when the receiving use depends on their direct relation? |
| **CC-D2-7** | Are publication occurrence, form, carrier, representation, file, dashboard and work-record uses recovered under their own rules, and is `U.View` membership a separately established property of the same episteme rather than another identity? |
| **CC-D2-8** | Is current prose free of peer-layer I-D-S vocabulary, `intensional object`, `DescribedEntity*`, `EntityOfInterest`, `EoI`, `EoIClass`, mandatory context recursion, and a local DescriptionContext tuple? |
| **CC-D2-9** | Is the word `plane` absent for this distinction, with `ReferencePlane` reserved for a subject pattern such as CHR that defines it? |
| **CC-D2-10** | Is wording about the “role” of a description, source, standard, clause, evidence item, publication, dashboard, or view resolved to its exact typed use rather than a spurious `U.SystemRoleAssignment`? |
| **CC-D2-11** | Do systems perform work while epistemes carry claims, and are statuses, gate verdicts, permission, acceptance, assurance, and runtime state kept under their subject patterns? |
| **CC-D2-12** | Does the application stop at the smallest sufficient result or return one exact missing-fact or missing-governor blocker? |

### E.10.D2:18 - Phrasebook

| Avoid | Use |
|---|---|
| “The role contains the state graph.” | If the passage is about the local kind, write what its description says. For example, “The description of this local system-role kind cites a `SystemRoleAssignmentStateRelation`. The graph shows when a particular assignment was in force and met the stated readiness condition (A.2.5).” Check that the source supports both claims. |
| “The diagram is the architecture.” | Identify what the diagram represents and how. If it conveys architecture claims, recover the description. For a claim about the installation, match the symbols to the equipment and verify the connections the claim needs (§8.4). Check view membership, form or mathematical inference where needed. |
| “MethodSpec draft.” | Keep the proposed specification if its use satisfies §4.1.3. Otherwise identify the method description and what remains to make it checkable. |
| “The PDF is the method.” | Find what the PDF conveys. It may carry a method description, plan or work record. Identify the method from the relevant claims. |
| “Same label, same thing.” | “Identify each entity under its own identity rule. For epistemes compare ClaimGraph, EntityOfConcern and effective scheme. Use F.9 only when a receiving claim also needs a semantic relation between exact local senses with different interpretation bases; keep the bounded-use claim and reliance separate.” |
| “Evidence status is a role state.” | “The status claim concerns its exact epistemic or deontic subject; use `SystemRoleAssignmentStateRelation` only for one exact assignment and predicate, or the direct system-state relation for another runtime fact.” |
| “The source has the approval role.” | “State the exact source-use, evidence-use, assurance-use, gate-use, or publication-use relation. For a claimed Work use, name the exact premise, governed reference, decision-use relation, or A.6.1 operation-argument binding and its actual participants. Try an established combination before `missing-governor` (A.6.RCD §4.7). None is a work-facing role assignment by wording.” |
| “Fill the description context tuple.” | “Name the receiving use and the exact viewpoint it selects only when that selection changes what the receiver reads or checks; do not create a context tuple.” |
| “The dashboard approves deployment.” | Determine which expression the dashboard makes available to whom. Establish separately the verdict or permission governing deployment. |

### E.10.D2:19 - Didactic memory

Use the short memory **use, claims, entity, scheme, grounds for this action**:

1. **Use.** What exact work, decision, inquiry, comparison, preservation, teaching, or publication use needs the description?
2. **Claims.** What exact ClaimGraph is being used?
3. **Entity.** What exact independently identified EntityOfConcern are those claims about?
4. **Scheme.** What effective ReferenceScheme makes the claims readable about that entity?
5. **Grounds.** Which further relation would change what the reader can conclude? If several are needed, how do they connect for this use?
6. **Stop.** Use the constitution alone when it suffices. Otherwise give the relations on which the answer depends, or the ground still missing.

### E.10.D2:End
