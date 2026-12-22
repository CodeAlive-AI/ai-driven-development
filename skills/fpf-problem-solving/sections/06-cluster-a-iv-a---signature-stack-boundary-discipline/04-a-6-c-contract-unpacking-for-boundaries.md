## A.6.C — Contract Unpacking for Boundaries

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative (unless marked informative)
> **Placement:** Part A → **A.6 Signature Stack & Boundary Discipline**
> **Builds on:** A.6 (stack + classification intent), **A.6.B** (L/A/D/E), **A.6.P:4.11a** (service/access subject-pattern recovery), **A.7** (EntityOfConcern, Description episteme, and carrier separation), **A.2.3** (`U.PromiseContent`), **A.2.8** (`U.Commitment`), **A.2.8.PER** (strong/weak permission, exercise, and conflict), **A.2.9** (`U.SpeechAct`), **A.15.1** (`U.Work`), **A.10** and **B.3** (evidence and assurance use), E.10 (`L-SERV` and `LEX-BUNDLE`), E.17 (MVPK “no new semantics” faces), F.12 (service acceptance and evidence discipline)
> **Naming boundary:** **F.18** may provide durable names for recovered terms when naming is current; it does not define or constrain the promise-content, speech-act, commitment, permission, work, evidence, or boundary ontology.
> **Vocabulary boundary:** “Contract”, “SLA” and “guarantee” are Plain-level source cues. The four questions unpack their meaning without defining a new `Contract` kind.
> **Purpose (one line):** Resolve the meaning of boundary contract language and decide what the governing terms and acts of the participants settle. Use the A.6.B Claim Register when the receiving use needs a record under §4.5.

**Use this when.** Use `A.6.C` when words such as *contract*, *promise*, *guarantee*, *SLA*, or *interface agreement* leave a consequential ambiguity about what was promised, instituted, governed, performed, produced, delivered, accepted, or evidenced. Also use it when several clear statements and acts have to be connected to decide whether an order is complete or who still owes work. When a recipient needs a result by a deadline, §4.3.1 helps test whether every way of meeting the terms will suffice.

**First useful move.** For a wording problem, rewrite the relevant assertion to identify its subject, predicate, operands and governing source. Keep the participants, values and conditions on which the assertion depends. For a decision about an order, begin with the undertaking in force and the facts that could change the recipient's decision. Use the corresponding questions in §4.1.

**What changes in practice.** Familiar contract language can remain in Plain prose while technical and normative claims become classifiable under `A.6.B` and adjudicable through their direct sources.

**Ordinary non-use boundary.** Clear local contract wording with no consequential ambiguity needs no unpacking record. A one-off repair may end in the repaired atomic prose; create or extend the Claim Register only when stable reuse, decision, audit, dispute, or cross-face projection needs it.

### A.6.C:1 — Problem frame

Boundary descriptions frequently use “contract” as shorthand for “the thing that governs the interaction”. That shorthand collapses four practical questions and the separately governed objects needed to answer them:

* **What was promised?** — the promise content, if any,
* **What was said, published, or instituted?** — the speech-act Work, descriptions, publication occurrences/forms/carriers, and any separately governed institutional effect,
* **What governance or permission-looking claim exists?** — the one atomic norm, grant, gate, exercise, evaluation, conflict, or source claim selected by its job,
* **What happened, what followed, and what supports reliance?** — dated Work, each separate result or delivery claim, and each evidence claim.

When these questions are answered with one undifferentiated object or row, authors can conflate a semantic guarantee with an undertaking, attribute a dated act to its description instead of its performer, encode runtime gates as if they were internal laws, or treat observability as a property of text rather than of carriers and work. A.6 and A.6.B already provide an L/A/D/E claim-classification discipline for boundary claims, but “contract” language remains a recurring entry point for category mistakes.

**Service-cluster note (modularity + lexicon).** When contract wording appears alongside *service*, *service provider*, *server*, *SLA*, *SLO*, or *service-level* and a relied-on boundary use hides a concrete subject or relation, recover that hidden choice through **A.6.P:4.11a** while asking the four questions below. Mere co-occurrence does not trigger recovery, and clear, quoted, historical, illustrative, or harmless ordinary wording remains usable. `U.PromiseContent` is written as **promise content**, never as bare “service”.

A.6.C makes contract-language usable inside the A.6 stack by providing a canonical unpacking that can be applied to APIs, hardware interfaces, protocols, and socio-technical boundaries.

**Non‑goals (to preserve modularity).** A.6.C does **not**:
* define “legal contract” doctrine (offer, acceptance, consideration, jurisdictional enforceability, etc.);
* resolve conflicts across scales or contexts: keep the current grant or prohibition as its own D claim, classify the conflict finding as E through A.6.B §4.5 `A6-AW-CONFLICT`, and use the mediation predicate and assertion only when mediation is current;
* redefine the core meanings of `U.PromiseContent`, `U.Work`, `U.SpeechAct`, `U.Commitment`, or the `A.2.8.PER` results—it only makes “contract talk” classifiable into those objects or claims.
* redefine quadrant semantics (`L/A/D/E`) or cross‑quadrant reference rules; those are defined normatively in A.6.B.

### A.6.C:2 — Problem

How can an author write (or repair) contract-language so that:

1. **Act and commitment claims name compatible participants**, without mistaking an interface description for the actual interface or its bearer,
2. **Governance claims** are distinguishable from permission-looking gate, exercise, evaluation, conflict, and source claims by the job of each atomic statement rather than by A.2.8.PER membership,
3. **Operational “guarantees”** become adjudicable by recovering the claim, the facts its predicate requires, and the grounds for any receiving reliance; the answer may be a supported result or an unresolved claim with its missing basis,
4. **Multi-view publication** (MVPK faces) does not create a parallel contract object or another canonical claim set by paraphrase drift?

### A.6.C:3 — Forces

| Force                      | Tension                                                                                                                                           |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Conversational convenience | People will keep saying “contract”; banning the term is unrealistic.                                                                              |
| Ontological correctness | Familiar contract wording can hide whether a guarantee is semantic, a prescription, an undertaking, or an observed result. |
| Boundary diversity         | Software APIs, hardware connectors, protocols, and SLAs share the “contract” word but differ in what is adjudicated and how.                      |
| Multi-view publication | Faces support audience fit when projection is needed; rephrasing can change the claim. |
| Adjudicability | When “guarantee” or authority wording leaves a consequential ambiguity, recover the semantic truth, generic prescription, individual commitment or current grant, entry predicate, or observed/evaluated claim needed by the receiving use. |
| Minimality                 | The unpacking should be lightweight enough to apply during routine authoring and review.                                                          |

### A.6.C:4 — Solution

Use the four questions to recover the claims made, then classify them through A.6.B. In interpreting a passage, preserve the relations it actually asserts. In deciding what an order has settled, establish the additional connections needed for the decision from the governing terms and the evidence.

