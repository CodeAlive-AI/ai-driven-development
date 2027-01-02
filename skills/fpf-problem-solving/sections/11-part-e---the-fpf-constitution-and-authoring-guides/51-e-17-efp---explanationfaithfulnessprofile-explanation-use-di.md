## E.17.EFP - ExplanationFaithfulnessProfile — explanation-use discipline over existing MVPK faces

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**One-line summary.** `ExplanationFaithfulnessProfile` classifies the bounded explanation use of a publication expression or representation of one exact claim-bearing episteme. The profile neither identifies the episteme expressed by the text nor turns changed claims into another expression of the source.

**Explanation-facing text in plain terms.** Consider a text expression constructed under the rules of an existing MVPK face. It may express only the part of an exact source edition needed for a declared explanation use. Identify that edition by its ClaimGraph, exact EntityOfConcern and effective ReferenceScheme. Then test whether this expression recovers enough of that edition for the use under E.24.PUB.

Omitting other source content neither claims whole-source coverage nor by itself constitutes another episteme. A changed assertion, concern or effective scheme needs its own identity decision.

**First identify the episteme and test the expression (ontic first screen).** Recover the reader’s question from the request for an explanation. An editor may declare a narrower use that the expression can already serve. If so, establish what that use contributes to the requested explanation (C.39.QR:4.1). Identify the source and the claims and grounds the reader needs before assigning a class.

1. Recover the exact source edition's ClaimGraph, EntityOfConcern and effective ReferenceScheme under C.2.1. Equal displayed words alone do not establish this identity.
2. Test whether the text expresses enough of that edition for the declared use under E.24.PUB §4.2. Try the reader’s question with only the text and what the reader can reach. To find a missing premise, vary a condition on the source inference (§4.2.b). For a method, try the step before showing its solution (§4.4). For a mathematical explanation, follow the operation back to the original question (§12a). Preserve every qualification that changes the answer or its required grounds, keep the source return, and disclose use-relevant omissions. A partial expression may qualify. A missing required condition leaves source sufficiency unresolved or fails the test, even when each displayed sentence is individually true. Omission alone does not create a target episteme. Apply A.6.3.RT as well when a representation-change claim is current.
3. If the text asserts changed content or concerns another entity or effective scheme, identify the exact target under C.2.1 and the source-to-target relation claimed under A.6.3.CR, A.6.3.CSC, A.6.4 or another applicable pattern. Establish that relation independently before EFP classifies the target expression. The class creates neither participant nor relation.
4. A causal or counterfactual addition belongs to a separately identified target with the source relation and causal grounds required by its claim. Reuse an independently supported C.28 conclusion within its limits; use B.5.2 when a new explanatory hypothesis must be generated or compared. EFP may classify the resulting expression when that classification is still needed.

**Explanation-use relation in plain terms.** State which exact episteme the published text expresses, how that episteme relates to the named source when it is a different target, which explanation-use class applies, and what downstream claim or effect stays outside the profile. Name the exact E.24.PUB publication occurrence, pins, traces, or provenance only when they are material to the present use.

**Use this when.** Use EFP when a source-pinned, reconstructive, didactic, or speculative ambiguity changes how a published explanation expression may be reviewed or used—especially for generated, retrieval-facing, model-facing, derivative, or interactive explanation. Authorship alone does not trigger the profile.

**What goes wrong if missed.** A publication expression, a rewritten episteme, and a new hypothesis are all called a rendering of one source. Helpful wording then hides a changed claim-bearing object or an unsupported source relation.

**What this buys.** First identify the episteme, then classify the bounded explanation use. The reader can tell which episteme is being published, how a changed target was obtained, and which stronger use remains blocked.

**Use a simpler note when it suffices.** A locator with a warning may let a reader find the source. To explain, make the needed connection and its grounds accessible. Establish separate claims about rewriting, representation, coarsening, comparison, retargeting, hypotheses, evidence, work, assurance or gate passage under the applicable patterns.

**First output.** One compact explanation-use note naming the exact source or related target episteme, explanation class, source reference, bounded explanation-reader use, blocked downstream use, and reopen or boundary condition.

The note names a source-to-target relation when the text expresses a separately identified target, including a changed concern or effective scheme. MVPK face, pins, provenance, and other source fields are inherited by reference unless ambiguity or a load-bearing use makes them relevant.

