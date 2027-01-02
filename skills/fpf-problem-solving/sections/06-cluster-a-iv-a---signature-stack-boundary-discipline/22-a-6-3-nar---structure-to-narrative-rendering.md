## A.6.3.NAR - Structure-to-Narrative Rendering

> **Type:** Specialization pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.6.3.NAR:1 - Problem frame

Use this pattern when selected source structure must become a readable sequential account for a declared reader or listener use. In plain language: **turn this structure into a narrative that this reader can follow without hiding what the narrative leaves behind**. Typical cases include a scientific mechanism turned into a paper section, an architecture trade-off turned into a team explanation, a conceptual graph turned into a lesson sequence, or an event graph turned into a story draft.

Start with the reader’s task. What must the reader put together? What should they still get to decide? For a new account, choose the source relations and the order that helps the reader use them. For an existing account, compare its claims and sequence with the sources. Keep what works and repair missing connections. To attribute the commission, selection, order or wording, trace the work behind each contribution (§4.3.1).

Plain starting vocabulary:

| Term | Plain meaning |
| --- | --- |
| `source material` | The episteme, publication, model, graph, architecture description or view, evidence set, situation record, event stream, proof field, or source pack from which the narrative is prepared. In an exact case, distinguish the source episteme from every form, carrier, world-side object, or additional input. |
| `selected source structures` | The relations, constraints, events, mechanisms, dependencies, conflicts, alternatives, or changes that must remain recoverable for the reader's use. |
| `source-structure selection rationale` | Why these structures, rather than other available structures, serve this reader or listener use. |
| `source temporal posture` | Whether the material concerns retrospective or reverse-engineered actuality, live unfolding, prospective planned structure, prospective fiction or canon, or a mixed case. State it only when it changes how the narrative may be read. |
| `rendering mediation mode` | Whether the narrative uses source claims directly or depends on an architecture description, view, decision, telemetry record, or another independently identified description. |
| `reader or listener use` | What the reader or listener must understand, decide, predict, reconstruct, or do after using the narrative. |
| `ordering and connective account` | The chosen event, causal, discovery, didactic, tension, traversal, or other order, plus the links that explain why one step follows another. |
| `narrative rendering` | The receiving sequential account. A page, audio file, slide, or publication carrier can express or make it available without being the account's claim-bearing identity. |
| `loss and return` | What the narrative omits, weakens, rearranges, or cannot support, and where the reader returns when that missing structure matters. |
| `narrating or rendering worker` | The person, team or system preparing the narrative. A dated Work claim follows A.13 and independent A.15.1 admission; F.6 applies only when precise assignment-bound attribution matters. Any authority claim has its own grounds. |
| `structural-information question` | How much of the selected source structure can this reader correctly extract from the narrative under the stated preparation, access and budget? Use `C.2.8` for the characteristic, `C.33` for architecture-use adequacy and the applicable domain evaluation for a local scale. |

**First useful move.** What must the reader or listener follow? Take a conclusion, choice or further step the reader should reach. Trace it back to a premise, alternative or earlier result in the source. Try leaving that connection out. What would the reader now have to guess? Begin with something they can recognise and make the evidence available before they need it. Leave connections they must discover for their own attempt (§4.3.1). Try a different order (§4.3.1). At a conclusion or choice, what can the reader work out from earlier facts? What has the telling already decided for them?

**What goes wrong if missed.** A memorable sequence substitutes for the source structure. Readers retain the story but cannot reconstruct the relations that licensed it, or they treat a connective sentence added for fluency as a source claim.

**What this buys.** Narrative ordering can make tangled structure usable while selection, sequence, loss and unsupported additions remain inspectable. Any proof, evidence or authority claim still needs its own grounds.

**Ordinary use.** Supply the account and its comparison with the source (§4). For orientation, teaching or internal discussion, this often suffices without a formal record.

**When does exact identity matter?** Ask what the recipient must be able to cite, dispute, inspect or rely on. Independent distribution, a new operation on a representation, admission of generated work or consequential use can require evidence of exactly which claims survived. Open §4.0.1 when the receiving use needs that identity and evidence. Public availability alone does not require this step.

Then recover source episteme `X`, receiving narrative episteme `Y`, and construction `n : X -> Y`, together with the additional source dependencies, scheme relation, loss, evidence, or assurance required by that receiving use.

Carrier export, generated-output admission, publication, evidence, assurance, ethics, and work authorization are separate questions; apply the corresponding pattern only when that claim is current.

### A.6.3.NAR:2 - Problem

Projects often need narrative because selected source structures are too tangled for a reader to use directly. A mechanism, architecture, model, evidence set, or event graph may need a beginning, order, tension, action, update point, or learning path before its intended reader can follow it.

Without `A.6.3.NAR`:

1. narrative is treated as a final style-polishing step;
2. narrative is treated as mere lossy summary even when sequence-making is the main representational move;
3. selected structure, ordering decisions, event models, and lost relations disappear behind fluent prose;
4. engagement is allowed to raise confidence, authority, ethical permission, or policy force without the current evidence relation, assurance result, ethical basis, or policy basis required for that stronger claim;
5. generated narrative output is trusted because it is coherent or dramatic;
6. exact identity and assurance fields are demanded before an ordinary reader-useful narrative exists, making the pattern needlessly hard to enter.


### A.6.3.NAR:3 - Forces

| Force | Tension |
| --- | --- |
| Selected source structure vs reader sequence | A reader often needs an ordered path, while the selected source structure may be a graph, mechanism, option set, architecture, or evidence field rather than a line. |
| Engagement vs truth boundary | Tension, viewpoint, protagonist, and pacing can help attention, but they do not widen truth, evidence, authority, ethical permission, or admissible downstream use. |
| Compression vs recoverability | A sequence can make it easy to follow one path but hide another option or suggest that a predecessor was indispensable. Which alternatives and dependencies must readers still be able to recover? |
| Event comprehension vs non-event structure | Some selected source structures involve events and actions; others involve dependencies, constraints, alternatives, or architectures. The pattern must support both without forcing a fiction model. |
| Domain richness vs a usable common method | Narrative domains use different ordering, viewpoint and evaluation conventions. Use the relevant domain distinctions while keeping the source-to-sequence comparison explicit. |

### A.6.3.NAR:4 - Solution

Build the account from the reader’s question. To assess or repair an existing account, follow the same questions with the text and its sources side by side. Keep what works. Use the answers as a short narrative note only where readers need them to use the account or avoid a likely misreading.

| What to decide | How to develop or check the account |
| --- | --- |
| Reader or listener and use | What should they understand, reconstruct, predict, discuss or do? |
| Source material and selected structures | Which source relations will readers need, and why? Trace a conclusion to its grounds or a sequence to the order the source gives or requires. Try reversing two passages. For work, trace what each operation needs from the others and when. Reversing the telling may be possible even if reversing the work is not. Give the time perspective or mediation when it affects order or reliance. |
| Ordering and connections | Will you follow events, causes, discovery, learning, tension, a traversal or another order (§4.3)? Which links come from the source? Which ones will you add to explain it? |
| Telling | Write from the problem through the selected structure to the conclusion. Track the reasoning (C.39:4.3.5), signal changes where needed (§4.3.1) and apply F.19 to technical prose. |
| Preservation and loss | Compare with the source. What can readers still recover? What did you foreground, rearrange, defer, omit or weaken? Which additions lack support? |
| Use and return | What can readers do on those grounds? Where should they return for an omitted relation or a changed question? Identify the method for any stronger claim. Apply F.19:4 in full to a proposed exclusion. |