#### A.6.C:4.1 — Four questions for contract-like boundary wording

When unpacking contract-like wording or deciding what the terms and acts together establish, ask the questions that bear on that use. A question may yield zero, one, or several atomic claims. Add corresponding rows only when stable reuse, decision, audit, dispute, or cross-face projection needs the Claim Register; the question itself is not a bundle part or direct-object kind.

1. **What was promised?**

   * The promised value or effect (the promise *content*) in the intended scope.
   * In FPF terms (A.2.3), **`U.PromiseContent` is promise content**, distinct from an execution event or an obtaining individual commitment.
   * **Prose head rule (normative).** When referring to `U.PromiseContent` in normative prose, authors SHALL use the head phrase **promise content** (or **service offering clause** or **service promise clause**) and SHALL NOT rely on the bare head noun *service*. If the surrounding text also talks about endpoints, systems, and operations, apply **A.6.P:4.11a** only when the current relied-on use hides which concrete subject or relation is meant; examples include a service access point, service delivery system, or service-delivery Work occurrence. Mere proximity to those words creates no additional claim or recovery duty.
   * **Recommendation:** when commitments, gates, evidence, or MVPK faces need stable citation of the promise content, give it a stable local ID (e.g., `SVC-*`) to prevent paraphrase drift.
   * **Claim-classification discipline:** keep meanings and definitions of the promised behavior in **L**. A generic prescription about that behavior is a separate **D** claim about its normative source and applicable rule content. If an actual System or separately governed party has that duty, state a separate **D** claim about the `U.Commitment`, plus any `A-*` and `E-*` references needed by that claim.

2. **What was said, published, or instituted?**

   * **Speech-act Work:** when the passage asserts a particular communicative act, apply A.2.9 to establish its `U.SpeechAct <: U.Work` occurrence. An ordinary source attribution or publication reference can suffice when no such occurrence claim is needed.
   * **Description/publication:** identify the utterance episteme and any publication occurrence, form, rendering or carrier whose identity changes the current claim or use.
   * One speech act or a combination **may** institute or update a commitment or strong grant only when the context policy recognizes the acts in that arrangement and the subject pattern's obtaining conditions are met.
   * Published utterance descriptions can carry L/A/D/E-classified claims. Identify any actual speech act and institutional effect separately under their subject rules.
   * **World-side obtaining rule (normative).** The predicates defined in A.2.8 and the cited context policy decide whether a commitment obtains; the predicate defined in A.2.8.PER together with that policy decides whether a strong grant obtains.

     Apply the instituting rule to every required contribution. Under A.2.9 a duty or grant can require one joint declaration or several distinct acts. Another basis for a commitment needs a subject pattern that admits it and gives its occurrence rule.

     Preserve the participants, scope/window, current policy, and any revocation or supersession conditions. A Claim Register row, utterance description, publication, carrier, or identifier creates or proves neither relation by itself.

     For a commitment, a cited fact is constitutive only when the identified rule makes that fact current and the pattern for that subject supplies its test. Publication or approval may establish a publication/status relation only through that relation's predicate and obtaining facts.
   * **Representation and reliance rule (normative).** In a boundary model you **MAY assert or rely on** a commitment or grant only through a separate atomic claim that identifies the `U.Commitment` or `GrantedPermissionRelation@Context` occurrence and cites its predicate, `SubjectPatternLocator`, participants, scope/window, and the currentness or evidence required by that use.

     Cite the applicable policy and the commitment’s instituting basis or the act or combination that instituted the grant. For a right conferred directly by a standing rule, cite that rule and the qualifying facts. Check terms on joint action against the parties acting together (A.2.8.PER).

     Never infer the relation from `Publish`/`Approve` wording, a document, carrier, or completed-looking record alone.

