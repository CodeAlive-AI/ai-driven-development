## A.6 - Signature Stack: Classify and Place Boundary Claims

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Mixed (normative only where explicitly marked; claim-classification semantics live normatively in A.6.B)
> **Builds on:** A.6.B for claim classification, A.6.0 and A.6.1 for declaration boundaries, A.7 for subject/description/carrier distinctions, and E.17.0/E.17 for view membership and publication.
>
> **Local terminology:** “Signature Stack”, “Boundary Discipline Matrix”, and “Claim Register” name authoring aids. **L/A/D/E** classify statements; they are not MVPK face designators or pattern IDs.
>
**Governing classification.** A.6.B defines the Boundary Norm Square, its quadrant conditions and cross-quadrant dependencies. This overview maps those claims to declaration, consequence/evidence and publication positions.

**What can I change at an interface that already works?** Start with something the other side can do or establish today. Which declaration, admission rule, right, obligation or observation makes that possible? A replacement can return the same answer and still take away a later choice. Follow the dependency through [the change](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change), including [changes to several reports together](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a6471---which-sources-of-evidence-can-change-independently).

**Which claims have to be separated?** Use A.6 when a boundary package, API, protocol, contract, compliance statement, SLO/SLA, connector, interface, or publication boundary mixes definitions, admissibility predicates, duties, evidence, and work effects into one account.

Classify the claims by L/A/D/E and locate each in the stack with its source. Material dependencies name the source claim by ID or canonical location, so work, reliance, evidence, commitment, and gate uses can return to their subject patterns; publication faces cite the same claims.

Use as much classification structure as the work or reliance claim needs. Split a statement when different claim kinds, governing bases, participants or consequences would otherwise remain ambiguous. Ordinary atomic prose can suffice. Keep existing stable claim references; use a Claim Register when it helps maintain the references needed for reuse, publication or reliance. Modifiers that leave one coherent claim need no separate entries.

**Typical neighboring subject patterns and authority-reference repairs.** `A.6.B` for the quadrant semantics, `A.6.C` for contract unpacking, `A.6.P`, `C.16.Q`, or `A.6.A` for lexical repair, and `E.17` faces for audience-specific publication of the same decomposed claim set.

**Common neighboring-pattern mistakes.** For cue preservation or an early unresolved cue, use `A.16` or `A.16.1`; if a qualified relation, quality term, or action invitation is itself being repaired, apply `A.6.P`, `C.16.Q`, or `A.6.A`; if duties, commitments, promise content, work effects, and evidence are being mixed into one contract sentence, split them through `A.6.B` and `A.6.C` rather than writing another undifferentiated contract paragraph.

**Causal and authority claims.** For claims about the consequences of acting, C.28 determines what the causal evidence supports; A.6.B separately classifies the boundary claims. Select an `A6-AW-*` row from A.6.B §4.5 for each permission-looking claim. Causal support alone leaves permission, duty and gate claims to their own bases.