#### A.6.3.NAR:4.0.1 - Exact construction branch

Open this branch when the identified receiving use depends on exact claim identity and preservation, under §1. Citation, distribution or generated status is a cue to examine that need, not a requirement by itself. Apply E.24.PUB separately when a publication occurrence, form, carrier, audience or bounded publication use matters.

Then establish the A.6.3 construction `n : X -> Y`:

1. identify source episteme `X` and receiving narrative episteme `Y` independently under C.2.1 by claim content, EntityOfConcern, and effective interpretation rules (`ReferenceScheme`);
2. require the same EntityOfConcern; a narrative about another concern requires A.6.4;
3. state how claims in `X` and any named additional source epistemes construct the sequential claim content of `Y`;
4. state the endpoint scheme relation, ordering rule, preserved and foregrounded content, admitted loss, prohibited strengthening, applicability, and return; and
5. cite every correspondence relation on which the construction depends and test it under its direct predicate.

Recover `X` as the source episteme whose claim content and EntityOfConcern supply the narrative source, and recover `Y` as the receiving narrative episteme. Treat input models and publications according to their source claims and keep forms and carriers in their direct roles. If the receiving item lacks recoverable claim content, an EntityOfConcern, or an effective reference scheme, keep it as candidate prose or a carrier and stop before asserting exact NAR.

When the exact branch is needed, use this fuller local record if the receiving use needs this form; otherwise retain the required construction information in the account already being used:

```text
StructureToNarrativeRenderingCase:
  sourceEpistemeRef: X
  receivingNarrativeEpistemeRef: Y
  viewingConstructionRefOrStatement: n : X -> Y
  additionalSourceEpistemeRefs?:
  exactCorrespondenceRelationRefs?:
  selectedSourceStructureRefs:
  sourceStructureSelectionRationale:
  sourceTemporalPosture?:
  renderingMediationMode?: direct-source-claims | architecture-mediated | mixed
  architectureMediationEpistemeRef?:
  sourceStructureDefinitionClaimEpistemeRefs?:
  sourceStructureConstraintClaimEpistemeRefs?:
  narrativeConstructionWorkRef?:
  narratingOrRenderingSystemRef?: U.EntityRef resolving to an admitted U.System
  narratingOrRenderingSystemRoleKindRef?: U.KindRef resolving to one local system-role kind
  narratingOrRenderingSystemRoleAssignmentRef?: U.RelationRef constrained to U.SystemRoleAssignment
  // For several commissioned contributions, group the relevant Work, performers and any relied-on assignments for each.
  readerOrListenerSystemRefs[]?: U.EntityRef values resolving to admitted systems
  readerOrListenerSystemRoleKindRefs[]?: U.KindRef values resolving to local system-role kinds
  readerOrListenerSystemRoleAssignmentRefs[]?: U.RelationRef values constrained to U.SystemRoleAssignment
  readerInterestOrUseHypothesis?:
  intendedReaderOrListenerUse:
  orderingRationaleOrTraversalRule:
  preservedStructure: // which source relations the reader can recover, and how the account conveys them
  foregroundedStructure: // which relations the ordering or emphasis makes conspicuous
  coarsenedOrLostStructure: // which alternatives or distinctions the account groups or omits and what that prevents the reader from inferring
  unsupportedStrengtheningBlocked:
  epiplexityOrStructuralInformationRef?:
  recoverabilityClassOrSourceBasisReturnCondition:
  eventModelSupport?:
  engagementOrMotivationClaim?:
  admissibleUse:
  nonAdmissibleDownstreamUse?:
  strongerClaimQuestionsAndActions[]?:
```

`selectedSourceStructureRefs` identifies the selected structures. A PatternID mentioned in `sourceStructureSelectionRationale` or surrounding prose only locates the content used to recognize or test them; it is not another structure reference. Include `sourceStructureDefinitionClaimEpistemeRefs` or `sourceStructureConstraintClaimEpistemeRefs` only when the identity of one or more definition or constraint claims changes reconstruction, comparison, dispute, or reliance. Both lists may be present and each resolves only to claim-bearing C.2.1 epistemes of the named kind.

Resolve `X` and `Y` to their C.2.1 identities. This record describes the construction alone. For production history, use the Work and performer entries for each contribution (§4.3.1). Identify joint Work where the history supports it. For each claimed Work recover its performers’ A.13 grounds, admit the occurrence under A.15.1 and use F.6 for any attribution tied to an assignment.

Include `readerInterestOrUseHypothesis` only when an assumption about the reader affects selection or ordering; retain it as a hypothesis. Include each optional System, system-role-kind, or assignment reference only when its referent and direct claim obtain independently.

Connect source epistemes, parameters, methods, tools, and `Y` through direct relations or A.6.1 bindings. If the Work first constitutes `Y` and that inception claim matters, use A.15.PROD to test that separate local claim.

`epiplexityOrStructuralInformationRef?` refers to a qualified `C.2.8` comparison or estimate when the narrative use depends on structural amount. Identify the receiving narrative episteme, its expression, the observer and relevant preparation, access and budget. A formal epiplexity or other mathematical estimate uses the `C.29` model-to-characteristic correspondence; a domain estimate retains its scale and evaluation conditions. The field remains optional for the ordinary narrative and note.

`nonAdmissibleDownstreamUse?`, also named `groundedNonAdmissibleDownstreamUse?`, is one optional explanatory field governed by F.19:4's plausible-reader test.

Publication remains separate. E.24.PUB identifies any occurrence that makes selected episteme `Y` available to an audience and bounded use through one independently identified expression and the state or realization of its independently identified carrier. Any selected reusable publication form constrains that expression separately. C.2.1 identifies `Y`, A.6.3 governs the construction `n`, and E.17.0 independently decides whether `Y` has `U.View` membership.

Use this optional unfolding block when an independently identified selected structure must be carried into a reader-facing sequence with explicit loss and return:

```text
NarrativeUnfoldingStructureBlock:
  sourceEpistemeRef: X
  structureBeingRenderedRef:
  unfoldingStructureBeingRenderedRef?:
  narrativeOrderingStructureRef:
  readerActSequenceHypothesis?:
  receivingNarrativeEpistemeRef: Y
  preservedStructure: // which dependencies or options the reader can reconstruct from the telling and on what grounds
  lostOrCoarsenedStructure: // which branches, constraints or other distinctions the reader must return to the source to check
  narrativeStructureUseReturnCondition: return to source episteme X, then through its designation relations to the selected source structure when an omitted branch or exact order matters; apply the relevant pattern for any stronger claim
  blockedOverread?: optional explanatory guard under F.19:4's plausible-reader test
```

`structureBeingRenderedRef`, `narrativeOrderingStructureRef`, and any receiving narrative episteme occupy different positions. Use `unfoldingStructureBeingRenderedRef` only when the source structure is itself a constraint-governed unfolding structure. Apply A.22.CGUS identity and membership tests to the source or narrative-ordering structure whose CGUS membership is claimed. The block records references to those structures; ordinary NAR does not require such a qualification. `returnCondition` names the same value as `narrativeStructureUseReturnCondition`, not a second return rule.