**Lower-burden ordinary branch.** Derive the answer from the note and what it makes accessible in time, using the reader’s stated preparation (§4.2.b). If this works and the wording rules out the unsupported inference at issue, stop expanding the note. Check [§4.2.a](51-e-17-efp---explanationfaithfulnessprofile-explanation-use-di.md#e17efp42a---working-model-first) separately for any required record of the source and reasoning. If a class distinction still affects what the reader can conclude or do, use the compact EFP result.

**Load-bearing use.** Open the fuller explanation review only when the rendering will guide work or reliance, be relied on externally, be disputed, cross contexts, affect the status of a participant covered by the decision, or be cited as evidence, approval, engineering justification, gate, or release reliance.

**Stop condition.** Finish when the expression and its accessible sources serve the promised use and readers can tell when to return to them. For a partial answer identify the remaining question.

**Bounded explanation-use examples.**

| Bounded explanation use | Source-finding check with no downstream claim or effect | Blocked explanation use |
| --- | --- | --- |
| A `SourcePinnedExplanation` or `SourceLinkedExplanationReconstruction` helps navigation, bounded restatement, or source inspection with pins and trace visible. | A didactic explanation helps onboarding or source-finding, while any operative claim returns to the exact source or target episteme and its obtaining source-to-target relation. An `A.10` evidence path opens only when the receiving use needs evidence. | Fluency alone is taken to establish assurance, approval, gate passage, release permission, or evidence of a claim or of work performed. Check any grounds the explanation actually supplies under the applicable rule (§4.5.c). |

**Neighboring patterns and project records.** `E.17.ID.CR` supplies the bounded-comparison discipline for a comparative review unit. `A.6.3.CR` and `A.6.3.RT` define same-entity rewrite and representation change. `A.6.3.CSC` defines the narrower-use result, blocked downstream use, and source-bearing reopen needed after deliberate coarsening. If the new explanation also changes the categories, identify what each account describes (`E.17` §5.1a). For the same EntityOfConcern, check which earlier claims survive the change of interpretation. Use `A.6.3.RT` to assess a change of representation. Use `A.6.4` when a claim about one subject is to support a conclusion about another.

`A.15` governs System-Role–Method–Work alignment. `A.15.1` independently admits dated Work. `A.15.4` repairs an appearance-based work or reliance use only while its prerequisite remains unclear. `B.3` supplies assurance and engineering-justification tests. `A.20` tests a named internal constraint for a stated case under that pattern's subject and applicability conditions. `A.21` governs a named gate decision under its applicable profile.

For permission-looking or policy-bearing prose, use `A.2.8.PER` for strong grants, exercises, weak non-prohibition/non-violation findings, and permission conflicts. Use `A.2.8` for obligation, recommendation-as-duty, and prohibition commitments. Use `A.2.9` for the communicative Work that institutes or revokes an effect.

**Common wrong escalations and boundary transfers.** Do not use this profile to hide new claims, bridge-comparison load, action-selection pressure, or gate-bearing guidance inside helpful prose. If the rendering is a bounded comparison, apply `E.17.ID.CR`. If it is only same-entity rewriting or representation shift, apply `A.6.3.CR` or `A.6.3.RT`. If a deliberately coarsened rendering's narrower bounded claim or effect, blocked downstream use, and source-bearing reopen are the problem, apply `A.6.3.CSC`. If it is already making world, work or reliance, assurance, or gate-bearing claims, leave `E.17.EFP` for the more exact downstream FPF pattern or project-side record.

**Generated-explanation repaired case.** Identify the exact source by its claims, concern and effective scheme, then test the generated text for the declared use. A sufficient partial expression may remain an expression of that source. Missing use-relevant content requires source return or repair, not automatic target creation. Changed assertions require an exact target and an independently obtaining source-to-target relation. An identity, sufficiency or relation gap leaves classification for that use open.

After identity and bounded sufficiency are settled, recover the source basis for each operative claim used beyond reader help. Use `A.10` when its evidence/provenance account is needed for the named reliance. An assurance, gate, work, permission, approval, or release claim also needs its applicable pattern and exact project record when required. Missing grounds keep the dependent use at reader help or source-finding.

**Common wrong first interpretation.** A fluent, confident, source-linked, or reliable-looking explanation is treated as evidence. First identify the exact episteme expressed by the text and any required source-to-target relation, then classify its publication expression for reader help or source-finding. Only an operative claim with an A.10 evidence path or another source relation that carries, supports, or exposes the source basis for the operative claim can carry downstream reliance.

If a generated explanation says "reliable" but no operative claim maps to a source relation, the E.17.EFP result is limited to source-finding or reader help. If someone nevertheless proposes relying on it downstream, the receiving `A.10`, `B.3`, `A.21`, or other relation named by value can return evidence-needed or no-bounded-current-use for that attempted reliance. It is not weak evidence by style, confidence, fluency, or citation-like wording.

**Generated-retelling survival.** Compression or omission may preserve a source edition's inspectable reader-help use, source-finding cue and quoted pins when the partial expression remains sufficient under the ontic first screen. State the limited use and material omissions. If the text strengthens or otherwise changes an assertion, or changes the concern or effective scheme, identify the target and establish its claimed source-to-target relation before classifying the target expression. Fluency and links establish neither identity nor sufficiency, evidence, assurance, permission, gate passage or work authority.

**Derivative text and adaptation source-link rule.** A fork, adaptation, abridged guide, translation, generated explanation, tutorial or access-format conversion first undergoes the same identity-and-bounded-sufficiency test. A sufficient partial expression may remain a source expression. Insufficient expression returns the exact missing source content or condition. A changed claim-bearing target requires its own identity and an obtaining direct relation. EFP then qualifies explanation use only if needed.

If the result will guide work or reliance, map each operative claim to its source basis. Use `A.10` when the evidence/provenance account must remain replayable for that reliance. Withhold reliance on unmapped claims. Keep independently supported uses.

**Published-expression and episteme identity over revision and regeneration.** Reidentify the source or target through ClaimGraph, exact EntityOfConcern and effective ReferenceScheme, then retest expression sufficiency for the declared use. A different selection of source content may remain another sufficient expression of the same edition. Equal words about another concern or under another effective scheme do not establish the same episteme. A changed target requires its direct source-to-target relation. Face, prompt, template, carrier or title alone settles none of these questions.

When use beyond ordinary reader help depends on how the text was produced, trace the particular output back through generation and editing. Check which version of the source reached each step and where its contribution can be traced in the result. If both a fresh extraction and a reused draft could explain the wording, look for the inputs and changes recorded for that run. Identify the generation or production relation and the source references it used only as far as the evidence allows. Neither relation changes episteme identity by itself. EFP records only the bounded explanation use of the resulting published expression.

**Pattern basis.** E.17 supplies face discipline; E.17.0 supplies viewpoint/view conformance only when `U.View` membership is material.
**Builds on.** `E.17.0 MultiViewDescribing`; `E.17` MVPK; `A.7`; `E.10.D2`; `A.6.B`; `F.9`; `F.18`.
**Coordinates with.** `ConservativeRetextualization`; `RepresentationTransition`; `E.17.ID.CR ComparativeReviewUnit`; `A.6.4`; `A.10`; `A.15`; `A.15.4`; `B.3`; `A.20`; `A.21`; `A.2.8`; `A.2.8.PER`; `A.2.9`.

### E.17.EFP:1 - Problem frame

The exact source episteme may need more than one publication expression or representation. Explanation work may also produce changed claim content. Identify the resulting target episteme under C.2.1 rather than treating its ClaimGraph as the whole episteme or hiding changed content inside the word `rendering`. Recurrent cases include:

- a manager-readable expression of the same technical ClaimGraph;
- connective explanation that remains entailed by the source, or else belongs to an exactly related target episteme;
- didactic use of a sufficient source expression, including a partial expression, or of a separately identified target with an obtaining rewrite or coarsening relation;
- exploratory use of a publication expression of a separately constituted hypothesis episteme.

FPF uses C.2.1 for episteme identity, A.6.3 and neighboring patterns for source-to-target relations, `E.17.0` for viewpoints and views, `E.17` for reusable publication-face rules, and E.24.PUB for exact expression, form conformance, bearing and publication availability. EFP supplies only the remaining bounded explanation-use classification of one expression of the already identified source or target episteme.

### E.17.EFP:2 - Problem

Without a dedicated profile:
1. an expression of the source, a rewritten target episteme, and a new hypothesis blur together;
2. readers use explanation prose as if it were a second source of semantic rules;
3. publication-side reviewers cannot tell which expressions remain within the bounded use of their explanation class;
4. source and evidence details are either demanded for every explanation or omitted when a named claim, dispute, derivative, or reliance needs them;
5. an EFP class quietly substitutes for C.2.1 identity, an obtaining source-to-target relation, bridge work, or a gate decision.

### E.17.EFP:3 - Forces

- **Clarity vs semantic restraint.** Explanation can help readers, but it does not mint new semantic commitments on publication faces.
- **Face discipline vs reader fit.** The same episteme can need different forms, while changed claims identify another episteme even when reader fit motivated the change.
- **Traceability vs accessibility.** Simpler renderings are useful only if readers can still recover how they relate to the source.
- **Didactic usefulness vs policy misuse.** A didactic or speculative retelling can help readers. Present it so they can distinguish it from assurance or gate-bearing content.
- **Explanation vs interpretation.** Some moves still belong to explanation rendering; other uses require interpretation, retargeting, or the FPF rule or project record that defines the world-side or gate claim.

### E.17.EFP:4 - Solution — review profile for explanation renderings on existing MVPK faces

#### E.17.EFP:4.1 - Informal definition

> `ExplanationFaithfulnessProfile` is a review profile for the explanation use of publication expressions or representations of exact claim-bearing epistemes on existing MVPK faces. E.17 supplies face discipline. E.17.0 supplies viewpoint/view conformance only when `U.View` membership is material.
>
> It does not create a new face family, episteme, or source relation. C.2.1 first identifies the exact episteme expressed by the text. E.24.PUB identifies the expression used here and any selected form conformance, while A.6.3.RT governs a claimed representation transition. When claim content changes, the applicable source-to-target pattern defines the relation and its obtaining test. EFP then states the bounded explanation use of that already identified expression.

#### E.17.EFP:4.1.a - Profile, episteme, and published-expression distinction

`ExplanationFaithfulnessProfile` is a **review profile**. Its cases concern passive publication expressions or representations of an exact `U.Episteme`.

Identify the episteme through its claim content, exact concern and effective scheme. Test the expression's sufficiency for the declared use. Then classify that explanation use. Partial expression can preserve the source identity. Missing needed content blocks that use, while a changed target needs a C.2.1 identity and an independently obtaining source-to-target relation. An EFP class supplies none of these prerequisites.

#### E.17.EFP:4.1.b - How to read this profile

This profile does not decide whether a claim is true or which claim-bearing object exists. It starts after C.2.1 identity and any required source-to-target relation are recoverable, then qualifies the explanation use of one publication expression or representation.

- `Faithfulness` names the review question for that explanation use, not a pass verdict or an episteme-identity rule.
- Class names are bounded-use labels for an expression or representation, not merit labels and not source-to-target relations.
- Use E.17 for reusable face rules and E.24.PUB for exact expression, form conformance, carrier bearing and publication availability.
- A changed assertion, concern or effective scheme reopens episteme identity even when the prose remains explanatory, didactic, reconstructive or speculative. Selecting only enough source content for a bounded use does not itself assert a changed ClaimGraph.
- A causal or counterfactual addition requires a separately identified target and grounds for that claim. C.28 governs causal support; B.5.2 supplies a new explanatory hypothesis when that is the work needed.

#### E.17.EFP:4.1.c - Local working vocabulary

The following terms apply to this review.

- **Source episteme and publication occurrence** = the exact source `U.Episteme` edition and, when material, the exact E.24.PUB `EpistemePublicationRelation` occurrence through which it is available. Neither is an expression, MVPK face, reusable form, carrier, or arbitrary physical item.
- **Current claim-bearing episteme** = the exact source or target edition identified by ClaimGraph, EntityOfConcern and effective ReferenceScheme. The published expression may express a sufficient part of that edition for the declared use. A target's claimed source-to-target relation must obtain under its direct pattern.
- **Published explanation expression** = one independently identified sign construction that expresses enough of the current claim-bearing episteme for the bounded explanation use. Identify its expression domain and equality rule under E.24.PUB when comparing what was supplied. It follows the reusable rules of the selected MVPK face. Those rules are not the filled text and do not acquire its explanation-use class.
- **Class assignment** = the explanation-use class assigned to that published expression on that face for the use under review.
- **Bundle-local class difference** = a case where two expressions in one bundle carry different bounded explanation uses.

These are review aids, not new kinds or relation types. EFP neither creates the current episteme nor substitutes for C.2.1, E.24.PUB, A.6.3, B.5.2, or another direct source-to-target pattern.

#### E.17.EFP:4.2 - Core profile fields

Perform the ontic first screen once without copying its result into a metadata record for every note. Most published expressions whose identity branch is already recoverable need only the compact explanation-use note:

| Core field | Question |
| --- | --- |
| `explanationClass` | Which local profile value is assigned for this use of the rendering? |
| source reference | Which exact source or related target edition, identified by claims, concern and effective scheme, does the text express sufficiently for this use? Which locator reopens that decision and any material omissions? Which E.24.PUB occurrence matters only when availability is load-bearing? |
| bounded explanation-reader use | What can the explanation reader do with this explanation now: understand, navigate, inspect, teach, or prepare review? |
| blocked downstream use | What wider claim or effect is not carried by the explanation? |
| reopen or boundary condition | What source change, dispute, use escalation, missing source relation, or neighboring-pattern boundary condition ends this profile use? |

The fuller field vocabulary below opens only when ambiguity or load-bearing use is present: different explanation classes for expressions constructed under the selected faces, source linkage dispute, connective reconstruction, reader-fit dispute, interaction or statefulness, derivative rendering, cross-context reuse, cited reliance, work or reliance, evidence, gate, engineering justification, bridge, or coarsening boundary.

- `faceRuleRef = E.17` and `viewpointConformanceRuleRef = E.17.0`;
- `sourcePublicationOrRecordForm`;
- `targetPublicationOrRecordForm`;
- `changeTargetRef`;
- `entityOfConcernPolicy = preserve` for explanation renderings over the same underlying source `U.Episteme` edition;
- `boundedContextPolicy`;
- `viewpointPolicy`;
- `referenceSchemePolicy`;
- `representationLanguagePolicy` identifies what the rendering must preserve or may change about the language used for its expression. An episteme-specific convention for interpreting a value belongs with `referenceSchemePolicy` when it affects the claim.
- `groundingPolicy`;
- `referencePlanePolicy`;
- `claimPolicy`;
- `claimScopePolicy`;
- `publicationScopePolicy`;
- `reliabilityTransportPolicy`;
- `pinningPolicy`;
- `provenancePolicy`;
- `lossProfile`;
- `claimContinuityClass`;
- `microtheoryContinuityClass`;
- `onticContinuityClass`;
- `bridgeUseCondition` (formerly `bridgeRequirement`, used when the explanation relies on a correspondence between source and receiving meanings under F.9);
- `worldContactPolicy`;
- `evidencePolicy`;
- `gatePolicy`;
- `workCrossing`;
- `sourceRelationRuleRef?`, `upstreamAuthoritySourceRef?`, `downstreamUseRuleRef?`, and `downstreamAuthoritySourceRef?`;
- `boundedFaces`;
- `publication-face kind value` when `publication face/form` or `interop publication form` discipline is present;
- `publicNamePolicy`;
- `explanationSourceRelationClass` using the shared `E.17:5.1b` vocabulary when source pointer, source availability or retrieval, source use, source faithfulness, claim-source relation, contradiction, omission, claim widening, added linkage, independent verification, bounded use, forbidden downstream use, or reopen trigger could diverge;
- no generic source-relation field; source relation is recorded through `explanationSourceRelationClass`;
- `augmentationRelation`;
- `addedLinkPolicy` when a non-obvious `SourceLinkedExplanationReconstruction` connective points to a derivation from the source claims or to an exact relation occurrence that those source claims already report and whose obtaining is independently established;
- `targetUserModel?` when reader-fit materially shapes the rendering;
- `interactionMode?` when the explanation is more than one static explanatory paragraph;
- `contrastiveQuestion?` when the rendering is answering a user-facing contrast or why-question;
- `boundedReaderUse?` when downstream use is bounded by intended reader and task;
- `overreadRisk?` when overinterpretation pressure is part of the review load;
- `evidenceRelation?` only when a named operative claim or receiving reliance consumes an A.10 evidence/provenance path;
- `noNewBoundaryClaims = true` on explanation faces;
- `compositionRule`;
- `reopenCondition`.

These fields inherit the `E.17:5.1e` local-field rule. They classify one explanation-facing rendering for review. They do not create `U.Kind`, `publication-face kind`, `RelationKind`, `KindBridge`, `EvidenceKind`, `GateDecision`, `SpeechAct`, `Commitment`, `U.Work`, authority reference, publication face, or project-side FPF kind and reference named by value unless another FPF pattern explicitly defines or instantiates that object.

The `explanationClass` value is a local source-relation and bounded-use profile value, not `ExplanationKind`, not `U.Kind`, not `EvidenceKind`, not `FaceKind`, and not a truth certificate.

When claim content changes, pause EFP until the practitioner uses C.2.1 to identify the target episteme and the applicable source-to-target pattern to identify and test the relation. EFP may then qualify a publication expression of that target only when explanation use remains a distinct question. It never substitutes for that relation or its obtaining test.

#### E.17.EFP:4.2.a - Working-model first

Ordinary published expressions do not restate every field or replay the ontic decision. When their exact claim-bearing episteme, MVPK face, any material E.24.PUB occurrence, and already published source references make the branch recoverable, the compact note inherits those conditions by reference.

A source-bearing review record becomes necessary when:
- explanation class differs between expressions constructed under different faces in the same publication bundle;
- the rendering relies on bounded connective prose that is not obvious from the source wording alone;
- didactic or speculative wording creates a credible risk of policy, assurance, or gate misuse;
- source linkage, provenance, or reliability transport would otherwise become unclear;
- the rendering is a fork, adaptation, translation, generated explanation, tutorial, access-format conversion, or another derivative publication that can be mistaken for the source publication, source relation, or source episteme itself.

When one rendering needs its own narrower bounded claim or effect line, blocked downstream claim or effect line, or source-bearing reopen rule because distinctions were deliberately coarsened for reader fit, the issue is no longer only explanation class. Apply `A.6.3.CSC Controlled Semantic Coarsening`.

#### E.17.EFP:4.2.b - What a publication-side reviewer checks first

A publication-side reviewer starts with five questions:

1. Which source edition is intended: what ClaimGraph, EntityOfConcern and effective ReferenceScheme identify it?
2. What explanation did the reader ask for? Can the reader recover the relation and its grounds over the requested range from this expression and the sources they can use in time? Retain the qualifications, source references and omission disclosures that affect this use.
3. Does the text assert changed content or concern another entity or effective scheme? If so, which exact target and independently obtaining source-to-target relation support its expression?
4. Which E.24.PUB expression or applicable A.6.3.RT representation expresses the identified episteme, and what, if anything, does its class change for the reader’s conclusion or action?
5. Has the expression begun carrying another unsupported claim, relation, reliance or deliberately coarsened use that must return to its direct pattern?

**How do I find a missing condition?** Trace the answer the reader needs back to the grounds the source gives for it. For an observation, how was the result obtained and what did it cover? For a choice, what reason does the source give? Take a condition on the observation, the inference or the choice. Hold the other grounds fixed where possible and ask what the source warrants if the condition fails. If several conditions must change together, follow the permitted change. Could the shortened text stay true while the reader loses the grounds for the answer? Recover what distinguishes those situations and show the reader where to establish it. For a proposed instruction, check both directions. What does the source say has to hold for this use? Could the reader follow the instruction and still fail that test? Could it take away an option the source promises? Follow earlier choices through their later uses. If the author devised one way to supply what the user needs, identify what warrants that choice. Is there a reason why others must use the same way?

A record can explain why somebody chose one method on one occasion. If readers must choose on another occasion, look for the rule connecting their circumstances to the alternatives while the choice is open. Can they establish which conditions hold and what follows in each branch without supplying a choice from the illustration? Give the general argument or a usable route to it. Where the source establishes only the earlier decision, state what is still missing for the later one.

**Would a short note suffice?** Try the reader’s task with the note and what it lets them reach. If that supplies the explanation and its limits, ask what different interpretations of the note would change in its use. If the source, relation and permitted use are clear and classification would change nothing, keep the note for that use. Check separately whether [§4.2.a](51-e-17-efp---explanationfaithfulnessprofile-explanation-use-di.md#e17efp42a---working-model-first) requires a review record that identifies the source. Even when a class label would change no action, preserve all the grounds that record requires. If a prerequisite is missing, return the gap to the author. A class label cannot supply it.

Where a distinction between classes matters, record the class that follows from the answers above (§4.3.a). Give further detail for each publication form only where §4.2.a requires it.

#### E.17.EFP:4.2.c - Interpretant-side block

This profile classifies the explanation use of expressions constructed under existing faces. It does not describe full interactive explanation systems.

When reader fit materially changes the explanation class, bounded use, blocked use, or reopen condition, make only the distinction needed for that change. A familiar audience and static note may need no separate reader-model field. A contrastive or interactive case may need one or more of `targetUserModel`, `interactionMode`, `contrastiveQuestion`, `boundedReaderUse`, or `overreadRisk`.

These names are optional prompts, not a five-field publication block. They serve only to show the reader-fit difference that changes the present use.

If the use depends on how much of the account a reader can reconstruct, try their task with what they bring to it. Which distinctions, relations and combinations would they need to recover from the expression? For instance, can they tell which operating conditions the observations cover and which conclusions rest on those observations? Use `C.2.8` with the relevant preparation, access and budget. Check separately whether those connections agree with the source. Keep the exact episteme identified by the first screen: a content change requires its own target, even if the revised explanation is easier to use. The ordinary source-linked note remains sufficient whenever it meets EFP's non-use condition.

#### E.17.EFP:4.3 - Explanation class set

The profile uses four explanation classes:

- `SourcePinnedExplanation`
- `SourceLinkedExplanationReconstruction`
- `DidacticRetelling`
- `SpeculativeRetelling`

In field form, the local assignment is `explanationClass = SourcePinnedExplanation | SourceLinkedExplanationReconstruction | DidacticRetelling | SpeculativeRetelling`.

Class assignment follows, and never replaces, the ontic first screen.

- `SourcePinnedExplanation` qualifies an expression or representation that expresses enough of the exact source edition for the declared use, with qualifications needed for the reader’s conclusion or action, source return and use-relevant omissions recoverable. It claims no whole-source coverage.
- `SourceLinkedExplanationReconstruction` qualifies a non-obvious connective only when it remains in the same source ClaimGraph. Either a stated derivation from the exact source claims recovers it, or the source ClaimGraph already reports an exact relation occurrence shown independently to obtain under its defining pattern. An independently true relation that the source does not claim belongs to another target ClaimGraph.
- `DidacticRetelling` qualifies teaching or onboarding use of a sufficient source expression, including a partial expression, or of an exact target connected under `A.6.3.CR`, `A.6.3.CSC` or another applicable pattern when pedagogy changes claims, concern or effective scheme.
- `SpeculativeRetelling` qualifies only the bounded exploratory use of an expression of a separately constituted hypothesis episteme, normally produced under `B.5.2`. It is not a speculative expression of the original source ClaimGraph.

These values are not `U.Kind` values, MVPK faces, semantic merit grades, source-to-target relations, or episteme identities. They state how the published expression may be used after those objects and relations have been recovered.

Assign the class for the use under review. A teaching passage can quote the source or reconstruct a connection between its claims. Keep the quotation or derivation available when the reader needs to check it. If different expressions in a bundle convey different epistemes, identify each episteme and the use of its expression.

#### E.17.EFP:4.3.a - Ordinary class-selection guidance

A practical order is:

1. identify the source's ClaimGraph, exact concern and effective scheme;
2. test sufficiency of the text for the declared use, including qualifications and omissions;
3. identify any changed target and independently obtaining source-to-target relation;
4. identify the expression or representation and assign an EFP class only if that explanation-use distinction changes what the reader can conclude or do.

Use `SourcePinnedExplanation` for a sufficient source expression, `SourceLinkedExplanationReconstruction` for an already justified connective explanation, `DidacticRetelling` for bounded teaching use of the identified source or target, and `SpeculativeRetelling` only for a separately constituted hypothesis episteme. A missing prerequisite returns its exact gap. Any narrower reader-help use must itself satisfy the source-expression test.

Do not keep one narrower-use target with declared source-loss mode inside explanation merely because the prose is reader-friendly. When its narrower bounded claim or effect, blocked downstream use, and source-bearing return are primary, use `A.6.3.CSC Controlled Semantic Coarsening`. EFP may qualify a later publication expression only if explanation use remains a separate live question.

#### E.17.EFP:4.3.b - Entailed connective and `addedLinkPolicy`

To decide whether a conjunction, pronoun or change of order merely clarifies the source, put back the full names and the conditions on each claim. Check which occurrences must refer to the same subject and occasion. If the source already states those connections and the wording adds no proposition, it simply clarifies the source. No `addedLinkPolicy` is needed for that case.

`SourceLinkedExplanationReconstruction` applies to a less obvious connective only when one of two bases is recoverable:

1. the exact source claims plus their effective reference scheme make the connective a consequence under a stated derivation; or
2. the exact source claims already report the relation occurrence, and that occurrence independently obtains under its defining pattern.

When that basis is material but not visible in the prose, a compact `addedLinkPolicy` points to it:

- `addedLinkKind` — the connective being exposed;
- `sourceReferenceSet` — the exact source claims used;
- `effectiveSchemeOrRuleRefs` — the designation, interpretation, ordering, or inference rules used by the derivation;
- `derivationOrRelationRef` — the inspectable derivation or the exact relation occurrence already reported by the source claims and independently shown to obtain;
- `claimContentResult = source-recoverable` — confirmation that the connective introduces no unsupported target claim;
- `reopenTrigger` — a source, scheme, rule, context, or relation change that invalidates the basis.

The policy is an index to the basis, not evidence that the basis exists. `boundednessReason`, a forbidden-link note, or author intent may help delimit use, but none substitutes for `derivationOrRelationRef`.

If neither a derivation nor the required source-reported relation can be recovered, the claimed connection remains unresolved. Withhold it pending support.

When a new claim is established as such, constitute its exact target episteme under C.2.1 and apply the direct relation, bridge, comparison, or B.5.2 hypothesis pattern that fits the new claim. If that result is unavailable, remove the connective or leave EFP. A downgrade label cannot make it source-linked.

#### E.17.EFP:4.4 - Working bounded-use matrix

| Class | Claim/source relation | Augmentation boundary | Usually bounded faces | Usually bounded publication-expression use | Usually forbidden uses |
|---|---|---|---|---|---|
| `SourcePinnedExplanation` | sufficient expression of the exact source edition for the declared use; whole-source coverage is not claimed | no claim-level augmentation | `PlainView`, `TechCard` | source inspection, navigation, or bounded restatement | an assurance, gate, evidence, or work claim not separately established |
| `SourceLinkedExplanationReconstruction` | same source ClaimGraph with a connective recovered by a stated derivation from source claims, or by an exact relation occurrence already reported there and independently shown to obtain | no new relation by class label | `PlainView`, `TechCard` | bounded explanation while the exact derivation or source-reported relation remains recoverable | use for which the source, scheme, derivation, source relation claim, or obtaining basis is unavailable |
| `DidacticRetelling` | sufficient source expression, or expression of a separately identified target connected under A.6.3 or another applicable pattern | pedagogy does not hide target identity or relation | `PlainView` | didactic or onboarding use | policy, assurance, gate, or source-replacement use |
| `SpeculativeRetelling` | expression of a separately constituted B.5.2 hypothesis episteme | causal or counterfactual claim belongs to the hypothesis ClaimGraph | `PlainView` | clearly marked exploratory use | evidence, assurance, gate, release, or policy use |

This matrix assigns no evidence relation. An ordinary EFP result needs no A.10 path. Exact evidence, trace, pin, or provenance details open only when a named claim, dispute, derivative transformation, or receiving reliance consumes them and its applicable pattern or project record requires them.

`ExplanationFaithfulnessProfile` ordinarily stays on `publication face/form`. On an `interop publication form`, identify the exact source. Establish which differences, connections and operations the receiving system relies on. Show how to recover each from what arrives. Try the operation using the received material. Check them over the promised range, including what readers must be able to recover later. The expression cannot introduce explanation-specific semantics into interop publication. Didactic or speculative restrictions are use-profile restrictions over existing faces, not new face kinds.

Source-pinned explanation on `AssuranceLane`-facing publication is exceptional. Unless the exact face or source policy permits that use with visible evidence carriers, source pins, and no added semantics, reviewers treat `AssuranceLane`-facing explanation rendering as blocked.

`DidacticRetelling` may carry analogy, scaffolding, or reader orientation without asserting a domain fact. Every domain claim it does express belongs either to the exact source ClaimGraph or to an identified target episteme with an obtaining source-to-target relation. Marking prose non-canonical or trace-free does not erase claim content, create its episteme, or establish that relation.

When an analogy or scaffold sits beside technical content, make its role visibly distinct. For a method explanation, keep the reader’s starting material, including any answer they must check. Set the worked solution aside. Can the reader recover the required step and its grounds (§4.2.b)? If an argument needed for that step occurs only in the illustration, expose it or point directly to it and state where its premises hold. If it supports only that instance, retain the limit. A visual cue establishes neither episteme identity nor a source relation.

To identify the source or decision, a locator resolving it suffices. If the reader must consult it, follow that route with the rights, equipment and time available. Publish exact claim IDs, pins, trace paths, provenance details, or an A.10 evidence relation only when a named claim, dispute, derivative transformation, or receiving reliance consumes them. A reopenable locator does not by itself establish an evidence path.

When a reader-fit difference changes the bounded or blocked use, state only the relevant audience, interaction, question, use, or overread distinction. Do not publish or inherit all five reader-model fields for ordinary reader help.

#### E.17.EFP:4.5 - Shared explanation rule set

##### E.17.EFP:4.5.a. - Preservation rule

Every published explanation expression under this profile expresses enough of one exact episteme edition for the declared use. Source identity rests on ClaimGraph, exact EntityOfConcern and effective ReferenceScheme. Sufficiency rests on keeping the qualifications needed for the reader’s conclusion or action, source return and disclosure of use-relevant omissions. A partial expression may satisfy both.

Insufficiency does not constitute a target. Changed content, concern or effective scheme requires its own identity decision and any claimed source-to-target relation. E.24.PUB publication occurrence remains separate, and the EFP class changes neither identity nor relation.

##### E.17.EFP:4.5.b. - Loss and reliability rule

A published expression states material omission, reordering, simplification or connection. An omission that removes information required by the declared use blocks that use even when the remaining text is true.

When the expression instead asserts changed content, identify its exact target and establish the claimed source-to-target relation under A.6.3 or another applicable pattern. An EFP label supplies neither missing content nor that relation. Reliability is never silently widened by more persuasive prose.

When a concrete reader-fit difference is load-bearing, expose only enough of its bounded use or overread risk to prevent the didactic or contrastive expression from being mistaken for assurance, policy, or gate guidance.

##### E.17.EFP:4.5.c. - Downstream-use and boundary rule

This profile stays explanation-facing and episteme-facing. It does not decide bridge stance, retargeting, action selection, executable docking, gate-bearing claims or effects, assurance, engineering justification, or work enactment.

If a case starts carrying one bounded comparative review case, rival interpretations, bridge-mediated comparison load, world consequences, work or reliance consequences, gate consequences, assurance, or engineering justification, apply the neighboring FPF pattern, then name the project-side object or record that carries the claim or effect and its FPF kind. Relevant patterns include `E.17.ID.CR`, `F.9` for an obtaining Bridge and its bounded-use claim, `F.9.1` for an optional stance note, `B.5.2`, `A.6.4`, `A.15`, `A.15.1`, `A.15.4` only while an appearance hides the needed work or reliance prerequisite, `B.3`, `A.20`, and `A.21`.

Interpretant-side fields do not weaken that boundary rule. They serve only to bound reader use. They cannot authorize unsupported downstream guidance.

If a coarsened explanation-like rendering needs a narrower bounded claim or effect, a blocked downstream use, and a source-bearing reopen condition, apply `A.6.3.CSC Controlled Semantic Coarsening` rather than keeping the case in ordinary explanation-use discipline.

##### E.17.EFP:4.5.d. - Composition and reopen rule

Repeated `SourcePinnedExplanation` over expressions of the same exact source edition can be idempotent for the same bounded use. Recheck sufficiency if the selection changes. Check also whether a new order or grouping hides a step or changes an inference. Changed assertions, concern or effective scheme reopen C.2.1 identity and any source-to-target relation.

Didactic target expressions reopen when their target edition, relation or use changes. Speculative expressions reopen when their B.5.2 hypothesis edition, prompt relation or exploratory use changes.

#### E.17.EFP:4.6 - Hard boundary rules

A rendering reviewed under this profile keeps the following explicit:
- it does **not** create a second face family;
- it does **not** turn faces into a second semantic rule track;
- it does **not** license new A.6.B boundary claims on explanation faces: law claims, use-boundary claims, deontic or commitment claims, and effect or evidence claims;
- it does **not** replace bridge discipline, retargeting discipline, or world or gate boundary discipline;
- it does **not** let `publication face/form` and `interop publication form` collapse into one undifferentiated explanation channel.

If explanation text carries a changed ClaimGraph, stop class review, identify the exact target episteme and establish that the direct source-to-target relation obtains. Resume EFP only for a publication expression of that target when bounded explanation use remains separately material.

### E.17.EFP:5 - Archetypal grounding

#### E.17.EFP:5.1 - Source-pinned explanation across multiple faces
Compare two ways of telling the same cooling-loop result. Check the loop, load condition, temperature claim and cited observations in both renderings to see whether the reader receives additional evidence or a different expression of the existing evidence.

**Source claim slice.** `Claim D-14: Cooling loop CL-2 maintains the required temperature margin during standard load. Evidence pins: T-44, E-17.`

**`PlainView` rendering.** `Cooling loop CL-2 keeps the required temperature margin during standard load. Source pins: T-44, E-17.`

**`TechCard` rendering.** `D-14 — CL-2, standard load: required temperature margin maintained. Evidence pins: T-44, E-17.`

This stays within `SourcePinnedExplanation` because the rendering changes readability, not the semantic load.

#### E.17.EFP:5.2 - Entailed connective

**Separate account with its own claim designators under thermal scheme `RS_plantThermal`.**

- `D-14: During standard load, CL-2 outlet temperature is at most 65 °C.`
- `D-18: During standard load, inspection criterion IC-7 is satisfied when that same outlet temperature is at most 70 °C.`

**Published reconstruction.** `During standard load, CL-2 outlet temperature satisfies the IC-7 upper-bound criterion stated by D-18.`

The connective is recoverable because both claims concern the same outlet and load context, `RS_plantThermal` supplies the Celsius order, and `65 <= 70`. The compact `addedLinkPolicy` points to `{D-14,D-18}`, `RS_plantThermal.order`, and that one-step derivation, so a reader can check the implication. This expression may be `SourceLinkedExplanationReconstruction` while those premises and rules remain current.

#### E.17.EFP:5.2.a - Non-entailed link exits the profile

**Source claim.** `D-21: The reserve path remained available during observed overload interval O-7.`

**Proposed connective.** `Therefore the reserve-path design is robust against every short overload.`

No source premise, effective-scheme rule, or already obtaining robustness relation derives the universal design claim. `addedLinkPolicy` cannot repair that absence.

To retain the sentence, constitute exact target episteme `E_robustnessClaim` and apply the direct robustness, comparison, bridge, or B.5.2 hypothesis pattern appropriate to the intended claim. Until that relation obtains, remove the sentence or leave EFP. It is not source-linked reconstruction.

#### E.17.EFP:5.2.b - Selected-method explanation with an explicit source relation

**Source slice.** `The method-selection note chooses method M-2 because the material stays below threshold T and resource window W is available. It also says that work plan WP-17 is required before execution and result measurement RM-4 afterwards.`

**Published explanation.** `M-2 is selected here because the material stays below threshold T and resource window W is available. WP-17 is required before the work, RM-4 after it.`

The selection relation and both limits are explicit in the source, so this is ordinary same-ClaimGraph re-expression. It needs no `addedLinkPolicy`. It is not evidence that work occurred, a gate decision, or engineering justification.

For the next job the resource window may have closed. The source explains this choice of M-2. It leaves open whether to wait, change the plan or choose another method when the window closes (§4.2.b).

Selection use concerns exact `U.Method` M-2. Planning concerns `U.WorkPlan` WP-17 under A.15.2. Any claim that work occurred requires a dated `U.Work` under A.15.1. Evidence, engineering-justification, or gate use remains under A.10, B.3, A.20, or A.21 only for a claim of that kind.

#### E.17.EFP:5.2.c - Partial source expression and a mixed-face bundle

**Source edition.** In this example, `ReservePathDescription-E4` concerns path `R-1` and its overload intervals under effective duration scheme `RS_duration`. It contains `D-31: R-1 is configured to remain available for overload intervals no longer than five minutes` and `T-8: Observed interval O-7 lasted two minutes`.

**`PlainView` expression.** `R-1 is configured for overload intervals up to five minutes. Source: ReservePathDescription-E4, D-31. Use: orientation to the configured duration; this expression omits the O-7 observation.`

For that use, D-31 is sufficient and the expression may be `SourcePinnedExplanation` of the same source edition. It does not assert T-8, observed availability or a guarantee. The omitted T-8 does not constitute another episteme, and the class claims no whole-source coverage.

**`TechCard` expression.** `O-7 falls within D-31's configured duration window. Sources: ReservePathDescription-E4, D-31 and T-8.`

That connective follows from `2 min <= 5 min` under `RS_duration`. The expression may be `SourceLinkedExplanationReconstruction` with this derivation pointer. The bundle states the class difference.

The PlainView expression alone cannot answer whether O-7 fits: that use needs the omitted T-8 and must return to it. Neither comparison establishes that the path remained available.

**Missing qualification.** Suppose an identified source edition also states `D-32: This availability configuration applies only while the backup supply is energized`. An expression giving only the true five-minute duration is insufficient for deciding whether the configuration applies during loss of that supply. Return D-32 and the supply-state facts before that use.

This insufficiency creates no target episteme. A separate assertion of unconditional availability would be changed content requiring its own target and relation.

**Equal words, different subject.** The same duration sentence about path `R-2` does not identify the `R-1` source. Likewise, identical displayed duration words interpreted under another effective scheme do not establish the same source identity. Recover the exact concern and scheme and apply the relevant retargeting or scheme-change pattern before claiming a source-to-target relation.

#### E.17.EFP:5.3 - Didactic retelling

**Source episteme claim.** `The pressure-control condition is satisfied whenever the reserve valve opens within 80 ms.`

**Didactic publication expression.** `For onboarding: opening the reserve valve within 80 ms is enough to satisfy the pressure-control condition. The rule alone need not settle what happens if the valve opens later.`

The timing contrast explains the direction of the source implication. `DidacticRetelling` qualifies only its teaching use. If the text instead says that the whole system is safe, that different safety claim requires its own target episteme, an obtaining source-to-target relation, and the applicable safety relation before publication. A didactic label cannot supply them.

#### E.17.EFP:5.4 - Speculative retelling

**Observed-source episteme.** `The pinned source notes record the observed recovery, but they do not explain why the recovery was so rapid.`

That observation may frame an abductive prompt. If `B.5.2` produces hypothesis episteme `E_couplingHypothesis` with claim `A temporary coupling effect may have accelerated recovery`, that claim belongs to the new hypothesis ClaimGraph, not to the observed-source edition.

**Speculative publication expression of the hypothesis episteme.** `Exploratory hypothesis: a temporary coupling effect may have accelerated recovery. This is the separately identified hypothesis, not a claim of the incident source.`

`SpeculativeRetelling` qualifies only this expression's exploratory explanation use. It neither constitutes `E_couplingHypothesis` nor turns the expression into a passive rendering of the observed source.

#### E.17.EFP:5.4.a - Anti-example: explanation that quietly becomes a new claim

Report availability for the observed overload interval (§5.2.a). Check whether a conclusion about the design would need further grounds.

#### E.17.EFP:5.4.b - Anti-example: reader help that quietly becomes policy-bearing use
**Source slice.** `The onboarding note explains, in simplified prose, that the reserve valve usually opens quickly enough to keep the local pressure condition inside the tolerated window.`

**Overreaching rendering on an `AssuranceLane`-facing use.** `This explanation is sufficient assurance that short overloads stay inside the tolerated window.`

This assurance sentence has a different ClaimGraph. It requires an exact target episteme under C.2.1 and the applicable A.10/B.3 relations. Until those obtain it is unsupported and receives no EFP class. The earlier onboarding expression may retain its bounded didactic use, but that class neither carries nor weakens the assurance claim.

#### E.17.EFP:5.4.c - Boundary to lighter explanatory note with source-bearing return
**Source slice.** `The technical incident note says the reserve path remained available during overload recovery within the measured load band, but it also keeps one unresolved ambiguity about recovery latency.`

**Proposed shortening.** `In plain terms: the reserve path stayed available during overload recovery.`

Restore ‘within the measured load band’ and retain the latency uncertainty where it affects the reader’s conclusion. Omission alone need not create another episteme. An assertion about the whole recovery beyond that band changes the claim. Identify the target under C.2.1 and obtain the additional grounds. A.6.3.CSC permits a narrower use and cannot warrant this extension.

#### E.17.EFP:5.5 - Class-specific reopen cues in the worked slices
- **`SourcePinnedExplanation`** reopens when the pinned source claim set, source pins, or face-use assumptions change so that the rendering can no longer remain claim-preserving and visibly source-bound.
- **`SourceLinkedExplanationReconstruction`** reopens when any source premise, effective-scheme rule, derivation, context identity, source claim about the exact relation occurrence, or that occurrence's obtaining basis changes or disappears.
- **`DidacticRetelling`** reopens when the exact source or target edition connected under A.6.3 changes, or when teaching use starts functioning as policy-bearing, design-bearing, or gate-bearing guidance.
- **`SpeculativeRetelling`** reopens when its exact B.5.2 hypothesis edition, prompt link, or exploratory use changes. It never falls back to being a passive expression of the observation source.

#### E.17.EFP:5.6 - Boundary to interpretation and world or gate use

If a text carries a new hypothesis or another changed claim, first constitute its exact target episteme and apply `B.5.2`, A.6.3, or the other direct source-to-target pattern. Comparative review, rival interpretation, bridge, world, gate, assurance, and engineering-justification uses likewise require their own patterns. EFP can only qualify a later published expression's explanation use.

#### E.17.EFP:5.7 - Human-authored and generated task replay against the simpler alternative

Compare the forms against their sources and the grounds available to this audience in time for its task. The comparison can support an editorial recommendation. That recommendation satisfies an order for advice. When issue is required, establish who can select the form, who may issue it to this audience and how the recipient can obtain it. The same party may hold both powers. Observed comprehension, effort and error rates require evidence from the corresponding use.

| Task and simpler alternative | What the reader can find | Meaning preserved | Comparison the author must make | Use the text supports | Editorial decision |
|---|---|---|---|---|---|
| **Human-authored shift note.** An engineer writes two sentences repeating inspection note N-14. The alternative is a source-linked orientation note. | The two sentences name the inspection and direct the reader to N-14. | Check the repeated claims and the conditions attached to them in N-14. | Compare the two sentences with their source. | The shift note serves as orientation and identifies N-14. The inspection record retains the uses supported by its own contents and conditions. A request to find the operating procedure needs a usable return to that procedure. A shift decision requiring two connected conditions must make both recoverable in time. | Where the simple note provides the commissioned orientation, recommend it with the source return and the use limit. An authorized editor can issue it when publication is due. |
| **Generated incident explanation.** A report of one recovery adds `therefore the design is robust`. The alternative labels it `AI summary` and links the report. | Both versions display the new conclusion. | The source supports the recorded recovery. Design-wide robustness needs its own target claim and grounds. | Compare the scope of the added assertion with that of the source. | The editor can catch the unsupported inference even when the source link resolves. | Remove the unsupported inference. If a wider claim is still wanted, identify and justify it separately before relying on it. |

The two editorial decisions turn on what a reader can recover and what the source supports. Swapping the authors would leave both decisions intact. The external studies in §11 concern the particular populations they examined.

### E.17.EFP:6 - Bias-Annotation


Scope: **Conditional** where explanation-class ambiguity changes use. External source grounding is limited to generated, model-facing, retrieval-facing, or interactive explanation. A sufficient note can spare the reader a classification. The need to document its grounds still depends on §4.2.a. Ordinary human-authored use remains a local design branch.

### E.17.EFP:7 - Conformance Checklist

These checks apply only after EFP's use condition survives the simpler-note comparison. Keep the checks required for that use, including any expressly commissioned ones. Retain an additional check if it can change a conclusion, its grounds or the next bounded use, prevent an overclaim or preserve a necessary source reference or return condition.

Use core ordinary checks first. Conditional rows open only when reader-fit, bundle-local class difference, bounded explanation class, connective reconstruction, derivative rendering, or downstream reliance use is present.

#### E.17.EFP:7.1 - EFP-Core ordinary checks

0. **CC-EF-0 — Exact episteme and sufficient expression are recoverable.**
   Identify the source through ClaimGraph, exact EntityOfConcern and effective ReferenceScheme. Compare the declared use with the reader’s original question. For a promised explanation, the expression and its accessible source supply the relation and grounds the reader needs, or identify the part the expression supports and the question still open. Preserve answer-changing qualifications, source return and use-relevant omissions. Whole-source coverage is not required. Insufficiency returns the exact gap, not an invented target. A changed target needs its own identity and an independently obtaining source-to-target relation. A speculative causal or counterfactual claim belongs to a separate B.5.2 hypothesis episteme.
1. **CC-EF-1 — Explanation class follows identity.**
   The class is named for this use of the publication expression after CC-EF-0. It is not used as episteme identity or source-to-target evidence.
2. **CC-EF-3 — Source reference and blocked downstream use are explicit.**
   The compact note states the source and intended reading. Include limits and conditions for reconsideration that affect that use.
4. **CC-EF-5 — No new A.6.B boundary claims on explanation faces.**
   Report established rules with their sources and limits. Introduce no new A.6.B law, use boundary, duty, commitment, effect or evidence claim on this face.
5. **CC-EF-7 — No second face family.**
   A publication-side reviewer can tell why the case remains explanation-facing rather than becoming a second semantic rule track.

#### E.17.EFP:7.2 - EFP-Conditional checks

1. **CC-EF-4 — Interpretant-side block is explicit when reader fit changes the classification or use.**
   Only the reader-fit distinctions that change the current class, bounded use, blocked use, or reopen condition are stated. The five optional prompts are not a required block.
2. **CC-EF-2 — Face and `publication-face kind` boundary is explicit when present.**
   State face, pinning, provenance, or reliability details only when the present expression choice, dispute, derivative, or receiving use makes that boundary material and it is not already recoverable by source reference.
3. **CC-EF-6 — Boundary to interpretation, retargeting, coarsening, and world or gate use is explicit.**
   The boundary is explicit, including `A.6.3.CSC Controlled Semantic Coarsening` when a narrower bounded claim or effect, blocked downstream claim or effect, or source-bearing reopen condition becomes primary.
4. **CC-EF-8 — Bundle-local class differences are explicit.**
   When one publication bundle carries expressions with different explanation classes under its selected faces, state the difference for those expressions. One bundle-wide label would hide it.
5. **CC-EF-9 — Source-loss or changed-claim cases retain exact identity and use boundaries.**
   A didactic target names its exact A.6.3 or other relation. A speculative expression names its exact B.5.2 hypothesis episteme. Any material source loss or reliability downgrade states its bounded and forbidden uses without pretending that the EFP class supplies identity or relation evidence.
6. **CC-EF-10 — Reopen triggers match the class.**
   The published review note makes class-relevant reopen triggers visible when source claim set, pins, provenance, or face-use assumptions change (§5.5). Identify which source, derivation, reported relation, teaching use or hypothesis the explanation depends on.
7. **CC-EF-11 — Every non-obvious source-linked connective has a basis in the source.**
   The exact source claims and effective scheme yield a stated derivation, or those source claims already report an exact relation occurrence whose obtaining is independently established. `addedLinkPolicy` points to that basis. Withhold an unsupported connection. When the expression asserts new content, identify and justify the target separately.
8. **CC-EF-12 — Derivative renderings keep source links operative.**
   A fork, adaptation, translation, generated explanation, tutorial, access-format conversion, or other derivative rendering that will guide work or reliance maps each operative claim to the exact source passage, carrier path, or project record that evidences it and names that record's FPF kind when material. If a required mapping is missing, withhold reliance on the claims that need it. Keep independently supported uses. Apply `A.6.3.CSC` where coarsening matters.
9. **CC-EF-13 — Generated explanation reliance boundary is explicit.**
   For any relied-on explanation, establish the operative claim and the grounds required by the receiving use. A correctly transcribed archival entry can supply the requested date whether a person or a generator extracted it. Identify the generation, editing or verification work when the conclusion depends on that contribution. To credit an author with an entrusted judgement, establish what was supplied and what the author chose or justified. Evidence, assurance, approval, gate passage, release reliance and Work authority retain their direct grounds.

### E.17.EFP:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it is wrong | How to avoid it |
|---|---|---|
| Treating every explanatory prose block as equally faithful | rendering, reconstruction, didactic work, and speculation have different review loads | first try the simpler source-linked note. When class ambiguity affects the reader’s conclusion or action, name only the applicable class, bounded/blocked use, and reopen condition |
| Letting reader-fit stay implicit when explanation is tailored | a didactic or contrastive rendering can be overinterpreted as general or policy-bearing guidance | state only the audience, interaction, question, use, or overread distinction that changes the present class or boundary. Do not publish a five-field block by default |
| Using an EFP class as a second claim or relation track | changed claims hide behind reader-friendly prose | apply the full identity-and-bounded-sufficiency screen. If there is a separate target, identify it and the direct source-to-target relation that obtains before classifying its expression |
| Calling a connective source-linked because `addedLinkPolicy` names it | a policy declaration is mistaken for derivation or an obtaining relation | require exact source premises and effective scheme plus a derivation, or an exact relation claim already in the source plus an independently obtaining occurrence. Otherwise withhold the connection. Establish any new target separately |
| Treating speculative prose as a source rendering | a new causal or counterfactual claim is hidden inside an expression label | constitute the separate B.5.2 hypothesis episteme, then restrict only its publication expression's use |
| Collapsing MVPK face and `publication face/form` or `interop publication form` discipline | explanation appears to create a new publication family | stay on existing MVPK faces and keep named `publication face/form` or `interop publication form` and carrier policy explicit |
| Derivative text as source replacement | a changed ClaimGraph is treated as the original source because the text is easier to read | identify same-source expression versus exact target episteme and establish that its A.6.3 or other direct relation obtains before EFP classification |
| Explanation as evidence or assurance | a fluent or source-linked explanation is cited as proof, approval, gate passage, release reliance, work authority, or assurance | identify the exact episteme and any required source-to-target relation before classifying its publication expression; open `A.10`, `B.3`, `A.21`, `A.15`, or another direct record only for the exact operative claim and receiving use that need it |

### E.17.EFP:9 - Consequences

- Explanation classes become explicit and reviewable.
- Existing MVPK face discipline stays intact.
- The ordinary result stays compact. Exact pins, provenance, trace, reader-model, and evidence details appear only for the concrete use that consumes them.
- The boundary to interpretation, retargeting, and world or gate work becomes easier to review.

### E.17.EFP:10 - Rationale

EFP keeps the identity and bounded-use check when it changes the permitted use of an explanation. Prefer a simpler source-linked boundary sentence whenever it preserves the needed claims and prevents the same credible overread.

### E.17.EFP:11 - SoTA Alignment and Source-Scope Boundary

**Source-use rule.** A source supports only claims within the problem population and action it studies. The external sources below concern AI explanations, NLP/model interpretations, LLM-generated explanations, RAG outputs, or interactive XAI systems. They do not establish a universal architecture for ordinary human-authored engineering notes.

| Claim need | Exact source and its scope | Local use | Boundary or rejected transfer |
|---|---|---|---|
| Keep claim-bearing episteme, source-to-target relation, an expression, reusable publication form, and carrier distinct. | Current FPF `C.2.1`, `A.6.3`, and `E.24.PUB`. | Identify claims, exact concern and effective scheme, then test expression sufficiency for the declared use before EFP classification. | This is current internal ontology, not a conclusion imported from an architecture-description standard. |
| Explanations of AI-system results are purpose- and recipient-sensitive and must state knowledge limits. | Phillips et al. (2021), *Four Principles of Explainable Artificial Intelligence*, NISTIR 8312, DOI `10.6028/NIST.IR.8312`; government-guidance lineage. | Adapt bounded reader use and explicit limits when an AI explanation is current. | Do not generalize this XAI guidance into mandatory fields or classes for every technical explanation, and do not present it as the whole current research line. |
| Plausibility and faithfulness of model interpretations are different evaluation questions. | Jacovi & Goldberg (2020), *Towards Faithfully Interpretable NLP Systems*, ACL DOI `10.18653/v1/2020.acl-main.386`; research lineage. | For NLP/model interpretation, do not infer faithfulness from persuasive prose. | The paper studies interpretable NLP systems, not ordinary human engineering exposition; later work further distinguishes self-consistency and intervention-based evaluation. |
| Output-level consistency tests for LLM explanations are not automatically tests of faithfulness to model internals. | Parcalabescu & Frank (2024), *On Measuring Faithfulness or Self-consistency of Natural Language Explanations*, ACL DOI `10.18653/v1/2024.acl-long.329`; later repair of an overclaim in the evaluation line. | Call the check a self-consistency test when that is what it measures. | Apply only to generated/LLM explanation use; do not require it for human-authored notes. |
| Current LLM-explanation work tests faithfulness through model-behaviour intervention rather than surface plausibility alone. | Chuang et al. (2026), *FaithLM: Towards Faithful Explanations for Large Language Models*, EACL DOI `10.18653/v1/2026.eacl-long.177`; current research line. | Use an intervention-shaped evaluation only when the task asks whether an LLM explanation reflects model decision behaviour. | EFP's source ClaimGraph comparison is not a FaithLM score and does not import model-internal faithfulness into ordinary engineering text. |
| Retrieval quality, answer faithfulness, and answer relevance are distinct RAG evaluation dimensions. | Es et al. (2023), *RAGAS*, arXiv:`2309.15217`; Saad-Falcon et al. (2023), *ARES*, arXiv:`2311.09476`; RAG-evaluation method lineage. | Keep retrieved context, source use, and claim recoverability separate for RAG-generated explanations. | These metrics do not define FPF ontology, do not exhaust current RAG evaluation, and do not apply without a retrieval pipeline. |
| Repeated queries, evolving models/data, responsiveness, and traceability create system-level demands for interactive XAI. | Labarta et al. (2026), *X-SYS: A Reference Architecture for Interactive Explanation Systems*, arXiv:`2602.12748v3`; current emerging preprint. | Use interaction-sensitive prompts only for an interactive explanation system. | Do not transfer a five-component XAI system architecture or its fields to a static human-authored note, and do not treat an emerging preprint as settled standard. |
| Decide whether ordinary human-authored engineering explanation needs EFP at all. | No external source in this set establishes EFP's four-class architecture for that population. Local evidence is the two-case task replay in E.17.EFP:5.7. | Prefer a source locator plus one bounded/blocked-use sentence when that performs the task. Use EFP only when class ambiguity affects what the reader can conclude or do. | Present this branch as provisional local design rationale, not current external SoTA. Reopen if exact technical-writing, discourse, or decision-record evidence changes the comparison. |

**Source-grounded branch.** The XAI/NLP/RAG sources justify caution about generated or model-facing explanations: fluency, plausibility, retrieved context, or an `AI summary` label does not establish claim preservation, evidence, or reliance. They support the focused identity and use check only when that population is current.

**Local human-authored branch.** Use the source-linked note when its contents and use limit complete the intended job. E.17.EFP:5.7 gives the editorial grounds for that choice. To claim that readers understood it more readily, took less time or made fewer errors, compare the outcomes in the relevant work. The same questions apply to a generated note.

**Retained result.** Keep only the identity-and-bounded-sufficiency screen, an explanation class when it affects the reader’s conclusion or action, the compact bounded/blocked use, and a reopen condition. Add reader-model, trace, provenance, evidence, RAG, self-consistency, or interactive-system details only when their exact source-scoped situation is present.

### E.17.EFP:12 - Relations

- **Uses when current:** `C.2.8` for the extractable structural amount consumed by a bounded explanation use. Its comparison retains the identified episteme, expression that conveys it and qualified observer, while EFP retains explanation-use classification.
- **Builds on:** `E.17.0`, `E.17`, `A.7`, `E.10.D2`, `A.6.B`, `F.9`, `F.18`
- **Coordinates with:** `ConservativeRetextualization`, `RepresentationTransition`, `A.6.3.CSC Controlled Semantic Coarsening`, `E.17.ID.CR ComparativeReviewUnit`, `A.6.4`, `A.15`, `A.15.4`, `B.3`, `A.20`, `A.21`
- **Profile basis and main neighboring-pattern boundaries:** E.17 supplies face discipline. E.17.0 supplies viewpoint/view conformance only when `U.View` membership is material. A shift toward new semantics, a coarsened narrower-use target, or a gate-bearing claim or effect leaves the profile.
- **Boundary notes:** for a bounded comparison over a comparative review unit, use `E.17.ID.CR ComparativeReviewUnit`. For explanation-like renderings with a declared source-loss mode, use `A.6.3.CSC Controlled Semantic Coarsening` when their narrower bounded claim or effect, blocked downstream claim or effect, and source-bearing reopen are primary. For retargeting, use `A.6.4`. For work and reliance consequences, use the patterns that govern those claims, including `A.15` for alignment, `A.15.1` for dated Work, and `A.15.4` only while an appearance hides the needed prerequisite. For assurance and engineering-justification consequences, use `B.3`. For gate-bearing consequences, use `A.21` under the named gate’s applicable profile. Use `A.20` only for a named internal-constraint check under that pattern's subject and applicability conditions.

### E.17.EFP:12a - C.29 mathematical-lens use relation

> When a published explanation expression uses a mathematical lens, EFP still classifies and bounds its explanation use. Cite the applicable `C.29` output only for the mathematical-lens claim used. If the applicable C.29 result is `MathLensUse.LensCandidateNote`, retain its first-candidate recognition use and next lens-use action and output. `CandidateMathObject?` remains optional. For a load-bearing mathematical-lens claim, cite the exact `MathLensUse.OneLine`, `MathLensUse.MiniCard`, or `MathLensUse.FullCard` result required by C.29. Keep recoverable the candidate mathematical object, lens mapping mode, and stop condition required by that output. Where the reader needs the choice of mathematics explained, follow the question to a step that depends on a quantity, relation or operation. Show how the selected mathematics lets the reader perform that step (C.29 §4.2b). When explaining a mathematical method in ordinary language, follow the argument in the new words before changing how the reader is to reason (C.47 §4). Could the reader locate the subjects of each condition and establish it here? If the task is to produce a solution, recover the construction, including any choice made in the proof. Which choices are still the reader’s? Recover the correspondence from the definitions or construction and check it against the source. Show what the result warrants for the original question. Where an omission could matter, try varying the omitted condition and check how far the conclusion holds. Identify the property that stays the same under the changes in question, or the distinction the reader needs. Explain how to recover it from the representation and what the reader can no longer recover. Give `LensUseBoundaryValue` and `declaredLensUse` where C.29 requires them. Include `blockedLensOverread?` only when it passes F.19's plausible-reader test. Keep EFP's bounded explanation use and blocked downstream use explicit. Do not copy fields already recoverable through that exact reference. Add source-relation, evidence, face, or forbidden-use detail only when the receiving use makes it material; the mathematical-lens result does not make the explanation faithful, evidential, or admissible downstream by itself.

### E.17.EFP:End