3. **What governance or permission-looking claim exists?**

   * A generic prescription states what one policy or other normative episteme requires; it does not create an individual duty bearer or commitment occurrence.

     A claim that one actual System or separately governed party has that duty instead cites one separately obtaining A.2.8 `U.Commitment`. Here the normative episteme may be a contract, SLA, protocol, or policy, and the generic claim also states where its rule applies.
   * When you use the model to assert or rely on an individual obligation, recommendation-as-duty, or prohibition, write a separate atomic D claim whose direct object is that separately obtaining `U.Commitment`.
   * For permission wording use the [A.6 `A6-AW-*` rows in A.6.B §4.5](03-a-6-b-boundary-norm-square.md#a6b45---what-does-approved-allow). State the right in D. Give the entry predicate its own A claim. For E distinguish what actually happened, any finding and how it was established. Use an exercise relation only for a grant.
   * **Individual-commitment checklist (use only for the individual branch):**
     * identify one `U.Commitment` occurrence and the separate D-claim or `CommitmentAssertion` about it;
     * select exactly one actual bearer branch: an admitted `U.System` or separately governed party;
     * name non-empty duty referents, any actual counterparties, normalized modality, scope, and validity window;
     * cite the current constitutive policy, its individualizing rule, and the actual instituting basis required by that rule;
     * cite a system-role assignment only when that rule uses the assignment as an applicability ground—the assignment is neither bearer nor duty; and
     * add evidence-claim or carrier references only when the receiving reliance or adjudication needs them.
   * **Permission-branch pointer:** cite the selected `A6-AW-*` row, its A.2.8.PER object when applicable, and that atomic claim's quadrant. Preserve the object's own schema, participants, and references; do not reuse the commitment checklist.
   * A commitment is not “the spec text”: an utterance description carries the statement, while `U.Commitment` is the separately obtaining relation described by that statement (A.7 and A.2.8).
4. **What happened, what followed, and what supports reliance?**

   * **Work:** For one dated `W : U.Work`, recover through A.13 the Systems credited at the scale claimed. Use A.15.1 to admit that occurrence from the performance, enacted Method, extent and containing System. Evidence of timely delivery may settle the receiving question while the individual who made it remains unknown.

     Add an A.2.1 assignment reference and F.6 only when this account or a receiving use expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 identifies neither the assignment nor the performer.

     Missing or failed F.6 alone leaves independently admitted Work intact. If the same finding questions a premise consumed by A.13 or A.15.1 admission, recheck that premise and its dependent claims.
   * **Result or consequence:** for each result asserted or needed, use its own `A.15.1:4.6` ground. Look for an A.6.1 application/result binding or independently obtaining `WorkResultRelation`, A.15.PROD production branch, A.3.4 change, evaluation result, subject-specific delivery/transfer relation, or acceptance relation. Distinguish a missing ground from an unasked question.
   * **Evidence:** for a current evidence-use claim, name the supporting episteme, target claim and conditions required by its direct rule; use A.2.4 for first-use classification. Make the grounds required by any receiving reliance recoverable. Use A.10 when source recovery, provenance, currentness or bounded reliance must remain replayable; identify carriers and observation conditions when they affect the claim or its use.

**Decide what the commission has settled.** Start with the decision someone needs to make. A buyer may be deciding whether to close an order. A supplier may need to know whether a correction is still due. Work from the request, the terms that took effect and the available records. If a counteroffer changed the deliverable, establish whether and when the parties adopted it. An unanswered request can be all that happened.

For each condition on the next action, find what establishes it. For an owed action or result, identify who undertook to do or supply what for whom. Ask whether the same acceptable result could be produced another way and whether anyone is owed that particular performance in its own right. A supplier may commission an expert opinion to prepare its response. The customer may require the opinion as a condition of acceptance, or may have ordered the consultation itself. Look for the term or accepted change establishing each connection. A completed check may enable a later decision by the customer. It settles acceptance itself only if the agreement gives it that effect. Trace any promises between supplier and expert on their own terms. The supplier's need for the opinion can coexist with either customer arrangement. When the composition of the performed Work matters, B.1.5.EW:4.2 distinguishes a constituent action from work that supplies a result used by another. Follow each undertaking only as far as the receiving decision requires.

Establish what counts as delivery and what counts as acceptance. Producing an item, declaring it ready, delivering it, a user learning of it, and a party accepting it can happen at different times. One notice can declare completion in one undertaking and supply the entire deliverable in another. An earlier decision can settle today's inquiry when it covers the result, recipient and conditions now at issue. If the order calls for a fresh decision, establish that it took place. If the order makes receipt at an agreed repository sufficient for acceptance, a receipt identifying the required item and deposit can settle both delivery and acceptance. An order can make acceptance effective on deposit while allowing later objections. Acceptance then holds from deposit and the right to object continues for the stated period. If acceptance instead takes effect at the end of the period unless someone objects, establish that the period elapsed and that no qualifying objection was made. An earlier decision can settle acceptance if the terms also authorise that route.

Determine how the applicable rule combines the contributions. An authorised representative can accept for several recipients. A board's rule may require a quorum and a specified number of votes in favour. A clerk can record the decision the board reached. An order can instead require distinct assents, compatible parts, or a separate delivery to each recipient. Establish the scope of the mandate, the relevant acts and the connection between them that the rule requires. The records may cover different parts or editions when the rule recognises the correspondence. For a conclusion about a class of orders, show why the rule and the combination apply throughout that class, and which facts each order must supply.

Apply the terms to the facts that can be established. If every history consistent with the terms and evidence gives the same answer, and at least one such history is possible, give that answer. If records conflict, check which record governs or whether independent grounds settle the decision. When the conflict remains unresolved and the other grounds do not suffice, leave that conclusion open. If different histories would give different answers, or the conflict prevents a conclusion, identify the fact needed, where to obtain it and when the recipient needs it. A recorded refusal or a missed binding deadline can rule out one route to acceptance. A negative conclusion for the whole order requires grounds covering every route the agreement allows for the date in question. A missing receipt can leave delivery open. An adverse assessment can itself complete an order for an assessment. Determine separately whether correction, payment or further service is due under the corresponding undertaking.

If you are deciding which terms to accept for future work, test what the recipient could obtain under all the choices those terms leave open (§4.3.1).

**For example**, an archive orders a finding aid for two reading rooms. Its acceptance rule requires each room to approve the entries retained for it and both sets to use the same index. The east room accepts its entries in draft 6. The west room accepts its entries in draft 7. Either approval can establish a local decision. Both can establish acceptance of the combined aid if the retained entries are the approved ones and the two sets use the same index, as the order requires. An edit to the index that breaks this condition defeats that combination. If the order instead delegates acceptance of the entire aid to the head archivist, that officer's qualifying decision suffices. The same two room approvals then answer a different question.

#### A.6.C:4.2 — Classification recipe into A.6.B (L/A/D/E)

After unpacking, classify each **atomic** statement using the Boundary Norm Square as defined normatively in **A.6.B** (quadrant semantics + form constraints + cross‑quadrant reference discipline). A.6.C does not redefine `L/A/D/E`; it applies them to contract-language as follows:

* **Promise content and conditions → classify by the claim.**
  * Put meanings, invariants, and metric definitions for what is promised in **L** (`L-*` in signature laws and definitions).
  * Recover what “eligible”, “covered” or “valid iff” means. A definition or declared scope remains L; an admission predicate for a named action or application is A; a finding that a particular case meets the conditions is E. A duty concerning those conditions is a separate D claim.
* **Governance and permission-looking claims → claim-specific quadrant.**
  * Put a generic contract, SLA, protocol, or policy prescription in **D** as a claim about its normative source and applicable rule content. Put an individual-duty claim in **D** only when it cites a separately obtaining `U.Commitment` under A.2.8; do not use a completed record as the relation.
  * For authority-looking wording, select one `A6-AW-*` row (A.6.B §4.5). Norm or right → **D**, admission predicate → **A**, and an actual A.21 `GateDecisionResult`, exercise, evaluated finding/conflict, or source observation → **E**. Split a predicate and an actual gate result into separate atomic claims. Cite the A.2.8.PER object only where that row requires it; the selected subject pattern or kind of direct object does not choose the sentence's quadrant.
  * If a generic prescription or individual duty requires satisfying or enforcing a gate, its `D-*` claim **MUST** reference the relevant `A-*` claim by ID or canonical location (D→A).
  * If reliance on either D branch needs evidence, cite the relevant `E-*` claim or evidence-use relation (D→E); for the individual branch, a `CommitmentAssertion` may carry that reference.
* **Performed Work → E (did it happen?).**
  * Name the A.15.1 Work occurrence and its performer, Method, extent, and containing System. Add an assignment reference and F.6 only when the claim or a receiving use consumes precise assignment-bound attribution; do not add an output or delivery field.
* **Result or consequence → E when current (what else happened?).**
  * Use the applicable `A.15.1:4.6` predicate and subject assertion for each claim of a returned value, production, change, evaluation result, delivery/transfer, or acceptance. Cite the pattern that defines or constrains that claim.
* **Evidence → E when relied on (how can the claim be used?).**
  * State the target claim and the independently established evidence-use or other direct support relation, including its polarity and limits. Use A.2.4 for first-use classification and A.10 when a replayable source-to-use account is needed. Keep the grounds required by the receiving use; identify carriers and observation conditions when they affect that claim or use.

**Keyword placement rule (canonical claim set).**
Within the canonical L-, A-, D- or E-classified claim set, BCP-14 keywords are statement operators. Classify the claim through A.6.B: a generic prescription or an independently instituted duty, recommendation-as-duty or prohibition enters D. When `MAY`, `OPTIONAL` or authority-looking wording is ambiguous, use the `A6-AW-*` choices in A.6.B §4.5. If its object or meaning remains unresolved, retain it as bounded source wording with that uncertainty; marking it informative does not settle the claim.

#### A.6.C:4.3 — “Guarantee” disambiguation

When “guarantee” leaves a consequential ambiguity, use the applicable distinction below:

* **Semantic guarantee** → **L** (“by definition or invariant”).
* **Admission guarantee** → **A** (“this action or application is admissible iff …”).
* **Governance guarantee** → **D** (“provider commits or implementer must”).
* **Operational claim** → **E** (an actual occurrence, condition or result under its subject predicate). Name Work, evaluation or observation when the claim depends on it. Retain an unresolved claim when required grounds are missing; report a negative result only when the grounds establish it. Qualify evidence support for the receiving use under §4.1, question 4.

If none fits, recover the remaining meaning before classifying it. Mark an aspiration as such only when that is what the source expresses; otherwise keep the unresolved wording and the missing meaning visible.

**“Can we guarantee it?”** Before making an undertaking, the speaker may be asking what the provider can do. Recover who chooses the result and by when (A.2.3). For a guarantee across the whole range, can the provider meet the proposed terms alongside the commitments already in force? Use A.2.2:3. When preparation precedes the choice, use C.39:4.3.4 to find which options can stay open together. A calculation can settle that question under stated assumptions. For a claim about actual capacity (E), establish how those assumptions apply to this provider at the relevant time. To tell what the provider undertook (D), find the terms in force. To tell whether it kept the promise, use F.12:4. A target or a forecast of success can leave all three questions open.

##### A.6.C:4.3.1 - Could everyone keep their promises and still leave the recipient unable to decide?

Work back from the result the recipient needs and the time by which they need it. Which parties can still choose how to meet their terms? Hold those terms fixed and vary what the parties actually do. Try to construct a case in which all of them fulfil their duties and the recipient still lacks the result. Include only combinations that can occur. If the terms require coordination, find who arranges it and when. If the parties cannot fulfil all the terms together in a covered case, resolve that difficulty first (A.2.2 §3).

**Which options could we leave one supplier?** Suppose the recipient needs an exact answer in every covered case. The other parties keep their present options. Consider a finite list of reporting options. The recipient will know the agreed list. The supplier can choose any listed option in any covered case. Assume that adding an option leaves unchanged both what can happen under the others and what the recipient can tell about each performance. For each performance, consider all the evidence available to the recipient by the deadline, including information from other parties. Include the possibility of receiving no report if the terms allow it.

1. Try each option on its own. Could two performances give the recipient the same evidence yet require different answers? Include all the choices the other parties could make. Rule out an option if such a pair exists.
2. Compare the remaining options in pairs. Could the same evidence require different answers depending on which option the supplier chose? Mark each such pair as a conflict. The proposed terms can keep at most one member of each conflict. Where the recipient always learns the choice in time, that information itself distinguishes the options.
3. Start with the options that must remain. If step 1 rules one out or step 2 finds a conflict between two of them, change the arrangement or reconsider the requirement. Otherwise try the other surviving options in turn. Add an option if it conflicts with none already kept. Every option you skipped now conflicts with one you kept. You cannot add another surviving option to this list, though a different order can give a longer list. For use, obtain a nonempty list meeting the terms and a way for the recipient to derive the answer in time. If this list is too costly to use, keep the required options and try a smaller list or other compatible choices. Failure on one list leaves the others open.

**Why pairs suffice here.** If the same evidence permits two answers, take a performance requiring each. They use either the same option or two different ones. If neither test finds such a pair over the retained options, by proof or a feasible complete check, the evidence available in each case determines a single answer (C.29.1 §4.4). For a decision with several acceptable actions, test for one action that works across the entire group of cases still possible. Each pair could share an action while the whole group shares none (A.3.3.CC §4.3.1). When several suppliers change their offers, check the combinations again (A.6 §4.7.1 and C.39 §4.3.4).

**Example of preserving a supplier's choice.** In A.6 §5.4 the reviewer needs both test results. Suppose one supplier undertakes to send the first answer. The other can meet its undertaking by sending the second answer or by saying “yes” if the answers agree and “no” if they differ. The second supplier sees both results. The reviewer knows these terms, all four outcomes are possible and both reports arrive in time. Nothing else tells the reviewer which meaning the second supplier chose.

If the first answer is yes, the second message gives the second answer under either rule. If the first is no, the same message calls for opposite readings. Either rule would work if agreed in advance. To keep both, the parties could require the second supplier to identify the rule by the review deadline whenever the first answer is no. The supplier can tell when to include that information because it sees both results.

**Return to the undertaking.** The calculation shows where the parties could change the arrangement. Find who can revise the terms or restrict which versions may run together. Before relying on a new condition, establish what took effect (§4.1). To explain a particular outcome, check what was actually sent, what arrived before the decision and which interpretation the recipient used.

#### A.6.C:4.4 — MVPK faces are not second contracts

The atomic claims for one boundary use have one canonical source; use the A.6.B Claim Register when §4.5 calls for it. Publication faces present those claims for a bounded reader and use under E.17:

* Faces may **select, summarize, and render** claims for audiences. A selected episteme's `U.View` membership separately requires E.17.0 conformance to a viewpoint.
* Faces must not add a new boundary claim; they project the existing classified claims.
* Any face-level decision-relevant or normative-looking statement **SHOULD** cite the underlying claim ID(s) or canonical location(s). A new boundary claim **MUST** be added to its canonical source before publication on a face. Informative commentary may explain source claims without adding boundary semantics.

**Keyword rule (faces).**
Each face sentence containing a BCP-14 keyword MUST cite its existing classified claim ID or canonical location and direct object. A norm or right cites D, an entry condition A, and a gate decision, exercise or finding E. Use A.6.B §4.5 for permission wording.

A face-level keyword creates no object or quadrant. If the boundary claim is not traceable, put it in its canonical source before publishing it on the face; informative commentary is limited to explanation that adds no boundary semantics.
To avoid keyword-evasion, equivalent deontic phrasings (e.g., “is required to…”, “is prohibited from…”) SHOULD follow the same claim-reference discipline even when no BCP-14 keyword is present.

You may adapt the wording for the audience. The projection **MUST NOT** change the deontic or semantic claim. Check that it preserves who chooses among the ways of fulfilling a duty and what would count as fulfilment (A.6.B §4.4). Quote the source verbatim when exactness is critical or disputed.

#### A.6.C:4.5 — A.6.B Claim Register additions (recommended)

When stable reuse, decision, audit, dispute, or cross-face projection needs a record, use the **A.6.B Claim Register** (IDs, statements, quadrant, and canonical location). A one-off local repair ends with the repaired atomic prose. When the register is needed, add only the current A.6.C fields below without creating another record or ontology kind:

* `bundleId` (optional local ID grouping atomic claims discussed together)
* `questionRef` (optional pointer `Q1`, `Q2`, `Q3`, or `Q4` to the four questions above; it selects no kind, subject predicate, or quadrant)
* `directObjectDesignation`: use `U.RelationRef` constrained to the relation family for a relation occurrence, the applicable `U.EpistemeRef` for a whole episteme, or the admitted reference kind for another independently identified entity.

     When one claim inside an episteme is the direct object, use `C.2.1 ClaimAddress`: episteme-edition reference plus intrinsic claim identity declared by that edition's ClaimGraph.

     The entity-reference branches designate independently identified objects; the claim branch designates content inside the named edition. Neither carries the designated content.
* `directObjectPatternLocator` (the pattern-description locator for the ClaimGraph that defines or constrains that direct object; it asserts no ownership relation)
* `faceRefs` (optional mapping from `PlainView`, `TechCard`, `InteropCard`, or `AssuranceLane` to where this same claim is rendered)

Each row uses the A.6.B fields for one statement, claim ID, quadrant, and canonical location. Do not create a second boundary-language record or a `Permission`, `Utterance`, `WorkEvidence`, or result-or-evidence umbrella kind.

### A.6.C:5 — Archetypal Grounding

#### A.6.C:5.1 — What does the undertaking establish?

When boundary contract-language leaves a consequential ambiguity, recover the claim and referent, then answer only the live questions below. Keep ordinary metonymy when its participant and relation are clear. When attributing a dated act, establish who performed it at the scale claimed. A supported outcome may already settle a question about fulfilment. For an individual duty, identify its bearer and what put it in force. Investigate the bearer’s ability, access and available help when the question concerns fulfilment or the governing rule makes them a condition.

1. **What was promised?** State the promise-content claim if one exists.
2. **What was said, published, or instituted?** Identify only the asserted speech act, description/publication objects and institutional effects, under the conditions in §4.1.
3. **What governance or permission-looking claim exists?** State either a generic D prescription with its normative source and applicability, an individual D claim about an obtaining commitment with its actual bearer and institution basis, or the selected `A6-AW-*` claim in its own quadrant. State responsibility separately under its admitted domain predicate or return its missing governor.
4. **What happened, what followed, and what supports reliance?** State dated Work, each current result/change/delivery/acceptance claim, and each current evidence-use or reliance claim separately; omit absent claims.

When acceptance or the work still due depends on how undertakings, conditions or acts fit together, use §4.1 to establish the required connection. This includes one order with several required acts. Identify what was accepted and what remains open or due.

When those answers need stable reuse, decision, audit, dispute, or cross-face projection, write them in the one A.6.B Claim Register: one atomic statement, direct object, subject assertion, non-semantic pattern locator, and quadrant per row. Otherwise stop with the repaired atomic prose. Faces cite reused claim IDs or canonical locations; they do not create another bundle record.

#### A.6.C:5.2 — Promises, responsibility and performance in a system

**(A) Software API boundary**

*Draft wording:*
“The Payments API guarantees idempotency. Clients must provide `Idempotency-Key`. We log all requests. Availability is 99.9%.”

**Source clauses and additional illustrative premises:**

Preserve “We log all requests”; the draft supplies no particular logging Work or observation basis. “Availability is 99.9%” does not say whether 99.9% is a target, a promised bound, or an observed value; that meaning remains unresolved.

For the extended case below, assume the `PaymentsAPI` description/publication, definitions of idempotency and key uniqueness, a gate policy with an additional key-validity condition, and a generic provider-side idempotency prescription. These are additional case premises, not atoms recovered from the draft. The source's client requirement remains to provide `Idempotency-Key`.

* **Description/publication:** signature or mechanism publication for `PaymentsAPI` (MVPK faces: TechCard, InteropCard).
* **L:** define idempotency and the uniqueness semantics of `Idempotency-Key`.
  (“Idempotent” is a semantic property, not a duty.)
* **A:** admissibility predicate: request is admissible iff `Idempotency-Key` is present and valid.
  (Gate belongs to mechanism.)
* **D:** the API policy generically requires covered clients to provide `Idempotency-Key`. In this extended case it also states a provider-side idempotency prescription. No individual commitment follows from those clauses alone. If the case claims that `ClientIntegrator-A` or `ProviderSystem-A` bears one of those duties, cite that bearer's separately instituted A.2.8 commitment.
  (Responsibility, if claimed, needs its own direct relation.)
* **E — additional hypothetical evaluation:** suppose admitted system `PaymentsAvailabilityEvaluator-A` performed `AvailabilityEvaluation-Payments-T1 : U.Work` over the Payments API request population and window `T` using the availability metric stipulated for this evaluation.

     A.6.1 application `PaymentsAvailabilityApplication-T1` has result binding `availabilityResult -> AvailabilityResult-Payments-T1`; that C.2.1 result episteme states `observedAvailability=99.9%` for `T`.

     When the SLA decision relies on this result, an A.10 path links it to the request-log and measurement carriers used. This hypothetical observation does not select the meaning of the draft's unlabeled 99.9%.

**(B) Hardware interface boundary**

*Draft wording:*
“The connector guarantees safe operation. Devices must not exceed 20V. Negotiation must succeed before power is applied.”

**Source requirements and additional illustrative premises:**

The draft leaves open whether “Devices must not exceed 20V” is a device-behavior constraint or an obligation on a bearer covered by the governing rule, and it does not identify the safe-operation predicate. Preserve the 20V upper bound and the requirement that negotiation succeed before power is applied. The additional gate and test below do not resolve the bearer or safety choices.

* **Description/publication — additional case premise:** assume a published interface spec supplying the pinout, electrical ranges, handshake procedure, and the test declaration used below.
* **L:** electrical invariants and allowable ranges are definitions and invariants (truth-conditional).
* **A — additional gate premise:** suppose the interface specification makes power delivery admissible only after the handshake state reaches an agreed mode.
* **Requirement awaiting classification:** retain “Devices must not exceed 20V”; recover its constraint or duty-bearer reading before assigning it to L or D. The negotiation-before-power requirement remains distinct from the additional gate predicate.
* **E — additional hypothetical test:** suppose admitted system `HardwareTestSystem-A` performed `ConnectorSafetyEvaluation-T1 : U.Work` over `Connector-C1` under the declared method, load, and temperature window.

     A.6.1 application `ConnectorSafetyApplication-T1` has result binding `safetyResult -> ConnectorSafetyResult-T1`; that C.2.1 result episteme states `maximumObservedVoltage=19.8V`, `handshakeState=agreed-before-power`, and `ConnectorSafetyCriterion-v3=satisfied` for those conditions.

     When relied on, an A.10 path links this result to `TestReport-C1-T1`, `VoltageTrace-C1-T1`, and `NegotiationLog-C1-T1` carriers.

     In this hypothetical test, 19.8V is below the retained 20V upper bound. The separately given criterion result does not by itself settle the draft's unspecified safe-operation claim.

**(B-PER) Compact permission replay (only when the permission branch is live)**

*Situation:* “`ReleaseAuthoritySystem`, acting as release grantor under assignment `ReleaseGrantor-A`, approved `DeploymentAgent-A`, acting under assignment `Operator-A`, to deploy `Release-4711` after preflight.”

**Unpack + classify:**

* **Promise content (optional):** `SVC-RELEASE-4711` states which release artifact eligible consumers are promised.
* **Speech-act Work:** `ReleaseGrantorAssignment` is a declared `U.SystemRoleAssignment` species. Occurrence `ReleaseGrantor-A` has admitted System `ReleaseAuthoritySystem` as holder and the local release-grantor kind as assigned-kind value. That System performs dated `Approve` occurrence `SA-4711` under the assignment.

     The assignment supplies only the holder and assigned-kind facts used by the policy. Any authority required by `ReleaseGrantPolicy` must obtain independently.

     Suppose `ReleaseGrantPolicy` recognizes this act and every required condition in A.2.8.PER §4.4 holds. `SA-4711` then institutes `PER-4711`. Here the grant covers deployment only after a successful preflight for the same release.
* **D — current grant (`A6-AW-NORM-GRANT`):** `ReleaseOperatorAssignment` is another declared species. Occurrence `Operator-A` has admitted System `DeploymentAgent-A` as holder and covers this window. The grant's beneficiary participant cites that occurrence, and its permitted-action participant is `U.EpistemeRef(Deploy-Release-4711)`.

     This Claim Register row uses `U.RelationRef(PER-4711)`, constrained to `GrantedPermissionRelation@Context`, as its `directObjectDesignation`. `SA-4711`, the two assignments, policy, context, scope, and window remain grounds or qualifiers.

     Cite the granting act, occurrence and policy. For a current right, check that `PER-4711` still obtains under A.2.8.PER.
* **E — weak evaluation alternative (`A6-AW-WEAK`):** if the basis establishes only current absence of prohibition in a sufficiently complete frame, record `NonProhibitionFinding@Context`; do not promote it to a strong grant or place it in D.
* **A — independent entry predicate (`A6-AW-GATE`):** “deployment is admissible iff `PER-4711` currently obtains and the applicable preflight has already passed” is an `A-*` predicate. It may consume the grant as one condition but is neither the grant nor proof of gate passage. For an actual gate decision add a separate E claim under A.6.B §4.5. Include the profile’s treatment of missing check results.
* **E — actual Work and exercise (`A6-AW-EXERCISE`):** In this example the execution record identifies `DeploymentAgent-A` as the System that deployed `Release-4711` in `DeployRun-4711`. Establish the performer’s A.13 core with `Operator-A` as its assignment of species `ReleaseOperatorAssignment`. A.15.1 independently admits the dated Work `DeployRun-4711`. The release order assigns this deployment to the holder of `Operator-A`. The execution record ties the run to that order within the assignment’s scope. These facts support attribution under F.6, including holder equality and coverage.

     For past exercise establish that `PER-4711` remained in force throughout the run. Verify that the preflight passed for this release before the run and that the Work matched the action within the grant’s scope and window. A later green status alone leaves the order unknown. Only then may `PermissionExerciseRelation@Context` bind `WorkRef(DeployRun-4711)` to `U.RelationRef(PER-4711)`, constrained to `GrantedPermissionRelation@Context`. The assignment contributes the beneficiary and attribution facts consumed here.

     Missing or failed F.6 alone leaves independently admitted Work intact but blocks this attribution-dependent exercise branch. If the same finding questions a premise consumed by A.13 or A.15.1 admission, recheck that premise and its dependent claims. Planned work, the approval wording, and preflight alone are not exercise.
* **E — optional result or delivery:** if `DeployRun-4711` returns `ReleaseArtifact-4711`, cite the A.6.1 result binding or an already governed subject-specific `WorkResultRelation`; if that artifact is transferred, cite the independently obtaining delivery/transfer relation defined by its subject pattern.
* **E — evidence (optional):** an A.10 path may link the grant, Work, exercise, result, or delivery claim to its current carriers for one bounded reliance use.

#### A.6.C:5.3 — What a published account of an undertaking can establish

**(C) Multiparty protocol boundary (behavioural and session-type motif)**

*Draft wording:*
“The protocol guarantees progress. Participants must follow the sequence.”

**Source clauses and additional illustrative premises:**

The progress guarantee needs its semantic or operational meaning. For the illustrative case below, assume the published protocol description and the trace-admissibility criteria; the named trace evaluation is an additional hypothetical case.

* **Description/publication:** protocol description (could be a type spec or protocol spec plus explanatory views).
* **L — when the guarantee is semantic:** the progress property is a law over the protocol model (truth-conditional, within the theory).
* **A — additional entry-condition premise:** suppose a session-entry mechanism uses the declared trace criteria to determine whether an interaction may enter the session. Its entry predicate is A; the trace-validity definition remains L and an actual conformance verdict is E.
* **D:** the protocol description generically requires covered participants to follow the stated sequence. It asserts no individual commitment occurrence.
* **E — additional hypothetical trace evaluation, not inferred from the progress guarantee:** suppose admitted system `ProtocolConformanceEvaluator-A` performed `ProtocolConformanceRun-T1 : U.Work` over bounded interaction `Trace-42`.

     A.6.1 application `ProtocolConformanceApplication-T1` has result binding `conformanceResult -> ProtocolConformanceResult-T1`; that C.2.1 result episteme states `conformanceVerdict=pass` and `observedTerminalState=completed` under `ProtocolConformanceCriterion-v5`.

     For a disputed interaction, an A.10 path links this result to `MessageTrace-42`, `ConformanceRunRecord-T1`, and `ProtocolAuditRecord-42` carriers.

**(D) Socio-technical “SLA + audit trail” boundary**

*Draft wording:*
“Provider shall respond within 4 hours for Severity‑1 incidents. Only Severity‑1 is covered. Evidence is provided by ticket logs.”

**Unpack + classify:**

* **Promise content (service promise clause, when present):** a responsiveness promise for a defined incident class and window is separate from the SLA's generic prescription.
* **Description/publication:** SLA publication (and its views for different audiences).
* **Scope from the source:** the promise covers only Severity-1 incidents. This coverage restriction becomes an A claim only when a separately defined admission rule uses it as an entry or continuation condition for a named action or application.
* **D:** the SLA clause generically requires the covered Provider to respond within 4 hours for Severity-1 incidents; only Severity-1 is covered. Claim that actual provider `ProviderSystem-A` bears the four-hour duty only after the SLA's individualizing rule and required actual basis establish one A.2.8 commitment; otherwise keep the clause generic.
* **Evidence source clause:** the draft names ticket logs as evidence; it supplies no measured response interval.
* **E — additional hypothetical response evaluation:** suppose admitted system `SLAEvaluator-A` performed `ResponseEvaluation-Ticket-17 : U.Work` over Severity-1 ticket `Ticket-17` under the declared clock and measurement method.

     A.6.1 application `ResponseMeasurementApplication-Ticket-17` has result binding `responseIntervalResult -> ResponseIntervalResult-Ticket-17`; that C.2.1 result episteme states `observedResponseInterval=3h42m` and `withinFourHourTarget=true`.

     When the SLA decision relies on this result, an A.10 path links it to ticket, response-timestamp, clock-source, and severity-classification carriers. The four-hour requirement is from the source; `3h42m` is the additional hypothetical observation.

**From this ticket to the covered incidents.** Which event starts the four hours? Could a covered incident have gone unrecorded or generated several tickets? Start with the incidents the terms cover, match each to any responses and apply the agreed treatment of missing evidence (F.12 §6.1). If an automatic acknowledgement preceded a diagnosis, establish which response the terms require and which system supplied it.

**Who improved the check?** Suppose a second evaluation catches a missed incident. What did the evaluator identify on the first attempt? Which hints or corrections had reached the evaluator by each attempt? Find who first identified the omission, what the evaluator added and whose correction went into use (F.12 §6.1).

### A.6.C:6 — Bias-Annotation

* **Gov bias:** prefers explicit accountability and adjudication hooks; increases clarity but adds authoring overhead.
* **Arch bias:** optimises evolvability by preventing hidden coupling across stack layers.
* **Ontological and Epistemic bias:** enforces EntityOfConcern, Description episteme, and carrier separation; requires compatible participants for literal agency claims without rejecting recoverable interface metonymy.
* **Prag bias:** accepts that “contract” is common vocabulary; offers a disciplined rewrite rather than prohibition.
* **Did bias:** aims to be teachable via repeated unpacking examples across boundary types.

### A.6.C:7 — Conformance Checklist

A boundary description conforms to A.6.C iff it satisfies all items below:

1. **CC‑A.6.C‑1 (Four questions, atomic answers).**
   When contract-like wording leaves a consequential ambiguity, the text **SHALL** answer only the applicable four-question branches with atomic claims. Each asserted object and its subject predicate **SHALL** remain separately recoverable. Classify each claim through A.6.B and identify the defining pattern when its rules govern that claim. Where a conclusion about an order depends on several undertakings or acts, the account states which connection the governing terms require and the grounds for applying it, or identifies the connection that remains open.

2. **CC‑A.6.C‑2 (No agency to epistemes).**
   When attributing a dated act, the text **MUST** establish the performer at the scale claimed. A question about whether an eligible act occurred can be settled while the individual actor remains unknown. Establish the designated actor when the governing rule or commission requires one. For an individual commitment it **MUST** identify the actual bearer and the basis that puts the commitment in force. An API label, description, publication carrier, kind or assignment alone establishes neither participation nor the undertaking. Ordinary metonymy may remain when its participant and relation are locally recoverable.

   A generic prescription **SHALL** name its normative source and applicable content without inventing an individual bearer.

   An individual duty or commitment **SHALL** name its actual bearer and separately obtaining `U.Commitment`; an assignment may appear only as an instituting rule's applicability ground.

3. **CC‑A.6.C‑3 (Classify contract-language statements via A.6.B).**
   When contract-language leaves a consequential ambiguity, its unpacked statements **SHALL** be atomic L/A/D/E claims. In that unpacking, permission-looking wording **SHALL** select one `A6-AW-*` row in A.6.B §4.5; A.2.8.PER membership alone **MUST NOT** set the quadrant.

4. **CC‑A.6.C‑4 (Promise content ≠ Work discipline).**
   A statement about one dated Work **SHALL** name the A.15.1 occurrence. A result, production, change, delivery/transfer, evidence or acceptance statement **SHALL** use its own direct object and shall not be inferred merely from Work. Promise-content language remains about `U.PromiseContent`.
   When *service* or access-like wording occurs in a relied-on boundary claim, recommendation, decision, gate, assurance, publication, or reuse and hides the concrete subject, participant, predicate, kind, permission, Work occurrence, or next subject question, the text **SHALL** recover that hidden choice through E.10 **L-SERV** and **A.6.P:4.11a**, then state the assertion under the recovered predicate with its pattern locator. Quoted, historical, illustrative, and harmless ordinary wording remains outside this recovery rule; an actual `U.PromiseContent` referent still uses the head phrase **promise content**, not bare *service*.

5. **CC‑A.6.C‑5 (Evidence hook for operational guarantees).**
   When a “guarantee” expresses an operational claim, the text **SHALL** state the **E** claim’s predicate, object, relevant scope or window, and what establishes it or remains missing. Name Work, evaluation or observation when the claim depends on it. If required grounds are missing, retain the claim as unresolved; report a negative result only when the grounds establish it.

   For evidence use, the text **SHALL** keep the grounds required by receiving reliance recoverable under §4.1, question 4; use A.10 when a replayable account is needed and identify carriers or observation conditions when they affect the claim or use.

6. **CC‑A.6.C‑6 (No second contracts via faces).**
   MVPK faces **MUST NOT** add new boundary claims; they publish only the existing canonical L/A/D/E claims under E.17. Informative commentary may explain those claims without adding boundary semantics. An asserted `U.View` separately requires E.17.0 conformance.

7. **CC‑A.6.C‑7 (RFC‑keyword discipline inside faces).**
   Each MVPK face sentence containing a BCP-14 keyword **MUST** cite its classified claim ID or canonical location, direct object, and selected `A6-AW-*` row when permission-looking. A norm or grant claim cites D. A projection of an entry condition cites its A claim. A projection of an actual gate decision, exercise or evaluated finding cites its E claim.

8. **CC‑A.6.C‑8 (Obtaining is not representation).**
   A `Publish` or `Approve` utterance, a document, carrier, or record does not by itself institute or prove a `U.Commitment` or `GrantedPermissionRelation@Context`. The obtaining predicate and cited context policy decide whether the relation obtains.

   A Claim Register row may assert or support reliance on it only when the row names the occurrence, predicate, `SubjectPatternLocator`, participants, scope/window, and current evidence required by that use.

   For a commitment or grant, cite every instituting contribution required by the applicable policy. For a direct entitlement, cite the governing rule and qualifying facts (§4.1). The row alone creates no right or duty.

   When the grant occurrence is the row's direct object, `directObjectDesignation` **SHALL** be a `U.RelationRef` constrained to `GrantedPermissionRelation@Context`; an entity reference, `ClaimAddress`, display label, or arbitrary identifier cannot fill that branch.

### A.6.C:8 — Common Anti-Patterns and How to Avoid Them

| Anti-pattern                                        | Why it fails                                                   | Repair                                                                                      |
| --------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| **Literal commitment assigned to a description** | An interface label does not select a description or an actual bearer; a carrier bears a publication form and is not thereby a description episteme. | Recover the claim and referent. Keep a semantic guarantee or clear policy metonymy. For a literal commitment, name its actual bearer, the applicable policy and the facts establishing the `U.Commitment`. Retain any assignment on which the governing rule relies. Distinguish description, represented interface/access object, form and carrier only when the claim needs them. |
| **Guarantee-without-substrate** | The word hides whether the claim is semantic, deontic, an entry condition, or an operational claim such as an actual gate result or an observed or evaluated result | Classify semantic law as L, a generic prescription or claim about an individual commitment or current grant as D, an admission predicate as A, and an actual occurrence, condition or result as E; examples include an A.21 `GateDecisionResult` and other observed or evaluated results. Use `A6-AW-*` for permission-looking wording. |
| **SLA smuggled into laws** | A performance target can survive even when nobody has undertaken to meet it. | Preserve a goal as such. For a requirement identify the rule or actual commitment. Use L for metric meaning, A for admissibility and E for measured performance with A.10 support as needed. |
| **Gate written as obligation** | Confuses admissibility predicates with deontic claims | Write the predicate as A; write a generic prescription or separately instituted individual duty as a D→A reference. |
| **Work-result-evidence bundle** | “The delivered work and its log prove acceptance” makes one phrase carry occurrence, result, transfer, evidence, and verdict | Apply §4.1 to what the agreement makes sufficient for delivery or acceptance. A deposit can count as acceptance on the agreed conditions. Identify the particular Work and performer when performance itself is required or claimed. Use the applicable `A.15.1:4.6` route for each further claim. Use A.2.4 for first evidence-use classification or the direct rule for a further support claim. Use A.10 when provenance, currentness or bounded reliance must remain replayable, retaining the grounds required by that use. Omit absent claims. |
| **Face-level paraphrase drift** | A face silently changes a claim's object, quadrant or conditions for fulfilment | Use meaning-preserving face prose and cite the canonical claim ID or location, direct object, and selected `A6-AW-*` row when applicable. Add a new boundary claim to its canonical source before publishing it on a face. Use verbatim text when exactness is critical or disputed. |
| **Cross-scale contract collapse** | Commitments, grants, and conflict findings at different scales are treated as one D claim | Keep commitments and current grants as separate D claims; classify the permission conflict finding as E through `A6-AW-CONFLICT`; use mediation only under its subject pattern |
| **Mandatory four-question record** | Every clear use of contract wording creates rows for all four questions | Use the questions needed to resolve the ambiguity or decide what linked undertakings settle. A wording repair can end in the repaired prose. A decision can rest on one sufficient source. |

### A.6.C:9 — Consequences

**Benefits**

* Category mistakes become systematically repairable.
* Generic prescriptions remain usable without invented occurrences, while individual commitments remain distinguishable and adjudicable through their actual bearer, rule, instituting basis, scope, validity, and any evidence needed for reliance.
* Boundaries remain evolvable: laws, gates, governance, and evidence can evolve with controlled coupling.

**Trade-offs and mitigations**

* Unpacking and connecting claims takes time. Stop when the wording is clear for its use or the available facts settle the receiving decision. Keep a Claim Register entry when stable reuse, decision, audit, dispute or cross-face projection calls for it.
* Some stakeholders prefer “one sentence contract”; mitigated by MVPK faces that present curated projections while keeping the underlying claim set coherent.

### A.6.C:10 — Rationale

FPF already distinguishes signatures, mechanisms, dated Work, separately identified results or consequences, and evidence use. When contract-language collapses them, the author asks what happened, what separate result or delivery is claimed, and what evidence supports the reliance use.

F.18 may supply durable names for recovered terms, but it does not provide the ontology. A.6.C keeps promise content, speech act, commitment or grant, dated Work, application/result binding, production, change, delivery/transfer, evidence, and acceptance distinct and independently optional. This keeps contract language classifiable under A.6.B without turning A.15.1 into a semantic source of result or delivery.

### A.6.C:11 — Source contributions

The following sources contribute distinct disciplines to boundary interpretation.

* Dietz and Mulder distinguish production from the acts that request, promise, declare and accept a product. They connect several transactions for one order through the results each requires. In FPF, the terms governing a particular order determine what counts as its acceptance. [Enterprise Ontology, second edition, ch. 8, §§8.2.5–8.2.7](https://doi.org/10.1007/978-3-031-53361-7_8)

* [Íncer Romeo et al., *Quotient for Assume-Guarantee Contracts*, §3.1](https://eskang.github.io/assets/papers/memocode18.pdf) derive a specification for a missing component given a specification of the whole and of the part already supplied. In [*Pacti*, Algorithm 2](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/198157/3704736.pdf?isAllowed=y&sequence=1#page=10), Incer et al. compute a refinement for input/output contracts. Section 4.3.1 takes the question of what one supplier can leave open and tests a finite set of reporting options against what the recipient can distinguish. The proof uses C.29.1 §4.4. Establishing a supplier's duty still requires the terms and acts in §4.1.

* **BCP 14 (RFC 2119 and RFC 8174)** supplies the interpretation of capitalized requirement keywords. A.6.B separately classifies the claim; the visible keyword alone does not establish its object or whether an individual relation obtains.
* **Behavioural and session types** describe typed interactions, including safety and progress properties. These support the distinction between model properties, admission conditions, implementer obligations and actual trace results.
* **Algebraic effects, handlers and effect systems** distinguish declared operations from their handling. This is a useful analogy for declaration versus actual application; a result, production, delivery, evidence use or acceptance requires its own relation.
* **ISO/IEC/IEEE 42010:2022 viewpoint discipline** supplies conventions for descriptions under viewpoints. E.17.0 tests a selected episteme's `U.View` conformance, while A.6.3 governs any separately claimed construction. A.6.C keeps the boundary claims traceable across ordinary E.17 publication faces.

### A.6.C:12 — Relations

* **Uses and is used by**

  * Uses **A.6.B** for L/A/D/E claim classification, atomicity, and cross-quadrant reference discipline.
  * Used by **A.6** cluster conformance (“contract unpacking”) as the detailed, reusable form of that discipline.
  * Complements **A.6.S** (signature engineering): contract unpacking is a common constructor step when turning prose boundaries into publishable signatures.
  * Coordinates with **A.6.P** families: when “contract or guarantee” wording in a boundary use still leaves a consequential ambiguity after RPR, apply A.6.C to that ambiguity. (A.6.C is **not** a specialization of A.6.P; A.6.P is relation‑precision, A.6.C is boundary‑contract disambiguation.)

* **Coordinates with**

  * **A.7** (EntityOfConcern, Description episteme, and carrier) for correct placement of evidence claims.
  * **A.15.1** for the dated Work occurrence and its §4.6 dispatch to application/result, production, change, evaluation, evidence, delivery/transfer, and acceptance patterns.
  * **F.12** (service acceptance) for structuring how promise-level commitments connect to evidence and acceptance windows.
  * **E.17** MVPK “no new semantics” rule to prevent publication faces from becoming new contracts.
  * **A.2.8.PER** for the permission-side direct objects; A.6 `A6-AW-*` and A.6.B classify each atomic claim without treating pattern selection as its quadrant.

### A.6.C:End
