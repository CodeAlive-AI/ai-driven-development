## A.6.C — Contract Unpacking for Boundaries

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative (unless marked informative)
> **Placement:** Part A → **A.6 Signature Stack & Boundary Discipline**
> **Builds on:** A.6 (stack + classification intent), **A.6.B** (L/A/D/E), **A.6.P:4.11a** (service/access subject-pattern recovery), **A.7** (EntityOfConcern, Description episteme, and carrier separation), **A.2.3** (`U.PromiseContent`), **A.2.8** (`U.Commitment`), **A.2.8.PER** (strong/weak permission, exercise, and conflict), **A.2.9** (`U.SpeechAct`), **A.15.1** (`U.Work`), **A.10** and **B.3** (evidence and assurance use), E.10 (`L-SERV` and `LEX-BUNDLE`), E.17 (MVPK “no new semantics” faces), F.12 (service acceptance and evidence discipline)
> **Naming boundary:** **F.18** may provide durable names for recovered terms when naming is current; it does not define or constrain the promise-content, speech-act, commitment, permission, work, evidence, or boundary ontology.
> **Vocabulary boundary:** “Contract”, “SLA” and “guarantee” are Plain-level source cues. The four questions unpack their meaning without defining a new `Contract` kind.
> **Purpose (one line):** Resolve the meaning of boundary contract language and decide what the governing terms and acts of the participants settle. For a proposed guarantee, work out what the parties must agree to secure the result (§4.3.1). Use the A.6.B Claim Register when the receiving use needs a record under §4.5.

**Use this when.** Use `A.6.C` when words such as *contract*, *promise*, *guarantee*, *SLA*, or *interface agreement* leave a consequential ambiguity about what was promised, instituted, governed, performed, produced, delivered, accepted, or evidenced. Also use it when several clear statements and acts have to be connected to decide whether an order is complete or who still owes work. When a recipient needs a result by a deadline, §4.3.1 helps test whether every way of meeting the terms will suffice and to derive what to ask of a missing supplier.

**First useful move.** For a wording problem, rewrite the relevant assertion to identify its subject, predicate, operands and governing source. Keep the participants, values and conditions on which the assertion depends. To interpret an order or an existing agreement, recover what the recipient needs to establish or decide. Use the governing rule to find which terms took effect and what triggered any duties. Compare any requests and replies with those terms, including later changes (§4.1). For a proposed guarantee start with the result needed and any applicable deadline (§4.3.1). Use the corresponding questions in §4.1.

**What changes in practice.** A reader can identify the source and subject of each claim under `A.6.B`, decide what remains due under the terms in force and find choices that could defeat a proposed guarantee. Familiar contract language can remain in Plain prose.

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
* redefine the core meanings of `U.PromiseContent`, `U.Work`, `U.SpeechAct`, `U.Commitment`, or the `A.2.8.PER` results. It uses those meanings to interpret claims, establish what remains due and test proposed terms.
* redefine quadrant semantics (`L/A/D/E`) or cross‑quadrant reference rules; those are defined normatively in A.6.B.

### A.6.C:2 — Problem

How can an author write (or repair) contract-language so that:

1. **Act and commitment claims name compatible participants**, without mistaking an interface description for the actual interface or its bearer,
2. **Governance claims** are distinguishable from permission-looking gate, exercise, evaluation, conflict, and source claims by the job of each atomic statement rather than by A.2.8.PER membership,
3. **Operational “guarantees”** become adjudicable by recovering the claim, the facts its predicate requires, and the grounds for any receiving reliance; the answer may be a supported result or an unresolved claim with its missing basis,
4. **Several undertakings and acts** can be used together to establish what remains due and whether the terms let the recipient obtain the intended result, and
5. **Multi-view publication** (MVPK faces) preserves the same claims without introducing a parallel contract or another canonical claim set by paraphrase drift?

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