#### A.6.3.NAR:4.1 - Ordinary and reliance-facing cases

An internal explanation, teaching example, orientation narrative, or early team account normally closes with the narrative and its source comparison. A compact note is useful when it makes their relation inspectable.

Move progressively. Add temporal posture, event-model support, mediation, viewpoint, engagement, or worker history only when each distinction changes the use or blocks a likely error. Open the exact construction branch only at its declared trigger. A reliance-facing case then carries forward the ordinary narrative and its source comparison, adding only the exact account required by the receiving use.

#### A.6.3.NAR:4.2 - Exact same-EntityOfConcern and correspondence-mediated profiles

This subsection applies only after the exact branch is open. Exact NAR is same-EntityOfConcern: `X` and `Y` designate the same concern even when their effective reference schemes differ. Similar content or a declared correspondence does not relax this rule. If the receiving narrative concerns another entity, use A.6.4 and state the retargeting relation there.

Use the **direct-source-claims** profile when `n` constructs `Y` from claims in `X` and fixed configuration. A situation, event stream, domain model, proof-dependency field, evidence set, fictional canon, or source pack can contribute only through claims in `X` or through named additional source epistemes and relation occurrences. The raw object, graph, set, or pack is not the source endpoint.

Use the **correspondence-mediated** profile when `n` depends on relations among `X`, additional source epistemes or their designated structures. Recover each needed relation under its defining predicate and identify the source assertion used by the construction. That assertion may remain within a broader source episteme; a separate relation-description episteme is needed only when the use depends on it. C.34 applies only when its correspondence test fits the architecture use.

##### A.6.3.NAR:4.2.1 - Direct and architecture-mediated routes

In the direct route, the source episteme states or designates the source situation, event structure, proof dependencies, canon claims, or source-pack claims that `n` orders. Viewpoint discipline may help, but `X`, `Y`, and `n` remain the central objects.

In the architecture-mediated route, one architecture-description, architecture-view, decision, candidate-structure, or telemetry episteme participates as `X` or as a named additional source episteme. Independently recover any selected A.22 structures, world-side holons, decisions, relations, or telemetry occurrences that its claims designate. The return chain is `Y` to source episteme(s), then through their designation relations to structures or occurrences when those are current.

Keep every selection, coarsening, abstraction, omission, ordering, and correspondence explicit by using the applicable `C.32.*`, C.33, C.34, architecture-description, or decision test. NAR defines only `n`'s source-to-narrative construction, preservation, loss, and return boundary.

In either route, identify temporal posture when it affects interpretation. A historical reconstruction, live commentary, prospective project narrative and fictional continuation have different source claims, uncertainty and ordering conditions. A dated narrative-construction Work claim remains separately governed by A.13 and A.15.1, with F.6 only for precise assignment-bound attribution.

**When a change of subject sounds like a change of date**, ask whose activity each clause follows. You can describe a creator in operation and a product in the making at the very same instant (A.1.STM). Mark the new subject where carrying on with the old one would change the inference. A time expression can locate both activities yet leave that shift invisible. On returning, restore the premise that the reader needs from the earlier account (C.39:4.3.5).

#### A.6.3.NAR:4.3 - Ordering rationale

The ordering rationale is the structure-to-sequence rule.

Common ordering rationales:

| Ordering rationale | Use when |
| --- | --- |
| Event order | The selected source structure is a sequence of happenings or state changes. For planning, distinguish required order, possible overlap and open choices (§4.3.1). |
| Causal order | The selected source claims describe causal links whose order matters to understanding a mechanism, dependency, intervention, or consequence. |
| Discovery order | The narrative teaches how a claim, design, or explanation was found. |
| Didactic order | The source material is reordered so a learner can build prerequisites and reconstruct the selected source structures later. |
| Tension order | The narrative preserves conflicts, trade-offs, obstacles, failed attempts, or unresolved alternatives. |
| Traversal rule | The source material presents a graph, architecture, relation set, or option field and the narrative follows a declared path through it. |

If the source material only changes carrier form, file format, export layout, OCR extraction, or byte order, this pattern is not open. Carrier serialization alone is not narrative rendering.

##### A.6.3.NAR:4.3.1 - Show where the reader needs to change what they follow

