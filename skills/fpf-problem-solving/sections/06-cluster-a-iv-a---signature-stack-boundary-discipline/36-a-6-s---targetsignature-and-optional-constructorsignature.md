## A.6.S - TargetSignature and optional ConstructorSignature - demand-driven signature engineering

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Mixed (normative where RFC 2119 keywords appear; quadrant classification is governed by A.6.B)
> **One-liner:** To construct or revise a declaration, try a choice the user must retain. Follow it through the proposed rules to what the user could obtain (§4.1). For a question about an existing assertion, relation, application or Work, start there. Add a separate ConstructorSignature only when a named receiving use needs reusable constructor vocabulary, laws, and applicability. Keep an operation description, any mathematical arrow, its application, performed Work, and publication faces distinct.

**Object boundary.** A.6.S admits no `U.SignatureEngineeringPair` kind or durable arrangement individual. The spelling is retired. `TargetSignature` and `ConstructorSignature` are use-specific designations for two independently identified `U.Signature` epistemes; neither designation adds another kind, constitution relation, or identity discriminator. Merely pairing two documents or naming both signatures establishes no relation between them.

**Use this pattern when** you need to decide how to construct a declaration or which revisions to allow. What must remain possible for its users? Will you or someone else need the same rule to construct or check further declarations or revisions? [§4.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed) helps decide whether the operations themselves need a stable declaration across applications, editions or publishers.

**Do not use this pattern** merely because an edit, direct assertion, view or carrier write occurred. Apply its direct rule. A single revision alone gives no reason to add a ConstructorSignature.

**First useful move.** Say what to construct or change in ordinary language (§§4.0–4.1, illustrated in [§5](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s5---archetypal-grounding)). Identify the signature at issue and any change in what it declares. Distinguish the operation application, System, Work, result or edition relation when they matter to that account. Then ask who needs a reusable declaration of the constructor operations.

**What goes wrong if missed.** At one extreme, the signature, the operation description, and the Work that changes or publishes it collapse into one “contract/editing” story. At the other, every small edit acquires a second signature, a pair object, two operation lexicons, and a full attribution package.

**What this buys.** The light path stays light. Where repeatable constructor language has users, the ConstructorSignature can preserve that language while the TargetSignature, operation description, A.6.2 arrow, application, Work, assignment, carrier, and publication view keep their own identities and direct relations.

### A.6.S:0 - PCP-TERM/LEX token guards (local-first)

This pattern reserves the following tokens in Tech (normative) register:

* **TargetSignature** — the engineered signature episteme (and its editions) under construction and stabilisation (**not** the EntityOfConcern, and **not** the target source or cell of an F.9 relation).
* **ConstructorSignature** — the enabling signature that describes constructor operations for TargetSignature evolution (do **not** mint a second Tech token such as `EnablingSignature`).

Rename-guards (common collisions):

* **enabling** — Plain adjective meaning “producing/maintaining the TargetSignature”; it is not a `U.*` token.
* **constructor** — distinguish the objects consumed by the claim: ConstructorSignature, constructor-operation description, any A.6.2 mathematical arrow, the applying System, and independently admitted Work. A system-role classification or assignment is a separate claim. Spell out Constructor Theory when that physics concept is intended.
* **target** — qualify the word when its intended object is ambiguous: for example, TargetSignature, F.9 target cell or target holon. A locally clear use needs no repeated expansion.
* **contract** — if source wording uses this Plain shorthand, recover whether it means `TargetSignature`, Contract Bundle, promise content, commitment, or work/evidence. In this pattern the intended recovered value is usually `TargetSignature`; promises, duties, and gates are classified under `A.6.B` and `A.6.C`.

### A.6.S:1 - Problem frame

Boundary descriptions often arrive as “half-signatures”: an n-ary relation in ordinary prose, overloaded markers such as *binding*, *anchoring*, or *contract*, and unstated assumptions about participants, applicability, and publication. Teams then revise the boundary through edits, reviews, and partial publications.

A.6.5, A.6.6, A.6.2-A.6.4, and E.17 already govern several different moves that may occur during that work. The missing discipline is not a universal engineering container. It is a proportional choice:

1. state the edit, relation, arrow, application, Work, edition, or view and stop when that answers the use; or
2. when a named receiver needs the same constructor vocabulary and laws again, identify a separate ConstructorSignature and state the dependency or use that connects it to the work.

Without that choice, four failures recur:

1. the TargetSignature, constructor-operation description, application, and performed Work are conflated;
2. a one-off revision is inflated into a durable two-signature apparatus;
3. semantic changes hide behind generic edit language instead of identifying the receiving episteme and any actual edition, continuity, or reference change; and
4. publication views acquire claims not present in the described signature.

An episteme does not act. When performed Work is claimed, recover each actual performer `U.System` and the complete A.13 core, then independently admit the dated occurrence under A.15.1, as set out in §4.0. A System may separately apply a described operation. Use F.6 afterward only for a receiving claim that consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 identifies neither assignment nor performer, and the assignment itself does not act.

### A.6.S:2 - Problem

FPF needs a pattern for **engineering signatures as boundary epistemes**: a disciplined way to construct, revise, and publish a target `U.Signature` from partial input, while maintaining:

* separation between *signature* and *mechanism* (A.6.0 vs A.6.1),
* separation between *laws*, *admissibility*, *deontics*, and *work evidence* (A.6.B),
* explicit multi‑view publication without semantic drift (E.17),
* reproducible evolution across editions without silent mutation.

### A.6.S:3 - Forces

* **Stability vs evolution.** TargetSignatures must be stable enough to coordinate, yet change as understanding improves.
* **Explicitness vs overhead.** Unpacking slots/bases/views increases clarity but also increases authoring effort.
* **Arrow law vs enacted work.** An A.6.2 arrow may state the effect-free relation between source and receiving signature epistemes. An application of the described constructor operation has its own predicate, extent, and identity rule under A.6.1. Claims about a created successor or written carrier identify the changed object and effect; any performed Work is admitted separately. For performed Work, recover each actual performer's complete A.13 core and let A.15.1 independently admit the occurrence, as in §4.0. Add F.6 only when a later claim expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 checks that exact Work-assignment link and identifies neither the assignment nor the performer. Missing or failed F.6 alone leaves the Work intact.