When unpacking contract-like wording or deciding what the terms and acts together establish, ask the questions that bear on that use. A question may yield zero, one, or several atomic claims. Add corresponding rows only when stable reuse, decision, audit, dispute, or cross-face projection needs the Claim Register; the question itself is not a bundle part or direct-object kind. Keep ordinary shorthand when its participant and relation are clear. If a decision about fulfilment turns on the means available to the bearer, establish access, ability and available help. Do the same if the governing rule makes them a condition of the undertaking. [When does a reply settle an order?](04-a-6-c-contract-unpacking-for-boundaries.md#a6c51--what-does-the-undertaking-establish)

1. **What was promised?**

   * The promised value or effect (the promise *content*) in the intended scope.
   * In FPF terms (A.2.3), **`U.PromiseContent` is promise content**, distinct from an execution event or an obtaining individual commitment.
   * **Prose head rule (normative).** When referring to `U.PromiseContent` in normative prose, authors SHALL use the head phrase **promise content** (or **service offering clause** or **service promise clause**) and SHALL NOT rely on the bare head noun *service*. If the surrounding text also talks about endpoints, systems, and operations, apply **A.6.P:4.11a** only when the current relied-on use hides which concrete subject or relation is meant. Mere proximity to those words creates no additional claim or recovery duty.
   * **Recommendation:** when commitments, gates, evidence, or MVPK faces need stable citation of the promise content, give it a stable local ID to prevent paraphrase drift.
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
   * Establish a claim of responsibility under the rule that assigns it. An assignment or a duty alone need not supply that rule. If the basis is missing, leave the responsibility claim open.
4. **What happened, what followed, and what supports reliance?**

   * **Work:** For one dated `W : U.Work`, recover through A.13 the Systems credited at the scale claimed. Use A.15.1 to admit that occurrence from the performance, enacted Method, extent and containing System. Evidence of timely delivery may settle the receiving question while the individual who made it remains unknown.

     Add an A.2.1 assignment reference and F.6 only when this account or a receiving use expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 identifies neither the assignment nor the performer.

     Missing or failed F.6 alone leaves independently admitted Work intact. If the same finding questions a premise consumed by A.13 or A.15.1 admission, recheck that premise and its dependent claims.
   * **Result or consequence:** for each result asserted or needed, use its own `A.15.1:4.6` ground. Look for an A.6.1 application/result binding or independently obtaining `WorkResultRelation`, A.15.PROD production branch, A.3.4 change, evaluation result, subject-specific delivery/transfer relation, or acceptance relation. Distinguish a missing ground from an unasked question. When an operation may be resumed or repeated, [which result is owed after which attempt?](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change)
   * **Evidence:** for a current evidence-use claim, name the supporting episteme, target claim and conditions required by its direct rule; use A.2.4 for first-use classification. Make the grounds required by any receiving reliance recoverable. Use A.10 when source recovery, provenance, currentness or bounded reliance must remain replayable; identify carriers and observation conditions when they affect the claim or its use.

**Find out what has taken effect.** Identify what has to be established, for whom and as of when. If a decision depends on it, who must decide and by when? Identify the terms in force and the events, if any, that triggered particular duties. Establish when each change took effect and which work it covers. Where someone made a request, compare it with those terms. Did the provider undertake anything new in response? If the provider changes, [who still owes work on cases already open, and on which clock?](../05-part-a---kernel-architecture-cluster/16-a-2-8---u-commitment-individual-duties-to-act-or-refrain.md#a2843---occurrence-identity-and-continuity)

Trace the finding or decision back to what it depends on and when each contribution matters. For each contribution check the terms for any undertaking to supply it and identify who owes what to whom. Check whether the terms allow a different way of providing the same result. Establish which tasks are due even if they yield no usable result and who retains each choice under the terms and how long it must stay open. A contribution can enter the work, supply a condition for acceptance and be due under a separate undertaking. Establish each connection on its own grounds. For composition of the work use B.1.5.EW §4.2. For separate undertakings see §5.4.

**Which cases are we checking?** [Derive the covered occasions from the undertaking](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/18-f-12-evaluate-promise-fulfilment-from-work-evidence.md#f124---core-idea-didactic) before matching them to reports. One occurrence may give rise to several reports or leave none. Recover the event that starts each obligation and what would discharge it. When the undertaking calls for a timely opportunity to act, [trace what the recipient could still change](../09-part-c---kernel-extension-specifications/141-c-41-of---fit-a-checklist-to-its-occasion-of-use.md#c41of41---locate-an-occasion-that-can-change-the-work). Distinguish the information provided, the choice it enabled and the work that followed. See §§5.3–5.4.

**Was the promised result accepted?** Compare what was promised, what the provider actually produced and what the provider declared ready. What, if anything, did the authorised party accept, and on which terms? If the results differ, find out whether the parties agreed to a substitution and what became of the original obligation. When did delivery occur? When was notice given? When did the recipient learn of the result? Check each event the rule needs. One act can have several effects.

**When did acceptance take effect?** If the rule recognises tacit acceptance, identify whose conduct counts and what made it count here. If an event by itself has the prescribed effect, establish the event and the rule. That effect alone leaves assent open. Whose conduct would express assent, even tacitly, and on whose behalf would it count? For each way to accept that the terms recognise, find the last required event or elapsed period and anything that can prevent or reverse the effect. Distinguish a condition that postpones acceptance from a right that continues after it. Use an earlier decision only where the terms allow it and it covers the result, recipient and conditions at issue. If a fresh decision is required, establish that it was made. If acceptance confers a right, when can the recipient first exercise it and for how long? See §5.5.

**Which period does the right cover?** Identify the work or results to which it applies and the dates the terms use to include them. The period covered can start before the recipient can exercise a right. What, if anything, must they do first (§5.5)?

**What exactly could be withdrawn?** Identify the act the participant wants to undo, its performer and addressee. What can that participant do alone? Whose agreement is needed, and by when? Establish which effects stand while the matter is open and after a refusal. If withdrawal takes effect, find the earlier decision, if any, that becomes open again. Check what can now be accepted, rejected or requested anew. A change in what the parties owe need not undo work already done.

Follow the result into each undertaking that uses it. Which act starts the dependent work? What must wait for which result? Redo those checks under the resulting terms, retaining what has already been settled on independent grounds. Check separately whether anyone is now obliged to repeat or correct the work. See [§5.5](04-a-6-c-contract-unpacking-for-boundaries.md#a6c55---when-does-acceptance-take-effect).

When several contributions are required, match them by participant, authority, scope, edition and time. Use the rule for combining them to determine whose acts count, on whose behalf and for which parts. If the records concern different editions, establish the correspondence the rule requires. Within each possible history use only acts that occurred together in that history. Separate findings about the parts suffice only when they also establish every required connection (§5.6). For a class of orders, establish which rule and connections apply throughout the class and which facts each order must supply.

To construct possible histories, place the established events in the order the records require. Look for acts that can bring a term into effect, defeat it or undo its effects, including optional acts (§5.5). Where occurrence or timing is uncertain, compare the possible orders and times of these acts, including their absence where possible. Follow what could then happen, keeping the events consistent with one another and with the evidence. Apply the terms to each history that fits the evidence. Use the agreed treatment of missing or disputed records. Include histories of non-performance. If no history fits, resolve the conflict or use independent grounds that settle the decision. Otherwise, was there acceptance **by** the date in question? To say yes, find at least one way it took effect by then in **each** remaining history. To establish that it **still stands** on that date, find an acceptance still in force then in each history. Different routes may suffice in different histories. A negative conclusion on either question requires excluding every way it could hold in every remaining history. If the answers differ, find the fact that would distinguish them, where to obtain it and when the recipient needs it. Leave the conclusion open where the evidence does not settle it. Apply the same test to whether the order may be closed, and separately to who still owes what and which rights remain.

If you are deciding which terms to accept for future work, test what the recipient could obtain under all the choices those terms leave open (§4.3.1).

#### A.6.C:4.2 — Classification recipe into A.6.B (L/A/D/E)

After unpacking, classify each **atomic** statement using the Boundary Norm Square as defined normatively in **A.6.B** (quadrant semantics + form constraints + cross‑quadrant reference discipline). A.6.C does not redefine `L/A/D/E`; it applies them to contract-language as follows:

* **Promise content and conditions → classify by the claim.**
  * Put meanings, invariants, and metric definitions for what is promised in **L** (`L-*` in signature laws and definitions).
  * Recover the meaning of each qualifying condition. A definition or declared scope remains L; an admission predicate for a named action or application is A; a finding that a particular case meets the conditions is E. A duty concerning those conditions is a separate D claim. See §§5.2–5.3.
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
**Which words carry a requirement?** Check the drafting convention the parties adopted. When BCP 14 applies, give a listed keyword its special meaning only in capitals. Distinguish an absolute requirement from a recommendation and an option. A recommendation allows a justified departure after weighing the consequences. For an optional implementation feature, check interoperability both with and without it, apart from the feature itself. An option for the implementer is not necessarily a choice promised to a user. Ordinary prose can also impose a requirement. Recover its force from the governing text (§5.2).

Within the canonical L-, A-, D- or E-classified claim set, BCP-14 keywords are statement operators. Classify the claim through A.6.B: a generic prescription or an independently instituted duty, recommendation-as-duty or prohibition enters D. When `MAY`, `OPTIONAL` or authority-looking wording is ambiguous, use the `A6-AW-*` choices in A.6.B §4.5. If its object or meaning remains unresolved, retain it as bounded source wording with that uncertainty; marking it informative does not settle the claim.

#### A.6.C:4.3 — “Guarantee” disambiguation

When “guarantee” leaves a consequential ambiguity, use the applicable distinction below:

* **Semantic guarantee** → **L** for a definition, law or invariant.
* **Admission guarantee** → **A** for a condition of entry.
* **Governance guarantee** → **D** for a prescription or undertaking.
* **Operational claim** → **E** (an actual occurrence, condition or result under its subject predicate). Name Work, evaluation or observation when the claim depends on it. Retain an unresolved claim when required grounds are missing; report a negative result only when the grounds establish it. Qualify evidence support for the receiving use under §4.1, question 4.

If none fits, recover the remaining meaning before classifying it. Mark an aspiration as such only when that is what the source expresses; otherwise keep the unresolved wording and the missing meaning visible.

**What does a promise about running a protocol cover?** Identify who controls each branch, which effects may escape and which remaining work a handler may abandon or resume. Separate an obligation to start from one to finish. For a progress claim recover what has to happen eventually, under which assumptions on the other parties, delivery and scheduling. Is it enough that communication continues, or must a particular request be answered? A time bound requires a further argument. [Check the allowed runs](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change) before using a protocol property for an undertaking. A verdict on one run concerns that run. [See §5.3](04-a-6-c-contract-unpacking-for-boundaries.md#a6c53--what-a-published-account-of-an-undertaking-can-establish).

**“Can we guarantee it?”** Before making an undertaking, the speaker may be asking what the provider can do. Recover who chooses the result and by when (A.2.3). For a guarantee across the whole range, can the provider meet the proposed terms alongside the commitments already in force? Use A.2.2:3. When preparation precedes the choice, use C.39:4.3.4 to find which options can stay open together. A calculation can settle that question under stated assumptions. For a claim about actual capacity (E), establish how those assumptions apply to this provider at the relevant time. To tell what the provider undertook (D), find the terms in force. To tell whether it kept the promise, use F.12:4. A target or a forecast of success can leave all three questions open.

##### A.6.C:4.3.1 - Could everyone keep their promises and still leave the recipient unable to decide?

Work back from the result the recipient needs and the time by which they need it. Which parties can still choose how to meet their terms? Hold those terms fixed and vary what the parties actually do. Try to construct a case in which all of them fulfil their duties and the recipient still lacks the result. Include only combinations that can occur. If the terms require coordination, find who arranges it and when. If the parties cannot fulfil all the terms together in a covered case, resolve that difficulty first (A.2.2 §3).

If the result is a contribution to a system, [develop the test of its use](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). Assume the recipient gets exactly what was promised. If the test fails, follow the contribution to the point of use. Compare what reaches that point with what the recipient needs there. Check which of the differences the terms allow, including changes in the surrounding work. Even a pass can leave the intended benefit in doubt. Compare [changing the contribution with changing how it is used](../../dpfs/engineering-dpf-suite/syse/23-syse-2---develop-linked-use-and-system-concepts.md#syse244---compare-changes-on-either-side-of-the-boundary). See [the measurement needed for a design decision](../../dpfs/engineering-dpf-suite/syse/21-syse-16---recover-the-systems-and-conditions-needed-for-a-us.md#syse165---worked-case-upgrading-an-occupied-buildings-heat-pump-plant).

**What must the missing party undertake?** Fix the result and the terms of the part already provided. Under what conditions does the known supplier owe its contribution? Do we have to secure those conditions, or may we get the result another way? [Compare delivery through the supplier with direct delivery in §5.4](04-a-6-c-contract-unpacking-for-boundaries.md#a6c54---was-the-expert-opinion-itself-ordered).

For a guarantee conditional on the known supplier keeping its terms, start with all situations covered by the whole. Exclude only histories in which that supplier breaks its terms. When protection against such a breach is itself promised, include those failures in the design. Where both parties comply, we must obtain the required result. To rely on both parts under their stated conditions, we must also secure those conditions. Otherwise a supplier might owe nothing just when its contribution is needed.

**When is this the least restrictive specification?** For this conditional guarantee, compare assume–guarantee contracts over the same set of possible histories. Mark in each promise what triggers it and what counts as fulfilment. Keep who may choose, by when and under which conditions. Apply these clauses to each possible course of events (§4.1). Call the conditions and guarantee for the whole W and G and those for the known part B and H. Write P and Q for those still to be found for the missing part. Each letter denotes a set of histories, not a claim classification. Include in each guarantee every history outside its own conditions, so H includes even histories where B fails. This convention leaves the behaviour there unrestricted. It does not show that work took place.

To secure **only the result** wherever both guarantees hold in W, require `W ∩ H ∩ Q ⊆ G`. Thus Q must exclude every history in W ∩ H where G fails. By the convention above, P must include every history we exclude this way. For this test alone Q may allow all other histories. The result can be secured even if one part’s conditions never arise.

For **composition of the two contracts**, the joint guarantee is H ∩ Q. The joint conditions require B and P wherever that guarantee holds and leave the other histories unrestricted, giving `(B ∩ P) ∪ ¬(H ∩ Q)`. Here ¬ takes the complement among the possible histories. To refine the whole, these conditions must cover W and the joint guarantee must imply G. Since G already includes everything outside W, the two tests together say `W ∩ H ∩ Q ⊆ B ∩ P ∩ G`. What does that force on the missing part?

* P must include W ∩ H. If a history in W ∩ H fell outside P, it would satisfy Q by convention yet violate the rule.
* In W ∩ H, Q can allow only histories in B ∩ G. Outside W ∩ H this comparison places no restriction on Q.

Consequently take P = W ∩ H. Let Q require B and G there and permit everything elsewhere. These terms pass the rule. Every adequate alternative must cover at least those conditions and allow no more behaviour. This is the weakest specification under that comparison, not yet a feasible undertaking. [Who must supply which prerequisite?](04-a-6-c-contract-unpacking-for-boundaries.md#a6c54---was-the-expert-opinion-itself-ordered)

**Can the parties work to those terms?** The calculation can mention facts the supplier cannot observe or influence. For one decision, group the covered situations by what the supplier will know in time. Include any other situation indistinguishable by then. Keep a response only if it is available throughout and on every permitted continuation meets the conditions and secures the result wherever required. First check that the response allows the work to proceed in each member, with the other parties still able to meet their terms. Reject a circular arrangement in which each party waits for the other to start.

If the available information and continuations for each response stay fixed and choices between groups are independent, any retained response in each group works there. For actual use, show how the supplier can find and give such a response from the available information by the deadline. A discarded response cannot be added freely because the case that excluded it is still possible. If a required group has none, change the information, means or terms. If the parties cannot express the exact terms in their working vocabulary, group histories that no available description distinguishes. Every expressible set must include or exclude each group as a whole. For a condition covering a required set, take the union of the groups it meets. For a guarantee permitting only acceptable behaviour, take the union of the groups wholly within the permitted set. Each union, if expressible, is the closest approximation in that direction. Can the parties actually state it? Even when they can describe each group, they may have no finite way to describe an infinite selection. If needed, try a wider condition or a more restrictive guarantee they can state, or add a distinction. Check the two clauses together. Every history ruled out by the revised guarantee must be covered by the revised condition. Otherwise the convention above admits it again. Compare the resulting terms with the same aim. To secure the result alone, keep excluding the failures identified above. For composition, cover **at least** W ∩ H and ensure **at least** B and G there. Check that the revised terms are achievable and identify which choices the change removes. For a sequence of choices [check what each party can still do at each step](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence).

**Which choices should the terms leave open?** The weakest specification above allows every history that any adequate alternative allows. Can we also leave every acceptable reporting rule open? If we agree on one rule in advance, the recipient can use that agreement to interpret the report. Offer two rules together and the same report may require different answers. Now the recipient needs one way to interpret the evidence across both rules. [Choose which options to offer one supplier](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro44---how-much-choice-can-one-supplier-keep) or [several together](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose). Where the recipient only needs to act, check for [one suitable action](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same) across **all** the cases the recipient cannot distinguish. If a notice of the choice would help, specify who can give it and when it must arrive. See §5.7 for a choice that need only be reported under certain conditions.

**Return to the undertaking.** Identify the combinations that defeat the guarantee. Find who can revise the terms or restrict which versions may run together. Before relying on a new condition, establish what took effect (§4.1). To explain a particular outcome, check what was actually sent, what arrived before the decision and which interpretation the recipient used.

#### A.6.C:4.4 — MVPK faces are not second contracts

The atomic claims for one boundary use have one canonical source; use the A.6.B Claim Register when §4.5 calls for it. Publication faces present those claims for a bounded reader and use under E.17:

* Faces may **select, summarize, and render** claims for audiences. A selected episteme's `U.View` membership separately requires E.17.0 conformance to a viewpoint.
* Faces must not add a new boundary claim; they project the existing classified claims.
* An informative face statement that could affect a decision or be read as a requirement **SHOULD** cite the underlying claim ID(s) or canonical location(s). A new boundary claim **MUST** be added to its canonical source before publication on a face. Informative commentary may explain source claims without adding boundary semantics.

**Keyword rule (faces).**
Normative face content and each face sentence containing a BCP-14 keyword **MUST** cite the existing classified claim by ID or canonical location and name its direct object ([A.6 §4.3](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a643---view-membership-needs-exact-viewpoint-conformance)). A norm or right cites D, an entry condition A, and a gate decision, exercise or finding E. Where several of these occur together, identify each. Use A.6.B §4.5 for permission wording.

A face-level keyword creates no object or quadrant. If the boundary claim is not traceable, put it in its canonical source before publishing it on the face; informative commentary is limited to explanation that adds no boundary semantics.
The same obligation to cite applies when the author expresses the requirement without using a keyword. See §5.2.

You may adapt the wording for the audience. The projection **MUST NOT** change the deontic or semantic claim. Check that it preserves who chooses among the ways of fulfilling a duty and what would count as fulfilment (A.6.B §4.4). Quote the source verbatim when exactness is critical or disputed. When several parties rely on different faces, [compare the conditions they see for the same order and version](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a643---view-membership-needs-exact-viewpoint-conformance).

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

A journal commissions a translation. Its editor replies, “We received your file.” Can the translator close the order? Follow the [four questions in §4.1](04-a-6-c-contract-unpacking-for-boundaries.md#a6c41--four-questions-for-contract-like-boundary-wording).

1. The order calls for a translation of the article and all captions. The file contains both. Is that the whole undertaking?
2. The editor acknowledges delivery in writing. The terms require express approval of the text by the editor before closure. This message only acknowledges receipt.
3. The journal separately engaged a proofreader. That assignment does not by itself establish who must correct the captions.
4. The received file and the editor’s message can establish delivery. Together they still do not establish approval. Look for the editor’s decision on this edition before closing the order. If the terms also require corrections, check which ones remain due even after approval.

Where the file, the message and the approval refer to different editions, [can the decisions still be used together?](04-a-6-c-contract-unpacking-for-boundaries.md#a6c56---can-two-approvals-establish-acceptance-of-a-whole)

In a dispute about this order, keep the terms, acknowledgement and approval distinct in the [Claim Register](04-a-6-c-contract-unpacking-for-boundaries.md#a6c45--a6b-claim-register-additions-recommended). A one-off clarification of what the editor meant can end with the corrected sentence.

#### A.6.C:5.2 — Promises, responsibility and performance in a system

**(A) Software API boundary**

*Draft wording:*
“The Payments API guarantees idempotency. Clients must provide `Idempotency-Key`. We log all requests. Availability is 99.9%.”

**Source clauses and additional illustrative premises:**

Preserve “We log all requests”; the draft supplies no particular logging Work or observation basis. “Availability is 99.9%” does not say whether 99.9% is a target, a promised bound, or an observed value; that meaning remains unresolved.

For the extended case below, assume the `PaymentsAPI` description/publication, definitions of idempotency and key uniqueness, a gate policy accepting exactly the requests that supply a valid key, and a generic provider-side idempotency prescription. These are additional case premises, not atoms recovered from the draft. The source's client requirement remains to provide `Idempotency-Key`.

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

The lowercase “must” is still an instruction to clients in this draft. Now suppose the revised protocol adopts BCP 14 and says implementations MAY offer replay of the original response. An implementation without replay may still recognise a repeated request and decline to reserve twice. Check whether clients can complete the exchange with both implementations. If the customer needs a copy of the original response, require that separately. If it reports an earlier approval, [can anyone rely on it for a current reservation?](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a652---payment-processing-system-and-its-api-boundary)

If the provider issues a promise of idempotent handling, a local ID such as `SVC-1` lets all faces cite that promise content (§4.1). It does not name the access point, the delivery system or the work of handling this request. A paraphrase such as “each covered client is required to provide the key” must cite the API policy’s client prescription and name the prescribed action, not cite `SVC-1` for the provider’s promise (§4.4). “Covered clients” identifies its scope; whether this request passes the gate is a separate question (§4.2).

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

The identifiers below are local to this example. No identity of participants or occurrences with A.6 §5.8 is assumed.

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
* **A — independent entry predicate (`A6-AW-GATE`):** Suppose the gate policy independently states that deployment is admissible iff `PER-4711` currently obtains and the applicable preflight has already passed. This is an `A-*` predicate. It may consume the grant as one condition but is neither the grant nor proof of gate passage. For an actual gate decision add a separate E claim under A.6.B §4.5. Include the profile’s treatment of missing check results.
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

Suppose the writer takes “progress” to mean that a waiting buyer will receive some message. A status message can meet that condition on every enquiry while the buyer never receives a decision. A promise to deliver a decision needs its own terms (§4.1). To check what the protocol ensures, look for a permitted run in which a covered enquiry never brings the buyer a decision, even if status updates continue forever. Even if every covered enquiry eventually brings a decision, check separately whether the wait has a common upper bound. Completion of `Trace-42` does not settle either question (§4.3). [Follow the request even through retries](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a652---payment-processing-system-and-its-api-boundary).

**(D) Socio-technical “SLA + audit trail” boundary**

*Draft wording:*
“Provider shall respond within 4 hours for Severity‑1 incidents. Only Severity‑1 is covered. Evidence is provided by ticket logs.”

**Unpack + classify:**

* **Promise content (service promise clause, when present):** a responsiveness promise for a defined incident class and window is separate from the SLA's generic prescription.
* **Description/publication:** SLA publication (and its views for different audiences).
* **Scope from the source:** the four-hour clause covers only Severity-1 incidents. If the provider made that promise on these terms, it has the same scope. The scope definition remains L. A separate rule that uses it as a condition for entering or continuing a named application gives an A claim.
* **D:** the SLA clause generically requires the covered Provider to respond within 4 hours for Severity-1 incidents; only Severity-1 is covered. Claim that actual provider `ProviderSystem-A` bears the four-hour duty only after the SLA's individualizing rule and required actual basis establish one A.2.8 commitment; otherwise keep the clause generic.
* **Evidence source clause:** the draft names ticket logs as evidence; it supplies no measured response interval.
* **E — additional hypothetical response evaluation:** suppose admitted system `SLAEvaluator-A` performed `ResponseEvaluation-Ticket-17 : U.Work` over Severity-1 ticket `Ticket-17` under the declared clock and measurement method.

     A.6.1 application `ResponseMeasurementApplication-Ticket-17` has result binding `responseIntervalResult -> ResponseIntervalResult-Ticket-17`; that C.2.1 result episteme states `observedResponseInterval=3h42m` and `withinFourHourTarget=true`.

     When the SLA decision relies on this result, an A.10 path links it to ticket, response-timestamp, clock-source, and severity-classification carriers. The four-hour requirement is from the source; `3h42m` is the additional hypothetical observation.

**From this ticket to the covered incidents.** Which event starts the four hours? Could a covered incident have gone unrecorded or generated several tickets? Start with the incidents the terms cover, match each to any responses and apply the agreed treatment of missing evidence (F.12 §6.1). If an automatic acknowledgement preceded a diagnosis, establish which response the terms require and which system supplied it.

**Who improved the check?** Suppose a second evaluation catches a missed incident. What did the evaluator identify on the first attempt? Which hints or corrections had reached the evaluator by each attempt? Find who first identified the omission, what the evaluator added and whose correction went into use (F.12 §6.1).

#### A.6.C:5.4 - Was the expert opinion itself ordered?

A buyer asks for a repair proposal. The supplier counters with an offer to deliver an assessment. Without evidence of the governing terms, neither document alone tells us what the supplier owes. Suppose the supplier agrees to develop the requested proposal. The supplier hires an expert. Under §4.1, trace separately what the supplier promised the expert and what the expert promised in return. The supplier may need the opinion for its chosen approach while remaining free to prepare the proposal another way.

Now vary the terms the parties adopt. If the buyer can accept a proposal only with an expert opinion, the opinion is a prerequisite for acceptance. If the supplier undertakes to arrange a consultation, it must arrange it even if the buyer can accept the proposal without the opinion. Both clauses can apply together. In neither case need the expert be authorised to accept the proposal for the buyer. And if the parties adopted the counteroffer instead, even an adverse assessment can complete the order for an assessment.

Suppose the expert is to warn the supplier in time to change its plans. An early forecast can discharge that undertaking while the outcome remains unknown. Check what was still open to the supplier when the forecast arrived (§4.1). What could the supplier still arrange then? Include time to decide, notify those doing the work and put the new plan into effect. Delivery by the stated date can still be too late for that purpose. A supplier can also ignore a timely warning.

**Which terms should we seek from the expert?** For a new order the buyer requires a proposal with a signed opinion by day 10. Given a signed opinion by day 7, the supplier promises to include it and deliver the proposal within two days of receiving it. Otherwise the supplier remains free to wait. The expert controls when the supplier receives the opinion and whether it is signed. Assume all dates are counted from the same start. Receipt by the supplier of a signed opinion by day 7 suffices. Allow a later or unsigned opinion and the supplier could keep its terms without delivering by day 10. Even a signed opinion on day 8 would leave delivery optional. Check the expert’s ability to meet day 7 before commissioning the work (§4.3.1).

Before placing the order, compare another offer. The buyer also accepts direct delivery by the expert. The expert has the complete proposal and can undertake to deliver it with the signed opinion by day 10 even if the supplier waits. This secures the buyer’s result. It leaves open whether the supplier will receive the opinion by day 7. To secure that condition too, keep the earlier delivery to the supplier in the order (§4.3.1).

#### A.6.C:5.5 - When does acceptance take effect?

A notice declaring completion can itself be the deliverable under another order. Here the supplier must deposit a report at an agreed repository. Suppose the terms make deposit sufficient for both delivery and acceptance. A receipt identifying the report and deposit can establish both without establishing that the buyer read the report or signalled assent (§4.1). A missing receipt leaves the matter open unless other evidence settles it. The buyer may object for a further week. Suppose acceptance on Friday gives the buyer the right to circulate the report from Monday. On Saturday the report is already accepted, but the buyer cannot yet rely on this right to circulate it.

Change the terms so acceptance by this route takes effect only at the end of the week unless someone objects. Establish the deposit date, the passage of the week and the absence of a qualifying objection (A.6 §4.1.1). A timely objection rules out this route. Before reporting non-acceptance, check whether the order also permits an earlier express decision (§4.1). Check payment and correction against their own conditions.

**Which reports may the buyer retrieve?** Suppose the supplier also offers access to a series of monthly reports. Under either offer, acceptance in April would allow retrieval starting in May. One includes reports from January onwards, the other only those from May. In May the buyer can obtain the March report under the first offer alone. Earlier coverage gives no right under either offer to retrieve it in April.

**Can the buyer take back an express acceptance?** The buyer accepted the supplier's declaration that the full report was ready, then discovered a missing appendix. Under this agreement the buyer’s request takes effect as a withdrawal exactly when the supplier consents to it. Until consent, and on refusal, acceptance stands. If the supplier consents, the declaration awaits a decision again. The buyer can now reject it. The agreement requires correction on rejection, so ask whether the buyer actually rejected.

**What if the parties agree on a substitute?** After withdrawal the buyer rejects the declaration. The supplier now owes a correction. They agree to replace that obligation with delivery of the shorter report at a reduced fee. The supplier delivers it and declares it ready. The buyer accepts that version in full settlement. No appendix is now due. If the new agreement instead preserves the obligation to supply the appendix, accepting the shorter report leaves that obligation in force. The archive separately promised to retain every deposited edition. It still owes that service under all these arrangements (§4.1).

#### A.6.C:5.6 - Can two approvals establish acceptance of a whole?

An archive orders a finding aid for two reading rooms. The archive accepts the combined aid exactly when each room has approved the entries retained for it and both sets use the same index. The east room accepts its entries in draft 6. The west room accepts its entries in draft 7. Either approval can establish a local decision. Both can establish acceptance of the combined aid if the retained entries are the approved ones and the two sets use the same index, as the order requires. An edit to the index that breaks this condition defeats that combination. If the order instead delegates acceptance of the entire aid to the head archivist, that officer's qualifying decision suffices. The same two room approvals then answer a different question.

If the archive gives this power to a board instead, check the quorum and required votes. A clerk's record can support the finding that they decided, even though the clerk had no vote. If separate deliveries are due, establish them separately (§4.1).

Suppose instead that each room has its own contractor and both deliveries are required to close the order. The archive knows that exactly one of the two required deliveries was made. Each contractor must still complete its own delivery if outstanding. The archive has lost the record of which room received its entries. We can refuse to close the order without being able to name the contractor to pursue. A receipt identifying the room would let us do both (§4.1).

#### A.6.C:5.7 - Can the supplier keep both reporting options?

In A.6 §5.4 the reviewer needs both test results. The reviewer can identify each supplier’s report. Here, unlike the initial comparison there, the reviewer cannot identify the reporting rule in time. Suppose one supplier undertakes to send the first answer. The other can meet its undertaking by sending the second answer or by saying “yes” if the answers agree and “no” if they differ. The second supplier sees both results. The reviewer knows these terms, all four outcomes are possible and both reports arrive in time. Nothing else tells the reviewer which meaning the second supplier chose.

If the first answer is yes, the second message gives the second answer under either rule. If the first is no, the same message calls for opposite readings. Either rule would work if agreed in advance. To keep both, the parties could require the second supplier to identify the rule by the review deadline whenever the first answer is no. The supplier can tell when to include that information because it sees both results. Apply §4.3.1 again if the reviewer only needs to act. To approve exactly when both tests pass, the reviewer can refuse on a first “no” and otherwise use the second message. That decision needs no notice of the rule. An obligation to identify exactly which tests failed would restore the need.

Now suppose a separate dispatch clerk knows which rule the supplier used and sees only the outgoing answer. The supplier can use either rule for each pair of results. For either rule and either outgoing answer the first result could be yes or no. The clerk cannot mark the rule **only** when the first result is no. Let the supplier mark it before handing over the message, get the clerk the missing distinction in time, or identify the rule with every message if the terms allow it. If the clerk’s mark is delivered reliably with the answer, the parties can mark just one rule and let the unmarked answer identify the other ([A.6.RO §4.6](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro46---can-we-use-the-agreement)).

### A.6.C:6 — Bias-Annotation

* **Gov bias:** prefers explicit accountability and adjudication hooks; increases clarity but adds authoring overhead.
* **Arch bias:** optimises evolvability by preventing hidden coupling across stack layers.
* **Ontological and Epistemic bias:** enforces EntityOfConcern, Description episteme, and carrier separation; requires compatible participants for literal agency claims without rejecting recoverable interface metonymy.
* **Prag bias:** accepts that “contract” is common vocabulary; offers a disciplined rewrite rather than prohibition.
* **Didactic risk.** A worked agreement can make its route to acceptance look compulsory. Check which acts the governing terms make sufficient and what other routes they leave open (§4.1).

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

7. **CC‑A.6.C‑7 (Normative wording and RFC keywords inside faces).**
   Normative MVPK face content and every MVPK face sentence containing a BCP-14 keyword **MUST** cite each underlying classified claim by ID or canonical location and name its direct object. For permission wording, cite the selected `A6-AW-*` row as well. A norm or grant claim cites D. A projection of an entry condition cites its A claim. A projection of an actual gate decision, exercise or evaluated finding cites its E claim.

8. **CC‑A.6.C‑8 (Obtaining is not representation).**
   A `Publish` or `Approve` utterance, a document, carrier, or record does not by itself institute or prove a `U.Commitment` or `GrantedPermissionRelation@Context`. The obtaining predicate and cited context policy decide whether the relation obtains.

   A Claim Register row may assert or support reliance on it only when the row names the occurrence, predicate, `SubjectPatternLocator`, participants, scope/window, and current evidence required by that use.

   For a commitment or grant, cite every instituting contribution required by the applicable policy. For a direct entitlement, cite the governing rule and qualifying facts (§4.1). The row alone creates no right or duty.

   When the grant occurrence is the row's direct object, `directObjectDesignation` **SHALL** be a `U.RelationRef` constrained to `GrantedPermissionRelation@Context`; an entity reference, `ClaimAddress`, display label, or arbitrary identifier cannot fill that branch.

### A.6.C:8 — Common Anti-Patterns and How to Avoid Them

| Anti-pattern                                        | Why it fails                                                   | Repair                                                                                      |
| --------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| **Literal commitment assigned to a description** | An interface label does not select a description or an actual bearer; a carrier bears a publication form and is not thereby a description episteme. | Recover the claim and referent. Keep a semantic guarantee or clear policy metonymy. For a literal commitment, name its actual bearer, the applicable policy and the facts establishing the `U.Commitment`. Retain any assignment on which the governing rule relies. Distinguish description, represented interface/access object, form and carrier only when the claim needs them. |
| **Guarantee-without-substrate** | The same wording can ask about feasibility or assert a rule, undertaking or actual result | For a proposed guarantee, check what the provider can do (§4.3) and what fulfilment would secure (§4.3.1). Classify a semantic law as L, a generic prescription or claim about an individual commitment or current grant as D, an admission predicate as A, and an actual occurrence, condition or result as E (including an A.21 `GateDecisionResult`). Use `A6-AW-*` for permission-looking wording. |
| **SLA smuggled into laws** | A performance target can survive even when nobody has undertaken to meet it. | For a goal, identify whose result matters and why. Keep a request or proposed target distinct from a rule in force. For a duty, identify the prescription or establish the individual commitment under §4.1. Use L for metric meaning, A for admissibility and E for measured performance with A.10 support as needed. |
| **Gate written as obligation** | Confuses admissibility predicates with deontic claims | Write the predicate as A; write a generic prescription or separately instituted individual duty as a D→A reference. |
| **Work-result-evidence bundle** | “The delivered work and its log prove acceptance” makes one phrase carry occurrence, result, transfer, evidence, and verdict | Apply §4.1 to what the agreement makes sufficient for delivery or acceptance. A deposit can count as acceptance on the agreed conditions. Identify the particular Work and performer when performance itself is required or claimed. Use the applicable `A.15.1:4.6` route for each further claim. Use A.2.4 for first evidence-use classification or the direct rule for a further support claim. Use A.10 when provenance, currentness or bounded reliance must remain replayable, retaining the grounds required by that use. Omit absent claims. |
| **Face-level paraphrase drift** | A face silently changes a claim's object, quadrant or conditions for fulfilment | Check that both versions say the same thing about the same subject. For a duty compare who chooses, the options and the conditions for fulfilment in both directions (§4.4). Restore any lost choice or restriction and cite the canonical claim ID or location, direct object, and selected `A6-AW-*` row when applicable. Add a new boundary claim to its canonical source before publishing it on a face. Use verbatim text when exactness is critical or disputed. |
| **Cross-scale contract collapse** | Commitments, grants, and conflict findings at different scales are treated as one D claim | Keep commitments and current grants as separate D claims; classify the permission conflict finding as E through `A6-AW-CONFLICT`; use mediation only under its subject pattern |
| **Mandatory four-question record** | Every clear use of contract wording creates rows for all four questions | Use the questions needed to resolve the ambiguity or decide what linked undertakings settle. A wording repair can end in the repaired prose. A decision can rest on one sufficient source. |

### A.6.C:9 — Consequences

**Benefits**

* Category mistakes become systematically repairable.
* Generic prescriptions remain usable without invented occurrences, while individual commitments remain distinguishable and adjudicable through their actual bearer, rule, instituting basis, scope, validity, and any evidence needed for reliance.
* Boundaries remain evolvable: laws, gates, governance, and evidence can evolve with controlled coupling.

**Trade-offs and mitigations**

* Unpacking and connecting claims takes time. For a wording repair, stop when the wording is clear for its use. For an order, settle the questions asked, including any separately requested facts or grounds, or identify what still prevents an answer. Keep a Claim Register entry when stable reuse, decision, audit, dispute or cross-face projection calls for it.
* For a one-sentence account, use §4.4 to check which claims and choices the reader can still recover. Use an MVPK face when a separate presentation helps preserve the governing claims.

### A.6.C:10 — Rationale

FPF already distinguishes signatures, mechanisms, dated Work, separately identified results or consequences, and evidence use. When contract-language collapses them, recover any undertakings and their terms. For a question about performance, compare what happened with those terms, distinguishing the work, its result, delivery and acceptance. Check the evidence for each finding the reader relies on. Before agreement, work back from what the recipient must obtain. Which choices could still defeat it even if all parties fulfilled their duties (§4.3.1)?

F.18 may supply durable names for recovered terms, but it does not provide the ontology. A.6.C keeps promise content, speech act, commitment or grant, dated Work, application/result binding, production, change, delivery/transfer, evidence, and acceptance distinct and independently optional. This keeps contract language classifiable under A.6.B without turning A.15.1 into a semantic source of result or delivery.

### A.6.C:11 — Source contributions

The following sources contribute distinct disciplines to boundary interpretation.

* **Can we act on an acceptance after someone objects?** [Dietz and Mulder, *Enterprise Ontology*, second edition (2024), ch. 8, pp. 133, 136–140, 147, 151–153](https://doi.org/10.1007/978-3-031-53361-7_8) distinguish production from coordination, including tacit acts, and connect transactions through their contributions to an order. They compare the latest request with the promise and the latest declaration with the acceptance. The product accepted can differ from the one promised. They date the social production fact at acceptance and distinguish the period in which it operates. In §4.1 follow the actual terms through a substitution and into the rights the recipient can exercise (§5.5). A technical event may suffice under a local rule without a tacit human act. [Dietz, *The PSI Theory*, §2.6.4, Fig. 11](https://www.researchgate.net/publication/320298882_The_PSI_theory_-_understanding_human_collaboration) follows an attempt to revoke acceptance back to an earlier choice. Adapt that reasoning in §4.1 instead of relying on the last notice alone. Recheck which transactions depend on each result when terms or decisions change. The actual agreement determines whose assent matters and what follows (§§5.4–5.6).

* **How much may the missing party choose?** For composition of both contracts, §4.3.1 derives the weakest remaining specification using the refinement test of [Íncer Romeo et al., *Quotient for Assume-Guarantee Contracts*, §§2–3.1, Theorem 3.5](https://eskang.github.io/assets/papers/memocode18.pdf#page=3). In a restricted input/output language [Incer et al., *Pacti*, Theorem 4.2 and Algorithm 2](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/198157/3704736.pdf?isAllowed=y&sequence=1#page=10) compute a refinement, which can suffice without preserving every choice. Adapt that distinction when interface variables change. Covering more situations or requiring a stronger result can secure the whole at the cost of excluding some implementations. Neither computation establishes an undertaking or what the supplier can know or do. For those, return to §§4.1, 4.3.1 and [A.6.RO §4.6](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro46---can-we-use-the-agreement). For the reporting options that can be offered together see [A.6.RO §§4.4–4.5](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro44---how-much-choice-can-one-supplier-keep).

* **Which alternatives may an implementer keep?** Adopt [RFC 2119 §§1–6](https://www.rfc-editor.org/rfc/rfc2119.html#section-1) and [RFC 8174 §2](https://www.rfc-editor.org/rfc/rfc8174.html#section-2) where BCP 14 governs (§§4.2, 4.4). Keep the interoperability requirement even for an optional feature. Check the convention again when translating a specification into an order. Neither typography nor an implementation option establishes a particular party’s duty (§5.2).
* **Which progress can the parties promise?** Adapt the distinction between enabled communication and a pending choice from [Hou, Yoshida and Kuhn, Definitions 3.10–11](https://mrg.cs.ox.ac.uk/publications/less_is_more_revisited_association_with_global_protocols_and_multiparty_sessions/main.pdf) in §4.3. Check assumptions again when changing the delivery model. A law about fair runs supplies neither a duty to implement it nor a verdict on a particular exchange (§5.3).
* **Who must finish the operation?** Adopt the distinction between declared effects and their handling ([A.6 §11](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a611---sota-echoing)). [OCaml 5.4 §§12.24.4–6](https://ocaml.org/manual/5.4/effects.html) illustrates why preventing a second resumption need not ensure completion. On changing handlers, recheck §4.3 against the promised result and the evidence for its delivery. The analogy establishes no acceptance condition.
* **What may a published explanation leave out?** Adapt the concern and viewpoint distinction of [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) in §4.4. Changing the audience can change what must be shown. [A.6 §4.3](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a643---view-membership-needs-exact-viewpoint-conformance) separates constructing a description from testing conformance and comparing what its readers can infer. The FPF restrictions on introducing claims through a publication face are additional.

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
