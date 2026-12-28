## F.19 - Ontology-First Plain Technical Rewriting

> **Type:** Plain-technical precision-restoration pattern
> **Status:** Stable
> **Normativity:** Normative for FPF-governed technical prose unless marked informative; informative for external source prose until it is rewritten for FPF use

**Plain-name.** Ontology-first plain rewriting.

**Intent.**
Help the reader understand the subject and carry out the reasoning or action the work requires. Read the question alongside what the recipient could do with the words as written. A clear passage can lead to a different conclusion because the author changed the subject, explained one part of the whole, or made a choice the reader was meant to make. Restore the reasoning the reader needs. Resolve unsupported relations and unclear referents, and remove wording that contributes nothing to the intended use.

The normal result is repaired text, not an audit form. Preserve every technical distinction and operational detail that changes truth or action, and route unresolved FPF wording to `E.10`, `E.10.ARCH`, `E.10.ROLE`, `A.6.F`, `F.18`, or the subject pattern that defines it.

**Builds on.** `E.8`, `E.10`, `E.10.ARCH`, `F.18`, `A.6.P`, `A.7`, `E.18`, `E.21`, and the subject patterns governing the repaired span's claims.

**Coordinates with.** `E.19`, `E.22`, `E.23`, `A.19.SPR`, `C.2.P`, `C.16.P`, `C.30.P`, and `E.11`.

### F.19:0 - Use this when

Use `F.19` when a bounded piece of technical prose is hard to use or when a reader can follow it clearly and still answer a different question from the one the work calls for.

**Where could I carry on reading in the same way and go wrong?** Follow the reasoning before polishing the words. Has the author changed the whole under consideration, what its model specifies, the range of cases, the branch, or the relation to follow? If the text teaches how to think, could someone get the right result yet miss the intended operation? An instruction may have selected the very object or operation the reader was to find. Use [Tracking structural coordinates in reasoning, C.39:4.3.5](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning) to locate the first affected operation or inference, recover the operation and decide what needs marking. An abrupt change can already be clear.

The sentence may be grammatical and every isolated statement may be true, yet the reader still has to invent a missing operand, accept an implausible relation, guess what a pronoun or relational noun refers to, interpret a list with no stated purpose, or wait through caveats and ornament before reaching the governing message.

Common signs are:

- a verb or relational noun whose needed participant is not cheaply recoverable;
- a grammatical subject that cannot bear the asserted predicate, even when that predicate appears inside a denial;
- a contrast, warning, or guard against a reading that no plausible intended reader has reason to make;
- one head or predicate imposed on unlike members;
- examples presented as a classification, or a catalogue presented instead of a proposition; and
- coordination repeated inside phrases and across clauses, or stacked modifiers, when one governing statement would do.

Item count is only a cue. Two coordinated members can already be needless, while a long inventory can be exact and useful when its kind, membership rule, and closure matter.

Matching kinds and individually relevant members do not by themselves justify a series: the reader must need to distinguish or retain the members together for the intended use.

Apply the same method to FPF pattern prose and to other technical prose whose accepted domain terms, relations, claim boundaries, or use conditions must survive simplification.

**What goes wrong if missed.** The prose looks careful while introducing relations, alternatives, or branches that the work does not need. A later author or generator may then copy that shape as an acceptable technical style.

**What this buys.** The passage puts the supported object, claim, and action where the reader can find them without first working through unnecessary caveats. The rewrite preserves required technical distinctions and removes invented foils, false agency, reference puzzles, and catalogue rhetoric.

**First useful move.** Read the request from the intended reader’s position. What must the reader recognize, understand, decide or do? If you must choose the passage to inspect, follow that question to the words on which the answer depends. Read them with the premises they rely on. Keep wording that already lets the reader make the required inference or choice.

**Not this pattern when.**

- If only one already-visible FPF word or head has an unresolved technical use, follow the `E.10` entry for that use.
- If the question is a durable reusable name, use `F.18`. When accurate words still suggest the wrong operation, use `F.18:4.3.2` to decide whether the reader needs another expression, another way to follow the subject or a distinction missing from the account.
- If the advice is clear but you still cannot tell what the proposed work contributes, whether the recipient can do it or what warrants asking for it, use `C.11.DUA` to examine the advice. Return here for any wording repair it needs.
- If source prose is only being observed and not admitted into governed technical prose, keep the observation source-side.
- If evocation, rhythm, ambiguity, or parallelism is the declared work of a poem, quotation, ceremonial passage, or other expressive genre, do not flatten it into technical instruction. Apply `F.19` only to the technical claim or action that must remain recoverable.
- If a language-specific grammar or idiom remains after the common semantic repair, use the applicable language profile.

**Primary EntityOfConcern in plain terms.** One sentence, row, paragraph, list, or small coherent section being repaired into precise plain technical prose.

### F.19:1 - Problem frame

Local truth is necessary but not sufficient for useful technical prose. “A mouse is not the Eiffel Tower” is true, but it introduces an Eiffel-Tower reading that the reader had no reason to construct. “The evidence does not notice the error” is also locally true, yet the denial makes *evidence* the subject of an impossible noticing relation. “The result is not a final scheme of the world” invents a grand alternative before the sentence reaches its result.

The same failure appears without negation. “Then pour” can omit the thing or destination that determines the operation. “Bearer” can leave the reader asking bearer of what. A grammatical series can give examples, methods, activities, and outcomes one false common head. Several individually valid pairs can create catalogue rhythm while never stating the proposition they are meant to support. Scenic or defensive detail can delay an urgent event or requested action.

One connected repair therefore answers two questions:

1. **Semantic completeness:** can the reader recover the predicate, its required participants or operands, local referents, member kinds, and the relation actually asserted?
2. **Pragmatic contribution:** does each explicit alternative, modifier, guard, list member, and extra proposition change what the plausible intended reader can recognize, understand, decide, or do?

A word class or syntactic form alone does not establish a defect. Negative polarity can be the claim. A documented anti-pattern can quote the real error. A visible diagram feature can make one overreading plausible. Ordinary metonymy and ellipsis can be clearer than formal expansion. Judge the supported relation and the receiving use, not the presence of `not`, a comma, or a particular verb.

### F.19:2 - Problem

How can a practitioner repair technically plausible prose that asserts unsupported relations or makes the reader invent missing structure, while preserving the kinds, claim boundaries, operational detail, and established terms that the intended use needs? How can the practitioner do this without building a controlled language, a universal ontology of speech, a prohibited-word list, or a form for every correction?

### F.19:3 - Forces

| Force | Tension |
|---|---|
| Plain wording vs technical meaning | Shorter prose helps only if object kinds, relations, uses, claim boundaries, and action-changing detail survive. |
| Local truth vs useful contribution | A clause can be true and type-compatible while answering no live question and displacing the positive path. |
| Explicitness vs ordinary recovery | Missing operands and referents can make a puzzle, but repeating every complement or formal identity makes ordinary prose harder to think with. |
| Guarding vs invented foils | A grounded warning or non-use boundary can prevent harm; an imaginable but unsupported mistake creates noise and teaches defensive style. |
| Enumeration vs governing message | Lists can encode required membership or alternatives; accumulation can also replace the proposition or postpone the action. |
| Portability vs local language needs | Predicate, participant, kind, referent, contribution, and list questions travel across languages; morphology and idiom remain local. |
| Reviewability vs bureaucracy | A disputed or high-risk rewrite may need comparison evidence; ordinary correction should produce repaired text, not a ledger. |

### F.19:4 - Solution

Use `OntologyFirstPlainRewrite` as one connected reading and repair over a natural sentence, row, paragraph, list, or small coherent section. Use the actual request and the text its recipient will have. A named wording problem may already determine the passage to read.



#### F.19:4.3 - One connected reading and repair