* **Multi‑view richness vs semantic coherence.** Views help stakeholders, but they risk becoming divergent “versions of truth”.
* **Local meaning vs cross-local reuse.** Signature claim content pins its effective ReferenceScheme where interpretation matters. The local kind and any source-local meaning remain separate values. Use F.9 for an actual semantic Bridge between local senses whose `<ReferenceScheme, LocalSenseClaim>` interpretation bases differ, and judge its bounded-use claim separately. Distinct F.17 cells or a mapping alone do not establish that relation.
* **Contract talk vs ontology.** “Contract” language invites mixing promises, norms, and invariants; FPF requires quadrant discipline.

### A.6.S:4 - Solution - start with the direct move; add a ConstructorSignature for named reuse

#### A.6.S:4.0 - Keep the signature, arrow, application, and Work separate

The smallest account names the object and move. Describe a signature revision through its source and receiving signature epistemes. A changed C.2.1 discriminator identifies another episteme; an edition or continuity relation requires its own source use, continuation rule, and preserved or deliberately changed features. Republishing unchanged claim content need not identify another episteme. A view, direct relation assertion, operation application, carrier write, and performed Work remain under their own patterns.

A **ConstructorSignature** is optional. When used, it is a `U.Signature` whose reusable declaration content describes a family of constructor operations: its subject and value or result range, vocabulary, laws, and applicability. It does not perform those operations and does not contain the Work that applies them.

If a constructor family also uses an A.6.2 mathematical arrow, identify that arrow separately. The arrow relates source and receiving epistemes. Its rule states how their claim content, EntityOfConcern, and effective ReferenceScheme compare. When it reads a neighboring grounding, representation, conformance, edition, or provenance occurrence, name that occurrence and the endpoint facts compared; the arrow neither changes the occurrence nor makes it obtain. A.6.3 and A.6.4 apply only to their viewing or EntityOfConcern-retargeting cases.

When dated authoring, deriving, materializing, validating, storing, or publishing Work is claimed, first recover each actual performer as a System under A.1 and its complete A.13 core: the local agential system-role kind and criterion, System classification, obtaining A.2.1 assignment, and the scope, working situation, and window needed by the use, with evidence for those claims. A.15.1 then independently admits the dated occurrence from its performance history, at least one Method actually followed, temporal extent, and at least one obtaining locally declared containing-System relation. Use F.6 afterward only for precise assignment-bound attribution through that same obtaining assignment; missing or failed F.6 alone leaves the independently admitted Work intact. Recheck an admission premise only when the same finding questions it. Additional classifications or assignments, an operation application and its bindings, the resulting episteme, and carrier, evidence, or publication relations enter only when their own claims are current. Add an agency-characteristic profile only when the local criterion, a claimed characteristic, or an assurance use requires it under A.13/A.15.1.

#### A.6.S:4.1 - Decide whether a second signature is needed

Start with the **TargetSignature**, the `U.Signature` to construct, stabilize or revise. From partial input recover its subject, value or result range, vocabulary, laws and applicability (A.6.0 §§4.1–4.2). Establish any gate, duty, evidence or performed construction Work separately.

**Which law does the input establish?** Try a result or action the user needs. Test it against the explicit terms. If these conflict, identify the conditions that cannot hold together. Otherwise vary what they leave open, including who may choose and when. Try one rule that allows that choice and another that restricts it. Look for an application where the two readings allow different results. Look for a definition, decision or other applicable constraint that settles the difference. An observed result can show that a choice was made while leaving both rules possible. Preserve a choice the source grants, including who can make it and when. If the grounds leave it uncertain which rule applies, keep the alternatives open without granting anyone that choice.

**Did the rule change or did we change the way we test it?** Where two rules compete, look for an admissible input and a choice or outcome that only one permits. If they agree on all outcomes, check whether the grounds, procedure or rights of choice differ. Trace the expected answer back to its source. Keep the way of producing that answer fixed and vary the declaration it reads. Then hold the declaration fixed and vary how the expected answer is obtained. Which change affects the law and which affects our ability to detect a breach? If a defective result could itself determine the expected answer, identify who has an independent rule and enough evidence to derive a conflicting answer or show the result is inadmissible. [Trace the test from its construction to the decision](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew43---follow-constituent-and-encompassing-work). To test whether every eligible item was recorded, establish what had to be covered independently of the entries found. Apply the recording rule. If matching items to entries, check whether any match still open could change the coverage judgement. A proof that each eligible item necessarily generated a retained entry can also settle the question. Establish any duty to record separately. Generating a test can leave the signature untouched. [Follow a boundary change into the next test](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s53---should-the-expected-answer-change).

