## A.6.4 - EntityOfConcern Retargeting: Judge a Bounded Use Across Different Entities
> **Status:** Stable
> **Type:** Definitional pattern

**One-line summary.** A result about one entity can guide a decision about another. Which property must carry over, what may be lost and what do the facts establish here?

**Retargeting in plain terms.** What can I infer about a different subject from the result I have? Start with the use I have in mind. What difference between the subjects could make that inference fail? Agreement on selected tests may suffice to prepare those checks while leaving certification of the whole open (§5).

**Use this when** C.2.1 identifies two epistemes about different entities. A change of model kind, ontology frame, predicates, coordinates or notation gives a reason to check which entity each concerns.

**What goes wrong if missed.** Calling the second account “another view” can silently carry over claims, evidence, approvals, authority or currency. Conversely, demanding a reversible mapping or semantic Bridge can block a sound one-way use.

**First useful move.** Name the two entities. Which question about the second could a result about the first help answer? Start from what would count as an answer. Which quantities, actions or relations does that test involve? Find what each account says about them. Match them by their meaning in the work and propose or identify the arrow `r` between the epistemes (§4.1). For a proposed use, state the claim `q`. Could the answer change while everything you kept stayed the same? For a decision now, find the rule or fact that settles it.

**What this buys.** You can retain a sound use, stop an unsupported one and say what would let you reconsider it.

**When the EntityOfConcern stays the same**, use A.6.3.CR for faithful restatement including translation, A.6.3.RT for an operation enabled by a change of representation language or reasoning medium, A.6.3.CSC for controlled coarsening or E.17.EFP for a change of explanation. When the question concerns a mathematical correspondence, use C.29 as described in §4.4 below.

### A.6.4:1 - Problem frame

**What does the receiving claim concern?** For each claim, trace its terms to what it describes (C.2.1). Could the property, question or notation change while that subject stayed the same? Compare the following cases.

* **Cabinet and routing structure.** Tests of a physical cabinet can support a claim about using a particular functional structure without establishing that the cabinet realizes it (§5). To rely on `Realises(Cab-7, Route-A)`, establish that relation under its own conditions.
* **Signal and spectrum.** A technician may examine one signal in two representations or compare two spectra as objects in their own right. The same Fourier calculation can serve either purpose (§5).
* **Observations and fitted model.** A dataset and a learned model can be different entities. Fit and held-out tests can support prediction for some uses even though individual observations and unmodelled distinctions are lost. Fitting the model is a separate activity.

In each case identify the entities independently (C.2.1). Then ask what the transfer would entitle you to do.

A domain relation, mathematical transform or F.9 Bridge supplies only what its own conditions establish.

### A.6.4:2 - Problem

Without this discipline:

1. **Notation decides ontology.** A changed coordinate system, mathematical domain, model kind, or predicate vocabulary is treated as proof that the EntityOfConcern changed.
2. **Retargeting is confused with viewing.** A move from one independently identified entity to another is called another view, so its loss and receiving-use boundary disappear.
3. **The invariant and loss remain rhetoric.** Phrases such as “energy is preserved” or “the model summarizes the data” do not say which claim survives, which distinctions disappear, or which use remains sound.
4. **A mapping apparatus replaces the case.** A generic kind bridge, score, diagram, or reversible optic is demanded even when the endpoints, q, and current facts already let the reader judge the named use.
5. **Arrow, claim, and execution collapse.** A mathematical arrow is treated as if it granted a use, performed an operation, or produced an episteme.
6. **A transformation-flow position is mistaken for a use judgement.** Placing r and q in E.18 does not establish the invariant or acceptable loss for the receiving use.
7. **Neighboring changes disappear into one label.** Grounding, representation, scope, operating conditions, viewpoint selection, publication, operation application, and performed Work are folded into retargeting instead of being identified only when they occur.

### A.6.4:3 - Forces

