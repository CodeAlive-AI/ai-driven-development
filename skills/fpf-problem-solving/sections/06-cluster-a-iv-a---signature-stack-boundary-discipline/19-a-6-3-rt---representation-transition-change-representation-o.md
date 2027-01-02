## A.6.3.RT - Representation Transition: Change Representation of the Same EntityOfConcern

> **Type:** Specialization pattern
> **Status:** Stable
> **Normativity:** Normative

### A.6.3.RT:1 - Problem frame

Use this pattern when changing the representation language or the reasoning medium helps someone inspect, compare or calculate using the same material. A table shown in time order and the same table aligned by component can use one language while supporting different comparisons. Exporting the chosen table to another file can leave both the language and the reasoning medium unchanged.

What does the user want to do by changing the representation of the same subject? Start with the source, even if it gives only constraints and a partial construction. What does the new form enable, make easier, hide or suggest without support? Exact episteme identities matter only for some uses.

Plain starting vocabulary:

| Term | Plain meaning |
| --- | --- |
| `source material` | The source claims, table, prose, diagram, model, record, publication, or other material being re-represented. In an exact case, distinguish the source episteme from its form, carrier, world-side concern, and additional inputs. |
| `content to survive` | The claims, relations, commitments, uncertainty, source pins, or distinctions the target representation must still support for the declared use. |
| `target representation` | The table, diagram, symbolic expression, sequence of signs or other representation made for the receiving task. Its visible form or carrier does not by itself identify a receiving episteme. |
| `representation language` | The conventional system that admits the expressions and gives them readings. A change in layout can preserve the language while changing what its user can inspect or compare. |
| `reasoning medium` | What the representation lets a user inspect, compare, infer, traverse, or replay more or less easily. |
| `representation delta` | What changed in shape, notation, salience, topology, ordering, interaction, or another representation factor. |
| `loss and recoverability` | What becomes harder to see or is omitted, and how the user can recover it when it matters. |
| `use and return` | What the target supports, what it does not support, and when and where to return to source material. |
| `representation worker` | The person, team or system doing the conversion. A dated Work claim follows A.13 and independent A.15.1 admission; use F.6 only when precise assignment-bound attribution matters. Doing the conversion grants no authority over the represented claims. |

**First useful move.** Work back from the answer or action the user needs to what they must do with the source material (§4.1). Which distinctions must survive? Use the supplied representation or arrange the required inputs in a form the user can read. From the conventions and skills available to the user, show how to perform the operation and what follows. For a question about actual use, check existing evidence first (§4.1).

**What can go wrong.** A neat row or edge can hide uncertainty, shift attention to a different subject or suggest a relation the source never established.

**Practical gain.** You can decide what the new form supports and where to recover a missing distinction.

**Ordinary use.** For inspection, comparison, finding sources, discussion or reversible planning, a target and a short note usually suffice.

**Exact claim identity.** Independent citation, a change of scheme, disputed support or reliance on a decoder may require exact claims or a proof of preservation. Recover the two epistemes and the construction `v : X -> Y` with its dependencies and limits (§4.1.a).

**Actual transition.** Use `RepresentationTransitionRelation@Context` when the Work and all six participants matter (§4.1.b). Showing how to construct the diagram leaves open who did it.

**Not this pattern when.** Use A.6.3.CR for faithful restatement or translation when the receiver needs the same claims in other words or another language, A.6.3.NAR when reader-useful narrative ordering is primary, E.17.EFP when explanation adequacy is primary, A.6.4 when the EntityOfConcern changes, A.7 for carrier work or extraction that has not yet constituted a receiving episteme, and A.6.3.CSC when a narrower-use coarsened receiving episteme is primary.

### A.6.3.RT:2 - Problem

Common failures:

1. teams treat text-to-table, table-to-diagram, and notation shifts as harmless formatting;
2. changes in reasoning medium and recoverability remain implicit;
3. a visible edge, row, geometry, or decoder output silently imports claims that the source did not make;
4. latent or distributed representations tempt users to treat feature geometry as ontology-by-default;
5. users cannot tell when the case has become retargeting, explanation, narrative ordering, carrier work, bridge use, or controlled coarsening; and
6. exact endpoint, occurrence, Work, publication, and assurance records are demanded before an ordinary useful target representation exists.

### A.6.3.RT:3 - Forces

- **Same concern, different reasoning medium.** Teams need representations suited to different tasks without silently changing what the claims concern.
- **Legibility vs recoverability.** A clearer target helps only if users can recover the source content and distinctions needed by the declared use.
- **Useful foregrounding vs unsupported strengthening.** Tables, diagrams, notation, and interactive views can expose structure while also making added links look source-given.
- **Representation change vs ontology change.** New notation or geometry can make structure visible; visibility does not establish world-side structure or a new EntityOfConcern.
- **Progressive exactness.** Ordinary conversions should stay easy, while externally relied-on or decode-mediated cases retain exact identity, source dependencies, loss, and evidence discipline.
- **Recoverability before decode ambition.** Directly inspectable cases establish the normal entry; latent cases need explicit decoding access and evidence for their use.

### A.6.3.RT:4 - Solution — preserve practical content across a representation change

#### A.6.3.RT:4.1 - Ordinary representation move

Start with the supplied target if there is one. With only a representation, compare the same mark or connection in other positions or nearby material. Try a reading that fits those uses. Where possible, trace how it was made and what someone does with it. Try changing it in a copy. Apply each plausible reading and look for a difference in what someone would do or observe. Check the intended meaning against the source convention and actual performance against the work or its traces. Where the intended meaning remains open, give the conclusions under the supported readings. Look for a convention, source claim or record that would decide between them. A reading you devise remains a proposal. Keep supported alternatives and the question they raise (§5.2.b, A.6.3.RT.OE §4.1.1). Build or repair only what the intended use requires.

1. What does the user need to compare, inspect, traverse, calculate, communicate or replay? Which conventions do those steps use? Identify the ones already available, the ones to explain and any you have to assume.
2. Locate the source. Recover the givens and unfinished work, including constraints, claims, commitments, uncertainties and references that matter. Keep unknowns visible.
3. For an open question, try arranging the material by time, source or participant and follow a gap or unexpected grouping (A.6.3.RT.OE §4.1.1). For a given question, try an operation the reader already uses for a similar result. Trace it back to its inputs. What would the inputs have to mean for that result to answer the question? Can you obtain them from the source without already knowing the answer?
4. Choose the form and medium. Arrange the inputs so the user can [recognise and combine them](20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe43---arrange-the-parts-around-the-needed-relation). Show how to form and read the expression, including any unfamiliar use of position, timing or marks. For a physical arrangement or learned representation, what warrants the reading here?
5. Compare with the source. What survived? What stands out, moved, disappeared or became harder to recover? Which apparent links did the representation introduce?
6. From the givens, reading conventions and assumed skills, show how to perform each operation up to the required conclusion or decision. Check why it works over the stated range. For a question about actual performance, inspect comparable work first. Try the operation under the intended conditions only if the remaining question calls for an observation that can settle it. What part of the arrangement helped or got in the way?
7. Describe changes in the representation and reasoning medium where they affect use or invite a stronger reading.
8. State the supported use. Follow each plausible reading of a decisive mark or connection into the action it would suggest. Which actions lack support in the source and other available grounds? Where that risk matters, say where to stop or what to reopen and when.