**Who chooses?** Trace the intended use to the points where a user can or needs to choose. Check which choices the terms reserve for them and which the new declaration would offer. For each, establish how the user can choose and convey the choice in time. Follow every possible effect and reply into that use. Where promises apply, compare the outcomes with [what was promised](04-a-6-c-contract-unpacking-for-boundaries.md#a6c41--four-questions-for-contract-like-boundary-wording) and check [whether fulfilment would suffice](04-a-6-c-contract-unpacking-for-boundaries.md#a6c431---could-everyone-keep-their-promises-and-still-leave-the-recipient-unable-to-decide). Could the provider do nothing at all? Check [progress under the actual protocol](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change).

Vary just the user’s choice. By the time the provider has to act, could it have exactly the same information for two choices requiring incompatible effects? Check together all the choices that could look alike (see “Can the participants make these changes?” below). Each pair might have a common acceptable effect while no effect suits them all. If there is no common way to proceed, preserve a distinction all the way to that decision or change the terms. If a user may ask for the same thing again, compare a new request with a retry. When their effects must differ, find who can tell whether a new effect is intended. Trace how that distinction could reach whoever acts on the request, survive a lost reply and remain available for the promised retry period. Specify whose requests can be recognised and for how long. Could concurrent attempts both act before either has recorded the result? Specify what must happen together and which other attempts must be excluded.

**Who can change the reports?** If providers can decide separately how to report a result, [which choices could we allow together](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro42---what-could-look-the-same)? Try holding the user’s evidence fixed while varying the result the user must establish. Check the [permitted combinations](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro45---what-agreement-would-let-several-suppliers-choose), including those a single revision would never produce. A restriction needed to protect this use still needs a decision by whoever can change the terms ([§5.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s51---repeated-engineering-of-a-service-boundary)).

**Can the participants make these changes?** At each choice, group the permitted histories by what the participant can tell at that point. If the participant must choose one action, find an action with a permitted continuation throughout each group. Check the choices together, finding [a rule for each participant to follow on their own evidence](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro46---can-we-use-the-agreement). [Regroup at later choices](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6148---state-comparison-claims-among-mechanism-declarations) using only the histories still possible under that proposal and the information then available. If no choice leads to a workable continuation throughout a group, reconsider any earlier choices you can change. Where a choice is guaranteed to someone, keep every alternative promised to them. Which distinction is missing at the first conflict? Who could supply it in time and may they do so? Otherwise revise the division of work or the promise ([§5.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s51---repeated-engineering-of-a-service-boundary)).

**What happens after a reply?** A declaration of possible results can leave open whether the caller continues, how many times and under which rule. Keep the offered result the same and vary the permitted continuations. Where that changes a promised outcome, specify the required effect and its scope. Check separately what [realises the operation](14-a-6-1---u-mechanism---reusable-law-governed-operation-declar.md#a6146---state-realization-as-a-direct-relation) and what ran.

Add a **ConstructorSignature** when a named receiving use needs reusable constructor-operation vocabulary, laws and applicability under A.6.0:4.8. This may serve later editioning, another authoring System, publication or another use that would otherwise reconstruct the same declaration. A concrete anticipated use can justify it. An observed second consumer is not required. A one-off edit, assertion, arrow, application or Work occurrence by itself supplies no such need. [Compare a one-off revision with a shared rule for making revisions](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s5---archetypal-grounding).

The two signatures remain separate C.2.1 epistemes. State only the relation that is current:

* when one signature cannot interpret a required term or replay a law without the other, use the A.6.0 declaration-dependency claim;
* when a System uses a Method or MethodDescription that cites the ConstructorSignature while revising the TargetSignature, state that method/source use and any actual application or Work under its direct pattern;
* when both signatures are merely relevant to the same local question, name them without inventing a pair relation; and
* if a receiving use needs a relation between them, use its direct rule or A.6.RCD for a missing rule; add explicit occurrence identity only when needed. A new framework pattern follows E.24, and a proposed U-kind follows E.24.UK. A.6.S admits no generic pair relation.

`TargetSignature` and `ConstructorSignature` are Tech designations of each signature's place in this use, not local system-role kinds. A publication may explain TargetSignature as “the signature being engineered”. SoI designates a product System in an extended enterprise under A.1.STM, rather than this episteme. Do not conflate the TargetSignature with its C.2.1 EntityOfConcern. Distinct signature editions remain distinct epistemes when their C.2.1 discriminator triples differ; any empirical-grounding, edition, continuity, dependency, source-use, or publication relation remains separately identified.


#### A.6.S:4.2 - Choose the constructor vocabulary that the receiving use needs

**What must the next author be able to change?** Identify the starting declaration, the changes that count as this operation and which laws and limits of applicability it must preserve. Vary the part open to revision and try to change a result that has to remain fixed. What condition on the operation would exclude such a revision? Can the author still make each change the users require? Declare those distinctions as the operation’s vocabulary, laws and applicability. Choose only the operation families the receiver will reuse. Both the slot operations and the declaration-change labels below are optional. [Which law limits the edit?](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s51---repeated-engineering-of-a-service-boundary)

When the law changes, which uses must keep their earlier meaning? Check [the authority](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a6421---separate-the-grounds-for-acting-from-reports-of-approval) to change the declaration, alter the implementation, [retarget a reference](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s43---change-discipline-viewing-vs-retargeting-vs-editing) or stop a proposed change separately for each action at issue. A rule for revising the signature may have to preserve what earlier references select. Who will need to [check that on the next revision](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s53---should-the-expected-answer-change)?

**What must survive an edit through a view?** First decide what counts as the same source and the same view for this use. Substitute the requested reading into the rule for producing the view. Trace the requested change back to the source fields the rule reads. Try changing those fields, retaining what other users need and recalculating dependent values. Keep only permitted sources that give the requested view. For a small finite set, try each permitted source. For an unchanged view try the original source first. If no solution works, reconsider the edits offered. If several work, use the agreed choice rule or return the choice to whoever holds it. For every admitted source and replacement, read the revised source through the same view rule. Do you get the requested value? Next supply the existing view as the replacement. Do you retain the source? Each question needs a separate answer.

If only the last request is to matter, compare writing two successive replacements with writing the second alone, starting from the same source. Check that both routes are possible wherever promised and leave equivalent sources. For arbitrary finite sequences this pairwise test suffices when all replacements remain available and equivalent sources stay equivalent under further writes. Collapse adjacent writes until only the last remains. If earlier changes must survive for some users, state what those users must still be able to recover. [What can change even when both first tests pass?](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s52---repeated-engineering-of-a-model-correspondence-signature) For independently editable views, [derive the update rules together](../09-part-c---kernel-extension-specifications/103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie41---what-must-come-back).

**Designation operations, when current.** Use A.6.5 for designations governed by a compatible RelationSignature SlotSpec: supplying or replacing a designation, typed substitution, reference retargeting and reference resolution. Keep the declaration, designation and actual participant distinct. Operation arguments and results remain A.6.1 declarations, and durable naming follows F.18. A reference retargeting and a change in its referent are different operations; ordinary wording may state either without a new SlotSpec.

**Assertion or declaration history, when current.** Use A.6.6 first to state the actual dependent, base, and direct relation. Stop when that readable assertion answers the use. If a named receiver needs the history of an optional assertion representation or reusable declaration, its local labels such as `declareBase`, `rebase`, `rescope`, `retime`, or `refreshWitnesses` may describe which represented field changed. They do not establish or change the world-side relation. Changing a witness reference is a designation edit. A claim that new evidence was produced needs its own basis; any deliberately asserted dated production Work follows §4.0.

**Mathematical arrows, when current.** An operation description may cite an A.6.2, A.6.3, or A.6.4 arrow only when that mathematical relation is useful to the receiver. The ConstructorSignature states the arrow family and the endpoint values or facts it reads or compares. The arrow remains effect-free; an application that produces a receiving episteme and any performed Work remain separate.

**Publication operations, when current.** For E.17 publication, a ConstructorSignature may declare a reusable publication or view-producing operation when its named receiver needs that declaration. Apply A.6.3 only when the operation uses a mathematical source-to-receiving viewing construction; identify those epistemes and the viewing rule. Keep the publication face faithful to its source and apply §4.4 for any separate `U.View` claim. For publishing a face, writing a carrier, committing a file, or issuing a release, distinguish any claimed operation application under A.6.1, any actual changed-object or effect claim, and Work admitted under §4.0. Neither signature performs those actions.

**What can you omit?** Set aside a proposed operation family. For each use, can the author still make every change the use leaves open and respect every restriction? Can whoever assesses revisions still distinguish the changes allowed from those ruled out? Ask each question where the use calls for it. Omit the family if all the required work remains possible without reconstructing the shared vocabulary or law. Repeat with only the means still present. Otherwise two substitutes could each justify removing the other. If several reductions would work, compare what the receiver must reconstruct under each ([A.11.OP §4.2](../07-cluster-a-v---constitutional-principles-of-the-kernel/10-a-11-op---decision-relevant-least-action-and-operational-par.md#a11op42---compare-keeping-and-removing-through-three-branches)).

#### A.6.S:4.3 - Change discipline: Viewing vs Retargeting vs editing

When more than one distinction is current, classify each move separately rather than forcing all four buckets into every revision:

1. **Publication form and conditional viewing.**
   A *presentation* change may be an E.17/E.24.PUB form or carrier change. Use A.6.3 only when a mathematical source-to-receiving viewing construction is current, preserving the EntityOfConcern. E.17.0 separately governs any `U.View` membership claim.

2. **Direct edits and conditional declaration history.**
   State a one-off vocabulary, law, applicability, or reference change directly. Use A.6.5 only when a compatible RelationSignature SlotSpec governs the needed declaration or designation operation; other references retain their direct rules. Use A.6.6 declaration history only after the actual base-dependence relation is stated and a named receiver needs that history.
3. **Editioning and reference retargeting.**
   When downstream use selects a new TargetSignature edition, identify that edition and retarget the references that must resolve it. Apply each reference's direct resolution and continuity rules; A.6.5 applies only where a compatible SlotSpec governs its designation. Preserve the previous episteme for uses that still select it.

4. **Epistemic retargeting and structural reinterpretation (A.6.4; rarer).**
   Use only when the source and receiving `EntityOfConcernRef` values resolve to different EntitiesOfConcern. A reference-only change that still resolves to the same entity stays with its actual reference operation. A.6.4 identifies the source and receiving epistemes and one arrow `r`. For a claimed receiving use, state a separate C.2.1 bounded-use assertion `q` about `r`, with the invariant, visible loss, named use, conditions, and affirmative or negative polarity. When a current-case judgement is needed, compare the facts with `q` and return exactly `satisfies`, `fails`, or `cannot decide`; `cannot decide` names the missing fact and reopen condition. This is distinct from an ordinary new edition of the same TargetSignature.

Rule of thumb:

* If only the publication form or carrier changes, use E.17/E.24.PUB and stop; no slot/base declaration is required unless another receiving use needs it.
* If the change is “new TargetSignature edition for consumers”, identify the new edition and retarget the references whose receiving use now selects it.
* If you need a retargeting between epistemes about different entities, use A.6.4 to identify the arrow `r`. State a separate C.2.1 bounded-use assertion `q` when a receiving use is claimed, and a separate current-case judgement when that case is evaluated. A kind difference alone identifies none of them.

**EFEM discipline.**
When a constructor operation uses an A.6.2 arrow family, declare its endpoint comparison and `entityOfConcernChangeMode` under A.6.2. An operation description that needs no mathematical arrow introduces none.
**Editioning is orthogonal**: you MAY mint a new edition even under `preserve`; references whose receiving use now selects that edition MUST be retargeted explicitly, with A.6.5 slot discipline where applicable.
For an actual measurement, actuation, validation run, carrier write, or other effect, identify any claimed operation application under A.6.1, changed-object or effect claim under its direct rule, and Work under §4.0 independently. An effect alone establishes neither application nor Work; the A.6.2 arrow performs none of these actions.

#### A.6.S:4.4 - Add publication and claim controls only when they are current

**Can this reader answer the question?** Identify the concern the viewpoint frames. Try changing a premise of the answer within the permitted range. Look for two admissible source declarations that require different answers or different grounds for the same answer. Can the reader tell them apart from the view and the other information available for this use? For all declarations that could yield the same evidence, is there one answer with any required grounds that works throughout? If so, show how to obtain such an answer and its grounds from that evidence with the assumed preparation and time. If that step is missing, supply it or identify the additional means needed. If no answer works throughout, [restore the needed distinction](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro44---how-much-choice-can-one-supplier-keep) or narrow the use. If the source itself leaves the answer open, return to [§4.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed).

For E.17 publication, choose a faithful publication form for the bounded reader/use and point to the source episteme edition. Preserve E.17's no-content-extension rule: informative explanation may expose source meaning without adding boundary commitments. Only when the selected episteme's `U.View` membership is asserted or needed, resolve its viewpoint and E.17.0 conformance; add an A.6.3 source-to-receiving construction only when that separate relation is current. The publication occurrence, carrier, viewpoint use, conformance claim, and any publication Work remain separate. When E.17's CC-MVPK-3b boundary claim-set condition applies, keep normative face text traceable to that A.6.B claim set, with informative commentary; a face does not become a second boundary specification. No MVPK package is required merely because a signature changed.

Classify atomic boundary claims under [A.6.B §4.1](03-a-6-b-boundary-norm-square.md#a6b41---four-claim-jobs-and-their-grounds). Distinguish the law, any entry or continuation conditions, the applicable prescriptions, commitments or grants and the actual observations, measurements or findings. Evidence use and actual Work need their own basis. Use a claim register when stable identifiers serve reuse, a decision, audit or cross-face citation. Preserve each material dependency by claim ID or canonical source location. Keep the TargetSignature focused on declaration content. Ordinary claims under their direct patterns suffice when no register is needed ([§5.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s51---repeated-engineering-of-a-service-boundary)).

#### A.6.S:4.5 - Signature-construction relation in a transformation-flow structure (informative)

If a team represents actual signature-construction Work as an E.18 `TransformationFlowStructure`, reference only the A.6.S objects and direct relations that the flow uses; do not convert them into a second graph ontology:

* Declared constructor arrows may appear at transformation-flow loci as independently defined A.6.2 values over signature epistemes. An actual operation application and any performed Work remain separately identified.
* Concrete carrier writes (commits, releases, registry writes, and carrier and source-currentness pinning) may be admitted as Work under §4.0; an E.18 Work locus may bind that already admitted Work. Use F.6 afterward only when the receiving flow account consumes precise attribution through the performer's obtaining A.13 assignment; missing or failed attribution alone leaves the carrier-write Work intact. Use A.10 for evidence and provenance, E.17 for publication, and the relevant carrier patterns for carriers. The constructor-operation declaration, any identified application that writes a carrier, and the admitted Work remain distinct.
* For validation and admission, E.18 governs any selected gate/check position; each check follows its own subject rule. When an actual gate decision is present, use A.21 and name its exact `GateDecisionResult`, bounded action, applicable `GateProfile` application, each required check with its `GateCheckApplicationResult` or the profile’s treatment of its absence, decision value, consequence, scope/window, and recheck condition. Use a short `GateCheckRef` only when a selected publication structure needs one, and a `DecisionLog` only when audit or reuse is current.
* For retargeting between epistemes about distinct EntitiesOfConcern, identify the arrow `r` under A.6.4. Add a separate bounded-use assertion `q` when a receiving use is claimed and a separate current-case judgement when that case is evaluated. Let E.18 place each only when that transformation-flow use is current. A kind change without that basis supplies no positive claim, and any actual operation application remains separate.

This mapping is optional. A revision alone requires neither an E.18 flow nor a ConstructorSignature. When a flow is current, use E.18 for its structure and E.18.2 for any mathematical description of that selected structure, including a graph or path description. Use C.29 only for a declared mathematical-lens use. A.6.S identifies the TargetSignature and any independently justified ConstructorSignature and operation declarations.

#### A.6.S:4.6 - State during construction (informative)

Use an existing edition or status distinction when it answers the construction question. A different state claim needs its own definition; a convenient label does not admit a kernel kind.
In most cases, use:

* **edition** + explicit continuity/withdrawal links for semantic evolution, and
* a coarse **status** (`Draft`/`Review`/`Stable`/`Deprecated`) for process signalling.

If a project needs a reusable state-change policy, place it in the applicable signature's declared content or in a separately identified policy episteme, according to its EntityOfConcern and use. A one-off status change is stated directly.
Where state-change policy is normative, express it as a status or state-transition policy for the relevant signature episteme or publication under its effective scheme and ClaimScope, with A.2.4 and F.10 status-use discipline and A.6.5 slot discipline where needed. Do not call the episteme's status a system role or create a system-role assignment for it; use E.10.ROLE to route bare *role* wording to the status, state, declaration position, or other direct branch.

### A.6.S:5 - Archetypal Grounding

**When one revision suffices.** An editor adds the law `Refund does not increase net balance` to `PaymentBoundarySignature` and issues edition 4. The changed ClaimGraph identifies a new signature episteme. The edition or continuity relation and the editor's Work are stated only when the receiving claim uses them. If nobody needs reusable constructor vocabulary, stop ([§4.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed)). No ConstructorSignature or pair object is created.

#### A.6.S:5.1 - Repeated engineering of a service boundary

**Working situation.** Several client teams and two authoring Systems will revise and republish the same payments boundary over multiple editions. They need one reusable account of the allowed authoring operations.

**TargetSignature:** `PaymentBoundarySignature` declares operations such as `Authorize`, `Charge`, and `Refund`; the participant meanings and ref modes reused in any relation declaration; laws such as idempotent charging; and the external-API applicability boundary. Keep operation arguments and results under A.6.1; A.6.5 governs participant positions only in a RelationSignature.

**ConstructorSignature:** The teams need to revise `Refund` without revising `Charge`. A change that allows an identical in-scope retry to charge twice would exceed that remit, even if all refund checks passed. Declare preservation of charging idempotence over its original scope as a law of this edit. They check that the revised operation still permits the required refunds under this restriction ([§4.2](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s42---choose-the-constructor-vocabulary-that-the-receiving-use-needs)). The teams reuse this rule in `PaymentSignatureEngineering`. Other operations they can declare as needed include

* a by-value law revision and a reference-retargeting operation when those distinctions are reused; apply A.6.5 only if the move concerns a SlotSpec in a RelationSignature, keeping ordinary law-content revision under its declaration rule and operation arguments/results under A.6.1;
* a direct calibration, provenance, or other relation assertion under its own pattern, with an A.6.6 declaration-change label only when a receiver tracks its represented history; and
* an E.17 publication operation for the repeated Plain, Tech, and interoperability publications, with a reusable view-producing operation only when needed and any A.6.3 construction identified separately.

`PaymentSignatureEngineeringPipeline`, if admitted as a System, may apply the described operations. Any claimed dated authoring or publication Work requires its complete A.13 performer core and independent A.15.1 admission as in §4.0. The ConstructorSignature does not act. Add the separate F.6 Work-assignment relation only for precise attribution through that same obtaining assignment; state an application binding, carrier, evidence relation, or additional classification or assignment only when its own claim is current.

**Can the caller still choose the charge?** Suppose two charges qualify. The caller may pick either for a refund and the service must refund the one chosen. A revision makes the service always refund the first and report exactly what it did. The report is accurate even when the caller chose the second. To [preserve the choice](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed), carry the selected charge through to the posting and [check the effect for each admitted request](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change). A display of the selection before posting cannot establish which charge was refunded.

**One partial refund or two?** The same caller can request two equal partial refunds on one charge with enough left for both. A retry after a lost reply should produce no extra refund. The charge and amount alone cannot distinguish these cases.

Let the caller choose a fresh identifier for each intended refund and reuse it for retries. Suppose one ledger controls the whole posting. Enforce uniqueness of the pair (caller, identifier). Only one transaction can claim it and commit. Make the claim, posting and recording of terms and result atomic. A competing attempt must wait for that transaction to finish or try again later. After a commit, reject a mismatch of terms and return the recorded result on a match. After a rollback the pair is available again. Retain the record throughout the promised retry period. After expiry this rule alone cannot protect a late retry. Separately check [what happens if a reply never comes](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a647---use-the-claim-dependencies-to-judge-a-boundary-change).

**Which changes can both publishers offer?** Now the client auditing a single refund needs to identify the charge from the reports alone. The ledger and the receipts service each report both charges in time. Each marks the refunded charge with the same refund identifier. Either team wants to omit the identifier when the other supplies it. The client can distinguish the two rows but has no record of the caller’s choice. Switch the refund from one charge to the other. In each report only the location of the identifier changes. With either omission alone the other report answers the question. With both omissions, changing which charge was refunded leaves all the evidence unchanged. At least one service has to preserve the link. Allowing each publisher to drop it independently would defeat [the declared use](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed). The teams can agree which publisher must keep the link or coordinate each change before it takes effect. Verify actual delivery separately.

Now require **exactly one** publisher to show the identifier. The ledger chooses first and may choose either way. If the receipts service has the same information at issue time after either choice, it has two incompatible instructions for the same situation. Always including the identifier would suffice under the earlier rule. Under the new one, the teams can let the ledger choose freely if it can tell the receipts service in time which way it chose. The service then takes the other action ([§4.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed)). [Telling the auditor later](11-a-6-ro---choose-which-reporting-options-to-offer-together.md#a6ro46---can-we-use-the-agreement) would leave the service unable to choose.

Suppose a further term requires exactly one notice for each completed refund. A handler that resumes the caller twice with the same successful reply could cause two notices if the caller sends one on every resumption. Preserving the balance alone would miss the violation. The teams could require one resumption on success or arrange for the dispatcher to deliver just one notice per refund. Either proposal still needs a check for missed notices and retries.

The publication faces are faithful forms over the TargetSignature edition for their bounded readers and uses. Any claim that the selected episteme is a `U.View` requires its own E.17.0 conformance under §4.4. `Guarantees idempotency` is unpacked into the law, any separate mechanism admission condition, deontic commitment, and evidence-use claim; the word *contract* creates none of them.

#### A.6.S:5.2 - Repeated engineering of a model-correspondence signature

**Working situation.** A research group maintains a correspondence signature across several model editions and publishes mathematical and engineering views. A second group must reproduce the same revisions.

`ModelCorrespondenceSignature` is the TargetSignature. Its vocabulary, laws, and applicability state the correspondence claim and the schemes in which it is interpreted. Cite an F.9 Bridge only when its direct predicate obtains between the F.17 local senses. State a separate bounded-use claim when a receiving use of that Bridge is claimed.

`CorrespondenceSignatureEngineering` is an optional ConstructorSignature because the second group reuses its declared revision and view-production vocabulary. A reference-retargeting operation may identify a new model edition. An A.6.2 arrow may compare source and receiving signature epistemes and any named neighboring facts; it changes none of those facts. The actual application, authoring System, Work, resulting episteme, and publications remain separate.

The mathematical view shows which inlet, A or B, corresponds to a flow variable. The source also specifies whether the engineering view must label that correspondence on the drawing. Both labelling choices are allowed with either inlet. An editor changes the inlet as requested and clears the label requirement only when the inlet changes.

Reading back gives the requested inlet. Reapplying the current inlet leaves everything intact. Yet starting with A and a required label, writing B and then A removes the requirement. Writing A directly keeps it. If the second group needs only the last setting to count, one remedy is to preserve the label requirement when changing the inlet. The source then agrees on both fields after either route ([§4.2](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s42---choose-the-constructor-vocabulary-that-the-receiving-use-needs)).

If the project only changes one reference dataset window once, state that direct revision and any needed Work or successor edition, then stop. Do not create the ConstructorSignature merely to host `retime`. Return to [§4.2](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s42---choose-the-constructor-vocabulary-that-the-receiving-use-needs) if another group needs to repeat and assess the operation.

#### A.6.S:5.3 - Should the expected answer change?

In [the test at 10](27-a-6-rcd---relation-claim-derivation-and-relation-kind-admiss.md#a6rcd56---a-failed-test-after-a-software-change), a team configures a service to generate tests from a selected rule. Its test expects acceptance at 10 under the inclusive rule. A runner tries the test on a version that rejects 10. The reviewer checks the discrepancy against the applicable rule. Who may [stop the change](01-a-6---signature-stack-classify-and-place-boundary-claims.md#a6421---separate-the-grounds-for-acting-from-reports-of-approval) on that finding?

* Change the declared lower bound from inclusive to exclusive. The same generator now expects rejection at 10.
* Keep the inclusive rule. The team changes the generator to copy the output of the very version under test. For a deterministic function with the same inputs, the runner now finds agreement even for an erroneous rejection. A reviewer with the actual response and the independent rule can still detect the error.

[Which operation changed](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s41---decide-whether-a-second-signature-is-needed)? The generator builds the test. Being authorised to revise the law gives no authority by itself to change that generator.

Now two maintainers may change the bound for future orders. Each earlier order must retain its original rule. Before changing a shared default, find which earlier orders depend on it. Keep the old editions accessible and preserve the resolution of protected references. Where the original edition is unknown and only these two rules are possible, the expected answers at 9 and 11 are still known. [At 10 the choice of edition matters](13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule).

To repeat this change, the maintainers declare which references they may retarget and which must still resolve as before. An edit that redirects an earlier order breaks this [law of revision](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s42---choose-the-constructor-vocabulary-that-the-receiving-use-needs) even if all the tests for future orders pass. A reviewer can identify that breach without permission to edit the declaration.

### A.6.S:6 - Bias-Annotation

Scope: signature engineering under the entry condition. The two-signature branch requires an identified reuse.

* **Architecture bias (Arch):** a reusable ConstructorSignature can improve repeated work but can also turn one edit into a framework.
  *Mitigation:* require a named receiver for the reusable vocabulary and laws; otherwise use the direct move and stop.
* **Onto/Epist bias (Onto/Epist):** treating “editing the signature” as harmless can hide semantic change.
  *Mitigation:* distinguish a direct edit or new same-EntityOfConcern edition from an A.6.4 retargeting. A changed C.2.1 discriminator identifies another episteme; A.6.4 opens only when the EntityOfConcern changes.

* **Pragmatic bias (Prag):** repeatable operation declarations cost authoring effort.
  *Mitigation:* introduce them only when a named receiver would otherwise reconstruct the same vocabulary or law.

### A.6.S:7 - Conformance Checklist

| ID | Requirement | Purpose |
| ---: | --- | --- |
| **CC-A.6.S-1** | State the assertion, revision, relation, arrow, application, or Work first. If it answers the receiving use, no ConstructorSignature or pair object is required. | Preserves the cheap direct path. |
| **CC-A.6.S-2** | A ConstructorSignature appears when a named receiving use needs reusable constructor vocabulary, laws and applicability under A.6.0:4.8; a concrete anticipated use can qualify. It is an independently identified U.Signature, without a U.SignatureEngineeringPair. | Prevents an unsupported pair and needless second signature. |
| **CC-A.6.S-3** | When both signatures are relevant, state any actual dependency or source-use relation the receiving claim needs. They may also be named without a relation claim; co-mention alone establishes none. | Keeps the useful connection explicit without inventing a universal pair. |
| **CC-A.6.S-4** | The ConstructorSignature declares only operation families its named receiver reuses. A.6.5 slot verbs, A.6.6 declaration-change labels, A.6.2-A.6.4 arrows, E.17 views, assignment identity, and evidence are each conditional on their own current use. | Prevents the constructor menu from becoming a mandatory package. |
| **CC-A.6.S-5** | A meaning change identifies a new TargetSignature episteme when a C.2.1 discriminator changes. State edition, continuity, and reference-retargeting claims only under their predicates; use A.6.4 only when the EntityOfConcern-retargeting arrow `r` is current, and identify any bounded-use assertion `q` and current-case judgement separately. | Separates episteme change, editioning, reference change, and retargeting. |
| **CC-A.6.S-6** | If an A.6.2-A.6.4 arrow is declared, keep the arrow, any separately governed use assertion, any current-case judgement, operation description, application, and Work distinct. Name the endpoint values and neighboring facts read or compared; the arrow changes no neighboring relation occurrence. | Preserves the arrow/application/Work boundary. |
| **CC-A.6.S-7** | If E.17 publication is used, each face is a faithful publication form over the source episteme and adds no new claim. A claimed `U.View` requires E.17.0 conformance; an A.6.3 construction is separate and conditional. Preserve applicable boundary claim-set traceability under §4.4. The publication occurrence, carrier, viewpoint use, conformance, and Work remain separate. | Prevents publication drift. |
| **CC-A.6.S-8** | A System, not a signature, assignment, or local system-role kind, performs actual Work. Recover each actual performer's complete A.13 core, including its classification and obtaining A.2.1 assignment, and let A.15.1 independently admit the Work as in §4.0; add the separate F.6 Work-assignment relation afterward only when the receiving claim consumes precise attribution through that same assignment. Add application, carrier, provenance, or evidence relations only when their own distinctions are needed. | Preserves agency without mandatory attribution paperwork. |
| **CC-A.6.S-9** | Laws, operational admissibility, deontic commitments, evidence use, and Work remain under their direct patterns. The TargetSignature and ConstructorSignature do not become all-purpose containers. | Preserves A.6.B and direct-relation boundaries. |
| **CC-A.6.S-10** | The account begins with an ordinary sentence naming what to construct, what is being changed or reused, or what was done, and what the user can expect or establish. Use formal vocabulary where it helps the recipient derive, check, construct or communicate what the task requires. | Check what follows from the opening sentence with the preparation assumed, before relying on a later definition (§4.4). |

### A.6.S:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Why it fails | Repair |
| --- | --- | --- | --- |
| **Pair object by juxtaposition** | Two signatures are named and called `U.SignatureEngineeringPair`. | No admitted kind, predicate, applicability, or occurrence identity exists. | Retire the pair token; state the dependency or use that obtains, or merely name both signatures. |
| **ConstructorSignature for every edit** | A one-line revision acquires two operation lexicons, arrow metadata, assignment, evidence, and publication records. | Reusable declaration work has replaced the actual task. | State the direct revision and stop; add a ConstructorSignature only for a named reuse of its vocabulary and laws. |
| **One publication mixes declaration and work record** | Target laws, constructor notes, review history, gates, and Work evidence share one undifferentiated artifact. | Signature, operation description, application, Work, and carrier cannot be distinguished. | Separate only the objects current for the receiving use; do not create a ConstructorSignature merely to hold notes. |
| **Silent semantic edit** | A law or applicability changes while consumers still cite the old episteme. | A new C.2.1 discriminator triple is presented as the same episteme. | Identify the successor episteme and the edition, continuity, or reference change actually used. |
| **Arrow as performed operation** | An A.6.2 arrow is said to author, validate, or publish a signature. | Mathematical relation, application, and Work collapse. | Let the arrow compare epistemes; identify any application, System, and Work separately. |
| **View as another truth** | Plain and Tech faces add different commitments. | Publication gained semantics. | Keep each face a faithful E.17 publication form over the source episteme and state any new claim separately; use §4.4 for view membership and boundary claim-set integrity. |
| **Episteme as actor** | The ConstructorSignature builds or publishes the TargetSignature. | Hides the acting System and gives agency to a description. | Say what the signature describes; name the System and Work only when the receiving claim needs them. |

### A.6.S:9 - Consequences

**Benefits.** One-off work remains readable and cheap. Repeated engineering can still reuse a stable ConstructorSignature. Edition, view, arrow, application, Work, assignment, evidence, and carrier claims remain independently repairable.

**Costs.** A project must decide whether reusable constructor content is needed by a named receiving use instead of opening a standard package automatically. When it is needed, maintaining another signature costs attention. The mitigation is the named-receiver test and a declaration containing only the vocabulary and laws that receiver reuses.

**Adoption test (informative).** What signature claim or change is current? For a proposed rule, can users still obtain what the declaration offers and exercise the choices it leaves to them (§4.1)? Does the direct account answer the question at hand? Which named receiver, if any, needs reusable constructor vocabulary and laws? A valid adoption result may contain one TargetSignature and one ordinary revision sentence, with no ConstructorSignature.

### A.6.S:10 - Rationale

Stable boundaries sometimes benefit from a reusable description of how they are revised. That is the useful two-signature technique: one `U.Signature` is the current target declaration, and another `U.Signature` declares constructor operations for a named reuse. It is not a universal architecture for editing and does not require a third pair object.

A.6.5, A.6.6, A.6.2-A.6.4, and E.17 supply distinct optional moves. Treating all of them as mandatory constructor primitives would recreate the ambiguity and overhead those patterns are meant to remove. The direct move comes first; the reusable ConstructorSignature packages only the operation language that has a receiver.

The result keeps viewing, declaration edits, episteme succession, reference retargeting, EntityOfConcern retargeting, application and Work distinct. A.6.B separately recovers the law, admissibility, deontic or observation claim hidden by contract wording.

### A.6.S:11 - SoTA-Echoing

* **What must happen after a reply?**
  Adopt the separation of the operation declaration from handling in [Leijen (2017), §§2.3–2.4](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/algeff.pdf#page=3). A handler can stop or resume a computation more than once. [Hillerström and Lindley (2018)](https://www.research.ed.ac.uk/en/publications/shallow-effect-handlers/) compare deep and shallow handlers. In §§4.1 and 5.1, matching the result type leaves the continuation to check. If further requests can arise, determine which handler then applies. A software rule alone cannot establish delivery.

* **Which edit laws does the recipient need?**
  Adapt the two laws for a fixed source type and view type in [Pickering, Gibbons and Wu (2017), §6](https://mpickering.github.io/papers/profunctor-options.pdf#page=23). [Foster et al., pp. 6–7](https://www.cis.upenn.edu/~bcpierce/papers/lenses-full.pdf#page=7) treat overwriting earlier edits as a separate, optional law. §§4.2 and 5.2 show where the first two leave an earlier edit visible. Revisit the laws if some writes become unavailable or the source must retain history. A viewing or retargeting arrow alone supplies no update operation.

* **What can a reader recover from a view?**
  Adapt [ISO/IEC/IEEE 42010:2022, §§3.7–3.8](https://www.iso.org/standard/74393.html). A viewpoint frames concerns and the view addresses them. §4.4 uses this distinction to find a question a faithful publication might leave unanswered. Recheck on a change of reader or concern. E.17.0 governs any FPF view membership claim. A reusable operation for producing such views is a further choice under §4.2. To assign responsibility for a view, identify the parties and the rule that makes one answerable for it.

* **Can each participant follow a rule for the whole exchange?**
  Adapt the distinction between allowed sequences and local implementability from [Li and Wies (2025), §1, Fig. 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol352-itp2025/LIPIcs.ITP.2025.15/LIPIcs.ITP.2025.15.pdf#page=2). A condition on a message can use information unavailable to its sender. §§4.1 and 5.1 apply that test to who can revise or omit a term. Recheck on a change in order, permitted messages or knowledge. The test for a particular conflict gives no general proof of progress for an asynchronous protocol.

* **Can we recognise a retry and still honour a second refund?**
  [Stripe’s refund operation](https://docs.stripe.com/api/refunds/create) identifies a payment and permits partial refunds. Its [API v1 retry policy](https://docs.stripe.com/api/idempotent_requests) associates a result with a request key for a limited time. [Amazon Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains why the caller supplies an identifier and why recording it and making the change need to be atomic and isolated from concurrent attempts. [§5.1](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s51---repeated-engineering-of-a-service-boundary) applies these distinctions to an edit of the law for a single ledger. Check other effects and replies separately.

* **Where did the expected answer come from?**
  [Schemathesis](https://schemathesis.readthedocs.io/en/stable/reference/checks/) tests generated requests against response conditions that depend on the schema and check settings. [Playwright](https://playwright.dev/docs/test-snapshots) can take the reference image from an actual rendering. Both can detect discrepancies. In [§5.3](36-a-6-s---targetsignature-and-optional-constructorsignature.md#a6s53---should-the-expected-answer-change) ask which discrepancies can disappear when the reference changes. Establish the rule for selecting it before accepting agreement as evidence of compliance.

### A.6.S:12 - Relations

* **Depends on:**

  * A.3.1/A.3.2/A.15/A.15.1/A.15.2 — Method, MethodDescription, WorkPlan, Work, and work-result separation
  * A.7 — Strict Distinction (object ≠ description ≠ carrier; Face ≠ Surface)
  * A.6 — Signature Stack: Classify and Place Boundary Claims
  * A.6.0 — `U.Signature`
  * A.6.2 — effect-free episteme-arrow discipline, only when a constructor operation uses a mathematical arrow; endpoint facts are read or compared, not changed by the arrow
  * A.1, A.13, and A.15.1 — System admission, the complete actual-performer core including local-kind classification and an obtaining A.2.1 assignment, and independent dated-Work admission; F.6 follows only for precise attribution through that same assignment
  * C.2.1 — episteme identity through claim content, EntityOfConcern, and effective ReferenceScheme, with empirical grounding and edition continuity kept as separate direct relations
  * (optional) E.18 — TransformationFlowStructure, when signature-construction work is represented as a transformation-flow structure
  * E.10 and LEX discipline — if the publication uses Plain twins (“the signature being engineered”) or shorthands, keep their exact Tech readings recoverable and keep Plain twins out of normative register
  * A.6.3 — Episteme viewing — EntityOfConcern-preserving episteme construction
  * A.6.4 — EntityOfConcern-retargeting arrows, their separate C.2.1 bounded-use assertions, and separate current-case judgements
  * A.6.5 — relation-declaration slot discipline
  * A.6.6 — Base Declaration Discipline
  * A.6.B — Boundary Norm Square & Claim Register discipline
  * E.17 and E.17.0 — MVPK and multi‑view describing

* **Coordinates with:** A.6.5 for a compatible RelationSignature SlotSpec and its designation operations, and A.6.6 for direct base-dependence assertions and optional declaration history. Neither vocabulary is mandatory.

* **Constrains:** a signature-engineering use only where the relevant meaning change, edition, reference retargeting, view, application, or Work claim is current; one distinction does not make the others mandatory.

### A.6.S:End