* **Changing the subject while retaining support.** Every receiving assertion needs A.6.2 P2 support, even one outside the invariant used here.
* **Useful loss versus hidden loss.** An omitted distinction may be harmless for one use and decisive for another.
* **Direct case versus universal apparatus.** A direct fact can settle a case. A diagram or correspondence still needs grounds for the inference drawn from it.
* **Composition versus equivalence.** Composition alone establishes neither agreement of routes nor reversibility, idempotency or semantic correspondence.
* **Modularity.** A use can change while the arrow stays fixed. With both fixed, new facts can change the judgement.

### A.6.4:4 - Solution — separate the arrow, use claim, current-case judgement, and any application

#### A.6.4:4.1 - Informal definition

> **Definition.** An **EntityOfConcern-retargeting morphism** is a local `EpMorphism r : X -> Y` whose endpoint epistemes concern different entities. A separate bounded-use assertion q affirms or denies that one declared invariant makes the stated loss acceptable for one named receiving use under named conditions.

`EntityOfConcernRetargetingMorphism` is a local mathematical subtype in the selected formal substrate, not a durable kind. This pattern defines that subtype and the practical discipline for claims about its use.

Keep four things distinct:

1. **Arrow `r`.** Identify the two endpoint epistemes X and Y, their different EntitiesOfConcern, the arrow rule or designator and the equivalence criterion of the chosen formal substrate.
2. **Bounded-use assertion `q`.** This C.2.1 episteme concerns r. Its ClaimGraph states the invariant, visible loss, named receiving use, conditions and affirmative or negative polarity. Its complete claim content, EntityOfConcern and effective ReferenceScheme identify q.
3. **Current-case judgement.** Do the current facts support the proposition as stated? Report `satisfies`, `fails` or `cannot decide`. A reference in q can locate the facts. The judgement neither changes q’s polarity nor reidentifies q or r.
4. **Application.** If a system actually uses a declared operation, identify the A.6.1 application, argument and result bindings, performing system and any Work separately (ER-6). The arrow alone names no occurrence.

**What can the recipient use the result for?** Take a step in which the recipient would rely on it. Establish what they need to know or be able to do at that step. Trace the required facts or choices to each account. In this pattern an *invariant* says exactly what should agree when you move between them. To propose an invariant, work back from a way the recipient could go wrong. Try altering what they need in one account while keeping everything the other tells them fixed. Check the direction the job requires.

| If you propose to… | Try to find… |
| --- | --- |
| admit any option the old check passes | one it passes that the receiving rules exclude |
| discard everything the old check rejects | one it rejects that the receiving rules permit |
| reuse both verdicts | either kind of disagreement |
| rely on a particular result | a case compatible with that result in which the proposed use would fail |
| extend a result to further cases | a missing case or a new condition that breaks the argument |
| claim that someone made the choice | the same output with the choice supplied by someone else |

A counterexample can settle a claim about a whole range. If you find none, what rules one out throughout that range? One proof may cover them all (§5). For attribution, a second way to get the same output defeats the inference from the output alone. Check what happened (ER-6). One paragraph may suffice for an ordinary case (§12). Add other commitments only where they affect the claim, judgement or action (ER-1, CC-A.6.4-5).

**What can I keep if the old check rejects good work here?** Decide what the two checks can observe in common and establish the meaning on each side. Do you need one preliminary check that retains every old pass and lets every valid new case through? Collect the reports possible on either of those grounds. Rejecting one loses a required pass. If you can decide separately for each report and know the full set, you can reject all the rest. Before approving the work, ask which retained reports a violation could also produce. They require further evidence.