For a supplied target a grounded judgement can suffice. For a new one provide the target and its note. Credit the givens for preserved claims. A new finding about the same subject needs grounds in the construction, observation or argument that produced it.

**What should I put together?** Trace a comparison back to where you had to search for its other term. Group the entries by the relation you used to find it. What else must match for the comparison to hold? Keep that condition with the entries. If finding the relation itself takes most of the work, [prepare the part that stays fixed across uses](../09-part-c---kernel-extension-specifications/122-c-40---develop-branching-search-from-reusable-material.md#c4046---develop-a-set-of-challenges-and-ways-of-handling-them). What change would require you to do it again?

**From a practice to a formula and back.** Which part of the work could you do with a formal rule? What did you have to decide to write the rule? To explain it, start with what the practitioner will have before making those decisions. [Recover those decisions and the choices that follow](21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr441---how-do-i-formalize-an-argument-and-get-a-usable-method-back). If readers must decide what the rule should specify, follow the work it will guide. Vary a feature the proposed rule ignores. If the same answer now prevents someone from proceeding, trace the difficulty to what they could have noticed before choosing. Showing the finished rule first can make that decision for them.

**Which way should I read the relation?** Suppose you know which outcomes each action could produce under which conditions. Group the entries by outcome, keeping their conditions. You can now look up candidate explanations of an observed result or means to a desired end. To guarantee the end in one step, return to the entries for each candidate action. Can you take it in time in every situation still possible? Must it finish with an acceptable result in each? A missing entry rules out a possibility only where the source is complete. If no single step suffices, [work back from what would let you finish](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv43---where-could-the-two-searches-meet).

If the language cannot express a needed distinction, look for cases that would appear alike but need different answers or share no usable action. Which difference would rule out an otherwise possible answer or action? Try a separate position, a mark or an added condition for it. Say when to use it, how it combines with existing signs and what the reader can infer. Try the cases together and include one where the information is missing if that can happen. Change languages if necessary. Use A.6.0 for reusable terms and laws, A.6.1 to declare operations.

The following questions can guide a compact note; retain only entries needed to interpret or use the target:

| Representation note entry | Practical question |
| --- | --- |
| User action | What should the target make easier? |
| Source material | What will the user return to? |
| Content to survive | Which claims, relations, commitments, uncertainty, or pins matter? |
| Target and reason | Which representation is chosen, and why does it help? |
| Preserved/foregrounded | What remains recoverable, and what becomes easier to see? |
| Rearranged/lost/added | What is omitted or weakened, and which apparent relation is not source-given? |
| Use boundary | What use is supported, and which plausible stronger use, if any, must be excluded? |
| Return | Does a material limit or changed question require source return, and where? |

#### A.6.3.RT:4.1.a - Exact episteme-construction branch

Open this branch when the receiving use depends on exact claim identity or an explicit preservation construction, as described in §1. The need comes from that use, not merely from a target being generated, cited or displayed independently.

Then establish the A.6.3 construction `v : X -> Y`:

1. identify source episteme `X` and receiving episteme `Y` independently under C.2.1 by claim content, EntityOfConcern, and effective `ReferenceScheme`;
2. require the same EntityOfConcern; a changed concern requires A.6.4;
3. state how claims in `X` and any named additional source epistemes construct the claims in `Y`;
4. compare the effective interpretation rules of `X` and `Y`, including the case in which they agree. State what the construction preserves, foregrounds or loses, what remains recoverable, where strengthening is prohibited and when the user should return to the source.
5. cite the grounds for each correspondence relation on which `v` depends. When reproducing the operation requires a particular expression, identify the expression actually used at each relevant endpoint and its representation language or decoding conditions. A change of expression can matter even if `X` and `Y` have the same effective rules.

Identify `X` and `Y` from their claim content, EntityOfConcern and effective schemes. A model or decoded output can supply an endpoint if those C.2.1 conditions are established; its label, visible form or carrier does not establish them. When an endpoint cannot yet be identified, retain the useful rendering or candidate carrier without asserting the exact construction.

Apply C.2.1:4.1.1 to the boundary between effective semantic rules and expression conventions. Rewriting signs through an already interpreted equivalence can preserve the same rules and episteme. Changing a designation meaning, operator rule, qualification, domain or interpreted dependency changes the effective scheme even if one selected answer is preserved.

An exact `v` performs no Work and is not a relation occurrence. A system may perform representation-transformation Work under A.15.1; methods, source-use relations, A.6.1 bindings, and any A.15.PROD inception claim remain separate. E.17.0 independently decides viewpoint conformance and dependent `U.View` membership. E.24.PUB independently identifies publication occurrence, form, carrier, audience, and bounded use. Completing the exact construction does not itself authorize reliance.

#### A.6.3.RT:4.1.b - Later-specific six-participant occurrence

Use `RepresentationTransitionRelation@Context` only when the transition occurrence is itself needed and all six participants plus Work are present. The suffix `@Context` retrieves one independently selected A.1.1 `BoundedModelUseStructure : U.Structure`; it introduces no generic context kind or description-context field.

```text
RepresentationTransitionRelation@Context <: U.Relation:
  TransitionModelUseStructureSlot = <TransitionModelUseStructureSlot, U.Structure, SelectedStructureReference constrained to one BoundedModelUseStructure>
  PreservedEntityOfConcernSlot = <PreservedEntityOfConcernSlot, U.Entity, U.EntityRef>
  SourceRepresentationEpistemeSlot = <SourceRepresentationEpistemeSlot, U.Episteme, U.EpistemeRef>
  ReceivingRepresentationEpistemeSlot = <ReceivingRepresentationEpistemeSlot, U.Episteme, U.EpistemeRef>
  SourceInterpretationRulesDescriptionSlot = <SourceInterpretationRulesDescriptionSlot, U.Episteme, U.EpistemeRef>
  ReceivingInterpretationRulesDescriptionSlot = <ReceivingInterpretationRulesDescriptionSlot, U.Episteme, U.EpistemeRef>
  direction = SourceRepresentationEpistemeSlot -> ReceivingRepresentationEpistemeSlot
```

The six SlotSpecs and their direction define the `RelationSignature`. `X` and `Y` concern the same entity. The subject of the source rules-description episteme is the effective interpretation rules of `X`. The subject of the receiving rules-description episteme is the effective interpretation rules of `Y`. Each description has its own claims and its own effective interpretation rules. To fill a description slot, supply the episteme with that subject. A language reference identifies a language. A rules-description slot takes an episteme. A manual whose subject is the equipment may mention the table rules without supplying the required description episteme.

A positive occurrence obtains only when all of the following hold together:

1. all six participants resolve, and the `BoundedModelUseStructure` was independently selected because its model-use organization changes this transition use;
2. A.13 identifies the performer, and A.15.1 independently admits the dated representation-transformation Work. If the current use also needs to say exactly which assignment covered that Work, F.6 checks that separate relation against the same A.13 assignment; F.6 identifies neither performer nor assignment, and a missing or failed attribution alone does not overturn independently admitted Work. If the finding also invalidates a premise consumed by A.13 or A.15.1, recheck that premise and the claims that depend on it. The Work uses all six participant values collectively through its governed inputs, result, references, A.6.1 bindings, or a combination of these;
3. exact `v : X -> Y` states claim construction, endpoint-scheme relation, same EntityOfConcern, preservation, loss or recoverability, prohibited strengthening, applicability, use, and return; and
4. every depended-on correspondence is a separately governed relation or claim.

Work, performer, assignment, method, operation application, source-use relations, and any inception claim are not seventh participants or identity discriminators. Work alone proves neither `v` nor the occurrence. Conversely, an inspectable `v` without the selected model-use structure and Work remains an ordinary exact construction.

The occurrence is participant-determined by the six-participant tuple. Changing any participant identifies another occurrence. A repeat Work episode, evidence change, publication, form, carrier, layout, transition-description edition, or C.29 output does not reidentify an unchanged tuple. A changed C.2.1 discriminator of `X` or `Y` first identifies another episteme and therefore another tuple.

#### A.6.3.RT:4.1.c - Transition description and source-relation epistemes

For a durable description of an obtaining occurrence, first establish that occurrence. Identify its description episteme under C.2.1 by claim content about the six-participant occurrence, that occurrence as EntityOfConcern and the description's effective `ReferenceScheme`. Editing the claim graph creates another description episteme without changing the occurrence.

A description may record the following comparisons. When the receiver needs to reproduce an operation on particular expressions, identify the expressions and their language bindings or the applicable decoding conditions. The six participants in §4.1.b identify the occurrence.

| Description content | Meaning |
| --- | --- |
| `transitionRelationRef` | The six-participant occurrence. |
| `viewingConstructionRefOrStatement` | Exact `v : X -> Y`, including claim construction, endpoint-scheme relation, same EntityOfConcern, preservation, loss/recoverability, prohibited strengthening, applicability, use, and return. |
| `representationTransformationWorkRef` | A.15.1 Work already used in the obtaining test; performer, assignment, Method, A.6.1 bindings, and any A.15.PROD inception claim remain separate. |
| `sourceRelationReferenceEpistemeRefs[]?` | Separately needed C.2.1 epistemes about source relations used by the construction; each relation retains its own obtaining basis. |
| `preservedClaimRefs[]` | Source claims carried into `Y` for this use. |
| `preservedCommitmentRefs[]?` | Commitments preserved when a commitment is current. |
| `interpretationRulesDeltaDescriptionRef` | The supported comparison of the endpoints’ effective interpretation rules, including the finding that they agree. |
| `reasoningMediumDeltaDescriptionRef?` | Changed inspection, comparison, inference, or replay affordance when material. |
| `representationLossDescriptionRef?` | Lost, narrowed, foregrounded, or rearranged distinctions. |
| `recoverabilityDescriptionRef?` | How omitted content is recovered from `X` or source relations. |
| `admissibleUseDescriptionRef` | What `Y` supports now. |
| `nonAdmissibleDownstreamUseDescriptionRef?` | A stronger use excluded under §4.1's plausible-reader and consequence test, when needed. |
| `returnConditionDescriptionRef?` | A condition requiring return to `X` or its source relations, when needed. |

At least one of loss and recoverability is explicit; both are explicit when distinctions are lost and a recovery route is claimed.

When the use needs a separate reference-bearing episteme about a source relation, identify it by its C.2.1 triple: claims about that relation, the relation as EntityOfConcern and an effective scheme. Include the relation kind, signature or defining pattern only as needed to recover the claim used by `v`. A claim cited within a broader source episteme can remain there; identify that source and claim without requiring a second relation-description episteme. Citation alone does not establish that the relation obtains.

Publication may expose `X`, `Y`, the occurrence, or its description; forms, carriers, C.29 representations, and publication occurrences substitute for none of them.

#### A.6.3.RT:4.2 - Progressive use and local vocabulary

What is the user relying on?

- **Ordinary target:** target representation plus compact note.
- **Exact construction:** add `X`, `Y`, `v`, endpoint schemes, source dependencies, and claim-level loss/return when the receiving use triggers them.
- **Actual transition occurrence:** add the six-participant relation, Work, and optional occurrence-description episteme only when that historical relation is itself material.

Use detailed vocabulary only when it changes the next representation decision or blocks a concrete overclaim:

- **semiotic mode** — the meaning-bearing relation doing the main work, such as structural likeness, trace, conventional code, model-mediated correspondence, or decode-mediated recovery;
- **factor delta** — the representation-factor change material to review;
- **source dependencies of `v`** — the identified source claims and relations on which the construction depends, including which are needed jointly for each part of it and any required precedence between those parts. This dependency structure can branch or join;
- **source-return references** — links or other locators used to reopen source material for omitted detail or a changed question;
- **decode-mediated case** — a case whose receiving interpretation depends on a declared decoding or access relation;
- **actionability shift** — an apparent change in what users think they can do, which is not work authority, gate status, or permission; and
- **recoverability evidence** — evidence that omitted content can be recovered well enough for the declared use.

State the actual use, loss, evidence, and return once. Use A.10 or B.3 only when a specific evidence or assurance claim is current.

#### A.6.3.RT:4.3 - Direct and correspondence-mediated constructions

In a **direct** exact construction, `Y` is constructed from `X` and fixed declared configuration. State the claim construction, endpoint-scheme relation, same EntityOfConcern, preservation, loss/recoverability, prohibited strengthening, applicability, use, and return; no generic correspondence object is required.

In a **correspondence-mediated** exact construction, `Y` depends on additional source epistemes or governed relations among their claim-bearing contents. Recover each needed relation and the source claims used by `v`. A table, model or graph may carry those claims and their grounds; its presence or a scheme difference alone does not establish that the relation obtains. Cite a separate relation-description episteme only when the construction needs one.

Both profiles retain the same EntityOfConcern. A correspondence by itself establishes neither an F.9 Bridge nor any substitution, comparative-review, evidence, or publication claim. Add C.29 only for a current mathematical modeling or reasoning use.

#### A.6.3.RT:4.4 - Recurring moves and useful deltas

**Who chose the correspondence?** Follow one claim into the new form. Trace a connection the reader might infer from a mark, its position or the way items are grouped. What does it relate, and in which direction? Does the source warrant that reading? Hold the new representation fixed and vary [what it omits, including joint changes](../08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr422---construct-or-select-an-abstraction). Could the answer change? Check which choices the instructions left open and what the performer did.

For example, one row per report may turn a second assessment into a second trial. If the next designer must regroup trials, recover which reports concern each trial (A.6.REL §4.2.1) and which features can affect the new test. A supplied table can already embody those choices. Trace a match back to the rule used and who chose it. For changing totals see C.29.1 §§4.4.1–4.4.2. For a change of notation or a diagram, show how to inspect an argument position or follow a dependency. Describe changes in salience, topology, apparent authority, calibration, interaction or use of signs where they affect the work.

**What did I gain?** From the same starting material, can you [replace each new operation](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394348---what-can-i-invent-with-the-operations-i-know) by familiar ones in the previous medium? Match the starting states. Give a rule for choosing and carrying out the replacement from the means and information then available. Try it together on every reachable match the user cannot tell apart at that choice. Where one operation becomes several, [try placing another permitted step between them](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr41---choose-the-state-step-and-inputs). Could someone use an intermediate value, interfere with the replacement or lose an opportunity? Include those continuations unless you can exclude them or justify treating the replacement as one step. Preserve what users and the remaining operations can observe, choose and do, including on failure and reuse. Check that the replacement finishes where required and that the states still correspond after each possible outcome. Each replacement then supplies the start for the next in any finite construction in scope. The new arrangement may still help you discover the method or finish on time. Compare the work of finding, preparing, using and maintaining the inputs. A failed replacement identifies a step to investigate. Another way to the same result may remain.

#### A.6.3.RT:4.5 - Preservation, loss, decode, and composition

##### A.6.3.RT:4.5.a - Preservation and conservativity

The ordinary move preserves the practical content named for the use. The exact branch compares two independently constituted epistemes concerning the same entity. Establish what readers can recover under the effective interpretation rules of each endpoint and what the new expression lets them do.

Check for unsupported strengthening when a target:

- upgrades a source-visible relation into dependency theory or another relation not present in the source;
- turns geometry, notation, embedding proximity, or decoder output into ontology-by-default;
- adds a Bridge, substitution, comparative, mechanism, temporal, or control claim that the source does not state and that has not been independently established under its governing pattern;
- collapses source alternatives, uncertainty, or bounded scope into one wider commitment; or
- treats decode-mediated recovery as direct givenness.

Check each target-side connective against the source or same-EntityOfConcern correspondence. A clearer, more structured, or more formal target does not establish a broader reliability claim.

##### A.6.3.RT:4.5.b - Loss and recoverability

Check what the target makes easier or harder to inspect, especially local qualifiers and uncertainty. Limit reliance accordingly. For coarsening that requires narrower use and source return, use A.6.3.CSC.

What does silence about a condition mean? An extract may leave joint operation to the source. A replacement model that permits independent settings for two controllers can admit a forbidden combination even if each list of settings is unchanged. Compare combinations under B.5.MR. To establish strict abstraction for this inquiry, exhibit a source completion, show that every admissible source completion read in the new terms satisfies the replacement and find an answer it allows that no source completion can produce. If the extract leaves the question open, say so.

##### A.6.3.RT:4.5.c - Decode-mediated entry

For a decoder, recover the source about the same concern, the decoding or access relation and evidence of recovery for this use. Which comparison could the decoder itself have supplied? Trace the answer back through the decoder to its inputs and learned or supplied rules. Could the same decoder obtain it without the feature credited to the encoder? Where the rules are known, derive what can be recovered with and without that feature. For actual behavior, use available records first. If further evidence is needed, consider varying the decoder with the encoded material fixed, or varying the relevant input with the decoder fixed and other clues comparable. Identify what each change could establish before running a comparison. A successful reading alone cannot locate that ability in the encoder.

A latent region, embedding, probe, rendering or publication may suggest where to look. Bound use by the evidence (§4.1). Some readings remain exploratory, report-only or unavailable. For exact reliance establish C.2.1 identity at both ends and recover `v` and its source dependencies (§4.2).

##### A.6.3.RT:4.5.d - Composition and reopen rule

A normalization repeat claim follows A.6.3:4.7: identify the first and next arrows, the same resulting episteme and composite equivalence, with a fixture or proof. Different orders of representation shifts may yield different results. For an ordered sequence, compare each source and target and carry forward earlier loss. Keep the content under test, scheme change, preserved or withdrawn commitments, loss/recovery and remaining action recoverable at each step.

Reopen the affected account when source content, endpoint identity, recovery assumptions, pins or provenance, correspondence or counter-witness disposition, primary semiotic mode, intended publication or receiving use, or accumulated loss changes. A changed EntityOfConcern requires A.6.4; a changed target-side claim uses the pattern that defines that claim.

#### A.6.3.RT:4.6 - Boundary triggers

| What became primary | Required move |
| --- | --- |
| Restating or translating the same claims for the reader | Use A.6.3.CR. Use RT as well when the new representation supports a distinct operation the reader needs. |
| Reader-useful ordering into a narrative path | Use A.6.3.NAR. Use RT as well when a change of representation language or reasoning medium enables an operation beyond the ordering of the account. |
| Explanation adequacy of an existing face | Use E.17.EFP. |
| Receiving episteme has an independently identified different EntityOfConcern | Use A.6.4 to classify the retargeting arrow. For a claimed receiving use, establish its separate C.2.1 bounded-use assertion. When evaluating that assertion in a current case, judge it as `satisfies`, `fails`, or `cannot decide`. |
| Changed kind, ontology frame, predicate set, mathematical domain, or notation without an established EntityOfConcern change | Repeat the C.2.1 identity test and use the ontology pattern for any changed claim. Stay in RT when the same EntityOfConcern remains current and representation is the primary change. |
| Same-signal time/frequency or another mathematical representation change | Stay in RT when the same EntityOfConcern remains current and representation is the primary change. Add C.29 only when the use depends on a contested or claim-bearing mathematical lens. A.6.4 opens only after C.2.1 independently identifies a different receiving entity. |
| Carrier rendering, export or serialization of a chosen representation; OCR or parsing that extracts carrier content without yet constituting a receiving episteme | Use A.7 or the corresponding carrier/extraction pattern. |
| A narrower-use coarsened receiving episteme | Use A.6.3.CSC with explicit loss and source return. |
| Cross-context equivalence, substitution, or Bridge use | Keep RT for the representation delta. Use F.9 to test a Bridge between two F.17 `SchemeSenseCell` values from different semantic contexts; cite the Bridge only if it obtains, and keep any C.2.1 bounded-use claim separate. |
| Bounded comparison over already available source epistemes | Use E.17.ID.CR; keep RT only for a remaining material representation change. |
| Problem formulation or abductive prompt, candidate, or selection | Use B.5.2.0 for the prompt and B.5.2 for the abductive loop. |
| Performed Work, a work plan, or authority to act | Use the applicable A.15 pattern for performed Work or a work plan. For an authority-looking claim, select the matching `A6-AW-*` row in A.6.B §4.5 and its direct subject pattern. An RT note or construction supplies neither the Work nor the plan and grants no authority to act. |
| Evidence or assurance force | Keep RT for preservation/loss and use A.10 or B.3 for that claim. |
| Temporal or dynamics claim | Use C.27.TA for the temporal property, C.27 for what it warrants and A.3.3 for a model of change. |
| Transformation-flow graph/path, step-validity, or gate-decision claim | Use E.18, A.20, or A.21 respectively. |
| A contested mathematical lens | Keep RT for the representation transition and use C.29 only for adequacy of that lens. |

### A.6.3.RT:5 - Archetypal grounding

#### A.6.3.RT:5.1 - Ordinary same-concern text-to-table move

**Source slice.** `Service S showed three recurring latency spikes in the evening batch window. Trace T-44 and dashboard pin D-17 concern the same service and time window.`

**Target table.** These are recurring latency spikes.

| Service | Window | Spike count | Source pins |
| --- | --- | --- | --- |
| Service S | Evening batch | 3 | T-44, D-17 |

**Inspection note.** The row and caption keep the service, window, count, recurrence and pins together. Prose order is lost. Do both pins identify the same three spikes? Only the service and window are shared by stipulation. Return to the note and traces for individual matches, omitted qualifiers, causes or severity.

An independently cited target includes the recurrence caption. When the receiving use needs the exact preservation construction, identify source episteme `LatencyFinding-X` and receiving episteme `LatencyTable-Y`. Both concern `Service-S-during-W` under effective schemes `ServiceTelemetryScheme-4` and `TabularTelemetryScheme-2`. `TabulateLatency : LatencyFinding-X -> LatencyTable-Y` is the exact construction; it states claim construction, endpoint-scheme relation, same EntityOfConcern, preservation, omission and recoverability, prohibited strengthening, applicability, inspection-only use, and return to the source note and traces. The visible table form and file carrier are not `Y`.

#### A.6.3.RT:5.1.a - A diagram used in a geometric construction

A.6.3.RT.OE:5.1 develops the equilateral-triangle construction on a nonzero segment AB in the Euclidean plane. It keeps the same segments available as radii of two constructed circles and as sides of the triangle. The radius equalities can then be combined in the geometric argument.

For the RT use, the source consists of the construction instructions and intermediate geometric relations. The representation note preserves the circle constructions and segment identities, names joint inspection as the gain, and returns to the subject premises if an intersection or equality is disputed. Geometry supplies the construction and justified conclusion; drawing measurements are not proof premises. The construction and drawing can develop together.

#### A.6.3.RT:5.1.b - Syllables against a hand-cycle reference

In Nelson’s exercise A.6.3.RT.OE:5.3 pairs given syllable durations with a three-beat hand cycle of four pulses per beat. The exercise supplies a six-pulse preparation. The durations then put the phrase’s end at pulse 36, the third cycle boundary. If a performer is to choose the preparation, specifying only an ending at some cycle boundary leaves several possible entries.

RT's representation note retains duration assignments, pulse constancy and cycle position, identifies coordination with the hand reference as the gain, and returns to those conditions when the ending no longer aligns. The utterance and gestures can both represent rhythmic content and realize rhythm. Fluency or learning requires observation when either is the question.

#### A.6.3.RT:5.2 - Positive later-specific table-to-diagram occurrence

Two authors can independently report the same connections. To establish a transition, find Work that used this table to produce this diagram and relate their interpretation rules. Take the following identities, bindings and Work as givens. Without the table, diagram and omitted qualifiers we cannot replay the preservation check.

Source episteme `CoolingLoopRelationTable-X` and receiving episteme `CoolingLoopDependencyDiagram-Y` state the same two connection claims about `CoolingLoop-7` under effective schemes `TabularPlantScheme-5` and `DirectedDiagramPlantScheme-3`. Assume each row names an outlet and the connected inlet. Under the diagram’s outlet-to-inlet convention, draw that arrow and carry over any condition on the connection. `Y` need not be a `U.View`.

The epistemes `TabularPlantInterpretationRulesDescription-5` and `DirectedDiagramPlantInterpretationRulesDescription-3` identify the rules for reading the table and diagram respectively. Each describes the effective interpretation at one endpoint. Independently selected `CoolingLoopReviewModelUseStructure` satisfies A.1.1 because its model-use organization changes this review.

A.13 identifies `PlantModelingTool-2` through its assignment. A.15.1 independently admits dated `CoolingLoopDiagrammingWork-18`. Here the Work was performed under that assignment, satisfying F.6. Missing evidence leaves attribution open. A refuted F.6 condition defeats it. Work admission stands unless the finding also undermines a premise it uses. Reopen any affected A.13 or A.15.1 premise and its consequences.

Who decided which rows should become edges? A tool may have followed a plant engineer’s mapping. To credit the tool with choosing it, establish which choices it had and how it made them.

The Work's A.6.1 bindings use all six participants. `DiagramCoolingLoop : X -> Y` is the exact construction; it states claim construction, endpoint-scheme relation, same EntityOfConcern, preserved connection claims, omitted table qualifiers and their recoverability, prohibited strengthening, applicability, topology-inspection use, and return to `X`.

Only then does this occurrence obtain:

```text
RepresentationTransitionRelation@Context(
  CoolingLoopReviewModelUseStructure,
  CoolingLoop-7,
  CoolingLoopRelationTable-X,
  CoolingLoopDependencyDiagram-Y,
  TabularPlantInterpretationRulesDescription-5,
  DirectedDiagramPlantInterpretationRulesDescription-3)
```

Its transition-description episteme cites the Work, construction, source relations, omitted qualifiers, topology-inspection use, blocked control-timing/work-order inference, and return to `X`. Rows become directed edges; pairwise lookup becomes topology inspection; each edge links back to its source-table relation. Publication, diagram form, and SVG carrier remain separate. `Y` is a `U.View` only if E.17.0 conformance independently obtains.

#### A.6.3.RT:5.2.a - Correspondence-mediated text-to-table shift

**Source prose.** `In the safety view, CL-2 maintains the required temperature condition during standard operating demand.`

**Target row.**

| Source framing | Subject | Preserved claim | Correspondence reference |
| --- | --- | --- | --- |
| Safety | CL-2 | maintains required temperature condition during standard operating demand | CM-12 |

The row preserves the source’s wording about temperature. To judge compliance, find the applicable rule and identify the object or medium, the measuring point and the criterion it specifies for that operating situation. The quotation alone leaves these open. `CM-12` is an additional illustrative correspondence reference, not content recovered from the source quotation. Until its relation kind, endpoints and obtaining basis are supplied, this row does not establish a correspondence-mediated exact construction.

When the receiving use needs an exact construction, identify `X`, `Y` and `v : X -> Y`, establish the same EntityOfConcern and recover the grounds for each relied-on correspondence. A row or record can state or support such a claim; it is distinct from the correspondence occurrence.

#### A.6.3.RT:5.2.b - Same-concern diagram-to-structured-notation shift

**Source diagram.** `CoolingLoop -> Sensor A; CoolingLoop -> Valve B`

**Target notation.** `dependsOn(CoolingLoop, SensorA)` and `dependsOn(CoolingLoop, ValveB)`

Did the author draw an arrow for a sensor reading, a command or a required connection? Look up the drawing convention and follow how each arrow was entered. For a claim about possible control, find what could issue the valve command. Follow Sensor A’s signal through the control rule. Could a change in the signal alter the command? To explain an actual command, trace the signals, the rule in force and the command on that occasion. If several inputs could have produced it, establish only what the history supports about its cause. The change of notation remains RT when the notation carries the same two source connection claims and adds no dependency theory. If `dependsOn` has stronger semantics than the source arrows, that added claim must be removed or separately established.

#### A.6.3.RT:5.2.c - Functional-description diagram, table, or screen shift

A source description says that a mixing cell transfers liquid from Tank A through heat exchanger H-2 to reactor R-4, while keeping instrumentation and control claims outside. A target table foregrounds the transfer path. This remains RT only while the same functional slice is represented without adding performed-work order, module structure, evidence, gate passage, or control architecture.

Explanatory diagram order is not physical time or Work order unless the source states that temporal claim. OCR or parsing that merely extracts pixels, text, or layout starts with A.7. If omitting exceptions, confidence bands, or source distinctions makes the target admissible only for a narrower use, use A.6.3.CSC.

#### A.6.3.RT:5.3 - Boundary to textual rewrite

Use A.6.3.CR for restatement alone. If regrouping the same words makes a comparison practical, check that change under §4.1 as well.

#### A.6.3.RT:5.4 - Boundary to explanation-facing rendering

A representation is changed mainly to teach or explain an existing face. Use E.17.EFP for that explanatory work. Use RT as well when a change of representation language or reasoning medium independently enables an operation the reader needs.

#### A.6.3.RT:5.4.a - Boundary to bridge-bearing comparison

A claim of operational equivalence between Pump P-2 and Unit U-7 at another plant needs grounds about both units under the required conditions and criteria. If comparison relies on correspondence across semantic contexts, resolve the F.17 `SchemeSenseCell` values, test the F.9 Bridge and justify its use under C.2.1. Use A.6.4 to test a proposed transfer of a finding between units. Keep any local representation change in RT.

#### A.6.3.RT:5.4.b - Boundary to carrier work

A table is exported as CSV and dashboard PNG after the table structure and the reading of its entries have been chosen. The later activity produces the CSV and PNG carriers by formatting, exporting, packaging, or rendering the already chosen representation; it is not another RT merely because the visible form changed.

#### A.6.3.RT:5.4.c - Boundary to coarsened dashboard view

An incident worksheet carries three causal branches, two confidence bands, and an open ambiguity; a dashboard tile foregrounds only cache-failover evidence. If the tile is useful only under a declared narrower use and explicit return to the worksheet, A.6.3.CSC is primary. Its retained evidence can cue inspection of the cache-failover branch; the tile alone leaves the three-branch causal comparison unresolved.

#### A.6.3.RT:5.4.d - Boundary to structure-to-narrative rendering

**Source structure.** `Architecture candidate C-2 has module split M, data-custody constraint D, placement constraint P, and unresolved latency versus maintainability trade-off T.`

**Unsupported narrative.** `The team first tried to preserve M, then found that D forced P, so C-2 accepts latency residual T to preserve maintainability.`

This adds an earlier attempt by the team, a discovery with the claim that D forced P, and a decision resolving the source's still-unresolved trade-off.

**Source-faithful reader ordering.** `To examine C-2, first consider module split M, then data-custody constraint D and placement constraint P; finally consider the unresolved latency-versus-maintainability trade-off T.`

The source-faithful alternative orders the selected structures into a reader path; “first”, “then”, and “finally” describe that reading order, not a history of design Work. Apply A.6.3.NAR for ordering, connective account, preservation/loss, use, and source return. Use RT as well if a change of representation language or reasoning medium contributes an operation beyond the ordering of the account.

#### A.6.3.RT:5.5 - Guarded decode-mediated rendering

Probe run P-8 is tied to model-state log M-12 and evaluation bundle EV-4. If their source material concerns one independently identified failure episode, a decoded rendering may suggest a cluster corresponding to that episode. Until the decoding/access relation and recoverability evidence support the stronger use, keep the result exploratory and report-only. A readable output may express an episteme, but an exact endpoint still requires its C.2.1 identity; a latent region or feature-cluster label does not supply it.

### A.6.3.RT:6 - Bias-Annotation

| Bias | Countermove |
| --- | --- |
| Harmless-format bias | Compare source and target for reasoning affordances, loss, and added claims. |
| Formality-first bias | Produce the useful target and compact note before opening exact endpoints or an occurrence. |
| Ontology-by-notation bias | Treat geometry, rows, edges, embeddings, and decoder output as representations until an independent ontology claim is established. |
| Clarity-authority bias | Do not let a cleaner target widen evidence, reliability, assurance, gate, or work authority. |
| Decode-givenness bias | Require explicit decoding access and recoverability evidence for the declared use. |
| Object-collapse bias | Keep exact construction, relation occurrence, performed Work, occurrence-description episteme, publication, form, and carrier distinct. |

### A.6.3.RT:7 - Conformance and counterexample replay

#### A.6.3.RT:7.1 - Ordinary and exact checks

1. **CC-RT-1 — Useful ordinary entry.** A user can recover the source content, choose a representation and a medium that support the next action, make the target, and compare it with the source before supplying exact endpoint identities. Givens, unknowns and a partial construction can support this first result.
2. **CC-RT-2 — Same concern and right family.** The target still concerns the same thing; the intended operation depends on a change of representation language or reasoning medium rather than wording, narrative, explanation, carrier work, retargeting, bridge use, or controlled coarsening.
3. **CC-RT-3 — Delta and source comparison.** Preserved and foregrounded content, rearrangement, loss, recoverability, and apparent links not licensed by the source are visible.
4. **CC-RT-4 — Use and return.** The supported use is clear. Any excluded use or source-return requirement follows §4.1's grounded plausible-reader and consequence test.
5. **CC-RT-5 — Progressive burden.** Detailed factors, semiotic mode, decode evidence, exact identities, Work, publication, evidence, and assurance appear only when each changes use or blocks a likely error.
6. **CC-RT-6 — Exact endpoints when triggered.** `X` and `Y` are independently identified C.2.1 epistemes with the same EntityOfConcern, each with its own identified effective scheme. Their model, display, output or carrier labels alone do not establish those identities.
7. **CC-RT-7 — Exact construction.** `v : X -> Y` states claim construction, endpoint-scheme relation, same EntityOfConcern, preservation, loss/recovery, prohibited strengthening, applicability, use, and return.
8. **CC-RT-8 — Exact dependencies and neighbors.** Correspondence dependencies obtain independently; C.29 representation, E.17.0 View membership, grounding, publication, evidence, assurance, bridge, gate, and receiving Work remain separate.
9. **CC-RT-9 — Later-specific occurrence only at its trigger.** A positive `RepresentationTransitionRelation@Context` has the A.1.1 model-use structure, preserved concern, `X`, `Y`, one episteme describing the effective interpretation rules of `X` and one describing those of `Y`, and Work satisfying §4.1.b.
10. **CC-RT-10 — Occurrence, Work, and description stay distinct.** The participant tuple identifies the occurrence; Work and production claims remain separate; the transition-description episteme has the occurrence as EntityOfConcern and its own C.2.1 identity.
11. **CC-RT-11 — Occurrence identity.** Only a changed participant reidentifies the occurrence; repeat Work, evidence, publication, layout, carrier, description edition, or C.29 output does not.
12. **CC-RT-12 — Reuse is local.** When the source or target, delta, dependency, loss, use, evidence, or return changes, reopen only the affected part of the account.
13. **CC-RT-13 — Construction and subject result.** The target representation supports the named operation. For an expression, identify the conventions used to form and interpret it. For a physical or learned representation, establish the correspondence or checked means of reading it that the inference needs. Justify the operation for the stated range. Show how the operation follows from what the user will have. Reserve a trial for an outstanding question about performance that existing evidence cannot settle and the trial can (§4.1). A new conclusion keeps its grounds in the subject work that established it.

#### A.6.3.RT:7.2 - Counterexample replay

| Case | Required result |
| --- | --- |
| Ordinary entry | A service note can become a useful comparison table and loss note without first inventing `X`, `Y`, `v`, Work, publication, or assurance records. |
| Constructive use | Givens and an intermediate geometric construction can become a diagram used in an argument. RT compares the diagram with those inputs; geometry establishes any new conclusion. |
| Limit of the chosen notation | If the language cannot express what the user needs to distinguish, select another representation language or try a mark for a distinction needed to answer or act, and specify how to form and read the resulting expressions (§4.1). |
| Preserve vs retarget | Exact RT requires equal EntityOfConcern; a changed concern requires A.6.4 even when labels overlap. |
| Faithful textual restatement or translation | Use A.6.3.CR when the task is to express the same claims in other words or another language. Use A.6.3.RT if the new representation also enables a distinct operation the receiver needs. |
| Different scheme | Scheme difference alone establishes neither `v`, correspondence, Work, Bridge, nor the six-participant occurrence. |
| Candidate vs `U.View` | A valid receiving episteme and RT construction may fail E.17.0 conformance and remain a non-View candidate. |
| Publication/form/carrier | Availability, form change, or carrier replacement substitutes for no endpoint and reidentifies no unchanged construction or occurrence. |
| Work without conservativity | A system may produce `Y`, yet unsupported strengthening or hidden loss blocks the exact construction and occurrence. |
| Grounded source, ungrounded receiver | Grounding of `X` does not transfer through `v`; `Y` has an `EpistemeEmpiricalGroundingRelation` only when its own covered claims and conditions make one obtain. |
| Readable decode without recovery basis | Keep only the exploratory or report-only use supported by the remaining grounds. A stronger use requires the same-concern source, decoding or access relation and suitable recovery evidence. Identify any episteme endpoint by C.2.1; readable output or a probe score alone does not do so. |
| Selected structure overread | The `BoundedModelUseStructure` is one participant only in the triggered occurrence; it is not transformer, viewpoint, `U.View`, representation, publication, or EntityOfConcern. |
| Cross-scheme dependency | Scheme difference, similar content, a description or C.29 output does not establish the exact transition. If the use asserts an F.9 semantic correspondence between two local senses, establish that Bridge and its separately needed bounded-use claim. Crossing contexts alone does not supply either. |
| Description or C.29 output | Editing the transition description or mathematical output does not change the occurrence unless a participant changes. |

### A.6.3.RT:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair move |
| --- | --- | --- |
| Endpoint dossier before target | Ordinary work stalls before a useful table, diagram, or notation exists. | Produce the target and source comparison first; open exact identities only at a named receiving-use trigger. |
| Every format shift is harmless | Representation changes alter inspection, salience, and recoverability. | State the practical representation/reasoning delta and compare source with target. |
| Scheme, semiotic mode, and viewpoint collapsed | Users cannot tell what changed or which claim needs review. | Name only the distinction that changes use, and keep viewpoint under E.17.0 when it is current. |
| Notation becomes ontology | Geometry or notation appears to define the world. | Point every target-side relation back to source claims or establish the new ontology claim separately. |
| Occurrence description treated as occurrence | A changed description, publication, layout, or carrier appears to change relation identity. | Keep six-participant identity on the occurrence and identify the description under C.2.1. |
| Retargeting hidden as representation | A changed EntityOfConcern is mislabeled as same-concern conversion. | Use A.6.4 when the concern changes. |
| Latent case first | Decode demands overwhelm the ordinary representation task. | Keep latent use exploratory until decoding access and recovery evidence are explicit. |

### A.6.3.RT:9 - Consequences

- Ordinary users can obtain a useful target representation without a six-participant record.
- Representation and reasoning-medium changes become explicit.
- Exact same-EntityOfConcern, scheme, source dependencies, loss, and occurrence identity remain available for consequential use.
- Recoverability and decode dependence become reviewable instead of hiding behind cleaner output.
- Work, View membership, publication, evidence, assurance, bridge, and ontology claims remain separate.

Costs and trade-offs:

- Authors must compare source and target instead of judging only appearance.
- Reliance-facing use adds exact identity and evidence work proportionate to the receiver.
- Some attractive targets remain orientation-only or exploratory because source return or recovery is weak.

### A.6.3.RT:10 - Rationale

The representation, its construction and an actual transition answer different questions. Comparing source and target establishes the preservation account needed for a use. An exact `v : X -> Y` states that construction between identified epistemes. The six-participant relation additionally connects the selected model-use structure, preserved concern, endpoints and scheme descriptions under the actual-Work conditions in §4.1.b. A user who only needs a comparison table can stop at the sufficient ordinary account.

An expression can help obtain a result by keeping relevant parts available for joint inspection or manipulation. This benefit depends on its arrangement, the permitted operations and the user's preparation. Comparing the expression with its source protects the givens while the subject Method develops the construction or argument. E.5.2 keeps the meaning portable when another notation is used; portability leaves the effort and available reasoning operations to be compared.

### A.6.3.RT:11 - SoTA-Echoing

**Practice question.** How can a practitioner change a representation so that it supports the next operation while retaining the source distinctions on which that operation depends?

**Selected answer and alternative.** Adopt comparison directed by the receiving use: identify the source and target meanings, make the target, inspect the relations the use needs, and expose loss and return. Adapt operative-expression construction to the same comparison. A serious default is conversion followed by a syntax, format-conformance or readability check. That default is sufficient for a carrier-only change when an established semantic contract already covers the required preservation. It is insufficient when the conversion can change the represented claim.

Compare the answers with the same source, target, reader preparation and requested operation. For example, `A then (B or C)` and `(A then B) or C` use the same labels and can both be well formed. Checking the represented dependency finds that only the first requires A before either continuation. The comparison in §4.1 asks the reader to inspect that dependency; a format or readability check can leave it unexamined. The selected answer spends effort on the distinction that changes the next action. It accepts that additional comparison cost rather than promising a cheaper conversion. Reuse an applicable semantic-preservation result when one already answers the receiving question.

To prepare an expression for use, find the parts that enter more than one relation. Arrange them so the reader can follow the same part through each grouping and use the relations together. In §5.1.a, keeping the same segments identifiable as radii and triangle sides supports the geometric argument. In §5.1.b, coordinating syllables with the hand cycle supports the rhythmic construction. A polished copy with those relationships hard to recover can preserve individual labels while remaining unsuitable for the operation. Separate the derivation under the stated rules from evidence about a performer’s ability to use the arrangement.

**How the choice shapes RT.** Section 4.1 combines target construction with source comparison and a derivation of the intended operation, reserving a trial for unresolved questions of actual use. Section 4.3 states the source and target semantics for a stronger preservation claim; §4.5 exposes loss and decoding assumptions. CC-RT-1 and CC-RT-13 check these moves, and §5 shows their use. This choice rejects syntax, visual appeal or decoder fluency as sufficient evidence of semantic preservation. Technical translation or causal-intervention claims require the semantics and tests appropriate to those claims; the ordinary comparison in §4.1 remains available when the practitioner needs none of them.

**Reopen this choice** if a target accepted by this procedure loses a dependency, timing relation or uncertainty distinction needed by the declared use; if a changed decoding assumption defeats the claimed recovery; or if an alternative preserves those distinctions and supports the same operation with less preparation or comparison effort. Revisit the affected branch and source comparison.


| Source and role in the comparison | Contribution | Rejected inference | Practical effect in RT |
| --- | --- | --- | --- |
| [Larkin and Simon (1987), §5](https://mechanism.ucsd.edu/bill/teaching/F12/cs200/Readings/larkin.whyadiagramissometimesworth.1987.pdf#page=34) | Putting related items together can reduce search, simplify matching and let a reader see a relation directly. | Equivalent information implies equal effort, or every diagram helps. | In §§4.1 and 4.4, locate the search the arrangement would replace and the work of preparing it. |
| Danielle Macbeth, [“Seeing How It Goes: Paper-and-Pencil Reasoning in Mathematical Practice”](https://doi.org/10.1093/philmat/nkr006), 2011, especially pp. 16-18 and 31-42; Catarina Dutilh Novaes, *Formal Languages in Logic: A Philosophical and Cognitive Analysis*, 2012, §§3.2, 5.2 and 6.1. Conceptual basis for the selected operative-expression line. | Prepare expressions, preserve common parts across useful groupings, and connect manipulation with interpretation and learned capabilities. | An expression is only a secondary illustration, or a semantically equivalent notation offers the same reasoning operations and effort to every user. | Grounds target construction and the Euclidean example. These arguments support the operation; they supply no measured learning gain for this pattern. |
| David P. Nelson, *Solkattu Manual: An Introduction to the Rhythmic Language of South Indian Music*, 2008, exercise 7. Constructive case supporting the vocal-gestural application of that line. | Coordinate syllable durations with a learned hand cycle and construct a phrase ending at a cycle boundary. | A symbolic or calculated alignment establishes a performer's fluency. | Supplies the duration assignments and six-pulse preparation in §5.1.b; the representation and the performance have separately assessable uses. |
| Stefan Hallerstede and John Hatcliff, “A mechanized semantics for component-based systems in the HAMR AADL runtime” (2025), DOI `10.1016/j.scico.2025.103312`; Jason Belt et al., “Model-driven development for the seL4 microkernel using the HAMR framework” (2023), DOI `10.1016/j.sysarc.2022.102789`, including the applied unmanned-aircraft case. Candidate basis for explicit semantic preservation in technical translations. | Prefer explicit source and target semantics, machine-checkable translation, named preserved properties, and an exercised analysis, verification, or generation path over language or diagram status. | An architecture-language label, visual model, code generator, verified platform, or standard conformance by itself proves lossless same-concern continuity, whole-system validity, or downstream authority. | Grounds technical model-to-analysis and model-to-implementation cases: state the source/target meanings, translation, checked property, residual loss, bounded use, and return. |
| Jonatan Reyes, Mina Massoumi, Anil Ufuk Batmaz, and Marta Kersten-Oertel, “Shades of Uncertainty: How AI Uncertainty Visualizations Affect Trust in Alzheimer's Predictions” (2026), preprint `arXiv:2602.01264`; two bounded studies with 37 general participants and 10 experts. Evidence that uncertainty encoding and audience can change reported confidence and perceived reliability. | Record audience- and encoding-sensitive changes in confidence, perceived reliability, and recognition of limits. | A vivid or continuous display is automatically more truthful, action-ready, or settled cross-domain evidence. | Supports revisiting the comparison when a different encoding or audience changes the interpretation of uncertainty. The two studies do not establish a universal RT rule. |
| Chinh Hoang and Mohammad Rashedul Hasan, “The Abstraction Gap in Vision-Language Causal Reasoning” (2026), preprint `arXiv:2605.28779`; a CAGE benchmark report used as failure evidence for fluency-only comparison. | Separate fluent target text from faithful causal-chain preservation. | Readability establishes causal fidelity, evidence, ontology, or a settled universal theory of representation change. | Supplies a benchmarked fluency-versus-causal-chain warning for the source-comparison and report-only boundary of generated or decoded explanations. |
| Atticus Geiger et al., “Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability” (JMLR 26, 2025), together with Denis Sutter, Julian Minder, Thomas Hofmann, and Tiago Pimentel, [“The Non-Linear Representation Dilemma: Is Causal Abstraction Enough for Mechanistic Interpretability?”](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dbb98528c9870377f3f0d133aae6050b-Abstract-Conference.html) (NeurIPS 2025). The first supplies a mapping-and-intervention approach; the second supplies a counterexample to unrestricted alignment. | Adopt explicit mapping and intervention tests, bounded by assumptions about information encoding. Sutter et al. show that sufficiently powerful alignment maps can fit an algorithm even when the model cannot perform its task. Mapping accuracy therefore needs to be judged together with what the map itself computes. | An alignment score alone establishes that the model implements the proposed algorithm. | In §4.5.c, state the decoding relation and the recovery it supports for the intended use. When that use asserts a model's mechanism, reopen the claim if the fitted map supplies the computation attributed to the model. |

The domain studies support the named comparisons within their stated tasks and evidence. RT adopts their source-comparison questions and adapts the burden to the receiving use; it leaves the subject's construction, intervention, learning and reliance claims to their own methods.



### A.6.3.RT:12 - Relations

- **Builds on:** `A.6.3` and `A.6.2` for effect-free source-to-receiving construction; C.2.1 for endpoint and description identity; A.1.1 for the later-specific model-use structure; A.13 for actual-performer identification; A.15.1 for independent dated-Work admission; F.6 only for current precise assignment-bound attribution; C.2.7 and E.10.D2 when representation factors or semiotic mode are material.
- **Operative-expression construction:** A.6.3.RT.OE prepares an expression under available conventions so the next operation can be performed. Use its result in the ordinary representation move of :4.1.
- **Coordinates with:** A.6.3.CR, A.6.3.NAR, A.6.3.CSC, E.17.EFP, E.17.ID.CR, A.6.4, A.7, F.9, B.5.2.0, B.5.2, A.15, E.18, A.20, A.21, A.10, B.3, C.27, A.3.3, C.26, and C.29 at the specific boundaries named above.
- **Keeps separate:** Work and method; E.17.0 View membership; E.24.PUB publication occurrence, form, carrier, audience, and use; grounding; bridge; evidence; assurance; gate; temporal, dynamics, and transformation-flow claims.
- **Boundary:** RT contributes preservation, representation/reasoning delta, loss/recovery, use, and return. It does not let a table, diagram, notation, model display, decoded output, publication, form, or carrier substitute for an exact episteme or authorize a stronger claim.

### A.6.3.RT:12a - Boundary with quantum-like state-representation shortcuts

Use RT when the primary move is the same-concern shift from one state representation to another: state vector to typed description, fuller model to quantized record, or one notation to another. Start with the ordinary representation note. Name the alternative representation and the work it should support. Work back from that use to what the reader has to recover. Compare the results they could obtain with each account, state what the alternative omits and say when to return to the fuller one.

Add the following only when the shortcut's claim requires it:

1. source and receiving schemes and the same EntityOfConcern;
2. representation-factor, reasoning-medium, salience, topology, actionability, calibration, or interaction delta that matters;
3. decoding relation and recovery evidence;
4. for a causal claim across levels of abstraction, the mapping of states and interventions. Identify the acts and effects each model represents. For each intervention offered for use, show how the performer could choose and carry out a corresponding act with what they can tell in time. The choice must work across the detailed states that still look alike then. For each intervention covered, express the detailed model’s predicted result in the other representation. Compare it with that model’s prediction under the corresponding intervention. Check agreement or apply the stated approximation criterion. For a structural claim, trace the required connections in both models and check the direction of each inference.
5. the C.26 cue and bounded use when a quantum-like state-representation claim is current.

| Ordinary shortcut note | Question |
| --- | --- |
| Source and content | Which fuller representation or evidence set carries the distinctions? |
| Shortcut | Which cheaper, typed, quantized, symbolic, or lower-detail representation is used? |
| Loss | Which precision or expressivity is lost, and which compatibility, recovery, or evidence relation is not carried? |
| Admissible use | Which use remains admissible—for decision, explanation, triage, comparison, or action selection? |
| Return | Which dispute, stronger-use demand, evidence gap, or recovery failure sends the user back to the fuller representation? |

For a shortcut with the declared QL cue, apply C.26:12b to the receiving use. A conditional comparison or explanation under the same assumptions can retain its sufficient account. Prediction, model adoption or a comparative-performance claim needs the applicable adequacy account; reuse existing support and obtain only the missing contribution. Reuse or formal notation alone does not require a fuller record. Do not describe ordinary compression, low-bit implementation, diagramming, or representation learning as quantum-like without a claim-bearing formal cue.

### A.6.3.RT:12b - C.29 mathematical-lens use relation

When RT imports a contested or claim-bearing mathematical lens, RT still carries source/target schemes, same-EntityOfConcern construction, preservation, loss, and return. Cite the applicable C.29 output only for adequacy of that mathematical lens. C.29 neither replaces the RT account nor broadens it into bridge, evidence, or causal authority.

### A.6.3.RT:End