**What does approval change?** To move from a reported display (`A6-AW-SOURCE`) to a right to act, identify the rule and qualifying facts or the grant covering that action (`A6-AW-NORM-GRANT`). A gate can require more. Separate its predicate from the actual decision (`A6-AW-GATE`). Check dated Work to establish exercise (`A6-AW-EXERCISE`). A finding of no prohibition (`A6-AW-WEAK`) answers another question. If norms clash, recover the terms of resolution and what the outcome permits (`A6-AW-CONFLICT`). Use the [six choices and their grounds in A.6.B §4.5](03-a-6-b-boundary-norm-square.md#a6b45---what-does-approved-allow).

For clear terms, [what does each party still owe](04-a-6-c-contract-unpacking-for-boundaries.md#a6c41--four-questions-for-contract-like-boundary-wording), and [would every permitted way of meeting the terms deliver the needed result](04-a-6-c-contract-unpacking-for-boundaries.md#a6c431---could-everyone-keep-their-promises-and-still-leave-the-recipient-unable-to-decide)? When agreement-like wording leaves an ambiguity that changes interpretation or use, use `A.6.C` to separate promise content, the instituting speech act, governance, Work, consequence, and evidence. For “recommended”, use A.16/A.6.A for a cue, `A6-AW-GATE` for an entry criterion, or A.2.8 only for recommendation-as-duty. Before action or reliance, return to the governing claim. Use A.15.4 while appearance hides the required prerequisite; use A.15 when the question is enactment alignment.

**Credential and register use.** Recover issuer, holder, verifier, status and currentness where they change the claim. A displayed register entry may have institutional force under its governing rule; in that case identify the object created or changed under the corresponding `A6-AW-*` row. Use A.2.4 for a first evidence-use or status-use classification and A.10 when a replayable source-to-use account is needed, rather than treating every display as an evidence relation.

**Conflicting-source boundary.** When a classified boundary claim disagrees with its governing source or a display, resolve the source order, decision source, freshness policy and supersession rule. Until then, keep cue use or source-finding available. For a conflicting or missing source, allow a bounded reversible probe only on its own adequate basis and with a stated stopping condition, without relying on the unsupported claim.

**Boundary and source repair assignment.** If the split exposes a missing claim or source, give the claim ID or canonical location, or the selected `A6-AW-*` branch to the identified boundary or source maintainer. Keep cue use or source-finding available. A bounded reversible probe needs its own adequate basis; the missing source blocks the unsupported Work or reliance use.

**Recurring ambiguity.** When a misleading boundary statement repeatedly causes the same ambiguity, repair its source and affected displays. Recover the L/A/D/E claims and their references so each reader need not reconstruct the same missing distinction.

For an incident-learning use, record the displayed phrase, intended Work or reliance use, unsupported claim or effect, missing or ambiguous L/A/D/E claim ID or canonical location, required source, plausible overread, safe disposition and upstream repair. Retain source, currentness and supersession references only where they change that case.

**Conventions:** The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, **MAY**, and **SHALL** are interpreted as in RFC 2119/8174 only when written in capitals.

**Statement identifiers (recommended):** Adopt the quadrant‑prefixed ID scheme from **A.6.B:0** for classifiable statements:
`L-*` (law or definition), `A-*` (admissibility gate), `D-*` (deontic or commitment), `E-*` (effect or evidence).
Normative face content **MUST** cite the canonical claim by ID or location and name its direct object (§4.3). Other uses of the claim in sections and faces **SHOULD** cite that ID or location. Face prose may explain or faithfully paraphrase the claim without creating another specification.
Stable IDs are useful when a duty or evidence claim refers to an entry predicate. Use the Claim Register in A.6.B:7 when it helps maintain those references across faces.
**Non-collision note (informative):** The `A-*` prefix here is “Admissibility”, not Part‑A numbering and not MVPK’s `AssuranceLane` face designator. If the local notation and context leave more than one of these readings open, prefer an explicit `G-*` (“Gate”) local convention while keeping the quadrant name “Admissibility”.

**Admissibility-predicate distinction (informative):** An `A-*` claim is an admission predicate for a named action or application under its governing rule inside the L/A/D/E-classified boundary claim set. It is not an A.21 `GateDecisionResult`, `GateCheckApplicationResult`, optional `GateCheckRef`, optional `DecisionLog`, or proof that a gate passed. An `A-*` claim may name conditions consumed by a later A.21 profile application; actual passage is a separate `E-*` claim about the `GateDecisionResult`. An A.20 `ConstraintValidity` witness remains separate from the predicate, each check application, and the gate result.

**Claim Register (informative, recommended).** When a Claim Register is useful, use the mini-record in **A.6.B:7**. It can record stack placement (Signature, Admission, Norms, and Evidence) and the face designators that cite each claim. Add `viewRef`/`viewpointRef` only when the corresponding episteme identities matter. Mechanical checks can test ID resolution and exact text copying; for a paraphrase, use §4.3 to derive what each version says about the same subject. Look for a case one version admits and the other excludes.

### A.6:1 - Problem frame

At an API, protocol, hardware connector, organizational interface or published model, a reader needs to distinguish the declaration from the conditions of use and what occurred. FPF supplies these contributions:

* `U.Signature` as a *public, law‑governed declaration* (with Vocabulary, Laws, Applicability).
* `U.Mechanism` as a reusable operation declaration with OperationAlgebra, LawSet, AdmissibilityConditions and Applicability.
* Multi-view describing through E.17.0 `MultiViewDescribing`, plus separate E.17 publication discipline for selected epistemes, face uses, forms, and carriers.
* Recover each claim's **EntityOfConcern** separately from its claim-bearing **Description episteme** and any **publication carrier**. The concern may itself be an episteme or carrier; its position does not establish agency, Work, evidence, or a decision.

A boundary account can blend these claims into one contract paragraph. Then a signature can acquire an unstated entry gate, a mathematical invariant can be read as a duty, or an effect can be asserted without its basis.

Connect the contributions in two steps:

1. Distinguish declaration layers from claims about occurrences and their consequences or evidence, and from publication uses.
2. Classify each boundary claim through A.6.B and place it where its governing content can be maintained and reused.

*Terminology note (informative):* In this pattern:
* **Layer** names a position in the account: Signature, Admission, governance, consequence/evidence or Publication. Actual occurrences remain the subjects of claims rather than parts of their description.
* **View** (`U.View`) is the same C.2.1 episteme individual when E.17.0 conformance to at least one exact viewpoint episteme obtains; it is not a projection operation, publication file, or document.
* **Viewpoint** (`U.Viewpoint`) is the same C.2.1 episteme individual when the fixed E.17.0 viewpoint-convention conditions obtain; its accountability use does not replace those membership conditions.
* **Face** (MVPK sense) is a publication form for a bounded reader/use. `PlainView`, `TechCard`, `InteropCard`, and `AssuranceLane` are face designators, not additional `publication-face kind` values. A face may expose an episteme that independently has `U.View` membership; the form, rendering and carrier remain separate from that episteme.

### A.6:2 - Problem

The following confusions change the interpretation or use of a boundary claim:

1. **Laws vs admissibility.** Authors encode runtime gate predicates as “laws”, or write invariants using RFC‑style deontic verbs, blurring “what is true or defined” with “what is allowed to be applied”. FPF separates these: admission predicates use the canonical source of their governing rule, including A.6.1 for mechanism applications; they do not belong in `U.Signature.Laws`.
   *Common mistake #0 — Applicability ≠ Admissibility (informative):* Signature `Applicability` scopes declared admissible use and bounded context; it is not a runtime entry gate. A mechanism's runtime entry predicates belong in `U.Mechanism.AdmissibilityConditions` as `A-*`. Such a predicate may consume the direct object selected by one `A6-AW-*` row as input, but it neither creates that object nor proves gate passage. A generic prescription states what one policy or other normative episteme requires; it does not create an individual duty bearer or commitment occurrence. A claim that one actual System or separately governed party has that duty instead cites one separately obtaining A.2.8 `U.Commitment`. Either branch can reference the `A-*` gate by ID or canonical location without becoming the gate.

2. **Admissibility vs deontics.** `MUST`, `SHOULD`, `MAY`, and authority-looking words do not reveal whether a statement is a duty, one `A6-AW-*` permission branch, or an entry predicate. Classify the claim by its job; neither the word, selected subject pattern, nor kind of direct object decides the quadrant.

3. **Contract talk category errors.** If “the interface promises…” leaves a consequential ambiguity about the claim or its participant, use A.6.C to recover it before treating the wording as an agency error. Use A.2.3 for promise content, A.2.9 for the instituting speech-act Work, A.2.8 and A.2.8.PER for the commitment or grant, and A.15.1 only to identify the dated Work occurrence. An application result, production, delivery/transfer, acceptance, and evidence use each follows its own row in `A.15.1:4.6` and is omitted when that claim is absent. F.18 only names recovered terms when durable naming is current.

4. **Effect claims without an actual occurrence.** A description, diagram, log or metric can state or support an effect claim. Establish the actual occurrence under its subject pattern. Use the Work conditions in 4.1 when a dated Work is claimed; natural, spontaneous or formal change can use A.3.4 without a Work claim. Name any observation used as evidence and obtain the support needed by the receiving use through A.6.B:5.4.

These confusions can defeat substitution behind a stable signature: an implementation change may unexpectedly alter a hidden gate, duty or evidence requirement. Make each applicable constraint recoverable under its own claim.

### A.6:3 - Forces

| Force                                        | Tension                                                                                                                                                            |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Modularity vs expressiveness**             | Trace each implementation detail to the client operation that might depend on it. Which of those details must clients be able to rely on, and which may a replacement change (§4.7)?                                                                           |
| **Truth condition vs governance content** | Whether the sentence states what is true or observed, or states a prescription, individual duty, prohibition, commitment, or grant; visible RFC words and the selected subject pattern do not decide this axis. |
| **Declared conditions and actual facts** | Some claims are settled from definitions; others require actual observations or evaluations under their subject predicates. |
| **View, viewpoint, and construction discipline** | A view is an episteme satisfying exact viewpoint conformance; a viewpoint is an exact convention-bearing episteme; optional A.6.3 construction and publication remain different relations. Losing any distinction makes omissions and provenance uninterpretable. |
| **Local meaning vs cross‑context reuse** | Boundaries keep meaning local ↔ cross-context reuse needs its correspondence and bounded-use basis. Use an F.9 Bridge only for two exact local senses when its predicate obtains; `CL` is optional evidence shorthand. |
| **Evolvability vs auditability**             | Auditors require stable evidence trails across interface revisions.                                                                                      |
| **Human readability vs formal precision**    | Plain explanations vs tech‑register constraints; both must remain aligned.                                                                                         |

### A.6:4 - Solution — A stack + a classification matrix

*What must someone decide at this boundary? What is defined? What admits the action? Who is bound or entitled to act, and on what grounds? What happened and how could we tell? If a claim changes, who can still rely on what?*

#### A.6:4.1 - What depends on what in the Signature Stack?

The **Signature Stack** arranges boundary claims by their dependence on reusable declarations. To decide what can change, follow the dependencies in both directions.

* From a claim about a particular implementation or observation, find the public declaration it relies on. Which definition, law or condition matters to this use?
* From a proposed change, find the claims that would need new grounds. An implementation or a way of collecting evidence can change while the declaration stays in force. Check which constraints the replacement must still meet (§4.7).

**Where could a different implementation start?** To find out what the client needs from a replacement, follow what they do with the current service. For a request, trace the step that uses the reply, handles silence or tries again. Where a client relies on continued availability, work out what the client could do during an interruption. Try changing the reply, its timing or what the service actually does while sending the same reply. Where the client’s next step would fail, work back to what the replacement would have to do. Take the behaviour you think would help, or a constraint the implementation already observes. Check whether a boundary claim calls for it. Imagine doing without it. Trace the change through every promise that depends on it. Can you meet those terms another way, or would you have to change them? Even if they all hold, a client may rely on a convention the terms leave open. To keep that use working, follow the convention or find how to adapt the client (§§4.7, 5.2).

The first four positions below classify boundary claims; the final two distinguish their actual subjects and publication uses:

1. **Signature layer (L: laws or definitions).** `U.Signature` provides the stable declarative boundary: Vocabulary + Laws + Applicability, without runtime gate predicates.

2. **Admission layer (A: entry and application conditions).** State when a named action or application is admitted under its governing rule. Mechanism applications use `U.Mechanism.AdmissibilityConditions`; A.21 gates use the applicable profile rule. `U.Mechanism` specializes `U.Signature` through the operation declarations, LawSet, AdmissibilityConditions and Applicability governed by A.6.1. Its admission predicates remain declaration content. Evidence-interface declarations and transport details keep their own claim classification; use A.10 when a replayable source-to-use account is needed, and name carrier-producing Work only when that occurrence is claimed.

   *Audit and AssuranceLane:* a boundary's local **Audit and observability** section states its evidence-interface declarations: carrier classes and required fields, correlation keys, and exposure interface. `Mechanism.AuditObservability` below is a local publication-section locator, not an A.6.1 content component.

   **Prescriptions or claims about individual duties concerning retention, access or enforcement are D-claims**. A general prescription remains a claim-bearing episteme; a claim about one obtaining individual duty cites the exact A.2.8 `U.Commitment`, its actual bearer, and its direct predicate. A system-role kind or assignment may be an applicability ground but is neither bearer nor commitment.

   An MVPK **AssuranceLane** is a publication face for auditors that explains how to adjudicate the evidence interface. Under CC-A.6.6, the `AssuranceLane` face references those evidence-interface declarations and relevant claim IDs or canonical locations; its explanation preserves their semantics.

3. **Deontic layer (D: duties, commitments, and permissions).** Put here a general prescription or a claim about an exact individual duty, recommendation-as-duty, prohibition, commitment, or `A6-AW-NORM-GRANT`. For an individual duty, cite the exact A.2.8 `U.Commitment`, actual bearer, constitutive rule, required instituting basis, and direct predicate. Test any responsibility claim separately through its domain predicate or return the missing governor. Other `A6-AW-*` claims keep their own placement. Reference related `L-*`, `A-*`, or `E-*` claims by ID or canonical location rather than duplicating their constraints.

4. **Observable-effects and evidence layer (E: Work-Effects & Evidence).** Each E claim names the actual occurrence or evaluated finding under its subject pattern and the observation/evidence basis needed by its receiving use. The subject may be Work under the conditions below, or a natural, spontaneous or formal change. When the publication uses separate sections, place the claim in Evidence-and-carriers; it may also be presented in an `AssuranceLane`.

5. **Actual occurrences and realizations (outside the description stack).** Substitutable realizations are exercised through dated Work only when each actual performer has its A.13 core and A.15.1 independently admits the occurrence. Add F.6 only when the receiving description also consumes precise assignment-bound attribution through the same obtaining A.13 assignment; missing or failed F.6 alone does not overturn independently admitted Work. If the attribution finding questions a premise consumed by Work admission, recheck that premise and the dependent claims.

   Work may participate in change, production, speech-act effect, evaluation, or evidence production, but each relation or claim must be established under the pattern that defines or constrains it. A.3 and A.3.4 also admit natural, spontaneous, and formal transformations without a performer, assignment, Method, or Work occurrence.

6. **Publication faces.** MVPK selects exact epistemes and publication forms for audience-specific face uses. A selected episteme has `U.View` membership only when E.17.0 conformance to the exact viewpoint episteme obtains; any A.6.3 source-to-receiving construction remains separate. The face designator, publication occurrence, form, rendering, and carrier are not the `U.View`.

Choose carrier schemas and correlation rules from the evidence the reader needs. Which occurrences must a reader be able to distinguish or join? Recover the conditions under which the keys are assigned, reused and retained. Check their adequacy at the reader’s point of use (§§4.1.1, 5.5).

##### A.6:4.1.1 - AssuranceLane skeleton (informative)

An MVPK **AssuranceLane** is a publication face that teaches a specific audience how to adjudicate `E-*` claims against the relevant evidence carriers, including those produced in Work. It cites the boundary's evidence-interface declarations and explains them without changing their semantics.

Minimal content (suggested):
- **Scope:** boundaryRef, version; viewRef and viewpointRef when view or viewpoint identity matters.
- **Carrier inventory:** carrier-class and carrier-schema refs (A.7 Carrier) + where to obtain them.
- **E‑claim map:** for each `E-*` ID, give the measurement conditions, carrier references, join and correlation keys, and a reference to the canonical claim. Cite the governing criteria for a pass or fail judgement where one is needed.
- **Operational policies:** references to relevant `D-*` duties (retention, access control, exposure), without redefining them.
- **Limitations:** sampling, redaction, missing signals, expected false negatives and false positives.

An `AssuranceLane` explains adjudication. Add a new boundary claim to its governing source before using it in that face; a permission-looking claim needs its selected `A6-AW-*` object and basis.

**What could be missing from every record we inspected?** Derive the population at issue from the conditions that bring the rule into force. Work back before the first selection that could have dropped a case. Establish which cases arose from evidence that covers them even if the suspected omission occurred. Look for a separate source where the same omission could hide a case from all the records in use. Where the population is uncertain, retain the possibilities. For each possible course of events, follow the traces it would produce through recording, combination, retention and access by the decision time. Keep cases with no matching trace. Where matches are ambiguous, fit them together under the actual rules for sharing and duplication. Check the matches jointly. A record that could meet any one of several demands need not meet them together. Establish that at least one account fits the evidence. If none does, resolve the conflict in the records or assumptions before inferring compliance, breach or absence.

**What would the recipient actually see?** Start with the effect or reply owed to that recipient. A transport acknowledgement can confirm delivery yet leave the content wrong. Distinguish the recipient's request from each internal attempt. Determine when the recorder assigns an identifier, which activities it records, which records it selects for export and which arrive intact. An identifier can survive without a recording and a recording without an export. For each aggregation recover the population, interval and operation. Can different observations give that same summary when the recipient needs to report different findings? If so, trace how the observations that change the finding disappear into the summary. Could the recipient still settle the question from another record in time? Otherwise keep or report enough to distinguish all cases needing different findings before the underlying observations disappear. If the evidence still leaves several findings possible, state what follows in all of them. For action alone, check whether one response would serve throughout (§4.7.1).

**Must the verifier recover the whole distribution?** To check that a value at rank k in increasing order falls strictly below a limit, count the eligible values strictly below that limit. For a valid rank starting at one, the k-th is among them exactly when the count is at least k. For disjoint parts covering the population, add those counts. Add the part sizes too if k depends on the total. Separate values at local ranks may not reveal how many qualify. [What can a service summary establish?](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a656---does-a-service-level-imply-a-penalty)

An absent trace rules out an event only when every otherwise possible way for it to occur would have left a trace visible here by now. A duty to record it supplies a test of compliance. The very breach under investigation may explain the silence. If silence leaves different decisions possible, find where the histories differ and when that difference would still be observable. Who can tell the histories apart in time? If someone else must act, can the distinction reach them in time to guide their choice? Use [C.41.OF §4.1](../09-part-c---kernel-extension-specifications/141-c-41-of---fit-a-checklist-to-its-occasion-of-use.md#c41of41---locate-an-occasion-that-can-change-the-work) to arrange for it while planning. For a proposed negative finding, see §5.5.

When a trace is present, try each account of its origin still consistent with the evidence. To attribute the trace to a particular event, exclude the alternatives that would make the attribution wrong. To check a requirement over the whole population, ask instead whether every remaining account meets it. If none does, establish where each fails. A violation can be certain even if the affected individual cannot be identified. Where neither conclusion follows, specify the missing observation or limit the claim.

**How many entries must be missing?** Suppose a known set of n events each requires its own entry. All entries actually made in the period are visible, and their number is finite. Each event can account for at most one entry, and each entry can belong to at most one event. Join each event to its possible entries. If these pairings are the only constraints and entries can also be unrelated, find the largest number m of disjoint pairs ([C.39.SMS §4.3.3](../09-part-c---kernel-extension-specifications/109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms433---who-can-use-the-limit-we-found)). At least n − m events lack an entry, since every account induces such pairs. Exactly that many can lack one: use a largest pairing and leave the rest unmatched. Even m = n establishes only possible coverage. To attribute an omission to a particular event, rule out **every** feasible account that supplies its entry. If some records have known origins or several entries go together, enforce those conditions in every account before taking the minimum. See [§5.5](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a655---which-requests-should-appear-in-the-audit).

Default placements (quadrant → stack layer / section):

* **L →** Signature.Laws (and, where appropriate, mechanism‑local semantic laws; never runtime gates)
* **A →** the canonical source of the governing admission rule; use `Mechanism.AdmissibilityConditions` for mechanism applications and the applicable profile rule for A.21 gates
* **D →** generic prescriptions, individual duties or commitments, recommendations-as-duty, prohibitions, and `A6-AW-NORM-GRANT` claims at their A.2.8 or A.2.8.PER subject pattern
* **E →** actual occurrences, evaluated findings, and evidence claims, including `A6-AW-EXERCISE`, `A6-AW-WEAK`, `A6-AW-CONFLICT`, and observations under `A6-AW-SOURCE`

**Related subject rules (informative):**
* **A.6.1 ↔ A‑quadrant:** `U.Mechanism.AdmissibilityConditions` is the canonical source for `A-*` admission predicates of mechanism applications.
* **A.10 / B.3 ↔ E‑quadrant:** when an `E-*` claim needs a replayable source-to-use account, recover its A.10 evidence-provenance path and bounded use. A missing required path narrows or blocks only the unsupported use. Open B.3 only for a named assurance claim about an exact target and assurance use.
* **A.2.3 and F.12 ↔ D/E separation:** a `U.PromiseContent` states the promised outcome and acceptance criteria; F.12 evaluates fulfilment using Work evidence. A general duty remains normative content, while an obtaining individual duty is one A.2.8 `U.Commitment` borne by an actual System or other admitted party. Any system-role kind or assignment used to establish applicability stays separate. `D-*` claims reference `A-*` and `E-*` claims by ID or canonical location when needed.

This placement supports change through the dependencies:

* A realization, audit format or transport mechanism can change while the boundary declarations remain valid, provided their applicable constraints are still satisfied.
* A changed declaration requires reconsidering the uses that depend on it and communicating any consequential compatibility or version change.

#### A.6:4.2 - Boundary Discipline Matrix: classify by A.6.B (the Boundary Norm Square)

A.6.B defines the matrix and cross-quadrant reference rules. Apply it first to what the source actually says. Keep any premises you add to settle an ambiguity distinct from those clauses (§§5.5–5.6).

The matrix distinguishes four jobs in a boundary account: defining meaning, declaring admission conditions, stating normative content or a deontic position, and reporting occurrences or evidence. Classify the claim by that job, then recover the conditions that settle it under A.6.B.

A declared admission predicate and its evaluation have separate jobs: the predicate is A; a particular evaluation result is E. D includes both generic normative content and a claim about an individual duty or permission, with different grounds for each. These distinctions let the same subject appear in several connected claims. The selected `A6-AW-*` row supplies the corresponding permission-word distinction. Actual evaluation or observation does not require inventing Work for a non-Work change.

Operational summary (quadrant → canonical claim layer in the stack):
* **L** (Laws & Definitions) → `Signature.Laws` (truth‑conditional semantics, in‑description)
* **A** (Admissibility & Gates) → the canonical source of the governing admission rule: `Mechanism.AdmissibilityConditions` for mechanism applications; the applicable profile rule for A.21 gates. A predicate may consume an exact grant or finding selected by `A.6.B:4.5`, but it neither creates nor resolves that object.
* **D** (Deontics) → generic-prescription or individual-duty A.2.8 claims and `A6-AW-NORM-GRANT`
* **E** (Work-Effects & Evidence) → actual-occurrence, evaluated-finding, and evidence claims, including the applicable E-side `A6-AW-*` row

Atomicity rule:

If a sentence mixes logical jobs, it is **not classifiable** as a single statement. Per **A.6.B**, split it into **atomic** claims so each one has exactly one quadrant and, ideally, an identifier you can reference. Preserve the alternatives, conditions and exceptions governing the parts. When one of several actions would suffice, splitting the descriptions must not make every action obligatory. A split that loses the link between a trigger and its consequence changes the claim.

Micro‑template: **Atomize → Classify → Place → Identify EntityOfConcern → Register when useful**

1. **Split when needed:** separate claims that perform different logical jobs. Keep each condition and exception attached to the claims it governs. Do the same alternatives remain open to the same parties?
2. **Assign** each claim to exactly one quadrant (L/A/D/E) using the matrix.
3. **Place** each claim in its canonical claim layer; use a separate section or publication form when the receiving use needs it.
4. **Anchor A.7:** name what each claim is about, separately from the episteme carrying it. Add publication and carrier relations when they change interpretation. For permission-looking wording, bind the direct object and participants required by the selected `A6-AW-*` row; the selected subject pattern or kind of direct object never supplies the quadrant.
5. **Register when useful:** add the atomic claim to the Claim Register if used. Downstream faces cite the claim by ID or canonical location and preserve its meaning in any explanation.

If a Work or reliance claim lacks its required source, narrow it to what the available source supports or hold the dependent use. A local or reversible use may proceed on its own adequate grounds once its stopping condition is stated.

**What did the source leave open?** For each proposed reading ask which subject, party, act, criterion and time it commits the reader to. Can you change any of these without contradicting the source? Compare the resulting claims for the intended use. Where the answer changes, seek the missing ground. A classification under an added premise is conditional on that premise. A general rule about behaviour does not report any particular occurrence. See the separation of rule, duty and observation in §5.5 and of performance, measurement and enforcement in §5.6.

**Does a statistical separation settle the boundary?** When a source invokes a Markov blanket or an active inference model, recover the variables, distribution and proposed conditional independence ([C.29 §4.2b](../09-part-c---kernel-extension-specifications/60-c-29---mathematical-lens-use.md#c2942b---discover-a-candidate-from-the-working-cue)). Hold the separating variables fixed. Compare what the model predicts about the inside variables before and after specifying the outside ones. In a finite probability table, restrict attention to separating values of positive probability. Within that part of the table, add the probabilities of the rows giving a particular combination of inside values and divide by the probability of that part. Compare this share with the one you get by also fixing the outside values, using the restricted group’s probability as the denominator. Check every inside combination and every such group of positive probability. To establish conditional independence, repeat for every possible setting of the separating variables with positive probability. If the conditional distributions agree throughout, the outside adds nothing to that prediction under the model. Find out whether the intended observer can obtain the separating values. For a proposed physical interface, component, local dynamics, description or agency threshold, identify the separate claim and [what would establish it](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a146---recover-holon-delimitation-and-boundary-crossing).

See **A.6.B:4–A.6.B:6** for the normative square, quadrant form constraints, and explicit cross‑quadrant link patterns (notably: **D→A**, **E→A**, **D→E**, and **A/E→L**).

##### A.6:4.2.1 - Separate the grounds for acting from reports of approval

What would the reader rely on the approval to do? Trace the assertion back to its direct object. Distinguish what the reader saw from any decision, right, undertaking or finding the display might report. Identify the issuer, governing rule, participants, covered action and period wherever the answer depends on them. If the act of making or publishing an entry changes the position, establish the rule giving that act its effect and whether its conditions were met. Compare the resulting scope with the intended use (§5.7).

Can the same observed approval coexist with failure of another claim the reader wants to rely on? If so, seek a separate ground for that claim. Even when the rule connects them, check its premises for this subject and occasion. Separate the evidence that an action was allowed from evidence of what the action achieved.

For a filled grant/exercise/evidence case and its near-misses, use `A.6.B:8.4.5.4`. It applies `A6-AW-NORM-GRANT`, `A6-AW-EXERCISE`, and the separate A.10 evidence claim by value.

Which further judgement does the reader need?
- if appearance hides the prerequisite for action or reliance, enter `A.15.4`; use `A.15` for enactment alignment;
- if evidence, currentness, or provenance is live, attach the `A.10` evidence relation;
- if a named assurance claim is current, use `B.3` for its exact target claim, argument, bounded assurance use and `AssuranceResult`; otherwise keep trust, readiness, compliance or release questions with their direct patterns;
- if an actual gate decision or passage is asserted, classify it as a separate E claim and cite the exact A.21 `GateDecisionResult`, bounded action, applicable `GateProfile` application, each required check with its `GateCheckApplicationResult` or the consequence of its absence, `decisionValue`, action consequence, scope/window, and recheck condition; use a short `GateCheckRef` only for a selected publication structure and a `DecisionLog` only when audit or reuse is current;
- if a flow witness or constraint witness is asserted, cite `A.20` `ConstraintValidity` status or witness;
- if a permission-looking claim is asserted, use the selected `A6-AW-*` row and its subject pattern; an entry predicate or `GateDecisionResult` does not substitute for another row;
- if release, deployment, rollback, or execution Work is asserted, cite the exact A.15.1 dated occurrence; then use only the applicable `A.15.1:4.6` row for an application result, A.15.PROD production branch, delivery/transfer relation, evaluation/acceptance relation, or A.10 evidence path. None is an intrinsic Work field;
- if the phrase is only an action invitation or cue, keep it in `A.6.A`, `A.16`, or `A.16.1` according to the current kind.

Policy engines, credentials, registers, provenance, and attestations can supply policy decisions, source claims, currentness, or evidence. Classify the observation of a visible permit, badge or registry value under `A6-AW-SOURCE`. Classify any further claim by what it asserts and check the required grounds for its named direct object and participants.

**May we use the same access decision again?** Recover the principal, action, resource and version, context and validity period. Which policy, facts about the participants and relations among them governed the answer? Reconstruct how the applicable rules combine, including what an error or the absence of a matching rule does. Check the reasons and diagnostics, not just the verdict. Follow the decision to the party who arranges access and to the point of enforcement. What was actually applied?

For the next use, establish which changes could alter the answer or end the authority to reuse it. Which readings does the rule allow you to combine? If a resource version requires one consistent state of the relations no older than a specified change, check that all facts used together belong to one permitted state at or after that change. Individually recent readings could combine facts that never held together. A lower bound on freshness does not require the latest state unless the rule says so. If reuse cannot be justified, obtain a decision on the new grounds. [What if the badge stays the same?](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a657---what-could-approval-establish-about-rollback)

#### A.6:4.3 - View membership needs exact viewpoint conformance

`MultiViewDescribing` makes the candidate episteme and exact viewpoint episteme explicit. The candidate has `U.View` membership only when E.17.0 conformance obtains. A projection or query may participate in an A.6.3 construction, but that construction does not establish membership. MVPK separately uses publication face designators (`PlainView`, `TechCard`, `InteropCard`, `AssuranceLane`) and their E.17 profiles. E.17:5.2 specifies the declared `publication-face kind` values.

The stack therefore requires:

* Every published face use identifies the selected episteme and its separate reader/use declaration. Name the exact viewpoint episteme through `U.ViewpointRef` when `U.View` membership or viewpoint identity is used; name the publication occurrence, form, and carrier when those identities change publication or reliance. The face designator is not any of those objects.
* Calling the selected episteme a `U.View` requires E.17.0 conformance; a face label, viewpoint reference, projection history, or publication does not establish it.
* Per **E.17** (“no new semantics”), a face **MUST NOT** introduce a new semantic commitment or any new object or claim selected through `A6-AW-*`. A face **MAY** add informative explanation, examples, and cross-references that preserve the source claims. Normative face prose cites the canonical L/A/D/E claim ID or location and direct object; it may faithfully paraphrase the claim. Add any new boundary claim to its canonical source before publishing it on a face. Use verbatim text when exactness is critical or disputed. For a protocol and its carriers see §5.3.
* Per **E.17** and **publication-face and publication-form discipline** (face‑kind closure), a publication package that claims MVPK alignment **MUST NOT** introduce additional MVPK face kinds as if they were first‑class kinds; if you need local headings, keep them as sections within the selected faces.

**Could two valid descriptions disagree?** Recover what each reader must be able to conclude and which claims have to agree. Align the subject, version, circumstances and actual publications in use. Trace each answer to its source. Where one answer no longer follows, look for a missing condition, an added commitment or a change of subject ([A.6.3 §4.3](16-a-6-3---episteme-viewing---entityofconcern-preserving-episte.md#a6343---apply-the-same-entityofconcern-and-conservativity-laws)). Where the relation between views matters, [state and check the correspondence](../11-part-e---the-fpf-constitution-and-authoring-guides/47-e-17-0---viewpoint-and-view-recognition-for-multi-view-descr.md#e170410---recover-multi-view-organization-and-correspondence-only-as-needed). [See §5.3](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a653---published-evaluation-protocol).

At a crossing between local vocabularies, name each party's meaning, the direction of communication and the actual translation. Which distinctions can the recipient lose without changing the answer or the permitted work? [Justify this use separately](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/14-f-9---relate-local-meanings-across-contexts.md#f942---judge-a-bounded-use-separately). If readers may edit through a view, determine what remains available from the original. Read back each accepted edit: does it give the requested view? Return the view unchanged: does the source stay the same? Merely being able to produce the view supplies neither guarantee. For [further edits and a choice of what to remember](../09-part-c---kernel-extension-specifications/103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie41---what-must-come-back), state which of these guarantees the editor owes.

#### A.6:4.4 - Recover the separate claims in contract wording

When a statement about a contract leaves a consequential ambiguity, use **A.6.C** to ask only the live questions: what was promised, what was said or instituted, what governance position obtains, and what happened. Use `A.15.1:4.6` to separate any dated Work from the result, production, delivery/transfer, evidence, or acceptance claims made. Clear wording, including a semantic guarantee or recoverable ordinary metonymy, needs no unpacking record.

* **Promise content (`U.PromiseContent`, A.2.3):** what is promised to be made available to eligible consumers — **a promise, not execution** (`U.Work`).
* **Utterance and publication:** identify what is stated and published in the boundary descriptions or faces. Identify any actual speech-act Work under A.2.9 when that occurrence or its instituting effect is claimed; publication alone does not establish such an act.
* **Commitment (individual deontic relation; `U.Commitment`, A.2.8):** whether one actual admitted System or other party is obligated, recommended-as-duty, or prohibited from doing something under an exact constitutive rule and required instituting basis. A system-role kind or assignment may help satisfy that rule's applicability conditions; neither is the duty bearer or the commitment relation. A commitment does not establish responsibility, which needs its own direct domain predicate or a missing-governor result.
* **Permission-looking claim:** do not make `Permission` a bundle part or quadrant. Use A.6.B §4.5 to select one `A6-AW-*` row for each atomic claim and cite its direct object.
* **Performed Work (`A.15.1`):** identify the dated occurrence, performer, Method, time and containing System using the conditions in 4.1. Precise assignment-bound attribution is the separate F.6 claim when needed; its absence or failure does not revoke the Work.
* **Result or consequence (`A.15.1:4.6` dispatch):** only when current, name the exact A.6.1 application/result binding or subject-specific `WorkResultRelation`, A.15.PROD production branch, A.3.4 change, evaluation result, delivery/transfer relation, or acceptance relation.
* **Evidence (`A.10`):** only when a receiving use relies on one of those claims, name the claim-bound evidence path and carrier.

In A.6 terms:

* The **signature** supplies the boundary's declared vocabulary, laws and applicability; it is not itself a promiser or obligor (A.7).
* Deontic claims use A.2.8 for generic prescriptions or separately obtaining individual duties and commitments, and `A6-AW-NORM-GRANT` for the current norm/grant branch. Other permission-looking claims keep the placement and object named by their selected row.
* Classify each atomic operational “guarantee” claim as **L** (truth-conditional law), **A** (entry predicate), **D** (generic prescription, individual commitment, or current right), or **E** (actual exercise, evaluated result, work effect, or measured property with evidence).

To follow the same subject through these claims, start at the consequence the reader needs. For each link back to the undertaking, ask what would establish that link for the same occurrence, parties and terms. Check which later claims a change to this link would defeat. Obtain a separate basis for each effect the performer could have failed to bring about while still doing the Work. See §5.8.

Use **A.6.C — Contract Unpacking for Boundaries** for the expanded account and the same `A.15.1:4.6` dispatch.

#### A.6:4.5 - Where statements go

**What settles the claim? What is its subject?** Before choosing a home for a statement, say what would settle it. Is it fixed by a definition or law, evaluated as an entry condition, established by a governing rule or instituting act, or determined from an occurrence or evidence? Place the claim where the responsible party can check and amend it on those grounds. Use the references in §4.2 for dependencies across the stack. The [classification table in §5.9](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a659---where-statements-go) applies this distinction.

Ask separately what the claim is about. Which item could change and thereby make the claim false or inapplicable? Compare revisions that affect the item, its description and the carrier of the description. If the claim concerns the description or its carrier, identify that subject explicitly. The quadrant does not supply the EntityOfConcern. For a claim with a missing referent, keep the classification if it is warranted but leave the application open.

Check the placement by changing the wording while preserving the claim. Express the relation explicitly so that its kind need not be guessed from a modal verb alone. Conversely, the same verb can express claims that depend on different grounds. In case of doubt, return to the intended action and the source of the constraint (§§4.2.1, 4.4).

* If a sentence combines a duty with an entry condition, split it into (A) a gate predicate (`A-*`) and (D) either a general prescription or a claim about one exact `U.Commitment` borne by an actual System or other admitted party (`D-*` referencing the gate by ID or canonical location). When observability matters, add an E claim only on a separate actual observation or result basis. A need for evidence does not assign a duty to retain it. A system-role kind or assignment may establish applicability only through an independently obtaining rule; neither bears the duty.
* For a mathematical rule, identify what it concerns and when it applies. Name the quantities, objects or events and state which values or combinations satisfy the rule. Write that test as a predicate in L for a definition, law or invariant and in A for an admission condition. If someone must perform the test or enforce its result, state that duty separately in D and cite the predicate (E.8).

#### A.6:4.6 - Classification sanity rules (informative, concept-level)

These are *writing diagnostics*, not tool requirements.

- **An RFC keyword is used as an obligation operator inside a Definition, invariant or admissibility predicate** → separate the D obligation from the L/A claim; write the definition or entry condition as a predicate.
- **`E-*` with no exact actual occurrence or evaluated predicate, or with a carrier but no evidence relation for the claimed use** → incomplete effect/evidence claim. Ground Work through A.15.1 only when it obtains; otherwise use A.3/A.3.4 or the exact interaction or causal-use pattern. A carrier supports the claim but does not create the effect.
- **A duty expressed only by reference to an entry condition.** What must the bearer do? Enforcing the condition and supplying what it calls for are different actions (§5.5). State the required action and cite the `A-*` condition and any `L-*` definition by ID or canonical location. Repeating them risks changing the rule.
- **A face adds a claim.** Classify it and add it at its canonical source before publishing the face. Put definitions in L, entry predicates in A, duties and rights in D, actual decisions, exercise and findings in E. Commentary can explain existing claims.
- **“The system must …” with no basis for “must”.** Follow the proposed behaviour into use. Find whose work depends on it and how. For a claim about a request, identify who asked for what. For a design claim, find what the design specifies. For a prescription identify the rule. For an individual commitment establish the actual bearer and constitutive basis under A.2.8. State an actual `E-*` behaviour claim separately when the evidence supports it. A service label, system-role kind or assignment establishes none of these by itself.

#### A.6:4.7 - Use the claim dependencies to judge a boundary change

Start with the receiving use: which clients, operations and observations must continue to work, under which conditions? Read the existing boundary claims and the proposed change against that use. The stack makes the different constraints findable; compatibility depends on their content and connections.

1. **Recover what the receiver relies on.** Include the meaning of inputs and results, admitted inputs, relevant interaction order and state changes. Add a duty, grant or evidence requirement when this use depends on it. Preserve the conditions and exceptions attached to each claim.
2. **Identify what changes.** Distinguish changing a definition, an admission condition, normative content, an implementation or an observation method. A change can affect several of these. Use the claim references to follow the consequences to the receiving use, including an A predicate that consumes a current D grant or E finding under A.6.B:6.4.
3. **Compare the old and proposed behavior in that use.** For a replacement offered to existing clients, determine whether previously admitted inputs remain admitted and whether the results, interactions and state changes still satisfy the old claims. When representations differ, state the correspondence used for this comparison. A stronger entry condition can exclude an old valid call; a weaker result condition can remove a property its client needs. Preserving a protocol or mutable state also requires its own sequence, history and progress conditions. See §5.2 for changes to input and result conditions.
4. **Establish the affected claims on their own grounds.** A declaration comparison can establish a conditional compatibility argument. Claims about an actual implementation, obtained grant, observed result or retained evidence need their corresponding grounds. A change to the means of observation can defeat a required check without changing the operation. When several providers can change their reports, use §4.7.1 to decide how to divide the work of preserving the evidence.
5. **Choose and communicate the continuation.** Preserve the old boundary, adapt the receiver or supply an adapter with a justified correspondence, or expose a changed contract and its affected uses. Reuse unaffected claims and evidence while their conditions hold. Keep an unresolved compatibility premise explicit. If the goal survives but the old request does not, [can the client issue a different request?](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6148---state-comparison-claims-among-mechanism-declarations)

Keep a concise description that carries these dependencies. For one operation whose meaning and use are already clear, its existing preconditions, postconditions and invariants can supply the comparison. A protocol specification can carry the interaction constraints; a policy and its evaluation interface can carry an authorization decision. Add the L/A/D/E organization where connected semantic, admission, governance and evidence claims otherwise obscure what a change affects. The labels organize those claims; the relevant contract, protocol, policy or subject Method supplies the preservation test.

**What would an old client see after a change of state?** Where the old terms govern a mutable object, relate each legal replacement state in scope to the state it represents for the client. Check that the old invariant holds there. For a live transfer, can you provide a replacement state for every starting state you undertake to carry over, with its outstanding obligations? Mapping new states back to old ones does not supply that transfer. Group the possible starting states by what the agent choosing the transfer instruction can tell apart in time. For one transfer decision, retain in each group the instructions that can be used in every member and that preserve the required state and obligations in every allowed outcome. With independent choices, one such instruction per group gives a transfer rule. To use it, show how to select and carry out the instruction in time from the available information and means. If none remains in a group, no choice based on that information alone can work. If some starting state admits no such instruction even on its own, what means or terms would have to change? If each state admits an instruction but the group has none in common, what could the chooser learn before committing? Include possible silence and test each resulting group with the time and means left for the transfer.

At each related state take any request the old terms admit. The replacement must admit it. Check every result it can give, including exceptions, and the resulting state against the old guarantee for that request.

**How can we find such a correspondence?** For a finite model of successive calls, list all pairs of old and new states that could correspond under the required meanings and obligations. Include in the states everything that constrains the next call. In each pair try every request the old terms admit there. Strike out the pair if the replacement excludes such a request or if some possible response and change of state lack an allowed old response with the required meaning and a successor pair still on the list. Include failures. Repeat until nothing changes. Every deletion is forced for a correspondence of this kind. Either an admitted call was lost or a match would have needed a pair already ruled out or an outcome the old terms never allowed.

Check coverage of the required states, starts and transfers above. From any surviving pair, each call and response can now be matched while leaving another such pair for the next call. This proves the comparison for any finite number of completed calls. A match can depend on the response. If each replacement state needs one fixed interpretation, choose a single old state for each from the surviving pairs. Repeat the test with just those pairs, including the coverage check. If the choices fail together, try another assignment before rejecting the replacement. Check separately that calls finish where required and that changes between calls are allowed. A runtime check reports on the calls and conditions it actually checked. It does not settle this comparison for all calls.

**What may never change between observations?** A restriction on how one state can follow another is not just a condition on each separately. Include changes by other clients and operations unavailable through the old interface. For a requirement relating any earlier observation to any later one, retain the earlier value and follow all permitted intervening steps. For a finite chain of steps, when every intervening state has the required interpretation and the relation is reflexive and transitive, it suffices to establish it across every step: the comparisons then compose. Otherwise compare the two ends even when every neighbouring pair passes its own check. [What could a new operation invalidate?](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a652---payment-processing-system-and-its-api-boundary)

**Can a change of handler or message order break the comparison?** On each old input, which effects can escape to the caller, which handler takes control and what work has already been done? Follow the continuation after a declared operation. Can it be abandoned, resumed or resumed again? Which handler will see the next operation? Compare the resulting work, including failures and side effects, with what the old terms allow. A restriction to at most one resumption does not ensure even one, nor does it rule out another invocation of the whole operation.

For a protocol, recover who can choose the next message and what each participant can know by then. At a branch, a recipient must be ready for every alternative still available to the sender. A sender substituting for another may not introduce an alternative its peer cannot handle. Narrowing the sender's choice can itself break a promise to leave that choice to a client. [Trace the client’s choice all the way to its effect](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed), including on a retry. Check each continuation under the actual rules for delivery and buffering. When relying on a global description, establish how each participant's behaviour conforms to its part in it.

**What kind of progress is promised?** At each reachable stage check for a message the recipient cannot accept, for a stop with work still pending and for a pending action that a continuing run can postpone forever. These are different failures. In a finite graph of complete states, mark one pending request and follow transitions that leave that request pending. Without scheduling restrictions, a reachable cycle in that part can repeat forever. Conversely, any infinite postponement there revisits a state, so such a cycle must exist. Check for a stop with that request still pending in the **full** graph. A state whose only exit fulfils it is not such a stop. Repeat for each protected request. Under a scheduling assumption, establish which infinite runs are allowed. Eventual communication between two parties need not deliver a particular answer or meet a deadline. [Compare retries in §5.2](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a652---payment-processing-system-and-its-api-boundary).

##### A.6:4.7.1 - Which sources of evidence can change independently?

A recipient may need several reports to establish one fact. Replacing any one report while keeping the rest can preserve that ability. Could several replacements together destroy it? Before choosing implementations, decide which differences to preserve and where.

**What did the earlier observations let someone establish?** Start with a case where they settled a question. Which other cases would defeat that finding or make the test inapplicable? Keep those alternatives even if the old evidence did not settle the question in them ([A.4 §4.2](../05-part-a---kernel-architecture-cluster/38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a442---which-departures-from-the-design-could-a-replacement-instrument-miss)). Could one of those alternatives now give the same evidence by the recipient's deadline? If so, an observation the client relied on may have been lost even though the operation still works. Repeat for each finding the client relied on. Set aside alternatives the client can already rule out in time without these reports.

First establish that the changes leave the relevant cases and the recipient’s other evidence fixed. If they do not, [derive the possible runs](../05-part-a---kernel-architecture-cluster/32-a-3-3---u-dynamics-state-space-and-transition-law-episteme.md#a33441---construct-the-state-and-allowed-continuations) and observations again. If the change could erase evidence about the original state or action, [work out when and how to secure that evidence](../09-part-c---kernel-extension-specifications/59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie42---when-would-we-lose-a-way-to-act-or-to-find-out) while it is still available. Check the resulting behaviour against §4.7. To [judge an earlier performance under a changed rule](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule), use what can still be established about that performance.

**To preserve the answer or the earlier findings**, ask: can each source choose any replacement independently in every case? In each case, does that choice fix what arrives from that source? Can the client identify each contribution and its version in time? Under [these conditions and the others in A.6.RO §4.3](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro43---which-source-must-preserve-each-distinction), find which source can keep each distinction through all its replacements. Otherwise [compare the evidence across possible combinations](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same) before [deciding which to allow](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose).

**To enable action**, [find a permitted move](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same) that works throughout each group the client cannot distinguish in time. This can succeed even when some earlier finding is lost. Establish which results and choices the client was entitled to rely on.

Take the surviving choices back to §4.7. Can the client still use the reports in time, with the program or procedure they must actually use? Check the terms that would keep the choices within that range ([A.6.C §4.3.1](04-a-6-c-contract-unpacking-for-boundaries.md#a6c431---could-everyone-keep-their-promises-and-still-leave-the-recipient-unable-to-decide)). See §5.4 for a loss detectable only when the replacements are tried together.

### A.6:5 - Archetypal Grounding

> **Informative.** Worked examples for learning the L/A/D/E claim-classification discipline; they do not add requirements beyond A.6:7.

#### A.6:5.1 - Apply the same classification to different boundary subjects

The payment and evaluation cases below distinguish declaration, admissibility, governance and actual effect or evidence claims. Classification determines where a claim belongs; its subject pattern determines whether the claimed object or relation obtains. Keep that object distinct from the episteme stating the claim and its publication carrier. For an E claim without a performer, classify the spontaneous change in A.3.4 §5.2 separately from any observation of it.

#### A.6:5.2 - Payment-processing System and its API boundary

**System:** the payment-processing System supplying the “Payment Authorize” service. A merchant asks what an approval message establishes about a particular payment. First recover what `APPROVED` means under the applicable rule. Then ask what establishes that this request received such a decision under that rule. If the question concerns the actual reservation and the message alone leaves it open, look for the transaction evidence that settles it.

* **Signature layer (A.6.0).**

  * Vocabulary: `PaymentRequest`, `AuthDecision`, `MerchantId`, `Money`, etc.
  * Law: when the service sends an `APPROVED` reply it holds the requested amount for this request, and `reservedAmount` reports that amount.
  * Applicability: bounded context “Payments Authorization”.

* **Mechanism layer (A.6.1).**

  * Admissibility gate: request is admissible iff `tokenValid ∧ merchantActive ∧ amountWithinLimit`.
  * Boundary transport details: HTTP headers and idempotency-key carriage. Declare canonical currency-conversion operations under A.6.1.
  * The local Audit and observability section specifies required evidence carriers (e.g., `AuthorizationRecord` event, log entry) and their fields, correlation IDs and retention class. Retention prescriptions and claims about individual retention duties remain in D.

* **Actual occurrence and work layer.**

  * The payment-handling occurrence is `U.Work` only when its actual performer first has the A.13 core and A.15.1 independently admits the occurrence from its Method, time, containing System, and other required direct facts. The A.13 basis includes the assignment in force. Use F.6 if this account must also establish that the performer handled this payment under that assignment. Failing to establish that link alone leaves the Work intact. Recheck any admission premise the finding undermines.
  * The ledger reservation change, event emission, timer transition, or retry effect is a separate actual-occurrence claim under A.3/A.3.4 or its interaction or causal-use pattern. Check each effect separately: knowing that the payment Work occurred does not show that the ledger changed, an event was emitted, or a retry happened.
  * Traces, logs, and metrics enter an A.10 evidence path for the effect being relied on; carrier presence creates neither Work nor change.
* **Publication faces (MVPK).**

  * PlainView: narrative for stakeholders (what the service promise is, in plain terms).
  * TechCard: signature or mechanism details (types, error codes, version policy, admissibility predicate refs).
  * InteropCard: machine‑exchange oriented boundary details (canonical field names, schema refs, transport bindings).
  * AssuranceLane: evidence bindings (which carriers exist, how to adjudicate `E-*` claims, retention and access duties by reference).

**Effects-and-handlers analogy.** In this software example, the signature exposes the operation interface. A.6.1 governs declared operation semantics and the separate realization relation; the realizing entity supplies the concrete handler implementation. Suppose the processing code requests an audit entry after approval. Here a deep handler records the approval and handles the audit request when it resumes the processing code. It writes the entry. A shallow handler returns the same approval but resumes the code under a handler that acknowledges the audit request without recording it. The reservation law can hold under both. If a client relies on a retrievable entry, the second arrangement fails that use (§4.7).

**Classification example:**

* “A request is admissible iff `tokenValid ∧ merchantActive ∧ amountWithinLimit`” belongs in Quadrant A (the declared admissibility gate).
* “Clients MUST include Idempotency-Key” is a D prescription. If an admission rule also requires that header, reference that rule’s predicate; the three-condition predicate above does not include it. An obtaining individual `U.Commitment` additionally needs the actual bearer, constitutive rule, instituting basis and direct predicate under A.2.8.
* “System emits AuthorizationRecord” is ambiguous between a generic emission rule and an actual event report. Only the actual-event reading belongs in E, with its occurrence basis supplied; the wording alone does not choose that reading.

**Changing this API.** Suppose the proposed replacement keeps the fields and the three-condition admission predicate above, but changes `APPROVED` to mean only that a request was queued. Apply §4.7 to an existing client that relies on the stated reservation law. The new meaning no longer guarantees a reservation at response time, so preserving the message type is insufficient for this replacement. Keeping `APPROVED` for an actual reservation preserves this claim; introducing `PENDING` calls for a further check. The old merchant ships on approval and rejects any other reply. If the new service sends `PENDING` and later makes a reservation, the merchant can abandon the order while the service holds the money. To permit that branch, agree who awaits the decision, when they can cancel and how the service learns of cancellation. Other compatibility conditions remain to be checked.

Alternatively, suppose the replacement adds `hasHeader(Idempotency-Key)` to the admission predicate. The existing D prescription already requires that header, but the old A predicate admits requests without it. For clients promised the old admitted-input set, the added condition is a restriction. For a use explicitly limited to requests that already carry the header, this restriction excludes no additional input. The compatibility conclusion therefore names the receiving population. Changing only the `AuthorizationRecord` schema instead returns to its consumers and evidence links; it need not change either the reservation law or admission rule.

**Can we send the approval sooner?** Suppose the service always waits for the merchant to receive the authorization record before sending approval. The terms require both deliveries but leave their order open. Once the money is reserved, could we send the two together? The merchant looks up the record on approval. Either delivery can now arrive first. To use the earlier reply, could the merchant ship on approval alone and match the record later by request ID? Check what shipping requires, that the match can still be made and that it will be in time. If the record itself is required to authorize shipment, an earlier approval alone cannot advance it (§4.1).

**Can another client undo the guarantee?** Suppose the terms also require a reservation to stay in place until settlement or an authorised release. The replacement tracks provisional and confirmed reservations separately. Both count if both hold the money. On migration, every existing hold needs a corresponding hold, including its outstanding release conditions. A total alone could leave open which merchant the reservation protects. Require the account and request references if the transfer otherwise cannot tell where to put the hold. A new housekeeping operation can erase a provisional hold before either event. Balances may be valid both before and after erasure, and every initial approval may have reserved the correct sum. Yet a merchant who relied on the hold can now lose it. Either protect both kinds of hold from that operation or change the undertaking (§4.7).

**What if a reply goes missing?** For each attempt, a handler in the merchant's program resumes its waiting computation once, with a decision or a timeout. If the merchant submits the request again, the service could still reserve the amount twice. To promise one reservation per request, check which attempts the service can recognise as the same request and what the retry does to the first hold. While the reservation stands, returning the first approval on each retry can still leave a cycle of lost replies and fresh attempts. After a valid release, that same reply would report a past approval. It could no longer serve as a new `APPROVED` reply under the stated law. If receipt is promised, what rules out endless retries?

#### A.6:5.3 - Published evaluation protocol

**Episteme:** A published “Model Evaluation Protocol” for a safety‑critical classifier.

* **Signature layer:** names operations such as `Evaluate(model, dataset) → Report` and states metric definitions (AUROC, calibration error) as Laws. A.6.1 governs the corresponding operation declaration and its argument/result meanings.

* **Mechanism layer:** the entry predicate requires the declared dataset/license condition, measurement-environment constraints and pinned seeds. Classify a separate institutional permission claim under its own `A6-AW-*` branch when one is made.

* **Deontics and commitments:** the protocol may prescribe that reviewers use dataset vX.Y and that authors publish MVPK faces and cite the measurement environment. If an organisation has an individual review-SLA duty, identify that actual admitted System or other A.2.8 party as bearer and establish the direct `U.Commitment` predicate. Any system-role classification or assignment remains a separate possible applicability ground.

* **Effects and evidence:** the dated evaluation run is a Work occurrence only when A.15.1 grounds it; its result episteme, any model or dataset change, and the report publication remain separate. Report files, logs, hashes, and trace IDs support the selected claims through A.10 but create none of those occurrences or results.

* **Multi‑view (MVPK face designators):**

  * PlainView for decision makers: what this protocol means for assurance.
  * TechCard for engineers: metric definitions named by value, admissibility predicates, and a clearly marked **Norms-and-commitments** section (D‑claims) for governance.
  * InteropCard for exchange-oriented consumers: conceptual field names, anchors, and schema references.
  * AssuranceLane for auditors: evidence map (which carriers support which occurrence claims) and adjudication steps keyed by `E-*` IDs.

This protocol description connects metric definitions with conditions for an evaluation and interpretation of its report. The signature stack keeps those claims available to their different uses.

**Where did the qualification go?** The TechCard ties an evaluation result to vX.Y under the specified measurement conditions. The PlainView says that the model meets the threshold in use. A model can pass on vX.Y and fail on the intended population. Unless a separate source supports the broader claim, restore the data and conditions to the decision maker’s answer. If a translator uses one term for both populations, send the qualification separately or withhold that conclusion. Both faces could have displayed the same number (§4.3).

#### A.6:5.4 - Example of two replacements that work separately and fail together

Suppose the evaluation in §5.3 compares each of its two metrics with a fixed limit. For a particular run, the reviewer needs the reported answer to each question. Did the first metric meet its limit? Did the second? All four combinations are possible. Two reporting systems read the same evaluation result. Each currently sends both answers. All versions include the run identifier. The reviewer has no other evidence and knows which versions sent the reports. Both reports arrive in time.

Each provider proposes to send only the first answer. Either change works while the other system still sends both. Hold the run identifier fixed. Consider two possible results with the same first answer and different second answers. If both providers change, the reviewer gets identical reports in these two cases.

**How to design a compatible change.** Suppose the first system will always send the first answer. That separates every pair of cases where the first answers differ. For the remaining pairs, hold the first answer fixed and vary the second. What could the second system report that would change each time? It could send the second answer. It could also report whether the two answers agree. That report also changes whenever the second answer alone changes. The reviewer can copy the first answer on agreement and reverse it on disagreement. The two providers can now change versions independently.

**What if the reviewer learns the version too late?** Now allow both ways of shortening the second report. Suppose the first system sends just the first answer, “no”. The second sends “yes”. If it sent the second answer, that answer was yes. If it reported agreement, the second answer was no. A version identifier delivered after the review cannot settle the question in time.

**Back to the receiving use.** Recovering both answers establishes what the evaluation reported. To establish who selected the criteria, who ran the evaluation and who used its result, follow the evidence for each claim (§4.4). If a correction could have supplied the answer, recover the first assessment. What had reached the evaluator by then, and what did the evaluator do with it (C.44 §4.6)? To reconsider the proposed reporting freedoms, return to §4.7.1.

#### A.6:5.5 - Which requests should appear in the audit?

Apply §4.2 to the policy before looking for evidence. Consider a sentence combining a “MUST”, a gate predicate and a statement about logging.

*Before (mixed, not classifiable yet):* “Clients **MUST** include header `X`; otherwise the request is invalid and the system logs `NotAdmissible`.”

*Recovered source clauses:*

* “Clients **MUST** include header `X`.”
* “If a request lacks header `X`, the request is invalid.”
* “If a request lacks header `X`, the system logs `NotAdmissible`.”

Recover the intended invalidity/admissibility meaning before fully classifying the second clause. Does the third clause describe how the system behaves or prescribe what it must do? Neither reading reports a particular occurrence. Below we add a prescription explicitly.

*Additional hypothetical illustration.* Suppose a separate boundary policy defines invalidity here as failure of the entry condition below and adds an implementer duty to the quoted Clients duty. Also suppose the observation stated in `E-OBS-1` occurred in this hypothetical case:

* `A-AC-1` (Quadrant A, Mechanism.AdmissibilityConditions): `hasHeader(req, "X")` is a necessary entry condition.
* `D-CL-1` (Quadrant D, Norms-and-commitments): “Client implementers **MUST** include header `X` in each request to this boundary (`A-AC-1`).”
* `E-OBS-1` (Quadrant E, Evidence-and-carriers): “For the selected request `req` lacking header `X` (`A-AC-1`), the system logged `NotAdmissible`; the observer recovered its `AuditLogEntry{code="NotAdmissible"}` in the audit stream.” What establishes the logging rule? How can we check the other requests?

**Whose task is it?** A duty to “satisfy `A-2`” in §5.9 would be ambiguous. Rejecting a request without `X` respects the entry condition. It does not supply the header. Apply §4.6 to separate the duties. An investigator needs the log to check what happened. That need does not itself assign a duty to keep it.

**Example of checking a claim about one request.** Following §4.1.1, suppose a request register (`Carrier.AuthorizationRecord`) lists each attempt and whether it carried header `X`. Within one trace the register assigns each attempt a distinct `requestId`. The audit log uses the same identifiers. The auditor checks for an entry bearing that pair of identifiers and the required code. The policy’s `D-LOG-1` requires logging `NotAdmissible` for every attempt lacking `X`, even one admitted in error. `D-RET-1` governs retention.

```
AssuranceLane:
  viewRef: <ViewId>
  viewpointRef: <ViewpointId>
  boundaryRef: <BoundaryId>
  version: <SemVer or revision>
  evidence:
    - E: E-OBS-1
      carrierRefs: [Carrier.AuthorizationRecord, Carrier.AuditLogEntry]
      measurement:
        conditions: "on every request lacking header X (A-AC-1)"
        vantage: "Operator and auditor pipeline"
        correlation: ["traceId", "requestId"]
      adjudication:
        check: "For each attempt lacking X, look for NotAdmissible with the same traceId and requestId."
        criteriaRef: "D-LOG-1 (apply to the request in E-OBS-1, §5.5)"
      references: [A-AC-1, D-LOG-1, D-RET-1, Mechanism.AuditObservability]
```

Two attempts in one trace could both lack `X` while only one has a log entry. Matching on `traceId` alone would associate the entry with both. Start with all requests lacking the header, including any the system failed to reject. Keep attempts without a match in the comparison. If no entry matches, could sampling, delay or loss explain its absence? Before concluding that the system failed to log the event, show that any such entry would have been visible to the auditor. To claim complete coverage, also establish that the register covers every relevant request.

If the two attempts require distinct entries and the complete log for them has just one, one is missing. Even without the request IDs we could establish that shortfall. To identify the affected request, check the correlation keys and their use under §4.1.1.

#### A.6:5.6 - Does a service level imply a penalty?

> **Informative example: guarantee, SLA, measurement and enforcement.**
>
> *Before (mixed contract prose):* “The service **guarantees** 99.9% availability per calendar month and **MUST** keep p95 latency under 200ms; breaches are penalized; operators **SHALL** alert on violations.”
>
> *Recovered source clauses:*
>
> * “The service **guarantees** 99.9% availability per calendar month.”
> * “The service **MUST** keep p95 latency under 200ms.”
> * “Breaches are penalized.”
> * “Operators **SHALL** alert on violations.”
>
> Recover the guarantee's meaning and bearer, the measurement and acceptance basis, and the breach trigger, penalty and applicable parties. Use **A.6.C** for the unresolved contract meanings and **A.6.B** to classify the resulting atoms. The split alone does not settle them.
>
> *Additional hypothetical illustration.* Suppose a separate policy identifies Provider and the service being measured, states the exclusions and workload `W`, defines the availability and latency metrics, and sets the two criteria in `D-SLA-1`. It requires paging within five minutes of a breach. The following E-claims assume that the stated evaluations and observation occurred in this hypothetical case; the alert observation concerns a separate violation case.
>
> * `D-SLA-1` (D). Under the stated exclusions Provider **SHALL** maintain monthly availability of at least 99.9% and p95 latency below 200 ms under `W`.
> * `E-SLA-AVAIL-1` (Quadrant E, Evidence-and-carriers): “The evaluation of the observed calendar month `T` reported `availability ≥ 0.999`, with measurements recorded in carrier `UptimeProbeSeries` from viewpoint `VP.ExternalMonitor`.”
> * `E-SLA-LAT-1` (Quadrant E, Evidence-and-carriers): “The evaluation under workload `W` reported `latency_p95 < 200ms`, with measurements recorded in carrier `LatencyMetricSeries` from viewpoint `VP.Client`.”
> * `D-OPS-ALERT-1` (D). Operators **MUST** page within five minutes of either `D-SLA-1` breach.
> * `E-ALERT-1` (E). A separate breach record identifies the incident and breach time. `AlertEvent{incidentId,ruleId,firedAt,target}` names that incident, when the rule fired and its intended target. Compare the operator’s page time with the breach time. Firing alone establishes neither paging nor receipt.
>
> These added policy and observation premises do not resolve the original guarantee, duty bearer or penalty clause.

**Can we decide from two p95 reports?** Suppose the latency test uses the observation at rank ⌈0.95n⌉ in increasing order. Two sites each report twenty requests under `W`. At the first all took 100 ms. At the second eighteen took 100 ms and two took 300 ms. Their p95s are 100 and 300 ms. Together the 38th time is 100 ms, below the limit. Now at the second site replace three of the 100 ms readings by 50, 50 and 200 ms. Each site's count, sum and p95 stay the same. The 38th time is now 200 ms, which fails the strict test. By §4.1.1, ask instead for the count below 200 ms and total count at each site, checking that the sites partition the same eligible workload. For N requests the verdict is positive exactly when at least ⌈0.95N⌉ fall below the limit. For this verdict the counts suffice. They need not tell us the actual p95.

Return to §§4.2 and 4.4. Even if both measured results meet the written limits, which workload and exclusions govern the promised service? The alert record for another incident cannot settle that question.

#### A.6:5.7 - What could approval establish about rollback?

Suppose the reviewer sees a badge reading “API-7 approved for production”. The observation establishes what appeared there. The following examples are informative. They separate authority wording from the evidence, assurance, commitment, gate-passage, or Work claim being made.

*Before (mixed):* "This API is approved for production use and guarantees safe rollback."

*Recovered source clauses:*

* “This API is approved for production use.”
* “This API guarantees safe rollback.”

Recover the approval's direct object and ground under the applicable `A6-AW-*` row, and the rollback subject and safety predicate. Both source claims remain unresolved until that meaning is supplied.

*Additional hypothetical illustration.* Assume supplied signature vocabulary defines the API operation and rollback terms; a separate boundary policy gives the request-admission predicate, policy window and exclusions. It requires the provider to enforce that predicate. Suppose the reviewer also saw the approval badge. For `E-API-1`, additionally assume that a named evaluation of an independently identified rollback occurrence reported success under a stated success criterion and observation basis:

* `L-API-1` (Quadrant L): the API operation and rollback terms are defined in the supplied signature vocabulary.
* `A-API-1` (Quadrant A): a request is admissible only under the named subject, action, object, context, and policy-version predicate.
* `D-API-1` (Quadrant D): the policy requires the provider to enforce `A-API-1` within the stated window and exclusions. If the claim is instead that one actual provider or operator bears this duty, cite its separately instituted A.2.8 commitment.
* `E-API-1` (Quadrant E): the named evaluation reported rollback success under its stated success criterion. Possible evidence inputs include the named work traces, audit records, or metrics. A gate decision carrier may support the gate-passage claim; rollback execution needs its own occurrence and evidence basis.

In this additional case, `A-API-1` applies `A6-AW-GATE`. The observation of the approval badge is an `A6-AW-SOURCE` claim; any further approval claim needs separate classification and grounds. The original production approval and safe-rollback guarantee remain unresolved. A success result alone does not establish the unspecified safety claim.

**What if the deployment changes?** The badge is still there. This time the operator has an access decision for the earlier build. The new build followed removal of the operator from the release group. Policy requires a decision from a single state of group membership and permissions at least as recent as this build's publication. The old decision predates the removal. Obtain another for this operator and build. If this route requires membership and the operator is still outside the group in the state used for the new decision, this route fails. Check the remaining rules before predicting the answer. Even a fresh `Allow` decision does not establish rollback safety (§4.2.1).

Apply §4.2.1. “Deploy because it would reduce harm” calls for a separate causal argument under C.28. Even a sound argument for that consequence would leave open who may deploy and whether the gate passed.

#### A.6:5.8 - From a promise to a deployment

**Optional-object example.** `SVC-DEPLOY-1` states promise content. Admitted system `ReleaseManager-4` performs `SA-4711 : U.SpeechAct` under `ReleaseManager-4@ReleaseShift`; the exact policy may institute `COM-4711 : U.Commitment` or `PER-4711 : GrantedPermissionRelation@Context`. Later admitted system `Operator-7` performs `DeployRun-4711 : U.Work` under its covering assignment.

If the application returns `ReleaseArtifact-4711`, cite the exact A.6.1 application and result binding. To claim the artifact as a result of `DeployRun-4711`, establish the applicable `WorkResultRelation` for that run and artifact. For delivery, establish the separate transfer relation defined by the pattern governing that artifact. For acceptance, identify the acceptance relation, its participants and the facts its rule requires ([A.15.1 §4.6](../07-cluster-a-v---constitutional-principles-of-the-kernel/16-a-15-1---u-work-dated-performed-work-occurrence.md#a15146---route-a-result-or-consequence-without-folding-it-into-work)). Include a verdict or evaluation result where required. Identify dated evaluation Work when the claim depends on that occurrence.

An A.10 path may support whichever one of those claims is relied on. Omit every absent object: the Work can occur without a result, delivery, acceptance, or evidence-use claim.

Return to §4.4. The deployment took place. Has the transfer occurred? Find the event and the rule that establish it. Does acceptance require the recipient to have received the artifact? If the rule allows another route, test that route too.

#### A.6:5.9 - Where statements go

> **Informative.** Classification examples for learning the discipline; they do not add requirements beyond A.6:7.

The table below uses near‑everyday spec phrases. The same visible words appear in different quadrants depending on what they *do*.

The `A.7 primary layer` field below identifies the claim's EntityOfConcern, with its kind when needed; it is not a layer selected from the quadrant. The concern may itself be a Description episteme or publication carrier and remains separate from the episteme carrying the claim.

| ID | Example statement (typical wording) | Matrix quadrant | Put it under… | A.7 primary layer |
| --- | --- | ---: | --- | --- |
| `L-1` | “`op f` is **defined iff** `P(x)` holds.” | L | Signature → **Laws** (`Definition:`) | Operation `f`; the relation of `x` to `f` is unresolved |
| `L-2` | “For all requests, `idempotencyKey` is **unique** per subject.” | L | Signature → **Laws** (`Invariant:`) | Requests' `idempotencyKey` values; the request population and `subject` are unresolved |
| `A-1` | “The mechanism may be applied only if `tokenValid`.” *(rewrite as predicate: `admissible(req) implies tokenValid(req)`)* | A | Mechanism → **AdmissibilityConditions** (entry gate) | Entry predicate `admissible(req) implies tokenValid(req)` |
| `A-2` | “A request is admissible only if header `X` is present.” | A | Mechanism → **AdmissibilityConditions** (mechanism entry case) | Request-entry predicate requiring header `X` |
| `D-1` | “Client implementers **MUST** include header `X` in each request (`A-2`).” | D | Generic prescription. An individual duty additionally requires the bearer and commitment under A.2.8. | The rule requiring `X` even on requests that would be rejected. |
| `D-2` | “Authors **MUST** publish a versioned MVPK face for this boundary.” | D | Conformance Checklist and publication norms (authoring plane) | Normative rule requiring authors to publish this boundary's versioned MVPK face |
| `D-3` | “Operators **SHOULD** rotate keys every 90 days.” | D | Norms: state the prescription; if an individual duty is claimed, identify its actual bearer, direct A.2.8 predicate, and any separately obtaining system-role assignment used only for applicability | Normative rule recommending that operators rotate keys every 90 days |
| `D-4` | “Implementers **MUST** expose audit‑log carriers via endpoint `/audit`.” | D | Norms-and-commitments (exposure duty) *about carriers* | Normative rule requiring implementers to expose audit-log carriers via `/audit` |
| `D-5` | “The vendor commits to `99.9%` availability over window `T` (SLA).” | D | Commitments and SLA: identify the actual admitted vendor System or other A.2.8 party as duty bearer, the direct commitment predicate, constitutive rule, required basis, window, and exclusions; any system-role assignment is only a possible applicability ground | The vendor's individual availability commitment |
| `E-1` | “`LedgerBalance-L17` changed from 80 to 65 across interval `T` under the stated account-continuity rule.” | E | A.3/A.3.4 actual transformation claim; no Work is inferred from the delta alone | Change of `LedgerBalance-L17` across `T` |
| `E-1-EVID` | “`AuditRecord-L17` evidences `E-1` for audit use under the stated source, window, and A.10 path.” | E | Evidence relation and carrier for the already named change | A.10 support relation from `AuditRecord-L17` to claim `E-1` for audit use |
| `D-6` | “Operators **MUST** retain audit‑log carriers for 30 days.” | D | Retention policy (deontic) *about carriers* | Normative rule requiring operators to retain audit-log carriers for 30 days |
| `E-2` | “For a separate evaluation, the measured `latency_p95` was `≤ 200ms` under workload `W` using measurements recorded in carrier `LatencyMetricSeries` from collector `C`.” | E | Measured-property claim with measurement conditions; subject unresolved | Entity whose latency is measured: unresolved; `LatencyMetricSeries` is the measurement carrier, not that missing referent |

Apply §4.5. “Shall” may state a duty or introduce a condition for admission. “Guarantees” can report a commitment or a measured property. For “the service shall respond”, recover the service provider, meaning of the promised response, bearer and instituting basis before attributing an individual commitment. In `E-2` we know where the measurement was recorded. We still need to know whose latency was measured.

### A.6:6 - Bias-Annotation

* Explicit classification can make a small repair needlessly elaborate. Use a register or additional publication face only when the receiving work needs it.
* For an effect, establish what changed. To attribute the change to Work, establish the performance and its contribution separately (§4.1). The seedling in A.3.4 §5.2 illustrates how to identify a change without attributing it to a performer.
* An audit-oriented description can emphasize carriers over what happened. Establish the occurrence or finding and then the evidence relation needed for reliance.

### A.6:7 - Conformance Checklist

| ID                                       | Requirement                                                                                                                                                                                                                                                                                    | Purpose                                                             |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| **CC‑A.6.1 (Stack declaration).** | A conforming boundary description **SHALL** identify placements for the claims it makes, distinguishing declaration, mechanism, governance, actual-occurrence/consequence/evidence and publication uses when present. A dated Work claim **SHALL** remain separate from any application result, production, change, delivery/transfer, evidence, or acceptance claim selected through `A.15.1:4.6`. | Preserves the distinct claims without requiring absent objects or intrinsic Work outputs. |
| **CC‑A.6.2 (Square discipline).** | A conforming boundary description **SHALL** classify each atomic claim by its job and recover its own adjudication conditions under A.6.B. Every permission-looking claim **SHALL** cite one selected `A6-AW-*` row (A.6.B §4.5) and that row's direct object; the selected subject pattern or kind of direct object alone never sets the quadrant. | Makes one actionable choice replace repeated permission catalogues. |
| **CC‑A.6.5 (Actual-occurrence, description, and carrier separation).** | An `E-*` claim **SHALL** identify the exact actual occurrence or evaluated finding under its subject pattern and **SHALL NOT** infer Work merely because change or a carrier exists. Any carrier used for reliance **SHALL** enter the exact evidence relation. | Preserves non-Work change and blocks carrier-as-effect errors. |
| **CC‑A.6.6 (Viewpoint accountability).** | Every published MVPK face use **SHALL** identify the selected episteme and bounded reader/use. When `U.View` membership or viewpoint identity is used, the face **SHALL** identify the exact `viewpointRef`. `U.View` membership requires E.17.0 conformance. Normative face content **MUST** cite canonical L/A/D/E claims by ID or canonical location and name their direct objects; meaning-preserving prose may explain them. Face content **MUST NOT** introduce a new commitment or any new object or claim selected through `A6-AW-*`. | Preserves viewpoint discipline without letting a publication face create governance or permission claims. |
| **CC‑A.6.6a (MVPK face‑kind discipline).**  | A publication that claims MVPK alignment **MUST** use E.17’s declared `publication-face kind` values: **publication face/form** and **interop publication form**. `PlainView`, `TechCard`, `InteropCard`, and `AssuranceLane` are face designators, with profiles selected under E.17. A publication **MUST NOT** introduce additional MVPK face kinds. Local “cards” may exist only as headings or sections inside the selected faces. | Aligns with MVPK and publication-face or publication-form discipline; prevents new‑face drift.            |
| **CC‑A.6.7 (Contract unpacking).** | When ambiguity in “contract”, “guarantee”, “permission”, or “promise” language changes interpretation or use, a conforming text **SHOULD** use only the live A.6.C questions for the object split and `A.6.B:8.4.1` for classification. Promise content, instituting speech-act Work, commitment or grant, dated performed Work, application/result binding, production, delivery/transfer, evidence, and acceptance **MUST** remain independently optional objects under their subject patterns. | Stops agency attribution and result/output rebundling. |
| **CC-A6-CAUSAL-DEONTIC-SPLIT (Causal/deontic split).** | When causal support and authority wording share a sentence, a conforming description **SHALL** use C.28 for the causal-use question and route each permission-looking claim to one `A6-AW-*` row. Neither result creates the other. | Prevents causal evidence from becoming hidden authority. |
| **CC-A.6.9 (Authority-wording split).** | Before authority-looking wording guides work or reliance, a conforming description **SHALL** select one `A6-AW-*` row in A.6.B §4.5 per atomic permission claim and cite that row's source and direct object. | Prevents a visible word from becoming authority or evidence. |

### A.6:8 - Common Anti-Patterns and How to Avoid Them

| Anti‑pattern                   | Symptom                                                         | Why it fails                                                                     | How to avoid / repair                                                                        |
| ------------------------------ | --------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| **Gate‑as‑law** | Conditions governing admission written as “laws” in the signature | Confuses signature laws with admission conditions | Check what the condition governs (§4.5). Put an entry predicate with its admission rule. For mechanism applications, use `Mechanism.AdmissibilityConditions`. Keep signature laws truth‑conditional. Assess behavioral compatibility by the conditions and outcomes in §4.7. |
| **RFC‑keywords in invariants** | “MUST” is used as an obligation operator inside a `Definition:` block                      | Confuses deontics with mathematical admissibility; undermines auditability       | State the definition, invariant or admission condition as a predicate (§4.5). Keep any duty to supply or enforce it separately in D (§4.6). Cite the predicate by ID or canonical location from CC when needed.               |
| **Paraphrase drift** | Same constraint restated across faces with changed meaning | Creates hidden divergence; breaks L/A/D/E claim-classification discipline and evidence accountability | Cite claim IDs or canonical locations and compare what the source and the face imply about the same subject under the same conditions (§4.3). Restore any claim the reader needs that no longer follows and remove unsupported additions. Use a Claim Register when stable reuse needs it. |
| **Interface-as-promiser and Work-result bundle** | “The interface promises delivery” assigns an individual commitment to the interface description, or “A.15.1 delivered the result” identifies Work with its result | A description is made an agent, while Work, result, transfer, evidence, and acceptance lose their own identity conditions | Name the actual bearer of the individual commitment; use A.6.C when ambiguity about promise, utterance, or governance changes interpretation or use. Use A.15.1 for dated Work; then exactly one applicable `A.15.1:4.6` row for each separate result, delivery, evidence, or acceptance claim. |
| **Carrier-as-effect guarantee** | A guarantee or log entry is taken to establish that the promised performance or change occurred | A description or carrier is treated as creating Work, change, or another effect; natural or formal change may also be forced into Work | Establish the occurrence or finding at issue. Use A.15.1 for grounded Work, A.3/A.3.4 or the exact interaction or causal-use pattern for non-Work change. Then obtain needed evidence support through A.6.B:5.4. |
| **Face called a view by form** | A face, diagram, query result, or publication form is called `U.View` without exact E.17.0 conformance | Appearance or construction history replaces the dependent-kind condition | Recover the exact candidate and viewpoint epistemes, test E.17.0 conformance, and keep optional A.6.3 construction and publication relations separate. |
| **Unresolved deontic subject** | “The system or service SHALL …” is used without deciding whether the sentence states behavior, a general prescription, or an obtaining individual commitment. | The phrase hides the actual subject, constitutive basis, and direct predicate; a system-role kind or assignment may be mistaken for the duty bearer or for responsibility. | Find out what the wording specifies (§4.6). Give the rule for a general prescription. For an individual commitment establish the actual bearer and what binds that party. State actual `E-*` behavior separately where supported. Test responsibility independently. |
| **Unclassified mixed claims** | Boundary prose mixes claim jobs without making their distinctions and dependencies recoverable | Change impact is hard to isolate; updates can affect unrelated claim kinds | Classify the claims present and make their dependencies clear; use separate sections only when the receiving use needs them. |
| **Authority-word overread** | “Allowed”, “approved”, or a visible permit is treated as a complete authorization result | The word hides which claim exists and which source grounds it | Select the `A6-AW-*` row by the asserted claim and identify any missing grounds. Keep any established source/display claim separate and stop the unsupported use. |

### A.6:9 - Consequences

| Benefits                                                                                                           | Trade‑offs / Mitigations                                                                        |
| ------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| **Evolvable boundaries.** Implementations can change while signatures remain stable.                               | More upfront structure; mitigated by MVPK faces that present only relevant slices per audience. |
| **Reduced category mistakes.** Object, description, and carrier confusion becomes detectable.                            | Requires discipline in writing; mitigated by the classification examples in §5.9.        |
| **Inputs for audit and replication.** Effect claims name their exact Work, transformation, interaction, evaluation, or other actual occurrence and use evidence carriers only through the needed evidence relation. | Requires identifying the applicable occurrence and evidence relations; a compact `AssuranceLane` evidence map can expose them. |
| **Clearer comparison across disciplines.** Normative duties can be considered alongside mathematical constraints without conflating their conditions. | Viewpoint and reader/use declarations supply the needed interpretation when those publication claims are made. |

### A.6:10 - Rationale

A boundary account can contain different claims, including:

* definitions and laws about operations or other mathematical objects;
* admissibility conditions for the selected operation;
* prescriptions, commitments or grants under their governing rules; and
* **actual occurrences and evidence** (effects may arise through Work, natural or spontaneous transformation, formal change, or another directly governed interaction, and evidence supports but does not create them).

Mixing these claims makes it harder to distinguish a semantic boundary change from an implementation change, and to test each claim against its own rule and evidence.

Reusable declarations constrain their realizations, while observations and evaluated results can expose a reason to revise those declarations. Keep the dependence and the reason for revision distinct. The classification follows what each claim says rather than its visible word, such as “must”, “guarantee”, “valid” or “allowed”.

### A.6:11 - SoTA-Echoing

> **Informative.** The sources below supply distinct techniques for declaration, substitution, interaction and observation. The L/A/D/E organization is FPF's authoring choice for keeping their boundary claims and dependencies recoverable. Historical foundations retain their stated scope; current documentation is identified where used.

* **Algebraic effects and handlers / effect systems.** [Leijen (2017)](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/algeff.pdf) and [Hillerström and Lindley (2018)](https://www.pure.ed.ac.uk/ws/files/76099718/shallow_effect_handlers.pdf) distinguish declared operations, effect typing and handler semantics. Adapt their distinction in §4.7 to follow the remaining computation, including which handler will process the next effect. [OCaml 5.4, §§12.24.4–6](https://ocaml.org/manual/5.4/effects.html) guards at run time against a second resumption but does not ensure a first or statically exclude unhandled effects. Recheck both the handling discipline and the operation's promised effects when changing realisations (§5.2). Neither supplies a provider's duty.

* **Contracts and behavioral substitution.** [Meyer, *Applying “Design by Contract”* (1992)](https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf), pp. 40–42 and 46–49, develops preconditions, postconditions, invariants and optional runtime monitoring. [Liskov and Wing, *A Behavioral Notion of Subtyping* (1994)](https://www.cs.columbia.edu/~wing/publications/LiskovWing94.pdf), §§1–2 and 5.2, adds preservation of invariant and history properties under a stated abstraction. Adapt the call conditions and the constraint approach in §4.7. Check the earlier promise across changes by other users too. A check at return can miss a later violation. Reopen this comparison when adding an operation, even one the old client never calls. Their formal conclusions apply under their computational assumptions; an API replacement also needs its interaction and receiving-use conditions.

* **Session types for protocol boundaries.** [Scalas and Yoshida (2019)](https://www.doc.ic.ac.uk/~ascalas/papers/scalas-yoshida-popl19.pdf) connects global protocols, participant types and process properties under explicit conditions. [Hou, Yoshida and Kuhn (2026)](https://mrg.cs.ox.ac.uk/publications/less_is_more_revisited_association_with_global_protocols_and_multiparty_sessions/main.pdf) revisits the association and liveness reasoning. In particular, their Definitions 3.10–11 distinguish an enabled communication from a pending choice and require progress along fair paths. Adapt the distinction in §4.7. Eventual transmission between the indicated parties can leave open which message gets through. Recheck the model before transferring the result to queued communication, losses or retries. Safety, deadlock-freedom and liveness have different conditions; a protocol theorem supplies only its stated property. The finite check for indefinite postponement in §4.7 assumes unrestricted scheduling; it does not apply a session typing theorem.

* **What may an editor promise?** [Barbosa et al., *Matching Lenses* (2010), p. 1](https://natefoster.org/papers/matching-lenses.pdf) distinguish reading back an update from leaving the source unchanged when the view is returned unedited. Adopt those two tests in §4.3 when both promises apply. A one-way projection can suffice for publication. Reconsider what must be retained on admitting edits. The laws alone do not supply a correspondence across contexts, a publication face or `U.View` membership.

* **Views and viewpoints.** [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), particularly its concepts in §5, distinguishes an architecture, its description, viewpoints, views and correspondences. Adapt the comparison in §4.3: check the correspondence needed for each concern on changing what a reader receives. Even separately conforming views can lose a required connection (§5.3). FPF's stack and face rules are additional choices. Query and projection operations can construct candidate epistemes and make omissions inspectable; E.17.0 supplies the separate FPF test against the exact viewpoint episteme.

* **Where does a translation matter?** [Evans, *Domain-Driven Design Reference*, Context Map, p. 29](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=36) locates the actual contacts between models, the translation and the direction of influence. Adopt that inquiry in §4.3 instead of inferring agreement from a common name. Recheck the receiving use whenever a local meaning changes. The L/A/D/E split and the justification of what may be lost for that use are additional FPF work.

* **Observability as evidence discipline.** [OpenTelemetry Trace API](https://opentelemetry.io/docs/specs/otel/trace/api/) and the [Trace SDK recording table](https://opentelemetry.io/docs/specs/otel/trace/sdk/#recording-sampled-reaction-table) distinguish span identity, recording and export; sampling or dropped records can limit available observations. The [Metrics Data Model](https://opentelemetry.io/docs/specs/otel/metrics/data-model/) (Summary) warns that quantile summaries need not combine. Adopt these distinctions in §§4.1.1 and 5.6 before inferring coverage or compliance from a report. These are current specification contributions, not proof of a payment result. [Google SRE, *Monitoring Distributed Systems* (2016)](https://sre.google/sre-book/monitoring-distributed-systems/) distinguishes a successful response status from correct service content under “Errors”. Check the service content where that difference affects the decision. Revisit the inference when the selection, delivery path or aggregation changes. A.10 connects the chosen observations to the claim and use; retention and exposure prescriptions belong to their own D claims.

* **Choosing what must remain distinguishable.** In [*Sensor Placement for Fault Detection and Isolation based on Structural Models*, §4.3, equations 15–16](https://orbilu.uni.lu/bitstream/10993/4479/1/0161.pdf#page=4), Rosich selects sensors that together distinguish the required fault pairs under structural assumptions (Theorem 5 excludes an underdetermined part). Establish detectability first. Section 4.7.1 adapts the comparison of cases to find evidence a replacement might lose. [A.6.RO §4.3](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro43---which-source-must-preserve-each-distinction) gives the argument for independent version choices and its limits.

* **Zero Trust, dynamic authorization, and policy as code.** Authorization practice separates policy, API, or schema text from a decision over subject, requested policy operation or work class, affected resource or work target, context, policy or gate version, decision source, and evidence. [Cedar's authorization semantics](https://docs.cedarpolicy.com/auth/authorization.html) separates a request's principal, action, resource and context from policies and entity data, policy evaluation, and the combined `Allow` or `Deny` response with diagnostics. A satisfied prohibition overrides a permit, no satisfied permit means denial, and a policy that errors is skipped and reported. Adopt the comparison of inputs and grounds in §4.2.1, not those specific resolution rules for other policies. The architecture in [NIST SP 800-207 (2020), §2.1 and §3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf) also distinguishes the policy decision from administration and enforcement, using policy and observable state as inputs. Adapt that separation when the party applying the decision changes. An institutional grant used by an FPF gate retains its own obtaining conditions. A.6 keeps the corresponding L/A/D/E claims connected; use A.15.4 when appearance leaves an action prerequisite unrecovered, and A.15 for enactment alignment.

* **Relation-based authorization and consistent evaluation.** The Zanzibar design, described by [Pang et al. (2019), §§2.1–2.3 and 2.4.4](https://www.usenix.org/system/files/atc19-pang.pdf), combines relation tuples with configured rules to determine effective permissions. Its access checks use a consistent snapshot constrained by the relevant content version. Adapt that test in §4.2.1 after a change in access relations or content (§5.7). The snapshot bound in this design need not be every service’s rule. The relation definitions, stored tuples, evaluation and returned decision make different contributions to that judgement.

* **Does the model locate a physical boundary?** [Bruineberg et al., *The Emperor’s New Markov Blankets*, §§3–4](https://doi.org/10.1017/S0140525X21002351) dispute the move from a statistical separation to a physical demarcation. Adopt the distinction in §4.2 without deciding between accounts of agency. Recheck the separation if the variables or distribution change. Neither that separation nor a name for a boundary supplies an admission rule, an invariant or an obligation.

### A.6:12 - Relations

* **Uses A.6.B as the classification authority:** `A.6.B:4.5` selects the job of permission wording. A.6 maps the resulting atomic claim to the stack; it does not put every `A.2.8.PER` object in D. The filled case in `A.6.B:8.4.5.4` demonstrates this classification.
* **Coordinates actual effects without merging them:** Use A.15.1 only to identify a grounded dated Work occurrence; use A.3.4 for an independently identified actual transformation, including spontaneous or formal change with no Work; state each interaction, causal, production, speech-act, evaluation, evidence, or result claim through its applicable predicate and pattern. A description or carrier alone creates none of them.
* **Constrains signature writing:** Reinforces A.6.0 separation of Laws vs operational gates (AdmissibilityConditions live in mechanisms).
* **Constrains mechanism writing:** Uses A.6.1 for OperationAlgebra, LawSet, AdmissibilityConditions and Applicability; local transport and evidence-interface sections retain their own claim classification.
* **Requires EntityOfConcern and Description-episteme / publication-carrier discipline:** Uses A.7 to prevent category mistakes; ties evidence to evidence carriers and publication faces to descriptions.
* **Coordinates `U.View`, `U.Viewpoint`, and publication use:** E.17.0 governs viewpoint and view membership; MVPK selects exact epistemes, viewpoints, face uses, and publication forms; A.6.3 governs only optional source-to-receiving construction.
* **Unpacks “contract” talk:** When boundary ambiguity changes interpretation or use, A.6.C applies A.2.3, A.2.8, A.2.8.PER, and A.2.9 to keep promise content, speech act, commitment or grant explicit; use A.15.1 only to identify dated Work, and its §4.6 dispatch requires the exact subject predicate for each application-result, production, change, delivery/transfer, evidence, or acceptance claim.
* **Uses relation-specific declaration disciplines:** use A.6.5 when an already recovered direct relation needs reusable participant typing. Use A.6.6 when basedness wording hides the dependent, base or direct predicate; stop at the ordinary assertion when it answers the receiving question.
* **Coordinates with `C.28 CausalUse-CAL`:** When boundary prose uses causal-use evidence or a causal-use verdict to justify deployment, release, duty, commitment, or admissibility, A.6 splits the boundary sentence while `C.28` carries the causal-use question, `CausalityLadderRung`, estimand, support basis, support verdict, and supported and unsupported causal uses.
* **Coordinates work and consequences:** `A.15.1` supplies only a dated `U.Work` occurrence. Its §4.6 table routes an application/result binding, production, change, evaluation result, evidence use, delivery/transfer, and acceptance to separate subject patterns. `A.15`, `A.10`, `B.3`, `A.21`, and `A.20` govern the enactment-alignment, evidence, assurance, gate, or constraint claim when current.

### A.6:12a - Quantum-like boundary-claim classification note

Use A.6 first for ordinary boundary, interface, API, protocol, contract, connector, publication-face, and observability-evidence wording. Quantum-like boundary prose is supported only when the boundary text needs a probe, order, frame, export, or state-reading distinction that ordinary boundary patterns would otherwise erase.

Action classification:

1. Identify the boundary sentence and name the boundary object in ordinary A.6 terms.
2. Name the actual participants and any channel or carrier required by the boundary relation or operation separately.
3. Apply the applicable ordinary FPF patterns to the ordinary boundary content: A.6, A.6.B, F.9, A.15, C.16, or C.25.
4. If a summary stands in for a fuller account, take a connection the reader needs to follow. Match its participants in both accounts. Can the reader still trace that connection in the right direction and distinguish it from others that matter (C.29.1 §4)? For a causal claim, establish the grounds for the explanation or for predicting the effects of a change (C.28). Trace the reported state to what was measured, inferred or set. For an intervention, identify the response that matters to the user. In both accounts identify the corresponding states, possible interventions and responses. Compare intervening and then summarising the result with summarising first and applying the corresponding intervention. For an approximate match, check the discrepancy against what the use tolerates. For this causal use, state how the intervention and its effects correspond, whether the match is exact or approximate and where it ceases to apply. Give those grounds before relying on a causal abstraction in the QL account.
5. Could the boundary act change the state or what its output conveys in a way that affects the intended reading, including a proposed passive read or lossless transfer?
6. If yes, apply `C.26.1` only to that remaining residual question; keep the ordinary boundary pattern active.
7. If no, keep the text in the ordinary boundary, bridge, work, measurement, or quality pattern and remove QL wording.

Minimum boundary discipline before a quantum-like boundary reading:

| Field | What the author names |
| --- | --- |
| Boundary | Which interface, protocol, context crossing, publication face, evidence boundary, or exact service/access relation is being described; when service/access wording hides the subject or relation, recover it through A.6.P:4.11a before using this table |
| Endpoints | Name the actual participants required by the boundary relation or operation, preserving their direct kinds. Use A.6.5 only when reusable participant typing is needed; its declaration slots are not actual participants. If bare *role* remains ambiguous, use E.10.ROLE before assigning it a participant meaning. |
| Channel or interaction | Name the actual interaction or operation under its direct predicate. Add a channel only when that predicate uses one. |
| Claimed state reading | What represented state is claimed before and after the act, and whether the act is treated as passive read, action, export, or probe |
| Evidence / carrier | Name the exact supported claim, evidence object and any carrier used for reliance through A.10. Keep a measurement value, observation, Work result and carrier in their own positions. |
| Export or loss | What is copied, transformed, no longer comparable, or not faithfully exportable |
| Ordinary pattern tried | Which of A.6, F.9, A.15, C.16, or C.25 already carries the baseline question |

Useful outputs:

- an L/A/D/E-classified boundary claim set when ordinary A.6 is enough;
- an F.9 Bridge and separate bounded-use claim when the export question concerns two exact local senses and the Bridge predicate obtains; add a Bridge Card only when durable packaging is useful;
- a C.26.1 note where the boundary act may affect interpretation of the result, distinguishing an established effect from an open question;
- a relation repair using `A.6.P` when coupling words become reusable relation candidates, plus `F.18` only when the recovered relation term itself needs durable naming.

### A.6:End