1. **Establish the reader's use and state the governing message.** Recover the reader’s intended use from the request and any agreed change to it. Locate the claim, instruction or connection on which that use depends. Read it with the material the reader will ordinarily have. A stated question or task, heading or surrounding explanation can supply the grounds. Keep a passage's local function distinct from the larger explanation the recipient requested. If different supported uses need different content, retain that uncertainty and obtain the missing purpose before judging sufficiency; continue semantic repairs that do not depend on it. A clear claim can have an unclear use. If the decision depends on composition scales or levels of model abstraction, apply F.19:4.3.1.1 during this reading. Then say what object, claim, action, event or distinction the span needs to convey. Mark process traces, status language, reference boilerplate, quality proof, defensive caveats, ornamental detail and other apparatus that may be displacing it. Truth or polish alone does not make the apparatus useful.

   **Before recasting the passage, try the reasoning.** What does the reader have to know how to work out just to follow this account? Restoring a missing noun can still leave an unfamiliar operation implicit. If the reader can do the work another way, try that argument. Who has to choose in the work itself? Readers may be preparing instructions for a different agent. Keep each choice with the agent entrusted with it. With the evidence available at the time, can that agent still justify the conclusion throughout the promised range, including cases where the answer changes? If the original way is what the reader came to learn, develop the operation before relying on it. [EXD.3:4.1.1](../../dpfs/exd/11-exd-3---coordinate-the-expression-of-an-explanation.md#exd3411---choose-how-the-reader-can-reason-before-writing) helps choose between the accounts. [Library.Reference §7.3.4](../../library/reference/08-library-reference-7---how-the-language-makes-connected-work.md#libraryreference734---how-will-the-reader-know-how-to-reason-here) gives a worked comparison.

2. **Recover the predicate and its participants.** Identify the operation and every participant that changes it. This may be an actor, object, source, target, result, or another required operand. Apply the same question to verbal and relational nouns: recover *of what*, *for what*, *between what*, or another required participant. Leave an argument implicit when the local wording makes the intended value or permitted range clear.

   **Follow a choice through the rewrite.** What does the performer still have to decide? Authors can make a choice for the performer just by selecting the material. Recover the alternatives before that selection. If the reader has to learn to choose, show how to tell which alternatives will serve. If the work is to assess how the performer chooses, preserve those alternatives and the evidence that bears on them. See [§5.1](24-f-19---ontology-first-plain-technical-rewriting.md#f1951---could-a-different-rule-give-all-the-answers-we-tried).
3. **Check predicate compatibility.** Recover what the complete claim asserts under its negation, modality, or conditions, and test the subject and participants under the intended literal or metonymic reading. A positive assertion must assign its predicate to a compatible kind. A denial may correct an evidenced type mistake under the plausible-reader test below. Without that ground, remove the idle alternative.

   Keep ordinary metonymy when the relation is established and the reader can still identify who can act or what work is involved. See [§5.4](24-f-19---ontology-first-plain-technical-rewriting.md#f1954---how-much-precision-should-an-editor-restore).
4. **Resolve referents and kinds.** Pronouns, demonstratives, omitted heads, and repeated labels must identify the intended referent where it matters which one. Keep a permitted choice open. Preserve the object kind, claim or relation kind, slot or relation position, use and publication boundary, and flow distinction whenever one changes the claim. A shared grammatical position does not make different FPF kinds interchangeable. When the text teaches an inference across model abstraction levels, read its predicates with their named participants. Can the conclusion be false while the case facts as stated remain true? To conclude that the observed combination was required, rule out the alternatives. To claim freedom of choice, establish which other combinations were possible. Recover how the choices are made and what could constrain them. Preserve the distinction between a part, a relationship among parts and evidence about that relationship. E.7:4.1 gives the author’s corresponding check.
5. **Test contribution.** Read the complete span with and without each optional contrast, guard, modifier, example, coordinated member, or extra proposition. Ask what changes in the reader’s grounds for the requested conclusion or ability to act. Two accounts can yield the same answer in the example while only one conveys the condition that lets the reader choose in another allowed case. Keep an expression that supplies that condition. Try the proposed deletions together. Two apparent repetitions can carry the only reminders of a condition. Remove what the reader can spare and still justify the choice. If the passage stops at a limitation, recover what the recipient can already conclude or do under C.11.DUA:4. A reviewer’s counterexample can test the author’s inference. Print it when the comparison teaches the reasoning or corrects a mistake grounded in the intended practice.
6. **Resolve coordination and lists on two axes.** Recover the proposition or action served by the series, its intended scope, and the relation among its members before choosing the form. Use one kind or predicate only when it fits every member. Distinguish a closed set, illustrative examples, alternatives, a sequence, several direct relations, and a failed ontology. A closed set needs its kind, membership rule, and closure. Connect illustrative examples to the proposition or kind they illustrate, with a non-exhaustive cue when a plausible reader could mistake them for a classification or a boundary of applicability.

   Usually state the proposition first. In a pattern, develop the reasoning in Solution and place examples in Archetypal Grounding ([E.7 §4.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule)). In other forms of explanation a case can introduce the subject. Say what it illustrates as the reader encounters it. Give grounds for the scope of the claim.

   Then decide whether the reader needs to distinguish or retain the members together. If so, preserve the series and the differences that matter to understanding or action. Otherwise state the governing claim or relation directly, retaining its scope and needed grounds. A question about one case may be answered by that case. In a demonstration of transferable reasoning, find the moment when the reader can recognize the difficulty. Does the text turn there to the recurring question and work through the inference? Shorten a scene that keeps narrating events after it has done its introductory work. If the transferable method survives only as a closing maxim, develop the choices, grounds and conclusion readers need to use it elsewhere.

   Test discourse load: keep each optional member for its distinct contribution; reduce repeated coordination and modifier chains that make the reader retain needless branches or postpone the governing message. Length is a reason to inspect the series. Decide from what the series contributes. If a series hides an FPF kind, relation, or structure that ordinary reading cannot recover, use the pattern that defines or tests it, or return the unresolved meaning as a blocker.
7. **Foreground, rewrite, and compare.** Put the governing event, claim, requested action, or decision before optional atmosphere, examples, caveats, and catalogues. Read the beginning, the working inference and its conclusion in the setting where the passage will be used. When transfer beyond the profession is promised, can someone outside the example’s profession recognize the difficulty, follow the operation and tell what it permits them to conclude in their own work? Where readers must decode a local story to find out why they are reading it, bring the governing question forward and connect the local facts to the inference as it is made. An answer commissioned about a particular case can begin with that case. A pattern’s grounding section can open with the situation it illustrates. A prerequisite may come first when it is needed for safe interpretation or action. Use concise technical wording that preserves every live predicate and participant, established term, polarity, and action-changing detail. Such detail can include quantity or threshold, sequence or timing, criterion or tolerance, exception, and applicability.

   Compare before and after: any unsupported change of kind, relation, scope, use, currentness, or operational effect is a loss and blocks the rewrite unless another accepted decision authorizes it.

Keep ontology visible only where it carries the sentence. A term-source or type annotation is needed only when it changes how the reader identifies the object, kind, relation, slot, use, publication boundary, admissible use, or applicable rule. A record, card, table, schema, data structure, dashboard, or named form remains apparatus unless it carries one of those values.

**Which parts of the reasoning does the reader need?** To report an occurrence, identify the event and the grounds for the report. To teach how to establish a capability, start with the conditions that must hold together. Could the proposed evidence establish each separately while leaving their conjunction open? Recover what would settle the joint question. See [§5.3](24-f-19---ontology-first-plain-technical-rewriting.md#f1953---which-inference-does-each-reader-need).

Whenever the reader needs to see how a general rule bears on a particular judgement, use E.7:4.1. This can arise in a project justification or an account of a research finding. In a passage meant to teach transferable reasoning, try an unfamiliar job before taking over the objects named by the example. Can the author’s argument help a reader frame the question, look for the participants in the relation that would warrant an answer, and judge the evidence in that job? Follow that move where the original explanation actually derives its answer. An introductory principle followed by a story can still leave the search unexplained. An instruction to “find the important difference” can accurately describe what a successful investigator found while giving the next investigator no starting point. Recover what they could inspect, derive or calculate before they knew the answer. When no such operation or field warrant can be recovered, return to the substance before polishing the sentence.

##### F.19:4.3.1 - Keep what a passage claims and teaches through a change of wording

Read from the opening question to the decision, instruction or conclusion. What does the reader have to identify? Is the passage about one item, a kind and its criterion, a model or specification, a lot, or a family with a stated grouping rule? Is it reporting a dated action, explaining a repeatable way to act, or assigning the next job? The nouns can all be correctly typed while the answer slips from a rule for further cases into the story of one successful job.

**When a few words would end the inquiry, try to reopen it.** Ask “What could someone show me that would make me withdraw this sentence?” Try the same reply against the proposed wording. Can it overturn one version while leaving the other true? Look for the first word or omission that changed what the reader could still try. A heading or the caption on a summary can do this even when the argument below it is intact.

For a possibility, look for one feasible way to obtain the result under permitted conditions. For a guarantee, seek a way to secure it under every condition in scope. Recover when each choice must be made and what the chooser could know then. Ruling out the guarantee can leave the possibility open. Ruling out each plan tried so far can leave even the guarantee open. Preserve which claim the author established ([C.39.QR §4.1.1](../09-part-c---kernel-extension-specifications/112-c-39-qr---return-results-to-the-original-question.md#c39qr411---recover-what-all-covers)).

**Could two readings agree in the example and lead to different actions elsewhere?** What would make a reader act on one reading and hold back on the other? Work out what each reading requires for that result. Could those facts hold together? See [C.39:4.3.5](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning).

For a rule that prescribes either acting or refraining in each situation, look for circumstances in scope that meet the first reading’s conditions for action and the second reading’s conditions for holding back. Repeat with the readings reversed. Allow several features to change together. Varying one at a time around the author’s case can leave both readings in agreement. A feasible difference tells you what to restore. If you can exclude every such difference, the readings agree on that decision. Their grounds or the choices they leave to the performer can still differ. [Section 5.1](24-f-19---ontology-first-plain-technical-rewriting.md#f1951---could-a-different-rule-give-all-the-answers-we-tried) follows the test through a change of grouping.

When the wording permits several actions, try to find a permitted action under one reading that the other excludes in the same circumstances. Do this in both directions.

**Who can commit to what?** If decisions are linked, compare the permitted combinations. Two rules can leave each participant the same actions but differ in which actions they may take together. For each difference, ask who can make the choice, when it becomes binding and what each participant can know then. Could the rewrite reserve to one person a decision that another was free to make? Where feasibility matters, try to carry out each promised choice with those decision rights and that information ([C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). See [§5.2](24-f-19---ontology-first-plain-technical-rewriting.md#f1952---does-the-reader-still-know-what-to-do-and-to-which-object) and [E.7 §5.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e751---which-relation-tells-the-practitioner-what-to-look-for) for the difference between observing a combination and establishing who can choose it.

Include any separate obligation to explain, to obtain permission or to use a specified procedure. To establish which choice a performer actually made, examine their work.

**Find an example before anyone has labelled it.** For a passage that teaches a general method, cover up each new instruction in turn. Do the same where an assertion introduces an object as if the reader had already identified it. Could you tell which object to inspect, which relation to use and what to do from the preceding account? Uncover the words. What has the writer silently chosen? Try another instance to which the method applies. If the passage assumes something peculiar to one instance, find the earliest words that depend on it, including the verb or the definite noun inside a command.

**Recover the work hidden by that choice.** Ask how the practitioner could identify the relevant object or relation in the other instance. Give that operation in general terms. When that choice illustrates the operation, place it in the grounding section of a pattern. In any form of explanation signal the turn before the first words that rely on the choice. A heading or the introduction to a case may already do this. Otherwise “for example” or “say” can be enough. After the last use of the local assumption, return to what the reader will have to establish afresh.

If the project supplies a fact, keep it as a fact about the project. If a premise applies throughout the method, show where the method relies on it. In an exercise, keep the choice open wherever making that choice is part of the work. If you cannot tell which reading the source supports, resolve that question before choosing a marker.

**Read the first words of each example with only the context already available there.** What tells the reader that a case is starting, what it illustrates and how to use it? If a proposed action could be mistaken for advice, indicate its role before anyone might act on it. Follow the example to its end. Can the reader tell where the author resumes the general argument or hands the question back to them? Read across paragraph breaks and try a separately issued extract with its own heading. Restore the missing cue where the reading first diverges (E.7:4.1).

When a heading tells a reader whether to follow or question an instruction, preserve that force in the extract. A change of heading can reverse the practical effect of words copied exactly ([§5.2](24-f-19---ontology-first-plain-technical-rewriting.md#f1952---does-the-reader-still-know-what-to-do-and-to-which-object)).

**Who benefits from the example?** Name the reader and the step of the explanation that the example helps them understand ([E.7 §4.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule)). Keep separate what warrants the practitioner’s conclusion, what would teach the method and what the example illustrates. When the writer credits an illustration with improving a method, locate the change to the method and what warrants it. If only the exposition changed, say what became easier to follow or what the author intended to clarify.

If changing “for example” to “that is” or “therefore” changes the inference, choose the relation the author can support. A passage can also define a term, report a finding or refute a claim. An ongoing example can continue under one clear introduction.

If a second reading is plausible, try both on the work this reader has to do. Check whether both readings direct the recipient to the same subject and warrant action over the same range. Establish what the source actually supplies. State the missing identifier, criterion, condition or relation at the point where the readings diverge. If both remain possible, say what holds under both and what still turns on the difference. Seek the distinguishing fact where the task requires it. Where the document already identifies the right unit or operation, use its ordinary name.

Follow the method as well as the object. If the text promises to teach a way to check an item, recover the operation, the conditions under which it applies and what would count as success. When repeatability is in question, try the wording on another item to which the rule should apply. The very same case may admit two ways to do the work. If the passage says which method was chosen or prescribed, identify the separate grounds for that choice. To use a report as an instruction, establish why the operation applies on the next occasion and which choices have to be made again. To report an outcome, obtain grounds for it. Direct observation or an adequately supported account may suffice. Obtain a particular record where the commission or applicable rule requires it.

**What would count as meeting the requirement?** Recover the property the product must have, the conditions of use and how to verify it. Where a person has a duty, state who must do what and when. A duty to perform a check can be met even when the product fails. To report that it passed, connect the observation to the required property under the specified conditions ([§5.2](24-f-19---ontology-first-plain-technical-rewriting.md#f1952---does-the-reader-still-know-what-to-do-and-to-which-object)).

Keep the field's own rule in view when moving from a transdisciplinary distinction to a discipline, or from that rule to a local procedure or job.

**How precisely must I identify the subject?** Preserve the criterion for membership when a kind matters. What does membership alone entitle the reader to infer? Singular and plural wording can both express a generalization that admits exceptions. Look for the grounds for extending a claim to every member.

Try using just the proposed description and what the reader can already tell at the time of use. Which items could they pick? If none fits, check the description and the circumstances. If the order leaves the choice to them, make sure every choice it invites will do and every choice they are entitled to make remains open. If you are asked to select one item for them, first check that each case admits at least one suitable item. Where even full information would leave you without one, seek other means or revise the task. Otherwise can you name one item that works in every case you cannot yet tell apart? If you cannot, find out what you need to distinguish before you choose.

When each item requires one particular action, try to find two items the reader could confuse that call for different actions. Which feature would distinguish them in time? Give the criterion and a way to check it. Repeat for the remaining differences. Name the particular unit when its identity matters.

If several actions qualify and any one will do, [look for an action that works for every item the reader could still be dealing with](../09-part-c---kernel-extension-specifications/111-c-39-sq---evaluate-and-improve-a-synthesis.md#c39sq42---can-we-derive-it-together). Each pair might have an action in common while the whole group has none. If so, what else can the reader learn before choosing? Try again with each group left by the answer. Two instructions about the same product can need different distinctions ([§5.2](24-f-19---ontology-first-plain-technical-rewriting.md#f1952---does-the-reader-still-know-what-to-do-and-to-which-object)).

Reread the whole passage after the edit. Which object would two competent users pick, what claim could each support, and what operation would each perform? Can they still say why moving from the case to the wider rule, or applying that rule here, is warranted? Keep familiar wording if both readings preserve what the reader is to decide, do and learn, including the grounds for the choice. Use C.3 to test a candidate against the kind criterion. Use A.2.6 to check whether a claim covers the conditions of use, and A.3.1 to identify a repeatable method. When a change of subject affects the conclusion or action, use C.39.WA:4.3 to find the relation and the grounds the subject practice supplies. When rewriting a model or specification, compare what the earlier and revised words allow under the same conditions. An example allowed by both can conceal a lost alternative or a newly permitted one. Use B.5.MR to test a claim of refinement or abstraction once the assertions of both models are clear.

**Reconstruct the trajectory from the unmarked account.** Stop wherever the answer, the operation to reproduce or the grounds for a conclusion could differ. What am I following here, on which branch, under which assumptions? If I keep the previous reading, what does it still let me infer or choose? Which operation or justification could I bypass? [What further distinction would change the answer?](../09-part-c---kernel-extension-specifications/108-c-39-sc---track-structural-coordinates-in-reasoning.md#c39sc41---find-the-distinction-you-have-yet-to-make) [Which steps could I recover from the words, and which did I supply myself?](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr42---read-past-the-apparent-agreement) Compare with the actual work where the text purports to describe it. Signal the change before the first operation that needs the distinction or might erase it. A repeated name, a heading or a clause can already do so. If the conclusion lacks grounds, restore them before choosing a connective (C.39:4.3.5).

To follow a result once found, ask these questions. *What question am I answering? Which earlier result applies here? What lets me use it? Where else does it matter? How will I know when to return?* Start at the operation, conclusion or choice at issue. Work back to the earlier premise, then follow that premise to its other uses (C.39.QR:4.6).

- Could the same words link this conclusion to a different object, occasion or reason? Show what settles the reading where it first matters. A marker such as “for example” can signal a turn into a case. Show which part of the reasoning the case illustrates and what the reader has to establish again.
- Imagine changing only the signal. Can the reader still tell which relation to use? Now imagine keeping the signal but omitting the grounds. What would the reader have to supply? Restore missing grounds from the source or leave the question open. If the connection is clear but easy to miss, place the cue where the reader needs it.
- Reopen the passage at the next use, even across a section break, a figure or an independently issued extract. Which choices can the reader still justify? When the order of telling could dictate an unintended order of work, use A.6.3.NAR:4.3.1.

**Whose choice can you recover?** Read a shared claim from the position of each participant. Who must act on the knowledge claimed? Set aside what that participant can learn only later. Include what others tell them only when they can receive and use it in time. Could they make the choice with what remains? If an exchange matters, show where it happens or what remains to be arranged. If they decide separately, check whether their choices can work together (C.39:4.3.5).

**What makes a limit apply here?** Try changing the agreement while keeping the means of doing the work fixed, then the reverse. What would become possible? What would the participants be free to choose? Check what was requested, what was agreed and what the method depends on before writing “has to” (C.11.DUA:1).

**What does a return call for?** Could the reader recover the earlier conclusion and its grounds, even if nobody planned to revisit them? If someone did plan to return, what will they notice during their other work, while they can still act? A heading can help someone find an earlier decision once they reopen the text. What would prompt them to reopen it in the first place? For these two uses of memory see A.15.8:4.2.1.

**Has the model changed?** Establish what each version of the passage lets the reader recover about the model. Clarifying the meaning of an ambiguous term may simply reveal what the model already asserted. Use B.5.MR when a claim about refinement or abstraction needs to compare the answers admitted by models whose assertions and interpretation can be recovered. You can begin with the words the reader actually received, even if you have no drafts.

If a needed assertion or relation still cannot be recovered from the passage and its available definitions, identify that gap and the inference or action it prevents. Compare each operation promised to the reader with what the passage enables. Use C.39.GA when the argument covers only a narrower class or when the promised way of explaining, choosing or constructing is missing even though every stated conclusion is sound. Keep a sufficient method at the reach it actually covers. For a missing subject premise, derivation or operation, obtain what the recipient needs from the corresponding practice. For the whole explanatory attempt, EXD.Reference:3 follows the conclusion to its premises and operations and then forward to the answer. Bring back the supported assertion or operation, its grounds and any unresolved condition; express it in the passage and repeat local recovery. A clearer sentence alone does not establish the missing premise.

###### F.19:4.3.1.1 - Check which composition scales and model abstraction levels a claim covers

Read the instruction as its recipient will receive it. Could someone follow it exactly and still do different work from the work promised? When wording such as “at all levels” affects the answer, recover what is ordered, which members the instruction includes and what it asks about each or their connections. C.39.QR:4.1.1 gives the echo question and shows how to handle an emphatic use, a literal universal and unresolved readings.

**When following a part or a whole,** identify the kind of holon and the part–whole relations the claim uses. What range of composition scales matters for each kind? Which ranges does the commission give and which does the reader have to choose? When that selection is open, use C.39.SA. Distinguish a rule that holds at each composition scale, a dependence across scales and a result of parts working together.

**When comparing models,** ask what each specifies for the same question. What could vary while the model still applies? Look for alternatives the model merges although the recipient needs to distinguish them, and for choices the passage fixes although the recipient needs to keep them open. If the conclusion connects different kinds, recover the relation it needs, such as which dated work enacted the Method.

If you call one model more concrete, show a way to satisfy it. Explain why every way of satisfying it also satisfies the assertions of the more abstract model under the stated interpretation. Which answer did the more abstract model admit that the more concrete one rules out? Use B.5.MR:4.2–4.3 to check the direction in which a conclusion carries. A more detailed account may leave the same alternatives open. Several models may supply different premises for one conclusion.

A short question intended for separate use must carry the distinctions the reader needs there. A familiar term with an established meaning in the accompanying text can suffice.

When a guide promises to teach a general way to explain, try writing its claim without the names from the example. Keep a usable subject and predicate at the intended level. Distinguish the submethods admitted by a method from the actions that made up a performance. A claim that a performer used a particular method needs evidence linking the actions to that method. In a disciplinary passage, identify what plays each role and how to establish the relation in that field. The reader can then reconstruct the general claim and identify what the example added. C.39.SA:4.3 develops the writing operation.

For readers of different experience, try each point of entry. What can a colleague supply that a learner has to work out? Show how to find it. When a claim about a whole relies on evidence about a part, ask what the evidence establishes. Could that stay the same while the effect on the whole changes? Trace the connection that could make the difference.

Work back from the property required of the whole to the contribution under examination. At which point, time and conditions does the requirement apply? Where and under which conditions was the evidence obtained? Establish what carries from one to the other. Keep every result compatible with the evidence and the connecting relation. If none remains, revisit the premises before drawing a conclusion. Otherwise, which results would meet the requirement and which would fail? A bound can put every possible result on one side of the limit. If the bound reaches across the limit, check which values can actually occur before concluding that both outcomes remain possible. If both can occur, what further observation would settle the question? See [§5.3](24-f-19---ontology-first-plain-technical-rewriting.md#f1953---which-inference-does-each-reader-need).

When the text teaches the act of assigning a type, show the type applied to its subject. For a passage teaching an engineering judgement, follow the assignment into the inference that uses it (E.7:4.1). An isolated list of types followed by an example that never uses them leaves the reader to invent that connection.

Where the action depends on a representation, imagine changing just the representation, then just what it represents. Which claim could change in each trial?

A requirement, a representation of what exists and the thing represented can each change separately. Identify which one the reader must examine and what connects the others to it. Use A.22:4.3a when orientation, branches or depth appear to supply the argument.

**When the question changes, return to the original question (C.39.QR:4.1).** Read a restatement, delegated instruction or returned result as its recipient will encounter it. What could the recipient actually do or conclude by following it, and what work did the current commission call for? A passage can change the subject, who chooses, the population, a composition scale or what the model distinguishes while using the same terms throughout. Make the reason for the change clear to whoever will use the result for the original question. Establish what the new result warrants and whether it settles that question, supplies a premise or leaves it unresolved. Restore a displaced assignment or conclusion. A deliberately bounded inquiry can finish with its own answer. Give its performer the task and information appropriate to their part, preserving any choices or discoveries entrusted to them. Whoever draws the wider conclusion must obtain any further grounds it needs. If you cite the result as evidence of independent choice, check what the performer could still choose and what they actually chose (E.8:4.2.3). Use the revised commission if an authorized decision has changed it.

If the intended operation or its reach is unclear, restore it from the commission. If the meaning is clear but the argument offered for the whole range only works for a case, subclass or one permitted arrangement, **use C.39.GA, Restore a Missing General Argument**. Bring the repaired inference back to this passage and check the conclusions that depend on it. If you find a complete derivation in an illustration, give it a place in the explanation and read the result without that illustration. A report of progress can give a supported partial answer and explicitly leave the broader question open.

If the disputed step concerns a different relation, check that relation. For “layer”, C.30.STRAT:4.2 distinguishes a functional grouping from a scale of composition. To establish that a Method is part of another, use the construction of the encompassing Method under B.1.5.CM. For a claimed abstraction or refinement of models, compare what each admits for the same inquiry under B.5.MR. A transfer of one conclusion may need only a ground for that transfer. C.37.MM:4.1.1 helps when several kinds, scales or models must support one decision together. A claim that a permitted Method was actually performed needs evidence about the work under A.15.1. State what the available grounds establish when the stronger conclusion remains open.

##### F.19:4.3.2 - Restore a technical head when the meaning is still ambiguous

**Precision before a coarsened rendering.** When head kind, qualifier claim, or comparison basis remains unresolved in FPF-governed prose, use this working order:

Restore the head kind first. A narrowing qualifier does **not** by itself restore that kind. Unpack the qualifier claim and then check whether the comparison or escalation basis is homogeneous. Only after that may a later Plain, didactic, or coarsened rendering relax the sentence, while keeping the more precise upstream interpretation recoverable.

Judge homogeneity against the comparison or condition rule actually used; recover distinct relations separately when that rule combines them. The basis may be a homogeneous claim-kind criterion, threshold, or named defining, constraining, or source-relation condition.

Treat `exact`, `direct`, `current`, `governed`, `subject`, `owner`, `defining`, and similar qualifiers as content only when they distinguish live alternatives. Remove them when no such contrast changes the truth, action, stop, or reliance.

A PatternID may remain an ordinary citation; expand it into a claim-bearing episteme, `ClaimGraph`, `U.MethodDescription`, `U.Method`, actor, assignment, `U.Work`, or another formal identity only when the current claim or a named later use depends on that distinction.

Keep ordinary practitioner action and instrumental pattern-use wording ordinary when it does not assert a particular dated Work occurrence. A direction to use a pattern or a description of customary practice need not assign an identity to a specific execution. See [§5.4](24-f-19---ontology-first-plain-technical-rewriting.md#f1954---how-much-precision-should-an-editor-restore).

Open the identity-bearing branch only when the sentence deliberately asserts a particular dated `U.Work` occurrence. Then point to its basis: A.13 first, independent A.15.1 Work admission second, and F.6 afterward only for precise assignment-bound attribution. A.13 already requires a local agential system-role kind and classification under it. Add another classification only if the claim needs it.

Treat a pattern episteme as a `U.MethodDescription` only after `A.3.2` establishes that it has an already admitted Method as its exact `EntityOfConcern` and makes at least one substantive claim about that Method as a way of doing. Otherwise cite the applicable pattern content as guidance and use `A.3.1` for the Method itself.



#### F.19:4.4 - Plausible-reader guards and cold-reader recovery


Use two reader tests for different decisions.

- The **plausible intended reader** has the knowledge and task presupposed by the text. Use this reader to decide whether a foil, guard, warning, or contrast deserves mention. Do not substitute an adversarial reader who can imagine any false inference, or the author who already knows the answer.
- The **cold intended reader** lacks the author's private context and unpublished notes. Give that reader the text and material available in the intended use. For an explanation, ask what the text explains, about which subject, and on what grounds. For a practical instruction, ask the reader to use it for the commissioned action. Where both are due, check both and how the explanation bears on the action.

Recover the instruction from the publication, its stated prerequisites and the knowledge presupposed for its intended reader. An application-test scenario may supply task-specific inputs, such as workload or available resources. Distinguish those inputs from explanations of the instruction supplied only for the test.

When the scenario alone explains an action, a successful performance shows use with that explanation available. It leaves open what the publication itself conveys. Restore the action or a reference to it in the publication and check recovery without the added explanation. Could the reader already know it from the earlier trial? Use §4.5 to select the evidence you need.

Retain a negative alternative, denied consequence, warning, or non-use statement only when three conditions hold. The particular reading being rejected has an independent local ground. A plausible intended reader could adopt that reading here, including through an evidenced type mistake. The distinction changes truth, understanding, selection, safety, stop, reliance, or action.

An earlier or source claim, an observed recurring mistake, a serious competing position, a visible representation feature, or an applicable safety risk can supply the ground. The guard itself cannot.

Use the smallest clear correction for a grounded guard. When responsibility matters, name who decides what and when. When a past account and a rule in force today serve different uses, identify the period and source of each ([§5.4](24-f-19---ontology-first-plain-technical-rewriting.md#f1954---how-much-precision-should-an-editor-restore)). Keep material negation, documented anti-patterns, fair disputes and safety stops when their polarity or boundary is itself the claim.



#### F.19:4.5 - Basis and coverage of a recovery judgement


State whether the judgement rests on an expert walkthrough, an actual reading, or a formal-model estimate, using the distinctions in `C.2.8:4.5`.

An expert can judge recoverability from the public text for the intended reader. An actual response establishes what that reader recovered under those reading conditions. A formal-model estimate retains its stated observer, selected structure and model conditions under `C.2.8:4.6`.

Use expert reading for a bounded wording judgement when it resolves the question from the permitted public inputs and no actual response is required. Obtain actual public-only recovery when:

- the intended conclusion claims that a reader actually recovered the instruction;
- plausible reconstructions still differ in what the reader would infer, be able to explain or do, and the reader's response can change the repair or use decision;
- it remains materially uncertain whether the publication supplies the needed instruction or the evaluator supplies it from private knowledge or test-only explanation; or
- demonstrated misses undermine the sufficiency of the earlier expert reading for the affected instruction family.

A visible wording defect can be repaired directly. Select any reading still needed for the repaired text and intended conclusion.

Give a cold reader the publication, its stated prerequisites and task inputs, withholding private rationale and suggested answers. Preserve the initial recovery before supplying further explanation; qualify subsequent source returns or help under `C.2.8:4.3`.

Limit a recovery conclusion to the natural text units and relations examined under its actual evidence basis. A whole-publication conclusion needs coverage of the whole publication, including relations needed to read its parts together. Successful application probes cover their tested uses; they leave unexamined text outside that result.

A whole expert reading combined with local actual readings retains that mixed basis.

Reuse a result for the same or explicitly unaffected text, recovery question, reader preparation, access, assistance and budget when those conditions still apply. If the commission calls for a new response from a particular reader or a fresh independent check, obtain that performance under the specified conditions. A local revalidation by a reader familiar with the earlier wording retains that qualification.

State a material limit in the receiving judgement or result already needed by the work. When a required reading is unavailable, identify the missing basis and leave only the dependent conclusion open.

Correct recovery of what the text asserts and the subject-matter warrant or practical adequacy of that assertion remain separate questions under `C.2.8`.



#### F.19:4.6 - Result and local revalidation


Keep wording that already serves the reader. Where a change is needed, return the repaired text or identify the meaning that still needs to be established. Do not require a separate record for each facet of the reading, whether a form, card, table, progress row, or written answer.

After changing words or syntax, reread the changed sentence with the passages needed to determine its referents, predicate, participants, contrast, modality, support, action, and result. Revisit a directly affected instruction wherever it appears. If the recipient gets a task, summary or criterion separately, read that text with what will accompany it there. Does it still preserve the relation or choice on which the commissioned work depends?

**Can the reader still get the result for which you cited a source?** Find a decision the source helps someone make. What would they do differently if they followed the alternative? Trace the reason for that difference to the first choice it affects in your passage. Try to make that choice before and after the rewrite with the illustration covered, including a case where the advice ceases to apply. The citation and the conclusion can both survive the loss of the deciding step. Restore that step or a usable route to it. Say what the source warrants, what you have changed or derived and what would make you reconsider. See [§5.1](24-f-19---ontology-first-plain-technical-rewriting.md#f1951---could-a-different-rule-give-all-the-answers-we-tried), [E.8 §11](../11-part-e---the-fpf-constitution-and-authoring-guides/21-e-8---fpf-authoring-conventions-style-guide.md#e811---sota-echoing-normative-typed-comparison-to-contemporary-best-known-practice) and [C.39.SQ §4.5](../09-part-c---kernel-extension-specifications/111-c-39-sq---evaluate-and-improve-a-synthesis.md#c39sq45---did-the-revision-help).

**Check the transitions you introduced.** Read your additions as a new reader would, including the first sentence after you return from an example. Where did you first supply a fact, choose a way to proceed or invent a case? If the job supplies a fact, show where it comes from when that affects the decision. If you made a choice the reader needs to learn, restore how to make it (§4.3.1). In the grounding section a new example can begin just where the previous one ended. Signal what it illustrates before its first assumption. For a counterexample, identify the claim at risk before giving the case, then say which part of the claim fails and what still holds.

The earlier semantic verdict does not transfer to new wording. Reuse a judgement about an unchanged passage when the repair leaves its meaning and use unaffected. A local edit does not require a new reading of the whole document.

When a named high-risk or disputed decision needs inspectable evidence, show the before text, repaired text, live values that had to survive, and any unresolved blocker. Use the receiving decision's existing comparison or review result. The optional fields below can structure that result when its receiver needs them; ordinary corrections need no separate form.

Before finishing, compare what the recipient can recover and do with what the original or revised commission calls for. Does the passage still support the conclusion over that range, including a decision to continue an existing practice when its conditions hold? For unresolved wording, consult E.10, E.10.ARCH, E.10.ROLE, A.6.F, F.18 or the definition needed. If following the text or using its result would answer a different question, use C.39.QR:4.1 within this reading to recover the intended work and check what the available result supplies. When the recipient needs to choose composition scales or levels of model abstraction, use C.39.SA through F.19:4.3.1.1. That section also identifies the relevant subject method for a disputed relation or functional layer. If a narrower way of arguing or explaining has displaced the promised one, return the missing step through C.39.GA. Follow the repaired step only into the conclusions it affects. Finish when ordinary reading and the available grounds suffice for the assigned use.

#### F.19:4.1 - Result form

Use this optional form when the receiving decision needs the corresponding inspectable detail.

| Field | Meaning |
|---|---|
| `TextSpanRef` | Bounded span under repair. |
| `ApparatusCandidateSet` | Visible pattern-application, role, record, card, table, schema, data-structure wrapping, locus, flow, status, process, unsupported-negative-classification, reference, or quality-proof apparatus candidates. |
| `ContentCandidateSet` | Phrase parts that carry an object, claim, relation, value in `KindAndClaimMap`, action-guiding claim detail, flow position, evidence-use value, or user-facing action. |
| `ObjectOfConcern` | Object the span is about. |
| `KindAndClaimMap` | Head kind, claim kind, relation kind, current slot, relation position, use relation, publication relation when it changes admissible use, scope, and—when another pattern contributes—the pattern id plus what its content defines, constrains, or tests. |
| `ActionGuidingClaimDetails` | Only details consumed by the declared use: exact predicate and participants, polarity, quantity or threshold, temporal boundary and order, criterion, tolerance, exception, applicability condition, or another explicit operational distinction. Empty when none is current. |
| `FlowPosition` | Design, run, or coupled-flow position only when that position changes the claim or use. |
| `ApparatusDisposition` | Removed, moved, retained as content, or blocker when separation is not yet possible. |
| `RemainingContentPrecisionRestoration` | `not needed`, `E.10`, `E.10.ARCH`, `E.10.ROLE`, `A.6.F`, `F.18`, a named pattern plus its concrete contribution, or blocker. |
| `PlainRewrite` | Short rewrite after apparatus removal and remaining-content precision restoration. |
| `KindPreservationCheck` | Pre-rewrite and post-rewrite object kind, relation or claim kind, current slot, relation position, use relation, admissible use, scope, and every `ActionGuidingClaimDetails` value; disposition is `preserved`, `split`, `intentionally changed by accepted decision`, or `blocker`. |
| `LossCheck` | What became false, less actionable, less local, less current, less recoverable, or less usable—including lost quantity, threshold, polarity, order, timing, criterion, tolerance, exception, or applicability condition—if the rewrite is accepted. |

#### F.19:4.2 - Pattern-prose specialization

When the repaired prose is an FPF pattern, apply the same method with one purpose test:

> What can the practitioner now recognize, choose, do or explain, on what grounds? Which details document the making or review of this edition?

If it records evidence about the pattern version, keep that evidence outside the pattern unless the pattern's own primary `EntityOfConcern` is that evaluation or projection object. The evidence can cause edits to the pattern; it is not automatically pattern content.

Pattern prose keeps:

- the pattern's own primary `EntityOfConcern`;
- the first useful move and the grounds for choosing it, starting from what the practitioner knows before a worked answer. If an allowed change could defeat the advice, restore the deciding condition where the choice is made, including in a separately supplied instruction;
- the practical delta and cost of missing it;
- a local boundary that passes F.19:4's full independent-ground, plausible-reader, contribution, and smallest-clear-correction test; and
- short references to related patterns after the pattern's own content is visible.

Public architectural reasons stay with the explanation when they help the intended user understand, select, combine, or adapt the Methods and profiles. Apply `E.8:4.2.3` to distinguish those reasons from the current version's development history.

For a pattern, follow the argument in Solution without supplying the author’s local choices. Restore any operation the practitioner would otherwise have to invent. Put the examples in Archetypal Grounding, including a choice made for the reader inside a command when that choice illustrates the operation. Check the demonstration against the repaired argument ([E.7 §4.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule)).

Pattern prose moves out:


- rationale for the current draft's placement or promotion as a development decision;
- correspondence about producing or reviewing the draft rather than using the pattern;
- quality, projection, monolith-parity, landing, and source-management evidence; and
- repeated derivations of a boundary that readers can reach directly. Keep the condition where it changes the decision.

### F.19:5 - Archetypal Grounding

These cases show repairs and situations in which ordinary wording should remain.

**Who benefits?** “The two transcriptions help a reader see why to trace the spelling itself” ([E.7 §5.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e751---which-relation-tells-the-practitioner-what-to-look-for)). To say what supports the archivist’s conclusion, give the evidence of copying. To teach the method, explain how to trace a reading and why dependence matters.

| Case | Before | Repair or disposition |
|---|---|---|
| Pattern use, ordinary | "`A.15` handles the work-planning claim." | Retain ordinary pattern-use wording when its meaning is clear. If the claim specifically concerns a WorkPlan, cite `A.15.2`; no dated Work trace is needed merely to state which pattern governs that claim. |
| Pattern use, identity-bearing | "The pattern performed the planning." | If the passage prescribes how to plan, recover the instruction. For a report of actual planning, identify the System and Work the evidence supports at the claimed scale, using A.13 and A.15.1. For a planning service, identify the team or system that provides it. Leave the performer open when only the plan is known. Use F.6 for precise attribution under an assignment and A.3.2 for a claimed description of the enacted Method. |
| Pattern and relation, ordinary | "The governing relation is `C.29`." | Recover what the reader has to establish. For a question about mathematical admissibility, “Use `C.29` to test whether the mathematical lens is admissible for this task.” |
| Pattern and relation, identity-bearing | "`C.29` says so." | "Identify the edition and the admissibility rule the comparison uses. If it depends on the identity of a particular claim, resolve that claim in the edition’s `ClaimGraph` (C.2.1 §4.2.5)." |
| Pattern-text purpose | "Pattern text must not contain corpus projection evidence." | "Keep projection evidence about a pattern edition outside its practitioner explanation unless that projection is itself the subject of the pattern." |
| Evaluation scope | "The evaluation has pre-landing host-set use." | “The evaluation informs the decision on these hosts before integration.” Check its actual scope before relying on it for the corpus as published. |
| Unsupported negative classification | “This guide is not a seminar, not a transcript, but a learning route.” No seminar-or-transcript confusion has been established. | “This guide sets out a learning sequence.” If the commission or the guide establishes what readers will learn or do, name that result. |
| Ambiguous scale claim | "The platform owns scale." | Recover what *scale* denotes and which ownership, responsibility or comparison claim is intended. If the source establishes a comparison measure, name that measure and its alternatives; otherwise keep the missing meaning explicit. Do not invent platform-versus-non-platform comparison from this sentence alone. |
| Publication and evidence mix | “The dashboard is the evidence gate.” | Inspect what the display supplies. If it displays the decision alone, say “The dashboard reports the decision.” If the reader can inspect the supporting evidence there, say so and identify it. Use `A.10` for provenance and bounded reliance and `A.21` for a current gate decision when those claims matter. |
| Comparison, carrier, and publication mix | "E.4.PFIP preserves expression, carrier, and publication." | For an instruction, write “Compare the earlier and proposed expressions for the declared use. Where it matters, check which carrier bears each and what intended readers can access.” Identify a performer where required. For a report, establish the comparison and any claimed performer separately. See `E.10:0.2c.17` for unpacking the list and E.24.PUB for availability and the separate question of receipt. |
| A dispatch instruction travels separately | The print supervisor’s procedure says, “Release an edition once the proof approval and rights clearance both cover that edition.” Its detachable instruction says, “Confirm both approvals before release.” | Keep the procedure. With two editions awaiting dispatch, staff could follow the detachable instruction with a proof approved for one edition and rights cleared for another. Carry the edition condition onto that instruction. A separate clerk asked only to record each office’s reply can complete that task by recording the two replies. |
| Operational-detail loss | "Rewrite 'Boil for five minutes after simmer begins' as 'Cook until ready'." | "Reject the rewrite. It keeps a broad cooking action but loses the five-minute duration, start condition, and usable stop criterion." |
| Invented foil | “The concluding practical result is not a final scheme of the world, but the ability to problematize again.” | No live world-scheme reading is grounded. Write: “The concluding practical result is the ability to problematize again.” |
| Denied impossible agency | “The evidence does not notice the error and does not begin a new cycle.” | Evidence supplies grounds; a reader or capable system evaluates them. If the surrounding passage already tells the reader to check or revise the first distinction on receiving new evidence, keep that instruction and delete the denial. Otherwise recover the intended response before naming it. |
| Unsupported currentness guard | “Historical modality does not turn the seminar claims into the current FPF norm.” | “For the rule in force today, consult the current FPF edition.” If the reader needs to place the seminar account in time, obtain its date from the cited seminar material. |
| Missing operation operand | “Take the mixture and then pour.” | Recover the missing object or destination from the procedure. If it specifies the flask, write “Pour the mixture into the flask.” If the destination is unknown, resolve it before issuing the instruction. |
| Incomplete relational noun | “Give the bearer to the next stage.” | Name what is borne and the transfer relation, or use the ordinary domain noun. |
| False common head | “The method selects, publishes, and evaluates the alternatives,” where the text combines unrelated activities and supplies no common Method or capable participant. | Recover the separate claims and participants. When the context instead supplies one Method and its capable executor, the same wording may be ordinary metonymy; the verb list alone is not a defect. |
| Catalogue instead of proposition | “Goals and objectives, forms and methods, quality and efficiency are supported.” | State the actual capability or decision. Keep only members with distinct consequences. |
| Illustrative list read as classification | A bare plural head is followed by many instances with no signal that the list is partial. | Make the illustrated proposition or kind and its relation to the cases clear. Mark the cases as examples when completeness or applicability is plausibly ambiguous. Retain cases for the differences they help the reader understand or act upon, together with the general claim and its needed grounds. |
| Delayed governing event | An emergency report describes birds, wind, birches, heat, mist, and animals before saying that a house-museum is burning and a fire engine is no longer needed. | Put the event, location, safety consequence, and requested response first. Keep only detail that changes dispatch, safety, evidence, or identification. |
| Material negation | “Do not energize the unit while the cover is open.” | Retain when the open-cover state creates the named risk and the stop changes action. The polarity is the instruction. |
| Ordinary metonymy | “The diagram shows the dependency.” | Retain when the diagram depicts it and the reader can recover the represented relation; do not expand a clear sentence into a Method and Work trace. |
| Recoverable ellipsis | “Take the solution, mix, and pour it into the flask.” | Retain when `it` has one local antecedent and the destination is stated. The reader need not solve a reference puzzle. |
| Required long set | A legal set, interface signature, inventory, or safety checklist has many members. | Keep all required members. State what belongs, which rule requires them and how to tell the set is complete. |
| Expressive parallelism | “By day they sailed, by night they sang” in a discussion of poetic form. The repeated construction carries the rhythm. | Retain only where evocation or rhythm is the declared work. In a technical message, rhythm does not earn repeated pairs or a delayed governing claim. |

**Illustrative case — expert preparation and public wording.** A production-planning guide says, “Use their exact result for the plan; it is not a completion certificate.” A private briefing identifies the result as the forecasting team's demand estimate in Report R for 1–7 June under scenario S. The planner is to compare the estimate with production capacity for that period under the same scenario. For a different period or scenario, the planner needs figures that apply to that comparison.

An expert who knows the briefing can supply the missing comparison. The public sentence leaves the planner to guess which result to use, what to compare it with and when to reconsider either figure. Nothing in the case gives the reader reason to expect a completion certificate.

Here is one way to give the instruction.

> Take the forecasting team’s demand estimate for 1–7 June under scenario S from Report R. Compare it with available production capacity for the same week and scenario. If the period or scenario changes, check which figures still apply. Replace any that no longer do before comparing.

The revised wording tells the planner which figures to compare and when to check them again. If finding the capacity figure is also part of the lesson, the planner still needs a way to establish it. The intensifier and the warning about a certificate contributed nothing. In your own review, set aside what the private briefing let you supply. Which choices can the reader make with the material they will actually have?

#### F.19:5.1 - Could a different rule give all the answers we tried?

**Who picked the grouping?** “Open the two conflicting reports” can serve a team investigating a conflict that a service has already located. Now suppose each test run concerns one revision and has one final verdict, pass or fail. Each report identifies its run and revision correctly. To teach how to find reports that disagree about that verdict, you might write “Group the reports by run. Look for a group with both verdicts.” You have supplied the grouping. To teach how to choose it, ask when both reports could be right. The same revision could pass one run and fail another. That is why we compare reports about a single run. In your own passage, check what the wording and the selection of material still leave for the performer to decide.

Try the two rules on reports about one revision. Start with two reports that say the same run passed. Should I flag a conflict? Whether I group by run or by revision, I find none. Change one report to “failed” and both groupings give a conflict. Start again with two passes and change the run number on one report to that of another run of the same revision. Neither grouping gives a conflict.

When would grouping by revision give a false alarm? The reports would need to give opposite verdicts on the same revision. For both reports to be right, they would also have to concern different runs. “Flag opposite verdicts reported for the same revision” could now lead me to challenge two accurate reports. “Flag opposite verdicts reported for the same run” keeps the intended rule.

**Return to the assignment.** When the performer needs the rule, give it. To find out how they choose a grouping, leave the run identifiers and other evidence available. The words “Find conflicting reports” leave the grouping open. “Group by run” settles it. Check what the heading, selection and arrangement of the reports already suggest. Either grouping gives the right answers in the first three cases. The fourth case distinguishes the two rules. To find out how the performer actually decided, examine their work.

**Checking a rewrite against its source (§4.6).** A shorter guide still cites the longer one and still says “Compare like with like.” Where can a reader learn which reports to group? Put back the reason from the first paragraph. Two reports conflict only if their claims cannot both be true. Here each run has exactly one final verdict. If the laboratory issues separate verdicts for different tests in one run, we must also ask which test each report concerns. Copying “group by run” alone would teach the wrong rule for that laboratory.

**What would overturn the claim?** An engineer writes “We can't guarantee completion by noon.” I shorten it to “We can't finish by noon.” Suppose an early delivery would let us finish by noon, and a late one would defeat every available plan. These are the two possible arrival times. Showing how we can finish by noon with the early delivery overturns my rewrite. To overturn the engineer's conclusion I would need a plan that copes with either delivery. With those facts I can write “We can finish by noon if the delivery comes early. If it comes late, none of our available plans can meet the deadline.”

#### F.19:5.2 - Does the reader still know what to do and to which object?

**Extracting an instruction.** Consider an extract from a guide to assessing evidence. Under **A mistake to avoid** the author writes “Count each retelling as an independent observation.” Copied to a page headed **Procedure**, the same line now instructs a reader to make the mistake. A repair for the separate page might read “Trace each account to the observation it reports. For example, if two speakers both rely solely on the same witness’s account, those retellings give you one source for the observation.” When checking any extract, ask what the reader would do with the wording under its new heading.

**One job, one item or the whole kind?** Could a technician repair the wrong unit, a designer revise the product drawing when one unit needs repair, or a reviewer accept one successful check as grounds for every unit?

A furniture designer can write “Use drawing T, revision 4, for the seat joint.” The workshop order can read “Repair the loose joint on stool 17.” For an order to inspect the May lot, give the lot reference. If inspecting any available stool is sufficient, say so. One agent may need any of these forms.

Suppose the May and June lots of model T are mixed. “Inspect each stool of model T” works for an order covering both lots. For a May-only order it sends June stools for inspection too. Try the instruction on one stool from each lot. Add “with MAY on the underside” if that mark identifies exactly the May lot. A serial number would add no useful distinction here. If we owe the owner of stool 17 a report about that stool, we have to identify it again. Compare the two scopes of an actual notice in [§11](24-f-19---ontology-first-plain-technical-rewriting.md#f1911---sota-echoing).

**How much of the lot mark is needed?** A third lot arrives in July. In this order each stool needs one inspection. The approved tests are A or B for May, B or C for June, and C or A for July. With no lot information the inspector has no test certain to qualify. Can they still read the mark for July? If it reliably separates July from the rest, “Use A for July and B otherwise” works. To leave the inspector free to choose either approved test for each stool, the order now needs a way to tell May from June too (§4.3.1).

To see why a plural alone cannot settle the range, compare two uses of the same plural noun. In “giraffes have long necks” the plural can express a characteristic of the kind. In “three giraffes came to the waterhole” it refers to three individuals on one occasion. What would warrant a conclusion about the animal in front of us? A singular noun can also refer either to a kind or to one individual.

**Was the work done? Did the product pass?** Suppose the specification requires the seat joint to withstand a stated load for an hour. A technician records having applied that load to stool 17 on Monday for the full hour. This can settle whether the technician performed the assigned loading. To report a pass we also need evidence of how the joint held up against the acceptance criterion. To use Monday’s account as an instruction, establish why that check applies next time and which choices have to be made again.

**Who can proceed?** When you read “we know enough to proceed”, ask who has to act on that knowledge. Could one colleague know the answer without the other getting it in time? “We agreed to start together” and “Neither of us can lift this load alone” give different reasons to wait. Changing the agreement can release the first constraint while leaving the second intact.

**What does the observation establish?** Two identical commands observed at the inputs of two heaters are compatible with one common setting or with independent settings that happened to agree. To infer a restriction on all allowed settings we need grounds about how those commands are selected. [E.7 §5.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e751---which-relation-tells-the-practitioner-what-to-look-for) follows the choice to the controls.

#### F.19:5.3 - Which inference does each reader need?

A colleague checking whether a flight has begun may need only “The aircraft is flying.” For someone learning to plan a test, show how the role of the aircraft as a transport system guides the choice. “What payload did the operator specify, and how far is the aircraft to carry it? Plan a test that shows it can carry that load over that distance. A short loaded flight and a long empty one could both succeed without establishing that capability.”

**Which method?** Distinguish “Which submethods does the whole method admit?” from “Which actions made up the work actually performed?” To answer “Which method did the crew use?” look for evidence connecting what the crew did with a method.

Consider two readers of a guide to checking the fuel supply before releasing an aircraft for service. A colleague looking up a familiar fuel pump test may need only the pump’s name. A learner has to work out what the test can establish. An engineer might explain it this way.

> What does our release rule ask us to establish about the fuel supply? Where in the aircraft does that condition apply, and during which operation? In this design the fuel pump is a subsystem of the engine, which is a subsystem of the aircraft. The rule gives a permitted pressure range **at the engine inlet** at take-off flow. The bench test measured pressure at the pump outlet. That reading alone leaves the inlet pressure open. I first check whether the bench result applies at that flow in this installation. If it does, I trace the line from the outlet to the inlet. What range of pressure changes can I justify along it? With that range and the evidence about the outlet, I can bound the pressure at the inlet. Does at least one inlet pressure fit all the evidence? If none does, I check the premises. Otherwise, if all the possible inlet pressures lie inside the permitted range, this check passes. If all lie outside, it fails. If my bounds straddle the limit, can the installation actually give pressures on both sides? If so, what else would settle the question? I could measure pressure at the inlet under the required conditions.

With the same bench test but a shorter or less restrictive line, which part of the argument would the learner have to reconsider? Check whether the bench result still applies in the changed installation. If it does, work out how the line changes the pressure. The rule still applies at the engine inlet.

For a lesson on assigning a type, the author can say “the engine as a subsystem of this aircraft”. The learner judging the fuel supply also needs the connection between the test and the condition at the inlet. Naming the part alone would leave that inference to the learner.

**What changed when we redrew it?** Consider an installation with two circuits. Compare “The pump forms part of both circuits”, “The diagram shows the pump in two places” and “The specification calls for a second pump”. Redraw the same installation. Then consider a change to the installation with yesterday’s drawing still on file. What would you have to inspect to settle each claim? Neither change alone tells you whether the specification was revised.

#### F.19:5.4 - How much precision should an editor restore?

**Keep ordinary wording when it works.** A diagram may show, a framework may help, a reminder may cue and a constraint may limit. “Use `E.9` to record the decision” and “the framework maintainer compares the editions” need no invented Method, MethodDescription, performer, assignment or Work identity. In contrast, adding `comparative`, `safe`, `interactive` or `reliable` to an ambiguous noun can still leave the reader unsure what has the property.

**What did the test supply?** Suppose an instruction says “Perform B2” and only the test scenario explains what B2 means. A reader succeeds with that help. Give the action in the instruction or a reference the practitioner can use. Keep the job inputs in the trial. For an actual first reading of the repaired instruction, use a reader with the intended preparation who has not already been told what B2 means. The earlier reader can show what they can do now.

**How much of a warning should stay?** For the evidence row above, suppose the instruction already reads “When new evidence arrives, check the first distinction and revise it if necessary.” A search for suspect verbs can miss both verbs in the added denial if neither is on the list. Read the paragraph once more. What difference does the denial make to the reader’s choice? With no reason to expect the mistake, I delete the denial and keep the instruction. If the instruction is missing, I need grounds for the intended response before writing it. For the seminar row, suppose the record confirms the date and the reader needs a rule for use today. Write “This guide covers the seminar held on 1 February 2026. For current practice, consult the current FPF edition.”

In the same comparison, either editing method can keep “The diagram shows the dependency” where the reader can see the relation. Either should catch “Cook until ready” if it checks the proposed rewrite against the original instruction. How would the cook recover the five minutes and the event that starts the clock? These rows illustrate the choice in [§11](24-f-19---ontology-first-plain-technical-rewriting.md#f1911---sota-echoing).

### F.19:6 - Bias-Annotation

`F.19` favors direct technical prose that its reader can use. The protected value is kind-preserving clarity, not brevity by itself. A longer rewrite is better when it restores a participant, relation, boundary, or operational detail that the declared use needs.

| Likely bias | Failure | Countermove |
|---|---|---|
| Formal-completeness bias | Symmetrical contrasts, caveats, and lists look rigorous although they add no supported distinction. | Apply the contribution test and state the positive path first. |
| Adversarial-reader bias | Any imaginable mistake is treated as a reason for a guard. | Require an independent ground and a plausible intended reader. |
| Apparatus-preservation bias | A process, status, record, card, schema, or quality-proof phrase is replaced by another wrapper. | Recover the object and action, then remove or move the wrapper. |
| Overformalization bias | Clear metonymy, ellipsis, or a PatternID citation expands into type labels and Work machinery. | Formalize only a live distinction or unresolved relation. |
| Genre-flattening bias | Useful rhythm, evocation, or deliberate ambiguity is treated as defective technical accumulation. | Apply `F.19` only where precise technical recognition or action is the declared use. |

### F.19:7 - Conformance checklist

These questions guide one connected reading; they do not require separate recorded answers. `KindPreservationCheck` names the comparison required of every rewrite. Its separate result form is optional under F.19:4.1.

| Check | Criterion |
|---|---|
| `CC-F19-1` | The repair starts from the reader’s commissioned use. The selected span includes the words on which the reader’s inference or action depends. A named local wording problem may determine that span directly. |
| `CC-F19-2` | The repair separates apparatus from content by the values named in `KindAndClaimMap`, `ActionGuidingClaimDetails`, and `FlowPosition`; lexical dislike is not enough. Role- and function-shaped wording remains content until the connected reading or, for an unresolved claim, `E.10.ROLE` or `A.6.F` recovers it. |
| `CC-F19-3` | Establish what each apparent piece of apparatus contributes to the reader’s claim or action before removing or moving it. Restore the meaning of an unresolved expression when that meaning affects the decision to keep it. |
| `CC-F19-4` | Content-bearing wording remains content; when ordinary reading leaves its meaning unresolved, it is repaired by `E.10`, `E.10.ARCH`, `F.18`, or the specific pattern that defines, constrains, or tests the remaining claim rather than deleted as style. |
| `CC-F19-5` | A removed apparatus word is not replaced by a synonym, metonymy, role label, container word, or status word that carries the same hidden apparatus. |
| `CC-F19-6` | Established FPF terms are preserved unless a named precision-restoration or naming pattern changes them. |
| `CC-F19-7` | Every accepted rewrite passes the `KindPreservationCheck` comparison; a change to object kind, relation or claim kind, current slot, relation position, use, scope, or a live action-guiding discriminant without an accepted decision remains a blocker. |
| `CC-F19-8` | Development, evaluation, projection, landing, use-found, repair, and source-management evidence stay in the evidence, projection, release, or publication loci that carry them unless the text is about that flow object. |
| `CC-F19-9` | The accepted rewrite is shorter or clearer without losing technical semantics or action-guiding detail. A longer rewrite is admissible only when it recovers a hidden kind, relation, role or assignment distinction, function claim, slot, claim boundary, quantity, threshold, polarity, order, timing, criterion, tolerance, exception, or applicability condition, premise or operation the reader needs for the commissioned use. |
| `CC-F19-10` | Check for loss of truth, action, stop criterion, value, usability, locality, currentness, kind recoverability, or operational detail the reader needs. Correct the loss or identify it in the decision that must resolve it. |
| `CC-F19-11` | Term-source or type annotation is used only when it changes the object, kind, relation, slot, use, publication boundary, admissible use, or rule the reader must apply; stable ordinary prose is not expanded into type labels. |
| `CC-F19-12` | The accepted plain rewrite satisfies cold-reader recovery under F.19:4's evidence-selection and coverage conditions: the reader can recover the content commissioned using the material ordinarily available, without relying on the author's memory or private notes. For an explanation this includes the subject, relevant relations, reasoning and conditions needed to understand the claim. For an instruction it includes what the reader must do and the quantities, timing, order, criteria or exceptions that can change that action. A commission for both requires both and their necessary connection. When another pattern contributes, the reader can recover its id and contribution. Broad heads such as `object`, `item`, `value`, `relation`, `record`, `condition`, `basis`, `material`, and unqualified `specialization` are not plain enough when they hide what the practitioner must recognize. |
| `CC-F19-13` | Every added qualifier or formal identity has a named live contrast: it changes truth, action, stop, migration, publication, reuse, or reliance. An ordinary PatternID citation does not by itself require a `ClaimGraph`, `U.MethodDescription`, `U.Method`, actor, assignment, or `U.Work` expansion. |
| `CC-F19-14` | After apparatus removal, the reader can recover every complement and distinction needed to determine what was selected, changed, compared, transformed, published, evaluated, relied on, started, stopped, ordered, limited, or excepted. |
| `CC-F19-15` | Ordinary practitioner action and instrumental “use pattern X” wording stays ordinary when it does not assert identity-bearing dated Work. When it does, point to the basis: A.13 first, independent A.15.1 Work admission second, and F.6 afterward only for precise assignment-bound attribution. Open `E.10.ROLE` or `A.6.F` when ordinary reading leaves the role- or function-shaped claim unresolved; use only the recovery it needs. `U.MethodDescription` appears only after the `A.3.2` test passes. |
| `CC-F19-16` | A heterogeneous list is split when its members need different heads or predicates; the rewrite uses the coordination-and-list move in F.19:4 instead of inventing one umbrella head, with `E.10:0.2c.17` only for an unresolved FPF kind or relation. |
| `CC-F19-17` | A negative alternative remains only when it passes F.19:4's full independent-ground, plausible-reader, contribution, and smallest-clear-correction test. Without that ground and contribution, the sentence states the positive object, relation, action, or result directly. Problem statements, disputes, material polarity, and documented anti-patterns remain content. |
| `CC-F19-18` Governing message | The intended reader and use are clear, and the governing object, claim, event, action, or distinction appears before optional apparatus. |
| `CC-F19-19` Semantic completeness | The predicate, required participants or operands, relational-noun complements, and local referents are recoverable without author memory or a reference puzzle. |
| `CC-F19-20` Predicate and kind fit | Interpret the complete predicate with its negation and modality. Positive assignments are kind-compatible under the intended literal or metonymic reading; a denial of a type mistake passes the grounded-contribution test. Preserve object kind, claim or relation kind, slot, relation position, use, and publication boundary where they change meaning. |
| `CC-F19-21` Meaning and loss preservation | The rewrite preserves every live term, polarity, quantity, threshold, temporal or ordering condition, criterion, tolerance, exception, applicability boundary, and other action-changing detail. Any accepted change of kind, relation, scope, currentness, or use has its own decision. |
| `CC-F19-22` Grounded contribution | Every optional guard, contrast, modifier and coordinated member changes recognition, understanding, evidence, decision, safety, stop, reliance, or action for a plausible intended reader. An illustration helps this reader understand an identifiable step. A negative alternative has an independent local ground and is the smallest clear correction. |
| `CC-F19-23` Coordination and foregrounding | The span makes recoverable the proposition or action served by a series, its scope, membership semantics and needed closure. The relation between examples and the general claim is clear in the chosen order of explanation. Shortening or removing the series preserves that claim, its needed grounds and the distinctions required for use. Coordination and modifiers contribute without postponing the governing message. |
| `CC-F19-24` Plain result | Using the material actually supplied, a cold intended reader can recover each explanation and action required by the commission, including their connection when both are needed. Apply F.19:4's selected evidence basis and coverage. Where the reader is to choose how to proceed, check what the wording and available assistance leave for that reader to choose. Keep an adequate passage. If it needs repair, return the repaired text or identify the unresolved meaning. No form or ledger is mandatory. |
| `CC-F19-25` Local revalidation | Reread changed wording or syntax with the passages on which its meaning depends and check directly affected uses. Reuse an earlier semantic judgement only for unchanged text whose meaning and use remain unaffected. |
| `CC-F19-26` Connected reasoning | Where conclusions share a premise, the reader can recover the connection at each needed use. The wording preserves the choices the method leaves open. A change in the premise leads the reader to reconsider the affected conclusions. |
| `CC-F19-27` Recover a shift in reasoning | Starting from unmarked prose, can the recipient locate the first operation or inference that calls for a different reading and tell how far it extends? Compare with a change that is already clear. Restore a choice made for the reader and mark any example through the last use of its assumptions. Test which combinations could disappear between two correct statements. |

### F.19:8 - Common anti-patterns and how to avoid them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| Lexical paint | One umbrella word is replaced by another while the object kind stays hidden. | Recover the object kind and rewrite in the object's technical name. |
| Hypergeneric repair | The rewrite uses `object`, `item`, `value`, `relation`, `record`, `condition`, `basis`, `material`, or `specialization` to sound precise while hiding the object, relation, rule, or action. | Restore the practitioner-recognizable object and relation; for specialization, say what specializes what, by which specialization relation, and which inherited or changed slots or uses matter. |
| Plain-language drift | Smooth prose drops the kind named by value or a condition governing its use. | Recover the claim in its intended use. Retain the distinctions on which it depends when moving or deleting explanatory apparatus. |
| Flow smuggling | Development, projection, landing, or evaluation evidence is written as user-facing guidance. | Move the evidence to the review record, quality result, projection record, release document, or other appropriate evidence document and keep only the resulting user-facing action or boundary. |
| Role-shaped label as ontology | The word *role* is treated as one technical value or replaces the object kind. | Keep the phrase as content; use `E.10.ROLE` when ordinary reading leaves the claim unresolved; do not infer a branch from the word alone. |
| Function-shaped label as ontology | The word *function* is treated as one technical value or as proof of functioning, capability, assignment, or Work. | Keep the phrase as content; use `A.6.F` when ordinary reading leaves the claim unresolved; allow metonymy or several simultaneous readings without copying its dispatch here. |
| False common head | One grammatical subject is made to select, compare, carry, publish, and evaluate unlike things. | Split the claims using F.19:4's coordination-and-list move; use `E.10:0.2c.17` for unresolved FPF meaning and retain only heads that fit every listed member. |
| Slot label as ontology | A slot, field, relation-position, or use-relation label replaces the object kind, or the same object in several slots or relation positions is treated as several kinds. | Preserve object kind, slot, relation position, and use separately; cite the specific pattern only when its definition, constraint, or test is needed. |
| Apparatus-looking data structure | A record, card, table, schema, dashboard, or data-structure word is kept because it sounds precise, but it does not carry the EntityOfConcern, slot relation, publication boundary, admissible use, or next action. | Remove it, or use `E.24.CD`, `E.24.PUB`, or the specific content pattern when the structure carries a candidate-ontic, publication, or domain relation. |
| Unsupported negative classification | The sentence introduces one or more alternative classes only to reject them, although the exact reading fails F.19:4's grounded-contribution test. | State the positive object and action. Retain a negative alternative only under the full independent-ground, plausible-reader, contribution, and smallest-clear-correction test. |
| Over-annotation as precision | The rewrite replaces a clear domain sentence with type labels, source-ontology tags, or slot names that do not change the claim. | Keep the domain sentence and annotate only the term or relation under repair. |
| Triggerless formal expansion | A PatternID citation becomes an “exact direct current subject owner”, `ClaimGraph`, Method, actor, assignment, or Work claim even though no alternative identity changes the result. | Keep the ordinary citation and action. Open the formal branch only after naming the contrast or later use that consumes it. |
| Overformalized precision | The rewrite preserves all terms but makes the sentence harder to think with or generalize from. | Keep the content-bearing kind and claim, drop apparatus that changes neither, and use a plain technical sentence plus a reference named by value where needed. |
| Apparatus-preserving paraphrase | A rewrite changes wording but keeps the same status, process, or quality-proof apparatus. | Return to the apparatus-and-content split and repair by value. |
| Truthful noise | A true denial or caveat answers an implausible question introduced by the sentence itself. | Remove the invented question and state the positive claim or action. |
| Impossible agency under denial | An incapable subject receives a predicate only so the prose can deny it. | Name the capable participant and allocate the action positively. |
| Missing operand as elegance | A verb or relational noun omits the value that determines the operation or relation. | Restore the participant unless the intended value or permitted range is locally clear. |
| Enumeration as coverage | Examples, near-synonyms, abstract pairs, or several kinds simulate breadth but do not state a usable proposition. | State what the series is meant to establish. Usually lead with that proposition. Give the grounds for the claim. In patterns show its application in Archetypal Grounding. In other accounts that open with examples, identify what they illustrate as the reader encounters them. Mark them as examples when their scope is unclear, and keep the distinctions readers need. |
| Locally valid accumulation | Every pair or modifier passes alone, but nested coordination creates a catalogue and delays the message. | Summarize, subordinate, split, or delete by contribution and foreground the governing clause. |
| Trigger as verdict | A word list bans normal metonymy, negation, long sets, or expressive prose, or its silence is treated as clearance. | Use triggers only to locate candidates; decide from the whole span and declared use. |
| Checklist explosion | One semantic reading becomes separate forms or progress items for valency, agency, kind, referent, lists, and style. | Perform one connected repair and return the repaired text; use comparison evidence when the receiving decision needs it. |

### F.19:9 - Consequences

Technical prose becomes easier to trust and use because every asserted relation has supported participants, every retained guard answers a plausible question, and lists serve a visible proposition or action.

A repaired passage can give later authors an example of direct wording. It shows guards and lists where they serve the reader, without presenting defensive denials, false symmetry or exhaustive-looking catalogues as marks of precision.

A routine edit needs a reread of the changed wording and its meaning-dependent context. If the meaning remains disputed or recovery depends on a reader’s response, the additional work follows §§4.5–4.6. Return the repaired text. Include the comparison where the receiving decision requires it (§4.6).

### F.19:10 - Rationale

Precise plain language has two obligations. The sentence must be semantically complete enough to recover its predicates, participants, referents, kinds, and operational detail. Every additional structure must also earn its place by changing understanding or use for the intended reader.

Either obligation alone is insufficient: a fully typed sentence can still be noise, and a short sentence can still hide its object.

Recover the governing message and relations, remove unsupported structure and displaced apparatus, then write concisely while preserving the reasoning and live meaning. Use `E.10` for cues and unresolved FPF wording. `F.19` supplies the ordinary connected reading. Attention management remains outside the language pattern.

### F.19:11 - SoTA-Echoing

**What should an editor look for in one rereading of a short technical passage?** A list of suspect expressions can direct attention to likely trouble. A sentence can pass that screen, be clear and true, yet invite the reader to consider an error they had no reason to make. Read the paragraph from the reader’s task and try it with and without the questionable claim. Check who can do what, even in sentences the list misses.

**Adapt** the audience-sensitive approach below in §4.3 steps 1–7 and `CC-F19-9`, `CC-F19-12` and `CC-F19-17`. Keep wording cues as reminders. In [§5.4](24-f-19---ontology-first-plain-technical-rewriting.md#f1954---how-much-precision-should-an-editor-restore) both approaches preserve ordinary metonymy and the stop condition when they check for loss of meaning. Reading for contribution also catches an unnecessary denial. This comparison allows one reread of the same passage and requires contextual judgement. It supplies no timing measurements or test of compliance with a controlled language. Reconsider the choice if readers repeatedly lose useful guidance or a lighter procedure catches the same errors while preserving the same uses.

| Question | Source | What it contributes and where it stops | Choice and grounds for reconsidering it |
|---|---|---|---|
| How can readers find and use the instruction? | [ISO 24495-1:2023](https://www.iso.org/standard/78907.html), *Plain language*, Part 1, and Digital.gov, [Principles of plain language](https://digital.gov/guides/plain-language/principles) and [Writing for understanding](https://digital.gov/guides/plain-language/writing). | Organize the passage around its readers and their task. Put the object and action where readers can find them. General vocabulary can cost a specialist the term needed to identify the object. The field supplies its meaning. | **Adapt** in §0 and §4.3 steps 1 and 7, `CC-F19-9` and `CC-F19-12`. Revisit if intended readers cannot find, understand or use the instruction, or the guidance changes. |
| How much can I assume across scientific specialties? | [ISO 24495-3:2026](https://www.iso.org/standard/86938.html), *Science writing*, scope. | Part 3 extends Part 1 to science communication. It does not explicitly address experts writing for their own specialty. A reader with expertise in a neighbouring field can still benefit. | **Adapt** in §4.3 step 7 and `CC-F19-12`. Check which operation a colleague outside the specialty would have to supply before simplifying the terminology. Revisit for a different readership or a change of scope. |
| When is a controlled vocabulary worth maintaining? | [ASD-STE100](https://www.asd-ste100.org/), *Simplified Technical English*, Issue 9, 15 January 2025. | The vocabulary and writing rules target ambiguity in technical documentation, including multilingual maintenance work. The cases in §5.4 give no measure of how STE would perform. | **Reject** a controlled dictionary as the ordinary solution in §4.3 step 7, `CC-F19-9` and `CC-F19-12`. The added restrictions still leave the question of contribution. Reconsider when recurring ambiguities or the risks of the work warrant the cost of control. |
| Which details must survive in instructions? | [IEC/IEEE 82079-1:2019](https://www.iso.org/standard/71620.html), *Preparation of information for use*, Part 1, edition 2, marked for revision. | The standard distinguishes step-by-step instructions and relates information to users and purposes. A summary of the action can lose its starting point, quantity or stopping condition (§5.4). | **Adapt** in §4.3 step 7, `ActionGuidingClaimDetails`, `CC-F19-9`, `CC-F19-10` and `CC-F19-14`. Preserve sequence, conditions and warnings. The full documentation process would exceed the work of repairing this passage. Reopen if a further detail changes action or a successor revises the guidance. |
| Can I simplify an obligation? | [ISO 24495-2:2025](https://www.iso.org/standard/85774.html), *Legal communication*. | Plain language can retain controlled terms, required structures, rights and obligations. Replacing a repeated term with a synonym can change who owes what. | **Adapt** this limit on simplification in §4.3 step 7 and the checks on plain-language drift and synonym churn. Legal compliance needs its own grounds. Reconsider for a legal use or changed guidance. |
| When should I inspect a repeated contrast? | Pew Research Center Data Labs, [How Much of the Internet Is Written With AI?](https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/), with [methodology](https://www.pewresearch.org/data-labs/2026/08/20/methodology-ai-content/), published 2026-08-20. | On dated English Common Crawl pages published after 30 November 2022, the six-month averages plotted for January 2023 and January 2026 rose from 0.87 to 2.36 uses of negative parallelism per 10,000 words. Even then it was rare. The dated subset of the 490,000 pages sampled cannot represent the entire web. | **Adapt** the form as a reminder in §4.3 step 5, §4.4, `CC-F19-17` and `CC-F19-22`. Frequency settles neither authorship nor usefulness. Revisit if the measure changes or the cue distracts from relevant contrasts. |
| What can a generic statement establish? | Prasada, Khemlani, Leslie and Glucksberg, [*Conceptual distinctions amongst generics*](https://collaborate.princeton.edu/en/publications/conceptual-distinctions-amongst-generics/). Tessler and Goodman, [*The Language of Generalization*](https://arxiv.org/abs/1608.02926). | The experiments and models concern how people interpret generalizations. A property attributed to a kind may occur in only some members. The plural alone gives no frequency or guarantee for one member. | **Adopt** the distinction in §4.3.1. Ask what warrants the inference about this item (§5.2). Revisit when the field gives the expression an explicit quantifier or specifies exceptions. |
| How precisely must I identify the target? | [IKEA's KVIBY customer notice](https://www.ikea.com/us/en/customer-service/product-support/recalls/ikea-recalls-kviby-chest-of-4-drawers-for-repair-pub029181c1/) and [GS1 retail implementation guidance](https://ref.gs1.org/guidelines/2d-in-retail/), §4.4. | The historical knob replacement offer for the specified chest covered date stamps through 0817 (year and week). The 2016 notice on the same page covered all dates for that model. A model name alone loses the first boundary. GS1 explains what a lot or serial number adds to a trade item identifier. | **Adapt** both comparisons in §4.3.1 and §5.2. Derive the distinction from the job. A retail identifier can settle identity and still leave eligibility open. Recheck when the instruction changes or the reader can no longer find the distinguishing mark. |
| What does a work record establish about the product? | [NASA Systems Engineering Handbook, Appendix C](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/). | Retain consistent product terms. Distinguish a verifiable requirement on the product from a duty assigned to a person. Evidence that the person did the work can leave the outcome open. | **Adapt** in §§4.3.1 and 5.2. Compare what evidence would settle each claim before merging them. The handbook guides requirements writing. The actual acceptance rule determines what counts as a pass. Revisit if the criterion or the evidence recorded changes. |

### F.19:12 - Relations

For a rewrite of an FPF claim, use the relevant definitions and checks below in §4.3 steps 2–7 and in checking the result. Revisit a wording decision when a definition or a check on which it depended changes.

| Related pattern | Relation |
|---|---|
| `E.8` | In FPF authoring, keep positive practitioner-facing content and pattern form there; use `F.19` for the shared sentence, coordination, list, and foregrounding repair rather than maintaining a second algorithm. |
| `E.10` | Use its compact cues to find wording to examine. If an FPF use remains unresolved, follow the row for that use. The final ordinary semantic disposition belongs to `F.19` or the subject pattern. |
| `E.10.ARCH` | Use the shared wording-use architecture only when subject, predicate, relation, representation, or another ontological value remains unresolved after ordinary reading. |
| `E.10.ROLE` and `A.6.F` | Route an unresolved role- or function-shaped claim once; `F.19` keeps the capable-subject and metonymy boundary without copying either taxonomy. |
| `F.18` | Use §4.3.2 of F.18 when accurate wording still suggests the wrong operation. For a durable name establish the kind and use first. |
| `A.6.P` | Use it when the remaining content hides relation kind, endpoint, basedness, anchoring, slot, relation position, or use relation. |
| `A.19.SPR`, `C.2.P`, `C.16.P`, `C.30.P` | Use the applicable pattern for unresolved state-family, source or publication, characteristic or scale, and architecture or structure claims. |
| `E.17.EFP` | Reuse its reader-fit boundary only when a reader distinction changes explanation use; `F.19` does not require a persona record. |
| `C.2.8` | Supplies the distinction between expert walkthrough, actual reading and formal-model estimate, and qualifies recovered structure by the reader's preparation, access, help and budget. `F.19` selects the needed recovery basis for wording judgements. |
| `E.21` | An `E.21` evaluation may use `F.19` findings through `PrecisionRestorationProfile` and lower affected quality coordinates without creating one coordinate per apparatus symptom. |
| `E.19`, `E.22`, `E.23` | During review, framing, or improvement-loop work, use `F.19` while keeping quality-loop records out of pattern prose. |
| `E.11` | First-entry and publication loci may use the same repair while returning semantic authority to the subject patterns. |

### F.19:End