If the check can express only certain restrictions, derive what each set of rules implies about the shared terms **before** dropping local detail. Identify the restrictions that every required pass satisfies. If the check can enforce them together, use their conjunction to exclude as many violations as these restrictions allow. Otherwise compare the combinations it can enforce. Which violations can each rule out and which will need a further check? [Forced orders](../09-part-c---kernel-extension-specifications/65-c-29-po---establish-what-an-order-allows-you-to-conclude.md#c29po422---which-sequences-can-we-still-rule-out) can survive through different intermediate steps. For [several checks or required improvements](../11-part-e---the-fpf-constitution-and-authoring-guides/43-e-13---pragmatic-utility-and-proxy-to-value-alignment.md#e13451---can-a-rule-based-on-these-measures-respect-every-required-verdict), follow what each required pass forces at the others.

A failed affirmative q rules out relying on it here. A negative q needs its own grounds. For `cannot decide`, withhold any use that depends on the missing fact. Keep the sources and ask who could settle the question in time. If the same action is justified in every remaining case, you can take it on those grounds while leaving the judgement open.

#### A.6.4:4.2 - Formal declaration and object boundaries

When a receiving use needs a reusable formal declaration, an A.6.0 `U.Signature(profile=FormalSubstrate)` episteme can declare the local subtype `EntityOfConcernRetargetingMorphism`. The declaration remains distinct from the subtype, an arrow, a use claim and an application.

```text
SubjectKind     = local formal subtype EntityOfConcernRetargetingMorphism of EpMorphism
RangedValueKind = admitted ordered-pair range over U.Episteme values satisfying the declared endpoint-kind constraints
ResultKind      = omitted; r is the declared subject, not an operation result
Applicability   = selected formal substrate and endpoint and arrow-family conditions
```

`X` and `Y` are C.2.1 epistemes. Identify the local mathematical arrow `r : X -> Y` as in §4.1. Apply ER-1 to describe the endpoint differences and any relation the rule reads.

In A.6.2’s category `Ep` use its `dom`, `cod`, identities, `compose` and mapping `α` to the endpoint-only thin category `EoCBase`. For retargeting, `α(r)=u_{α(X),α(Y)}` is the unique formal arrow between the two different EntitiesOfConcern. It forgets r’s rule and establishes no domain relation. The local function `entityOfConcernChangeMode` returns `retarget` for this endpoint change. It performs no evaluation of a domain function.

A.6.5 SlotSpecs belong only inside a reusable direct-relation declaration. They add no fields to r, X, Y or q.

#### A.6.4:4.3 - Laws (ER-0...ER-6)

These laws refine A.6.2 for the local retargeting subtype. Every assertion in Y remains subject to the parent P2 support condition, including assertions outside the invariant named by q. The laws do not assert durable U-kind membership.

**ER-0 - Arrow class and endpoint basis.**

An arrow `r : X -> Y` is in the local retargeting subtype only when X and Y are C.2.1 epistemes, `entityOfConcernChangeMode(r)=retarget`, and their EntitiesOfConcern differ. A shared label, kind name, diagram, implementation, use claim, or F.9 card identifies neither r nor its endpoints by itself.

**ER-1 - Arrow identity and neighboring facts.**

1. The selected formal substrate supplies r's arrow rule or designator and equivalence criterion; same endpoints alone do not identify an arrow.
2. The declaration states which parts of X and Y's claim content, EntityOfConcern, and effective ReferenceScheme remain the same or differ. It names any separately obtaining representation or other relation that r's rule reads and the endpoint facts compared; r does not change that occurrence.
3. Grounding, scope, operating condition, representation, and any viewpoint selected for a describing use remain separate values or relations.
4. A different scheme, scope, context, or plane does not by itself create an F.9 Bridge. Cite F.9 only for a claimed direct relation between two F.17 local senses.

**ER-2 - Separate use proposition and current-case judgement.**

For each claimed receiving use, state a separate C.2.1 proposition q (§4.1). It affirms or denies that the invariant is preserved and the loss acceptable under the given conditions. One r can support several such inquiries.

For a current decision, judge q from the case facts. A fact, proof, test or relation enters on its own grounds. Use A.20 for an internal constraint, A.10 for evidence use and B.3 for assurance or a material-reliance threshold when those claims arise. Reopen `cannot decide` when the missing fact becomes available.

**ER-3 - Composition and separately claimed final use.**

Two retargeting arrows with an exact matching middle episteme compose in the parent Ep category; A.6.2 category closure supplies the composite and requires it to satisfy the parent laws. The composite remains in the A.6.4 retargeting subtype only when its final endpoint EntitiesOfConcern differ and its other subtype laws hold. A round trip whose final endpoints concern the same exact entity is a preserve-mode EFEM arrow in the parent class, not an A.6.4 retargeting arrow.

A claim that an admitted composite is suitable for a final use is another q: it states the final source and receiving entities, preserved invariant, accumulated loss, receiving use, conditions, and polarity. Work back from the final account. Recover each intermediate reading that could yield it and the original situations behind those readings. Test the final use across the combined possibilities, even if each step served its local purpose. Judge the current case separately.

No universal SquareLaw follows. A consumer that claims two evaluation routes equivalent, or relies on a correspondence between epistemes, identifies the routes or correspondence, comparison rule, tolerated difference, and witness under the direct governor of that claim.

**ER-4 - Determinism and repeat boundary.**

Functionality, reversibility or equivalence of routes requires the selected formal substrate's domain, equality or equivalence and applicable witness. A retargeting arrow `r : X -> Y` has different endpoint EntitiesOfConcern, hence `X ≠ Y`; it is not self-composable, so `compose(r,r)` cannot express an idempotence law for that arrow. A repeat property of a construction operation is a separate claim about its rule and inputs. A.6.3:4.7 illustrates the first-arrow/next-arrow form when that repeat returns the same receiving episteme. Ambient time, randomness, solver state or external services must be accounted for when they can change the operation's result.

**ER-5 - Applicability and optional semantic-Bridge branch.**

Declare the admissible endpoint families and relevant mathematical conditions. Use ER-2 for each proposed use. Reserve F.9 for a separate relation between two local senses. Optional `CL` summarizes evidence about that Bridge. It supplies no threshold or participant for retargeting.

A named mapping or relation without a governing definition supplies no additional claim. If the receiving use needs that claim, identify its direct governor or leave the missing-governor question unresolved.

**ER-6 - Separate application, Work, and resulting episteme.**

For claims about actual work, trace what each participant received and did. Who chose the correspondence, applied it or used the comparison? To explain a choice, check what the participant was trying to do, any request they had received and the inputs they could use by then. For a claim of use, follow the result to the step where someone relied on it (A.15). For an operation actually applied, check its bindings (§4.1). For dated Work, establish the performer under A.13 and the occurrence under A.15.1. Use F.6 for precise assignment-bound attribution and C.2.1 for any resulting episteme.

**Can I rely on a method’s guarantee for this work?** Recover the conditions of the guarantee. What can the performer choose? One sufficient argument goes from the proposed work to the method. Show that every performance in scope corresponds to one the guarantee covers.

* Match each possible start to a start the method admits. State how to read the method’s situation from the work, preserving the observations, obligations and effects that matter to the claim.
* Suppose the match holds. For each possible next step of the work, show how the match continues from the situation already reached. Does the method allow that change? If the step has no counterpart, does the same method situation still describe the work? Include time and resource use wherever they matter. Choosing a different earlier history to explain each step can break the argument.
* This covers every finite beginning by extending the match one step at a time. Check also what the method requires of the whole performance. Rule out premature stops and show why required responses must come. Establish any assumptions about how others act. One way to rule out endless steps without progress is to find a nonnegative integer that must decrease at each such step until progress resumes. To establish a deadline, [bound the work left](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943417---what-will-i-still-be-free-to-invent) and the delays, including any wait for other participants.

If you need to **implement a particular choice** the method leaves open, go the other way. Which [available action](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) could the performer choose in time to secure it? The work could conform to the method while always taking another permitted branch.

**What did this record establish?** A record compatible with one permitted performance can still fit a violation. Recover at least one history consistent with all the evidence. [Look for another](../07-cluster-a-v---constitutional-principles-of-the-kernel/15-a-15---system-role-method-work-alignment.md#a154---solution) that would overturn the claim. Where did they first differ, and what evidence of that difference can you still obtain?

#### A.6.4:4.4 - Boundary with representation, explanation, transformation-flow structure, and neighboring claims

Identify both epistemes under C.2.1. For an A.6.2 arrow preserving the EntityOfConcern to qualify for A.6.3, establish the viewing construction and check its laws.

**Which additional question matters here?**
- **Same entity.** Use A.6.3.CR for faithful restatement, including translation. For a change of representation language or reasoning medium, identify the operation it enables (A.6.3.RT). Use C.29 for mathematical correspondence and bring its limits back to the operation.
- **Different explanation.** Use E.17.EFP for explanation mode, stance or explanation-facing publication.
- **Two local senses.** Only a separate claim relating F.17 local senses across semantic contexts calls for F.9. Establish its predicate before citing a Bridge. F.9.1 provides an optional stance note on an existing use claim.
- **An unspecified mapping.** For a proposed correspondence, identify what each side supplies to a required inference. If you are comparing two routes, follow the inference through both. Where did each get its inputs? What would have to agree for the conclusion to carry over? Check that correspondence across the required range (§4.1, ER-3).
- **A narrower use.** For the same entity with controlled loss, a narrower declared use and a return to source, use A.6.3.CSC.
- **Place in a transformation flow.** Use E.18, A.20 or A.21 to examine a `StructuralReinterpretation`, `PathSliceId`, `CrossingRef` or `DecisionLogRef` for the graph, path, constraint or gate claim concerned.
- **Latent representation or decoded output.** Use C.2.6 for source and use claims and C.2.7 for representation factors. Establish the source or model-state relations, decoding or probe relations and evidence of recoverability the use needs. Keep supported claims. Identify where to recover a missing premise before relying on it.
- **Abduction.** B.5.2 handles changes to the prompt, candidates, rivals, plausibility filtering, selected prime hypothesis and reopening. Apply A.6.4 as well when the EntityOfConcern changes.
- **Other claims.** Use the rules for the relation in question (§13).

E.18 may place r, q and the current-case judgement at a `StructuralReinterpretation` locus. Placement establishes neither their identity nor the result.

### A.6.4:5 - Archetypal Grounding (Tell-Show-Show)

**Can we reuse the order check from another project?** One team plans to run an early check on proposed sequences before paying for a detailed review. The source account X concerns the first project and the receiving account Y concerns the second. Their only ordering constraints here are mandatory precedences. Each milestone must occur once.

In the first project, analysis A must precede a staff briefing B, which must precede release C. In the second, A must precede a deposit D in the archive, which must precede C. The briefing can come anywhere. The transfer rule r matches A, B and C by their agreed functions and compares their forced precedences. On these endpoints two such arrows are equivalent if they use the same matching and comparison. Each agreement supplies its own requirements.

**Can we keep all the old reasons for rejection?** The team proposes (affirmative q) that every sequence allowed in the second project passes the first project’s check on the shared milestones. So the team could reject a proposal that fails it, leaving deposit to the local review. But the second project permits B, A, D, C. The old check sees B, A, C and rejects it. The judgement is `fails`.

**What part can we keep?** Both projects require A before C, through different intermediate steps. That is the only shared precedence. Reject any sequence placing C before A. For this narrower use the judgement is `satisfies`. The old sequence A, B, C still has a completion, A, B, D, C. But A, B, C, D would pass the same early check and violate the new agreement. Check the actual placement of D before approval. Removing the two written rules that failed to transfer would have removed the useful A-before-C test as well. C.29.PO §4.2.2 shows how to find all such tests without listing every sequence.

**Which routing claims carry over from the cabinet to the proposed structure?** X reports tests of cabinet `Cab-7` under configuration K, with L→1 and R→2, layout `Layout-7` and manufacturer `Maker-7`. A distinct definition Z specifies the functional `U.Structure` `Route-A` by L→1, R→2 and M→3. Y concerns `Route-A` and selects its declared L and R pairs. Identify X, Y and Z independently under C.2.1.

In a finite table, `TestedRowProjection : X -> Y` matches named inputs and takes their declared outputs from Z. Use the same endpoints and rowwise equality of the rule for equivalence. A fault checklist needs only the output number to inspect for L and R under K. For this use q affirms that the outputs agree and the checklist can omit layout, maker and M. They agree on both inputs, so the judgement is `satisfies`. Inspect 1 for L and 2 for R. Any mismatch gives `fails`. Otherwise a missing observation needed for the comparison gives `cannot decide`. Recheck after a change of configuration or inputs.

**Who selected L and R?** An engineer may have requested just those inputs. A test service may instead have tried all three and returned only the matches. The same table can hide a failure on M. To claim coverage, compare the requested inputs with the full test history. If the service chose which inputs to try, did it apply a supplied rule or devise one? To claim use, see which results shaped the checklist. A claim that the cabinet realizes the whole structure also needs a realization criterion and grounds covering M.

**Does a Fourier transform change the object under discussion?** A time series and its transform can both concern sampled signal `Signal-17` (A.6.3.RT). Parseval’s equality under the applicable normalization supports an energy comparison. Use C.29 if the correspondence or its limits are in doubt.

Suppose instead the receiving episteme concerns a distinct spectral distribution `Spectrum-17`, giving only the squared magnitudes of a discrete Fourier transform. Consider a record with a single unit sample and zeros everywhere else. Move the unit to a different position in the record. Each Fourier coefficient still has the same magnitude, since only one term contributes and its phase factor has magnitude one. The full complex transform with its sampling convention would distinguish the records. The squared magnitudes cannot tell us when the pulse occurred. For a frequency peak, check how `r` assigns frequencies to bins. If `q` concerns comparing the strongest bins of two records in general, we need their relative strengths and comparable frequency scales. Equal total energy alone leaves the peak frequency open. Two spectra can concentrate that energy in different bins.

**When can a prediction stand in for an observation?** A technician wants to use fitted model M to report deflection at two calibration loads. The acceptance procedure allows the substitution if the prediction at each load lies within 0.25 mm of a held-out measurement. Dataset D records held-out readings of 4.0 and 8.0 mm at those loads. M predicts 4.1 and 8.2 mm. The two discrepancies, 0.1 and 0.2 mm, satisfy the procedure, so the technician may use M for that report. For a certificate requiring the measured values, read them from D. To extend the substitution to another load, establish its accuracy there.

### A.6.4:6 - Bias-Annotation

A familiar label can hide a change of entity. A familiar verdict can hide a change of use. Try to use the same comparison in reverse. Which condition would you now need (§4.1)?

### A.6.4:7 - Conformance Checklist (normative)

**CC-A.6.4-1 - Endpoints and changed EntityOfConcern.** C.2.1 identifies X and Y and their EntitiesOfConcern; the two entities differ. A changed kind, frame, predicate set, domain, or notation alone does not pass this check.

**CC-A.6.4-2 - Arrow identity.** The selected formal substrate supplies r's endpoints, arrow rule or designator, and equivalence criterion. Same endpoints, a diagram, or a use claim alone does not identify r.

**CC-A.6.4-3 - Separate use proposition and case judgement.** For a claimed receiving use, one C.2.1 assertion q names r, the receiving use, invariant, visible loss, conditions, and affirmative or negative polarity. When evaluating a current case, a separate judgement reports `satisfies`, `fails`, or `cannot decide` from current facts. The same r may have another q and judgement for another use.

**CC-A.6.4-4 - Conservative receiving claim.** Every assertion in Y satisfies A.6.2 P2. For an affirmative q, `satisfies` additionally requires enough case basis for q's invariant, loss condition and stated use. For either polarity, facts contrary to q yield `fails`; a missing deciding fact yields `cannot decide` and names that fact and the reopen condition. Neither result changes q's polarity.

**CC-A.6.4-5 - Triggered additions only.** For a Description or specification-use episteme, name every material change to claim content, effective scheme, grounding, scope, operating condition, or selected viewpoint under A.7 and E.10.D2. Add those values, evidence, currentness, a route-equivalence test, or a reopen condition only when they affect q, the grounds or verdict for the current case, or what the reader can do.

**CC-A.6.4-6 - Separate semantic correspondence.** Test an F.9 Bridge only when the case also claims a relation between two local senses. The Bridge, its bounded-use claim, optional `CL`, evidence, and reliance remain separate from r and q.

**CC-A.6.4-7 - Separate application and Work.** For an actual use of a declared A.6.1 operation, identify its application and its actual argument and result bindings. Establish performed Work separately. For attribution, distinguish supplying the correspondence, applying it and acting on the result. The arrow alone establishes none of these.

**CC-A.6.4-8 - Change of representation.** Identify which operation the new representation enables on the same subject (A.6.3.RT). For the mathematical correspondence use C.29. Compare the two uses of a Fourier transform in §5. To use A.6.4 identify a different entity independently.

**CC-A.6.4-9 - StructuralReinterpretation boundary.** E.18 governs structure position, path, crossing, and gate relations. A.20 tests q's proposition only when an internal constraint is current, and A.21 governs any gate decision. None identifies r or supplies a `satisfies` judgement merely by reference or placement.

**CC-A.6.4-10 - Stop and ordinary use.** For `cannot decide`, withhold reliance on the unresolved claim. Name the deciding fact and when to reopen. Contrary facts give `fails`. One paragraph can suffice (§4.1). Add evidence, assurance, publication, currentness or a reusable formal declaration only when needed.

### A.6.4:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Correct action |
|---|---|---|
| Retargeting as viewing | A changed EntityOfConcern is treated as the same object under another viewpoint. | Resolve `EntityOfConcernRef` to the entity: same-entity arrows remain in A.6.2 preserve mode and qualify for A.6.3 only under its viewing laws; use A.6.4 when the independently identified entities differ and its retargeting laws hold. |
| Retargeting as publication rendering | A diagram, export, or face is treated as the arrow or as support for its use. | Keep publication forms in E.17 and E.24.PUB; state r and the separate use claim q only when each is current. |
| Universal Bridge as admission | A `KindBridge`, F.9 Bridge, `CL`, mapping, or optic is required or used to inherit every downstream claim. | Use the A.6.4 minimum basis; add F.9 only for a separate local-sense relation and state every neighboring claim under its own rule. |
| Mathematical notation decides retargeting | A Fourier, graph, path, or category representation is treated as proof that the EntityOfConcern changed. | Use C.29 for the mathematical lens and repeat the C.2.1 identity test. Use A.6.3.RT for an operation enabled by a representation change on the same subject (§4.4). Use A.6.4 only for independently different entities. |

### A.6.4:9 - Consequences

* **Viewing and retargeting separate.** A viewing arrow preserves the EntityOfConcern. A retargeting arrow relates epistemes with independently different EntitiesOfConcern; q states one bounded-use proposition, and the separate current-case judgement says whether the facts satisfy it.
* **StructuralReinterpretation receives one core rule.** E.18 can place r and q without duplicating their identities; the A.6.4 current-case basis remains the facts and separate judgement.
* **Loss becomes usable information.** A lossy mapping can serve one bounded purpose; reversibility and semantic identity remain separately established claims.
* **Optional apparatus stays optional.** F.9 enters only for cross-local-sense correspondence; route-equivalence, evidence, assurance, gate, publication, and Work branches enter only when their own claims are current.
* **Description boundaries remain visible.** Claim content, scheme, grounding, scope, operating condition, and viewpoint changes do not disappear into one retargeting bundle.

### A.6.4:10 - Rationale

A.6.4 exists because some mathematical arrows relate epistemes that concern different entities. A changed use claim does not create another arrow; the reader decides each receiving use from its q and current case facts.

### A.6.4:11 - SoTA-Echoing

**Practice question.** How can a transformation definition, its execution and a correctness claim remain separate, and which independent test establishes that the source and receiving epistemes concern different entities?

| Source or practice | Contribution | Limit |
| --- | --- | --- |
| [Zhao et al., *KBX: Verified Model Synchronization via Formal Bidirectional Transformation* (2024)](https://arxiv.org/abs/2404.18771) | KBX separates formal bidirectional-transformation definitions, generation of a synchronizer, and consistency verification. | This supports the declaration, application, and use-claim split. KBX synchronizes models; it does not decide FPF EntityOfConcern identity or make one bounded use sound. |
| [He and Zan, *BIT: A template-based approach to incremental and bidirectional model-to-text transformation* (2024)](https://doi.org/10.1016/j.jss.2024.112148) | BIT distinguishes a usable surface language, a formally defined core, executable printer/parser behavior, round-trip properties, and empirical cases. | This supports keeping readable first use, formal declaration, execution, and well-behavedness evidence distinct. BIT's model/text synchronization does not decide whether two FPF epistemes concern different entities. |
| [Abadi and Lamport, *The Existence of Refinement Mappings* (1991), §2.4, R1–R4](https://lamport.azurewebsites.net/pubs/abadi-existence.pdf#page=17) | Preserve observations, initial states and permitted steps. Check progress conditions on whole behaviours. | ER-6 adapts this proof direction. A local match can leave progress open. |
| [Howard et al., *Smart Casual Verification of the Confidential Consortium Framework* (2025), §6.2](https://www.microsoft.com/en-us/research/uploads/prod/2024/07/nsdi25spring-final392.pdf#page=7) | Check whether an implementation trace is consistent with at least one behaviour of the specification. | A matching behaviour leaves open what an incomplete trace omitted and what other executions could do. |
| FPF C.2.1, C.29, and A.6.3.RT | C.2.1 identifies each episteme and EntityOfConcern; C.29 bounds the mathematical lens; A.6.3.RT handles representation change with preserved EntityOfConcern. | These are the direct identity and routing rules. |
| Fibrations, cospans, Fourier transforms, and data/model mappings | These provide mathematical lineage and stress cases for endpoints, composition, invariants, and loss. | None proves that the EntityOfConcern changed or that a receiving use is sound. |

The A.6.4 split among r, q, and any application occurrence is a bounded FPF synthesis from these distinctions, not an externally established retargeting ontology.

### A.6.4:12 - Mini-checklist (for use)

Use 1–2 to classify the arrow. Add 3–4 for a claimed use and 5 for a judgement in a particular case. Use 6–7 where relevant.

1. **Does the EntityOfConcern change?** If no, use A.6.3 or another preserving pattern.
2. **Which arrow, endpoint epistemes and EntitiesOfConcern are involved?** Recover the arrow rule or designator and the equivalence criterion. Check support for all receiving claims, including those outside the proposed use (ER-1, A.6.2 P2).
3. **Which invariant does q state?** Trace a required answer or action to a relation the recipient relies on (§4.1). Work out what could go wrong if that relation changed. Specify what must agree between the two accounts, for which use and under which assumptions. Does q affirm or deny that they agree in this respect and that the remaining differences are tolerable?
4. **What is lost, and which receiving use tolerates that loss?** A broad "same meaning" answer is insufficient.
5. **What do current facts establish?** Which would defeat q? For `cannot decide`, what fact would reopen the case?
6. **Is a relation between two local senses also claimed?** Only then test F.9 separately; no Bridge follows merely from retargeting.
7. **Who did what?** For claims of actual choice or use, distinguish choosing a rule, applying it and using the result. Trace any Work and operation applications involved (§4.1 and ER-6).

### A.6.4:13 - Relations

* **Builds on.** A.6.0 for a reusable FormalSubstrate declaration; A.6.2 for the local arrow discipline; A.6.3 for the preserved-EntityOfConcern neighboring branch; C.2.1 for episteme, EntityOfConcern, and use-assertion identity; C.29 for mathematical-lens use and C.29.PO for precedence in §5; A.6.3.RT for preserved-EntityOfConcern representation transitions; A.6.5 for SlotSpecs inside a reusable direct-relation declaration; A.7 and E.10.D2 for Description and specification-use boundaries; C.2 and C.3 or the relevant domain pattern for the invariant; and F.9 only for a separately claimed relation between local senses.
* **Consumed by.** E.18 may place r and q at a `StructuralReinterpretation` locus; A.20 may test the proposition carried by q; E.17 may publish an episteme that describes the case; KD-CAL can assess a claim about a stated invariant. LOG-CAL (C.6) is planned. None redefines r or q.
* **Neighbor boundaries.** `A.6.1` and `A.15` govern an application and Work; `A.10` governs evidence; `B.3` governs assurance and reliance; `A.21` governs gate decisions; `C.27` governs temporal adequacy; `A.3.3` governs dynamics; the applicable direct control pattern governs control; and `E.24.PUB` governs publication. C.2.6 recovers source and use claims, and C.2.7 governs representation factors; B.5.2 governs its abductive-loop state.

### A.6.4:End