If you are devising a method, [check what you carried over from an earlier step](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning). When examining an existing argument, [locate the change in what you are following](../09-part-c---kernel-extension-specifications/108-c-39-sc---track-structural-coordinates-in-reasoning.md#c39sc42---locate-the-change). Before you choose the order of presentation, [make the turn recoverable in the form you will use](21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr44---make-the-turn-recoverable-in-the-chosen-form). What might the reader carry over that no longer applies? Mark the shift before the first affected operation or inference and show where the new reading ends. Look back for an earlier step that could erase a needed distinction. Show what to keep there. On changing branches, check which assumptions to restore. A new relation between the same participants may need new evidence. For another telling, record or image, [compare what each lets you reconstruct](20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe431---express-and-reconstruct-a-line-of-reasoning). A cue can draw attention to a fact. A missing observation calls for a source.

**Which earlier result do I need here? What connects it to this question? Where else will I need it?** Ask this even in a note to yourself. Even within a sentence, mark a change of question a reader might miss. When a sentence supplies a useful fact and invites you to follow another relation, keep the fact and try omitting just the turn. Where would you miss it? If two relations connect the same passages, test the need for each separately. Restoring one can still leave the other implicit.

**Work back from the choice, conclusion or method you want the reader to recover.** Try connecting the same statements differently. Could the result refer to another part, another date or another alternative? Would you arrive at a different conclusion or reach the same conclusion by a different route? If the route matters, show which operation makes the difference. Look for what settles that difference. It may be the identity of an object across two accounts, a correspondence between different objects, a rule for combining effects or a fact still to be obtained. If the work permits several alternatives, show who can choose among them.

**Follow the connection in use.** If this result changed, which other answers could change? At each use, what follows here and how can the reader tell? A shared premise can settle one question and leave another waiting for a second premise. For several open questions use C.39.QR:4.6.

**Who chose the route?** What had each participant seen before writing, generating or reading this account? Who set the rule for selecting and ordering the material, who applied it and who used the result? Could someone else have made the choice and left the same words? Look where the histories differ (A.15:4).

| What the reader has to do | What to make recoverable at the transition |
| --- | --- |
| Move from a whole to a part and back | Which part contributes what, how the contributions interact and what justifies the claim about the whole. Following an effect to a neighbour may take you outside that whole. |
| Compare two models | Which question they share, how to read the answers in the same terms and what each specifies. For refinement, show a way to satisfy the revised model and why every way of satisfying it preserves the earlier assertions. For strict refinement, identify an answer the earlier model allowed and the revision excludes (B.5.MR:4.2). |
| Use a case to illustrate a general account | Signal the turn into the example. Show what plays each relevant role, what the application needs from this case and what to establish afresh in another (E.7:4.1). |
| Extend a conclusion to the requested range | What the question covers, which cases or contributions the argument reaches and what justifies the extension. A new case can be within the method's scope while still missing from the investigation. |
| Follow an unfolding structure | Which continuations are available, what makes each possible, who can choose and what they will know in time. If you show the reader information from several participants, can the one who acts make that choice without seeing what only the others know? Use A.22.CGUS:4.1 to distinguish one course of events from the choices open before it occurred. |
| Change from finding a cause to supporting a claim or choosing a means | A cause helps explain how something happened. Evidence bears on what to believe. A purpose helps compare possible ways to achieve it. For “why?”, make clear which of these questions the next passage answers. |

**What order does the work impose?** When you read “first” or “then”, try reversing the operations. What would prevent that? An order agreed by the participants can apply even when neither operation needs a result from the other (B.1.5:4.2). Check what the agreement covers. If you are reporting what happened, distinguish the order on that occasion from any restriction on doing the work another way.

When one operation needs a result from another, locate the dependency within each operation. When does the result become available to the recipient? If it arrives late, which parts of the work can still begin? Which have to wait, and at what point? Trace each use separately when several activities need the result. Could the result reach the recipient while the operation that produces it is still under way? Tell the reader what has to be available by which point. When work recurs, distinguish successive occurrences.

Name the points you are comparing (C.29.PO:4.1–4.2). Distinguish the order of starts, the order of finishes and a requirement to finish one operation before another starts. A permitted overlap of positive duration rules out both requirements to finish one operation before starting the other. A physically possible or observed overlap alone leaves the terms open. To offer either successive arrangement, show that the work can finish in that arrangement too (§5.7).

Show how to finish under the arrangements you offer. One argument can cover many schedules. Bound simultaneous demand on each resource and show that each required result reaches its user in time and remains available and valid at every dependent step. Check that the same allocation satisfies all those bounds. To offer overlap, compare what the operations need together with what is available throughout the proposed overlap. Look for a resource either operation might occupy exclusively (B.1.5:4.2, A.22.CGUS:4.1.1).

**Choose the signal from the possible misreading.** Decide whether the reader needs to recognise an ordering of the account, a restriction on the work or a reference back to the same subject. For a turn the reader should follow, put the cue at the first affected choice, including in an extract that circulates alone. If the words already convey the relation, keep them. For a turn the reader should discover, trace what in the extract could suggest it and how to check it (§4.3.1, “What has the order already told me?”). In an exercise, keep that evidence available and [let the reader try first](../../dpfs/nstd/18-nstd-3---repair-missing-or-unsupported-narrative-connections.md#nstd34---solution). If readers must repeatedly reconstruct several connections, let them see the diagram or table while reading. Show how to match its entries to the text (A.6.3.RT.OE:4.3, §5.7).

**Which order did you observe?** Which orders does the agreement allow? Which can participants carry out? Check that results used together apply to the same matter and remain valid at the point of use. When a decision needs several contributions, show how the decision maker can obtain and use them together in time.

**Can the reader revise the order?** If a restriction can change separately, keep its grounds even when it follows from the others. Listing all the old possibilities can still hide a reason.

Try an order newly in question. Identify every independent ground for excluding it and ask which still applies. With a finite set of distinct milestones constrained only by strict precedence, draw an arrow for each required precedence and retain the grounds for it. After a withdrawal remove an arrow only if all its direct grounds are gone. A remaining directed path still forces its order. A cycle leaves no complete order. In an acyclic diagram, if there is no path from one milestone to another, putting the second before the first cannot create a cycle. To construct that order, add a temporary arrow from the second milestone to the first if needed. Repeatedly choose a milestone with no remaining predecessor, append it to the order and remove it from the diagram. While milestones remain, one must be available, since otherwise following predecessors would repeat a milestone. This constructs an order witnessing the freedom left by the agreement (§5.7).

When requirements interact, rederive what follows from the ones still in force. For several possible withdrawals use C.29.1 §4.4.2. Check physical feasibility separately.

**What has the order already told me?** Stop where you would have to decide what to examine. Cover the conclusion. When the account puts two facts side by side, could you have picked that pair with what you knew then? Keep that knowledge fixed and vary what happened later. If the opening changes with the outcome, it can explain a known result. To show how to find it, recover what prompted the comparison, how to choose its terms and what to do if the comparison comes out differently.

**Test the telling.** Vary the order while preserving what each participant could know. At each choice, trace who can still offer or select each alternative to what the telling has disclosed. Keep the order and change a relation, or several together if they interact. At the point of disclosure, rederive the conclusions from the grounds that remain. Show where the account lets the reader do so (§4.3.1). To establish independent discovery, look first for an attempt with ordinary access to the facts. What had reached the participant before the choice? Had the selection or ordering already pointed out the connection? Observe a new attempt if it could resolve a remaining question. If that selection is essential to finish in time, keep it for the work and assess the choice it leaves open (C.44:4.6).

#### A.6.3.NAR:4.4 - Event model, viewpoint, and agency

What can the reader infer about what comes next? Stop before a consequential change. From what the account establishes about participants, goals, conditions and effects of actions, derive the possible continuations. Group them by consequences for the reader’s question, keeping distinctions that later evidence could make relevant. Reveal the next observation. Which expectations must change? Which earlier grounds survive? A surprise can call for a new account of the event, a correction to one assumption or simply recognition of a previously open possibility. Compare what each explanation would lead you to expect with the evidence. Where the difference matters and the evidence leaves it open, show what observation might settle it or state the limit (§5.1).

Repeat from the position of each participant whose decision matters. Withhold anything they could not yet know. Does the proposed explanation of the decision still work? To change viewpoint, identify what the reader gains, what becomes hidden and whether a later disclosure justifies a return to the earlier decision (§§4.3.1, 5.6). Use the vocabulary of the narrative practice for narrator, viewpoint and focalization. Derive the changed consequences from the account with the reader’s assumed preparation. Compare them with what the source warrants. For actual comprehension, look first at the reader’s work. If needed, ask what changed and have the reader infer a consequence. Compare the answers with the source. Confidence and recall of a stated fact leave the inference open.

#### A.6.3.NAR:4.5 - Engagement, ethics, and assurance boundary

Engagement is a use claim. When engagement or motivation matters, state the intended effect, the source structure that may not be distorted for that effect, the affected reader or decision context, and the return condition. Use F.19:4's plausible-reader test for any optional explanatory guard.

Use `D.1` for ethical value-frame entry, `D.2` through `D.4` for affected parties, conflicting claims and decision use, `D.5` for bias, effects on affected parties, or ethical assurance, `A.10` for evidence, and `B.3` for assurance. Apply only the patterns needed by the current claim.

#### A.6.3.NAR:4.6 - Reopen, lower, and return rule

An ordinary narrative remains fit while its source material, selected structures, reader use, ordering/connective account, loss statement, and return still match the actual use. An exact case additionally depends on the current identities of `X` and `Y`, the construction `n`, its source relations, and every qualification used by the receiving claim. Repair the smallest affected account and its dependent claims.

| Trigger | Required move |
| --- | --- |
| Source material or selected structures change | Compare the narrative with the changed source. Retain it when the change leaves its selected structures, claims and supported use unchanged; otherwise repair the affected ordering, preservation, loss, unsupported additions or return, and restrict only uses no longer supported. |
| An exact discriminator of `X`, `Y`, an additional source episteme, or a depended-on relation changes | Reidentify only the changed object; restate the affected part of `n`, preservation, loss, and return. Use C.33 only for architecture-relevant captured/lost structure and G.2 only for its SoTA harvesting/synthesis claims. |
| Intended reader or listener use becomes stronger, broader, or more reliance-facing | Reassess the narrative for the changed use and retain any already supported use. Open the exact branch only if the changed receiver now makes claim identity material, and add only the identity, source-chain, evidence, assurance, ethics, publication, or policy account that receiver requires; otherwise revise the ordinary account only as needed. |
| Ordering rationale or connective account changes | Reopen the ordering and visible-loss account. Use RT as well when the receiving operation still depends on changing the representation language or reasoning medium after the ordering is settled; use CSC when a narrower-use coarsened episteme is primary. |
| Source material is missing, stale, or unreachable, or a stronger claim still lacks its claim-specific result | Identify and restrict the uses that depend on the missing, stale or unreachable source or absent claim-specific result. Restore source access or obtain the needed result when the receiving task requires it; preserve already supported uses. Use G.11 when currentness or freshness is the live defect. |
| Generated output, source-pack plan, schema, or admission result changes | Use C.35 for admission of an affected generated result to architecture use and G.2 for its SoTA harvesting/synthesis claims; reopen NAR only for the affected source-to-narrative relation, loss, and return. |
| Domain narrative vocabulary or relevant narrative, NLG, or cognitive SoTA changes a relied-on field | Refresh that domain basis and replay the affected use; do not enlarge Core vocabulary merely to mirror the domain source. |
| Downstream use requires evidence, assurance, ethics, publication, policy, decision, or work authority that NAR does not supply | Keep NAR as the narrative construction account and state the stronger claim under `A.10`, `B.3`, `D.1`–`D.5`, `E.24.PUB`, or the pattern that defines the needed decision or Work relation. |
| A correspondence or preservation claim weakens | Use C.34 for the correspondence that remains only when the receiving architecture use is within its scope, and C.33 for captured/lost architecture-relevant structures. Revisit a depended-on `C.2.8` structural comparison and its domain evaluation when the weakened claim changes what counts as correct recovery. Lower uses that required stronger sameness. |
| Observer preparation, access, assistance or budget changes for a relied-on structural-amount claim | Reopen that `C.2.8` comparison under the changed conditions. Revise the narrative when the changed recovery no longer supports its stated reader use. |

### A.6.3.NAR:5 - Archetypal Grounding

These examples show how to choose an order for a particular reader. Follow what each source establishes, how the sequence lets the reader use it, and which further questions would take the reader back to that source.

#### A.6.3.NAR:5.1 - Scientific mechanism narrative

A chemistry paper has calculations, candidate mechanisms, failed synthesis attempts and unresolved tension between theory and experiment. If the sources establish the discovery history, an internal explanation can follow it: failed attempts, structural clue, revised mechanism, new experiment, remaining uncertainty. Its note identifies the preserved claims and deferred calculations; any connective added to explain the sequence is distinguished from a source assertion. A mechanism-proof question returns to the calculations and experiment record.

Suppose two candidate mechanisms gave the same prediction under a shared assumption and the measurement falls outside that prediction. Which mechanism failed? The discrepancy alone cannot choose between them. Before naming a replacement, recover what supported the assumption and check how the measurement was made. Where do the proposed mechanisms differ? Trace that difference to a possible observation. Try changing an input or a condition that could expose it. If both accounts still give the same observable consequences, leave the choice open (§4.4). If the records establish only the finished comparison, present this order as a way of examining the question. Establishing what prompted the scientists to try it requires evidence from before their choice (§4.3.1).

When a receiving use needs exact preservation of this account, identify source episteme `ChemistryMechanism-X` and narrative episteme `ChemistryDiscovery-Y` about the same reaction case. `DiscoveryNarrativization : X -> Y` states the selection, scheme relation, discovery order, preserved and lost claims, any grounded proof-use exclusion, and source return. The calculation files express source content; the paper form and carrier express the narrative. Their file labels alone identify neither episteme.

#### A.6.3.NAR:5.2 - Architecture trade-off narrative

An architecture team needs to explain a candidate selection. It can order the account by the binding constraint, compared alternatives, decision and remaining trade-off. Preserve the decision's stated basis rather than inventing the sequence by which the team discovered it.

**Source account for this example.** For project system S, data must be processed at Plant P. Under workload W, C1 processes the data at P with a measured median latency of 40 ms. C2 processes it at regional site R outside P with a measured median latency of 30 ms under that same workload. Decision D selects C1 because processing at P is mandatory. Implementation requires authority beyond decision D.

**Explanation for a colleague asking why C1 was selected.** Decision D selects C1 because it processes S’s data at Plant P as required. C2 processes them at regional site R outside P. Under the same workload W, C2’s measured median latency was 30 ms against C1’s 40 ms. That 10 ms advantage could not meet the placement requirement. Can we start implementation? D alone gives no authority to do so.

**What the order explains.** Leading with the rule explains why C2 lost. The last question changes the subject from selection to authority. How the team discovered the constraint and whether it implemented C1 require further evidence.

When the receiver needs exact claim identity, `ArchitectureTradeoff-X` and `ArchitectureRationale-Y` concern the same project system, and `ArchitectureRationaleNarrativization : X -> Y` states the construction and return. Independently identified A.22 candidate structures are designated by the source claims. The posture is prospective during choice and retrospective when recounting the decision; publication, decision, synthesis and performed Work remain separate.

##### A.6.3.NAR:5.2.1 - Architecture narrative repair after source change

**Which alternative deserves another look?** In my notes on D I can start from C2 and explain its rejection. When I receive a notice that the placement rule has changed, I have to follow the link in reverse. I can prepare for that by recording, under the rule I will consult, which alternatives it excluded and why. I look up the changed clause. Which other objections to those alternatives still hold? Which checks stopped at the first objection (C.39.MC:4.4.1)?

Suppose the display puts the new rule beside C2. I can now reassess C2 even if I would have missed the connection. Did I arrange that reminder earlier, did a service match the notice to the decision, or did I just happen to have C2 open? Look for the instruction, the service’s selection or my own earlier query and find out what prompted it. Opening C2 on other business would leave recognition of the connection unproved.

**Revising the comparison.** Keep the old rule and measurements for D. Suppose C2 has a new measurement. If today’s rule still excludes R, a faster result there cannot settle the choice in C2’s favour. If it permits R, C2 meets that condition. Compare current measurements under a common workload and check the other criteria. Either way both candidates can stay in the account. Report a new selection only on evidence of a decision. Check the current mandate separately before implementing it.

Use C.33 to identify which relation the new narrative captures and what its representation leaves out. An earlier measurement can remain relevant to the history of D even when it no longer supports a comparison under the current workload. Use C.34 where a correspondence matters across the two accounts. Update the affected claims and links to their sources. In an exact case, reidentify only source epistemes whose C.2.1 identity changed and restate the affected construction `n` under A.6.3.

#### A.6.3.NAR:5.2.2 - Live unfolding event narrative

A commentator narrates a football match while it unfolds. The ordinary narrative selects score state, possession changes, tactical shape, player roles and positions, momentum, and uncertainty, then uses event and tension order for live orientation. Here *player roles* is ordinary football language for tactical contribution and behaviour—such as pressing, covering, marking, playmaking, or providing width—not an asserted FPF system-role kind or assignment. The narrative does not turn provisional interpretation into settled event evidence.

Later analysis, statistics, rule disputes, injuries or official-result use returns to the event record and official sources. When replay or dispute depends on exact claim identity, identify event-record episteme `MatchState-X`, commentary episteme `LiveNarrative-Y` and their construction `LiveNarrativization`. The match is the concern, source claims describe its events, and audio expresses the narrative through its form and carrier.

#### A.6.3.NAR:5.3 - FPF seminar-route boundary

A seminar team starts with decision D from §5.2 and adds a method description and records of actual work. Which system does D concern? Which candidate did it select and why? Learners can compare the two sites under the rule. Now ask, “Which candidate, if any, went into service?” Have learners report what the records establish and what remains open. D alone leaves that open. An installation record may do so too.

To find out whether learners make the distinction themselves, give them the records and ask about service before pointing them to D. Note what they consult and why. The seminar plan can identify prerequisites, choices and sources. The plan alone leaves the learners’ use open. The questions learners leave open may call for further practice or a change to the framework.

A separate E.24.PUB occurrence may make a selected narrative episteme available through a teaching form and carrier; publication neither constitutes the narrative episteme nor establishes the NAR construction.

#### A.6.3.NAR:5.4 - Franchise-continuation storycraft boundary

A storycraft team develops a proposed continuation using canon constraints, premise, theme, character agency, causal plot structure, viewpoint and stakes. The new events come from that story construction. NAR then orders the proposed events and relevant canon claims into a readable account, making selection, foregrounding, loss and source return explicit.

For an exact same-entity continuity account, identify the source episteme describing the proposed continuation and any additional canon-source epistemes, then identify `ContinuationNarrative-Y` about that same continuation. The construction states how its assertions follow from those sources. Canon alone does not supply newly invented events. Canon classification, story generation, rights, publication and narrative-quality evaluation remain separately governed. G.2 applies to SoTA source-pack synthesis and C.35 to generated results intended to inform architecturing, only when those uses are current.

#### A.6.3.NAR:5.5 - Homotopy-theory explanation boundary

A lecturer wants students to move a loop from one base point to another in the same path component. Give them a loop at x and the new base point y in that component. If they must devise the connection, let them try before asking how to reach x and get back. To explain the construction, point out that the given loop starts and ends at x. A journey from y that uses this loop still needs a way there and back. The shared path component ensures that a path from y to x exists. For the general construction take any such path p. To draw a specific loop, supply a path or show how to find one in the space given. Follow p, traverse the loop and return along p in reverse. They can now locate the beginning and end of the new loop at y. This order gives them a reason for introducing a connecting path before the formal statement about changing base points. One such path suffices to construct an isomorphism between the fundamental groups. When students calculate the image of a particular loop class, specify which path defines the isomorphism. Ask them to carry out the construction if their performance is the question.

When a mathematical use needs exact preservation, identify `HomotopySource-X` and `HomotopyNarrative-Y` about the same mathematical EntityOfConcern and state the construction, ordering and loss. Mathematical-lens, proof, source-use, publication and teaching-evaluation claims retain their applicable tests.

#### A.6.3.NAR:5.6 - Automated event-graph narrative

An editor receives a scene generated by a language model based on an event graph, participant goals, constraints and a domain schema. At this point the scene is a candidate for review. Compare its sequence with the source claims. Identify preserved constraints, omissions and invented links.

Suppose the scene opens with the outcome. Who chose to open with the outcome? The editor might have supplied that order. Inspect the input and what the service did with it. If the service applied a supplied ordering rule, replacing its prose generator can preserve that rule. If it selected the route too, find out how the replacement will select one. To establish use, check what the editor took from the draft into the delivered scene.

If the result may inform architecturing, use C.35 to establish which use it supports next. If exact identity matters, identify `EventPlan-X` and `StoryScene-Y` independently. State `EventNarrativization : EventPlan-X -> StoryScene-Y`, additional sources, loss, prohibited strengthening and return. The graph and schema are distinct from `X`. Generation Work, evidence, assurance and publication need their own grounds.

#### A.6.3.NAR:5.7 - Does the order of telling bind the people doing the work?

An analyst checks survey estimates against the data. A custodian checks permission to release those data. Compare two accounts of the same prerequisite for publishing estimates with data.

> Before publication with the data, obtain both approvals. Have the analyst check the estimates. Then have the custodian check permission.

A reader can take “then” to mean the custodian has to wait. Suppose the publication agreement leaves the order open. The report identifies the data for both checks. Each reviewer has access from the outset and neither needs a result from the other. Both have enough time for either order. To decide about overlap, find what each needs while working. Suppose both reviewers are available together and can use separate authorized copies with all other means available. Now the account can offer all three choices.

> Before publication with the data, obtain both approvals. The analyst checks the estimates and the custodian checks permission. The checks can overlap or run in either order. We explain the estimate check first.

Change just the access arrangement. Suppose one terminal must be occupied throughout either check and admits only one user at a time. Either order still works. Now write “Use the terminal for one check at a time, in either order.” The precedence question and the joint use of a resource call for different operations.

Return to separate access. This time the report omits the file list. Only the analyst can identify the files used. The analyst can send the list before checking the arithmetic. Which part of the permission check has to wait? If the check begins by opening the listed files, write “The custodian needs the list to start checking permissions. The checks can overlap if the list reaches the custodian while the analyst still has arithmetic to check and the custodian can act then.”

Suppose instead that the custodian can already check the terms of the survey agreement. The list first matters when the custodian matches the files to the agreement. Now write “The custodian can check the agreement right away. To approve release, the custodian also needs to confirm that the agreement covers every file on the analyst’s list.” Requiring the list at the start would exclude work the custodian could do while the analyst prepares it.

Now change the data for one estimate. Which calculations used the changed values? Which approvals cover the corrected release? The first question concerns dependence, the second the scope of an approval. Trace each calculation to the version of its inputs and each approval to the combination of report and data it covers. If each reviewer knows only their own decision, how can the publisher get both in time and match them to that combination?

Have each send the publisher a decision bearing the identifiers of both the report revision and the data it covers. For each approval of an earlier combination, check whether it also covers the revised report and data. Obtain any missing approval before publishing. This can work when both decisions can be delivered and checked in time (§4.3.1).

**Can we change the order after a clause is withdrawn?** Set aside the original publication agreement. Compare two new agreements governing three distinct milestones. Both require the analyst’s approval before the custodian’s and the custodian’s before publication. Only the second has an additional clause requiring the analyst’s approval before publication. Treat the listed clauses as the only restrictions on order. The sole order under either is analyst, custodian, publication. Now withdraw just the rule that the analyst must approve before the custodian. Would the agreement now permit publication to follow the custodian’s approval while the analyst is still working? Under the first, yes. Under the second, the separate clause still applies. The first diagram loses the only path from the analyst’s approval to publication. The second retains a direct arrow. Keep both reasons for an order even when they give the same schedule today (§4.3.1).

### A.6.3.NAR:6 - Bias-Annotation

| Bias | How NAR counters it |
| --- | --- |
| Story-substitution bias | Requires selected source structure, visible loss, bounded use, and source return before the narrative is relied on. |
| Formality-first bias | Produces a useful narrative and source comparison without opening an exact identity record that the receiving use does not need. |
| Engagement-authority bias | Treats engagement as a bounded use claim; evidence, assurance, ethics, and policy force remain with the patterns that define those claims. |
| Sequence-naturalization bias | Makes the ordering and connective account explicit instead of letting a fluent order look inevitable or source-given. |
| Carrier-serialization bias | Keeps file export, stream order, OCR, and layout changes outside NAR unless selected source structure is ordered into a narrative path. |
| Generated-fluency bias | Keeps generated output as candidate material until source comparison and any independently required admission pass. |
| Narratology-import bias | Keeps narratology and storycraft detail in domain practice instead of creating automatic FPF Core kinds. |

### A.6.3.NAR:7 - Conformance and counterexample replay

| Check | Pass condition |
| --- | --- |
| `CC-NAR-1` | An ordinary user can produce a readable narrative before supplying exact endpoint identities or assurance fields. |
| `CC-NAR-2` | Reader/listener use, source material, selected structures, and the reason for selecting them are clear. |
| `CC-NAR-3` | Trace each needed relation to the source or identify the link added in the telling. From what readers have at each turn, show how to recover the distinctions below (§4.3.1). For planning, the reader can tell what orders or overlaps are possible and what remains open. A reader asked to revise an ordering can recover the restrictions that still apply. For a shared premise, readers can tell which decisions to reconsider and what remains open. |
| `CC-NAR-4` | The narrative has been compared with its source for preservation, foregrounding, omission, weakening, rearrangement, and unsupported strengthening. |
| `CC-NAR-5` | The supported use is clear; source return is specified when omitted structure or a changed question requires it. Any excluded use passes F.19:4's full guard test. |
| `CC-NAR-6` | Temporal posture, mediation, event-model support, viewpoint, engagement and worker history appear where they affect use or prevent likely error. Who chose the rule, applied it and used its result? Which choice did the order of presentation already make for the reader? |
| `CC-NAR-7` | Evidence, assurance, ethics, policy, publication, decision, and Work claims use the patterns that define or test those claims. |
| `CC-NAR-8` | The exact branch opens when the identified receiving use depends on claim identity and preservation. Citation, distribution or generated status alone does not establish that need. |
| `CC-NAR-9` | In that branch, `X` and `Y` are independently identified by claim content, EntityOfConcern and effective interpretation rules (`ReferenceScheme`); a model, file or prose label alone supplies none of those identities. |
| `CC-NAR-10` | Exact `n : X -> Y` states same EntityOfConcern, claim construction, endpoint scheme relation, ordering, preservation, loss, prohibited strengthening, applicability, and return. |
| `CC-NAR-11` | Additional source epistemes and correspondence dependencies are exact when used; Work, system, system-role kind or assignment, method, publication, carrier, evidence, assurance, and `U.View` membership remain separately identified and must satisfy their own definitions or tests. Completing the exact record does not itself authorize reliance. |
| `CC-NAR-12` | Changes to the source, selected structure, order, loss, use, exact identity, depended-on relation or return are checked for their effect on the narrative. Preserve unaffected uses; repair affected content or restrict only uses no longer supported. |

Counterexample replay:

| Case | Required result |
| --- | --- |
| Ordinary entry | A team can turn an architecture trade-off structure into a useful explanatory sequence and loss note without first inventing `X`, `Y`, `n`, Work, or assurance records. |
| Preserve vs retarget | Exact NAR requires the same EntityOfConcern; a different narrated concern requires A.6.4 even when derived from `X`. |
| Same vs different scheme | Narrative order may be primary in either case. Use RT as well when a change of representation language or reasoning medium supports an operation beyond narrative ordering. Scheme difference alone establishes neither `n` nor correspondence. |
| Candidate vs `U.View` | A valid narrative episteme and NAR construction can fail conformance to viewpoint P. That failed test grants no `U.View` membership through P; conformance to another viewpoint remains independent. |
| Source publication/form/carrier | A publication can make `X` available and a form or carrier can express it; none becomes `X`, and a narrative page or audio file is not `Y`. |
| Narrative order | Chronology, tension, or didactic order is a declared construction rule, not automatically world-side event order, proof order, performed-Work order, or an obtaining relation. |
| Controlled loss | If `Y` is usable only under declared loss, narrower use, and source return, coordinate CSC; NAR ordering alone does not make the loss admissible. |
| Grounded source, ungrounded narrative | Grounding of `X` or a designated evidence set does not ground `Y`; recover a separate `EpistemeEmpiricalGroundingRelation` for `Y` only when its own claims satisfy that rule. |
| Selected structure overread | NAR may order an A.22 structure designated by source claims. Identify the source and receiving epistemes independently; keep the selected-structure and narrative-ordering positions distinct. |

### A.6.3.NAR:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair move |
| --- | --- | --- |
| Identity dossier before narrative | Ordinary teaching or orientation stalls before anyone receives a useful account. | Draft the smallest reader-useful sequence and source comparison first; open exact identity only when a named receiving use triggers it. |
| Good story as source replacement | The narrative is memorable, but later users cannot recover the selected source structure. | Take one step from the story. Trace what enabled it. Which continuations does the source allow or rule out (§4.3.1)? Try an alternative where one is open. Show where readers can recover those dependencies and alternatives. State what follows and where to check omissions, then add an exact construction account only when the receiving use requires it. |
| Tacit selection as narrative success | The author or model picked structures, but no one can explain why they serve this reader. | Ask what the reader should be able to conclude or do. Leave one selected relation out. What would a reader now have to guess? Try the omissions together. Distinguish a reason you find now from evidence of the author's choice (§4.3.1). Retain only a use supported by that account; if none is established, keep the narrative as a draft for revision. |
| Sequence by habit | Chronology, textbook order, or dramatic order is used without saying why it helps or what it hides. | Try another telling with the same source. What can the reader now infer earlier, what did the first order decide for them, and which order does the work actually require (§4.3.1)? |
| Engagement as evidence | Attention, transportation, or emotional uptake is treated as stronger truth or permission. | Keep engagement as a bounded use effect; use A.10, B.3, or D.1–D.5 only for the specific evidence, assurance, or ethics claim. |
| Narratology word import | Plot, focalization, voice, protagonist, suspense, or narrator are treated as automatic Core kinds. | Keep domain vocabulary in narrative practice unless a separate Core decision admits a reusable distinction. |
| Generated narrative by fluency | LLM output is accepted because it reads coherently. | Compare it with selected source claims, use C.35 when the generated result is intended to inform architecturing, and open exact NAR only if the receiving use requires it. |


### A.6.3.NAR:9 - Consequences

Positive consequences:

- A reader receives a usable sequence before formal identity work is required.
- Selection, ordering, connective additions, loss, and return remain inspectable.
- Exact episteme identity and source dependencies remain available when the receiving claim needs them.
- Human-authored and generated narratives face the same source-comparison boundary; their production histories remain separate from the narrative relation.
- Domain narrative conventions can be used without confusing them with FPF Core kinds.

Costs and trade-offs:

- Authors must compare the narrative with the source rather than judging it by fluency alone.
- Reliance-facing narratives require exact identity and preservation work proportionate to the receiver's use.
- If missing selected structure or source return makes the stated use unsupported, narrow the use to one whose requirements still hold, or keep the narrative as a draft.
- Evidence, assurance, ethics or policy claims add their own required work.

### A.6.3.NAR:10 - Rationale

Narrative makes non-linear structure usable by giving readers a path through events, mechanisms, evidence, options, architecture decisions, or prerequisites. That strength is also the risk: a well-formed story can make a source look simpler, more certain, more complete, or more permissible than it is.

The narrow reusable move is therefore reader-first and progressive. Choose structure for a use, order it, connect it, draft the account, and expose loss and return. Exact `n : X -> Y` is the stronger description of that move when a receiving use needs claim-level identity; it is not the entrance fee for every explanation.

### A.6.3.NAR:11 - SoTA-Echoing

| Source or practice anchor | Contribution | NAR use | Scope and limits |
| --- | --- | --- | --- |
| Roald Hoffmann, [The Tensions of Scientific Storytelling](https://roaldhoffmann.com/sites/default/files/fromd6/Tensions%20ofScientific%20Storytelling%20as%20published.pdf) (American Scientist, 2014) | Adapt the use of tension between accounts to organise a scientific narrative. | In §§4.3.1 and 5.1 keep a discrepancy open while its cause is unresolved. Distinguish an order for presenting the argument from the observed order of discovery. | This practice account leaves effects on particular readers to be established. |
| Wolf Schmid, `Narratology: An Introduction` (2010), and Matei Chihaia, `Introductions to Narratology: Theory, Practice and the Afterlife of Structuralism` (2012) | Adapt source material, selection, composition, order, viewpoint, and presentation as domain distinctions. | Grounds the ordering/connective account and viewpoint-sensitive loss. | Historical domain anchors; fiction-specific vocabulary does not become FPF Core ontology. |
| Tan T. Nguyen, [A Review of Mechanistic Models of Event Comprehension](https://arxiv.org/abs/2409.18992) (2024); Lijuan Chen and Xiaodong Xu, “Neural and Behavioral Evidence for Differential Processing of Narrative Perspective in Novel Reading” (2026); Christoph Mengelkamp, Stefanie Golke, and Markus Appel, [Effects of Reading Goal Instructions on the Comprehension and Metacomprehension of Informative Narratives](https://onlinelibrary.wiley.com/doi/10.1002/acp.70036) (2025); Antonios Georgiou, Tankut Can, Mikhail Katkov, and Misha Tsodyks, “Large-scale study of human memory for meaningful narratives” (2025) | The named studies examine event models, prediction and update, reading-goal effects, reconstruction, memory loss, metacomprehension error, and viewpoint-sensitive recovery. | Adapt prediction and revision in §4.4. Mengelkamp and colleagues report different findings on inference across their two experiments. Check the actual inference under the intended reading goal before relying on a study instruction. | These studies inform narrative use. A claim about a narrative's effects, assurance, ethical permissibility or policy authority requires grounds applicable to that claim. |
| Albert Gatt and Emiel Krahmer, “Survey of the State of the Art in Natural Language Generation” (2018); Amal Alabdulkarim, Siyan Li, and Xiangyu Peng, “Automatic Story Generation: Challenges and Attempts” (2021); Rogelio E. Cardona-Rivera, Arnav Jhala, Julie Porteous, and R. Michael Young, “The Story So Far on Narrative Planning” (2024); Vikram Kumaran, Jonathan Rowe, Bradford Mott, and James Lester, “SceneCraft: Automating Interactive Narrative Scene Generation in Digital Games with Large Language Models” (2023), DOI `10.1609/aiide.v19i1.27504`; Yuan Ma, Richard Susilo, Patrik Haslum, and Hanna Suominen, “Text-to-Text Automatic Story Generation: A Survey” (2026); Aynigar Rahman, Aihe Yu, and Kyungeun Cho, “Game Knowledge Management System: Schema-Governed LLM Pipeline for Executable Narrative Generation in RPGs” (2026) | Adopt content and narrative planning, grounding, controllability, schema constraints, repair, and evaluation limits for automated cases. | Grounds the generated event-graph case, generated-fluency boundary, source comparison, and conditional C.35 architecture-use exit. | The 2018/2021 surveys are historical anchors; the 2024/2026 planning, survey and schema-governed work supplies the later sources used here. |
| Melanie C. Green and Timothy C. Brock, “The Role of Transportation in the Persuasiveness of Public Narratives” (2000); Michael F. Dahlstrom and Shirley S. Ho, “Ethical Considerations of Using Narrative to Communicate Science” (2012); Hanna Meretoja, “Narrative and Human Existence: Ontology, Epistemology, and Ethics” (2014, background only); FPF `D.1` through `D.5` | Adapt engagement as an effect with a bounded-use and ethical boundary. | Grounds the engagement check and the anti-pattern against treating engagement as evidence or permission. | Historical/background anchors. Current evidence, assurance, ethics, and policy claims still require their own sources and FPF patterns. |
| Zeldes and colleagues, [eRST](https://aclanthology.org/2025.cl-1.3/) (2025), and Ainsworth, [DeFT](https://doi.org/10.1016/j.learninstruc.2006.03.001) (2006) | Concurrent discourse relations can have different signals. Readers may have to relate several representations. | In §4.3.1 test the contribution of each link separately and show how to identify the same subject in a second view. A single signal may preserve only one of the links. | Discourse analysis and display design leave the grounds for the subject inference to the practice concerned. |
| Haisjackl and colleagues, [Understanding Declare models](https://link.springer.com/article/10.1007/s10270-014-0435-z) | Readers in these studies had difficulty with combinations of constraints even when individual constraints were understandable. | In §§4.3.1 and 5.7 find the orders a reader could infer after a withdrawal. Listing the possible orders once loses independent grounds for them. | The studies concern Declare models. Derive the available orders from the proposed narrative (§4.3.1). Evidence of how its readers actually reasoned is needed for a claim about their comprehension. |

**When is a different telling worth the work?** Keep a direct account if readers can already follow and revise the relevant inference. When the same account leaves a choice looking compulsory or puts a later fact in a participant’s hands too soon, reconstruct the choice under the conditions then available. This costs more than checking successive sentences. Reopen the comparison when the task, source, viewpoint or disclosure order changes.

### A.6.3.NAR:12 - Relations

- **Specializes:** `A.6.3` for structure-to-sequence narrative construction. The ordinary entry exposes selection, ordering, loss, use, and return; the triggered exact branch states same-EntityOfConcern `n : X -> Y` and any correspondence dependencies.
- **Coordinates with:** `A.6.3.CR` for same-regime textual re-expression, `A.6.3.RT` when the receiving operation depends on a representation transition, `A.6.3.CSC` for controlled semantic coarsening, `A.6.4` for changed EntityOfConcern, and `E.17.EFP` for explanation-use adequacy.
- **Uses when current:** `C.2.8` for extractable structural amount, the applicable domain evaluation for its local scale, `C.29` for a mathematical estimate's correspondence, `C.33` for captured and lost architecture-relevant structure, and `C.34` for a correspondence claim needed by architecture work.
- **Coordinates with:** `A.22.CGUS` for its ordinary branch when continuation conditions need clarification. For a claimed source or narrative-ordering CGUS, establish that structure's identity and membership; the optional unfolding block records references to that structure.
- **Coordinates with:** `C.35` for generated results entering architecture work, `G.2` for its SoTA harvesting/synthesis claims, `E.6` and `E.11` for learning order and first-entry publication questions, and `E.17` for publication-form use, `E.17.0` for viewpoint conformance, `E.17.AUD` for audience, and `E.24.PUB` for publication questions.
- **Uses when current:** `G.11` for source-return currentness; `D.1`–`D.5`, `A.10`, and `B.3` for the ethics, evidence, or assurance claims they define.
- **Uses when current:** `F.19` for plain language in technical narrative and for the plausible-reader test of an optional explanatory guard.
- **Boundary:** NAR defines the structure-to-sequence construction, preservation, loss, and return boundary.

### A.6.3.NAR:End
