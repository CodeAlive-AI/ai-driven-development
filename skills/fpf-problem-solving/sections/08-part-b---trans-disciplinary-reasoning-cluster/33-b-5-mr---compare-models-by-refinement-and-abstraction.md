## B.5.MR - Compare Models by Refinement and Abstraction

> **Type:** Method pattern
> **Status:** Stable

### B.5.MR:1 - Problem frame

**Use this when** you need a model to determine something left open by another model, or need an abstraction that leaves some determinations open while retaining a useful conclusion. The practical question is which answers remain admissible and which conclusions can still be used. Two specifications of a design, two accounts of a method or two editions of the rules for constructing a model can each raise that question.

A useful first result identifies the inquiry, the assertions preserved and the answers admitted by each model. For refinement establish a surviving completion and preservation of the earlier assertions (§4.2). A strict refinement for this inquiry also excludes an earlier admissible answer. For abstraction run the preservation test in reverse. A strict abstraction also admits an answer excluded before, so reconsider any conclusion that depended on that exclusion. When deciding between theories that answer different questions, B.5.TC helps identify a comparable use. When the change is in the actual system, examine the changed system directly.

### B.5.MR:2 - Problem

More detail can narrow a choice, leave the answer unchanged, or contradict an earlier commitment. Omitting detail can leave the same assertions recoverable or lose a premise the reader needs. A change of wording, a new unit or a newly chosen discipline may also change what the reader takes the question to mean. How can the reader construct and compare models while establishing what each change permits them to infer?

### B.5.MR:3 - Forces

A practitioner needs a comparison in ordinary terms. A consequential claim of preservation must cover all remaining possibilities. Model editions can use different representations. An apparent exclusion can arise from dropping a difficult case, changing the meaning of a quantity or switching from a design condition to a report of actual performance. An abstraction can serve a wider inquiry while losing a conclusion needed for a particular decision.

### B.5.MR:4 - Solution

Begin with one question that both models answer. Which designs, executions or other alternatives does each model admit? To refine a model, choose something it leaves open. Show that at least one alternative remains and that every remaining alternative satisfies the earlier assertions under the chosen interpretation. To abstract a model, decide what to leave open and apply the same test with the starting model on the concrete side. The answers tell you whether the difference is strict and which conclusions still hold.

#### B.5.MR:4.1 - Recover the assertions and the answers left open

Identify the modeled entity or the range of candidate applications left open, the inquiry, and the conditions under which each answer will be read. Keep the force of the claims explicit when it matters. Permitted values, predicted values and observed values answer different questions. For a claim-bearing model recover its content, EntityOfConcern and effective interpretation under C.2.1. For a physical model establish which observations on it warrant which inference about the target. PHY.1 in Physical Thinking gives the similarity conditions for transferring a selected observable across changes of scale or operating conditions.

Recover what the model asserts about the participants: which quantities may vary, which relationships must hold, which designs qualify or which performances a Method permits. The relevant subject Method supplies their types and grounds. A stated condition may be an assertion of the model or an assumption under which it applies; distinguish these when they change the answer. If the expression leaves its assertion unrecoverable, use F.19 before treating it as a model at a higher abstraction level.

A **completion** is one way of settling what the model leaves open for this inquiry while satisfying its assertions. A candidate design, a possible behavior or a structure satisfying stated axioms can serve as a completion. The inquiry determines what answer can be read from it. Several different designs can give the same answer. A completion need not have been observed, built or authorized for use. Two models may allow the same outcomes yet assign them different probabilities. To preserve a lower bound on the chance of an outcome, check that every remaining distribution meets it under the same conditions. If the use requires the exact probability fixed by the earlier model, or the new model must refine it, preserve that value. A range of probabilities can still preserve a lower bound.

#### B.5.MR:4.2 - Test preservation and strictness

Identify the completions each model admits. Call the proposed refined model C and the model whose assertions it must preserve A. When their languages or detail differ, explain how every completion of C is read in the terms used for A's answer, and why that reading serves the inquiry. Test that a completion of C exists and that each completion of C, so read, satisfies A's assertions. When these tests hold, **C refines A**, and **A is an abstraction of C**, for this inquiry and interpretation. The two names give converse directions of the same comparison.

This relation includes equivalent answers. To establish **strict refinement**, also identify an answer admitted by A that no completion of C can produce. Only with this strict difference call C **more concrete** than A and A **more abstract** than C. Show a surviving completion of C so that exclusion cannot be attributed to inconsistent assertions. See [§5](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr5---archetypal-grounding) for a strict change that leaves a guarantee intact.

If a model admits no completion, examine which assertions make it infeasible. If both models admit none, neither supplies a feasible answer. When each admits at least one completion, equal sets of observable answers establish agreement for this inquiry. If each admits an answer the other excludes, the models are incomparable by refinement. They may still share answers. If they share none, their assertions conflict under the common reading. When feasibility or the correspondence is unknown, identify what would settle it.

To express the order, write **C ⪯ A** for “C refines A”. In a common interpretation, let S(M) be the nonempty set of completions satisfying model M. Then C ⪯ A exactly when S(C) ⊆ S(A). On model descriptions this is a preorder: distinct descriptions can preserve one another. On the distinct sets of completions it is a partial order by inclusion. Reading it in reverse gives abstraction. A proper inclusion can still leave all the inquiry’s answers available. For a strict step *for that inquiry*, identify an answer the restriction removes.

Within a chain of models that pass the feasibility and preservation tests under a common interpretation, models that admit the same answers share a level for this inquiry. On different branches, models can give the same answer and impose incompatible constraints. Test preservation separately for the pair in question. A different inquiry can distinguish models the first one treated alike. Before composing comparisons across languages, establish how their interpretations compose.

**Can we refine the parts separately?** Suppose the whole admits exactly the combinations satisfying the parts’ assertions and the [conditions linking them](../09-part-c---kernel-extension-specifications/102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm42---test-the-joint-conclusion). If each part preserves its earlier assertions and the links are unchanged, every new combination still qualifies. There may be none. Exhibit a joint completion. Recheck the whole if the links change or if a rule compares the alternatives to select one. Removing a competitor can change the selection.

A claim of greater accuracy needs a reference and an error criterion. A bound can establish accuracy against a mathematical reference. For a claim about accuracy on an actual system, use observations under the relevant conditions. Refinement alone supplies neither empirical accuracy nor evidence of actual performance.

##### B.5.MR:4.2.1 - Refine a model for a further decision

Choose a value, design decision or permitted performance the next decision needs settled. Obtain grounds for binding it and apply §4.2. An added assertion may already follow. If the new model admits a previously excluded answer or contradicts an earlier assertion, reconsider the claim of refinement.

**What do we need to find out?** Keep the earlier answer fixed. For an exact answer, look for two completions giving different answers to the next question. To choose one action, can you find, for every candidate action, a completion that would defeat it? If so, no action will work throughout, even if each pair of completions allows some common action. Which further assertion would rule out the difficulty? Find out who can establish it for the relevant occasion. If it is a constraint you can impose, check what still qualifies after imposing it. A prescription and evidence of its fulfilment can settle different questions ([§5.1](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr51---does-the-stock-total-settle-the-issue)).

**Which restriction would let us offer a method?** Keep the success criterion fixed. Narrowing the range of possible situations can enlarge the choice of methods guaranteed to work (C.39:4.3.5). Restricting what your generator can produce can remove a suitable method.

Suppose you can specify any nonempty subset of a finite range S and must choose one method before learning which situation will occur. For each of the finitely many methods you can supply, find its range of success R within S. A restriction to nonempty T works with that method exactly when `T ⊆ R`. Find **all the maximal ranges** without trying every subset. Keep the nonempty ranges that no other method’s range strictly contains. Each works as it stands. Every feasible T fits in one of them, since the family is finite. If only some restrictions can be imposed, find the maximal permitted subsets inside each range before comparing them.

To support one specified range T, try a method you have. Seek a case in T where it fails or a bound establishing success throughout T. Keep the method with the argument. When comparing many implicit ranges, an unresolved inclusion cannot justify discarding a method. Before losing access to a generator, compare the ranges for methods you can still build. A discarded range may now be maximal. If S describes existing conditions, excluding a case calls for evidence. See [§5](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr5---archetypal-grounding) for a change in what the generator can supply.

##### B.5.MR:4.2.2 - Construct or select an abstraction

Which conclusion, choice and grounds must remain available? Hold the proposed summary fixed and vary everything it leaves open, including how the parts fit together. If two completions require different answers, find what the summary concealed. An exact answer can be recovered from the summary alone only if it is constant throughout each such group. If it is, assign that answer to the group. For actual use, how can the recipient obtain it from the summary in time? To choose an action it can suffice that the group admits one action that works throughout. To justify the choice, preserve the premises from which that guarantee follows.

**Could I still make the change?** A design can remain admissible while the only way to reach it has disappeared. Compare the permitted changes from the same starting model. [Trace the updates](../09-part-c---kernel-extension-specifications/102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm44---reopen-only-the-dependent-conclusions) to see which alternatives you can still reach. If you must be free to revise again in any order, [compare what the editor must leave possible after every further revision](../09-part-c---kernel-extension-specifications/103-c-37-mm-ie---design-independent-edits-through-related-views.md#c37mmie41---what-must-come-back).

Apply §4.2 with the starting model as C and the abstraction as A. Include every new possibility A admits, even one with no counterpart in C. Try the omissions together. If either of two grounds alone entails the conclusion, removing each in turn from the original can hide what is lost by removing both. To repair a loss, take a newly admitted possibility that defeats the conclusion. Which earlier relation excluded it? Restore a justified restriction and check what else remains possible. Even if the chosen conclusion survives, which others no longer follow? Repeat the comparison for each receiving use.

**Which assertions could we leave out together?** Start with a feasible model. Suppose you can retain any selection of a finite list of assertions. All must hold in the starting model. Keep the subject, interpretation and background conditions fixed. For each completion of that background that defeats a required conclusion, which listed assertions does it violate? At least one of those assertions must stay. An empty list of violations shows that even retaining them all would not suffice.

Conversely, if a selection rules out every such completion, the conclusion follows. Every original completion still qualifies. To find a selection, start with none and seek a defeating completion still admitted. Branch on which one of the violated assertions to retain, following each choice until the conclusion holds or no choice remains. Every successful selection has to include a choice at each such fork. If no further defeating completion is found, establish that none exists before accepting the selection. Drop redundant assertions. Compare the resulting models by §4.2. The fewest written assertions need not leave the most answers open. See [§5.2](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr52---which-timing-requirements-could-we-drop-together).

If the action is still to be chosen, try the guarantee for each available action as the required conclusion. Compare the summaries that permit a choice. When all remaining completions look alike at the time of action, a different remedy for each would leave the chooser without instructions. If several actions must stay open, check their guarantees together.

Leaving a variable open does not establish that a result at one value holds at every newly admitted value. Wider claims need their subject grounds. Clearer wording with the same assertions leaves this order unchanged.

#### B.5.MR:4.3 - Read the levels of model abstraction and refinement

Read **L0 → L4 as levels of model abstraction** and **L4 → L0 as levels of model refinement**. Both names describe one order. A more concrete model preserves the earlier assertions and rules out an answer the more abstract model allowed. Abstracting a model or refining a model is the work of constructing or selecting the model on the chosen side of that comparison. In a chain of applications the five names below identify what each model specifies.

**What survives a change of level?** Start from a result for an arbitrary admissible case. Find the relations the argument actually uses. Which choices may vary? Which must stay linked? Which alternatives must someone be free to select or exclude? In each receiving discipline identify the things and operations that play those roles. Establish the required relations there and interpret the result in the work of that discipline. To use a formal construction in practice, show how to obtain its inputs and carry out its operations.

To go back, release the local choices together. Try to derive the same conclusion for what the wider model admits. At a step that fails, can you replace the local premise with a relation that suffices wherever it holds? Establish the result under that condition and show how a practitioner could tell when to rely on it. If the result fails for an admitted case, narrow the claim or seek a weaker conclusion that survives. [Section 5.3](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr53---which-transfer-does-the-total-determine) shows where a bound survives the loss of an exact answer.

| Level, from more abstract towards more concrete models | What the model specifies |
| --- | --- |
| L4, foundational | A formal or computational construction and the choices its own conditions permit. |
| L3, transdisciplinary | A principle interpreted across eligible disciplines. Bind it to the construction wherever that interpretation is warranted. |
| L2, disciplinary | A subject discipline and the professional method, constraints or interpretation used there. |
| L1, local | Conditions shared by a particular setting or recurrent local population. |
| L0, individual | The identity of the particular entity or occurrence being modeled. Its unobserved characteristics can remain open. |

**Use the levels when deciding what a result establishes.** Identifying an occurrence at L0 leaves open which assertions about it have evidence. Separate what was required or intended from what could be expected on the evidence available then. To establish what happened, obtain evidence of the event in relation to the requirement in force. Even a bound can settle compliance. To assess a guarantee for every application of an L2 rule, derive the result throughout its range or exhibit a permitted application that defeats it. For a probability claim test the promised probability (§4.1). A claim about how often the result was achieved calls for evidence about the eligible population and period. An argument about what follows from the rule also leaves its authorship open. C.39.QR:4.2–4.3 connects each claim to its grounds. See [§5.4](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr54---which-claim-does-a-delivery-record-settle).

Check each pair for one inquiry under §4.2. Establish which earlier assertions every remaining design or permitted performance satisfies. Show that at least one remains. If the step is strict, name an answer that can no longer be obtained. The same test applies to two models of one design or method, including when both are disciplinary models.

Do the refinements lie on one chain? From a shared model, different restrictions can leave the same number of answers without admitting the same ones. To show that neither branch refines the other, find in each a completion that violates an assertion of the other. An answer on each side that the other excludes suffices ([§5.5](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr55---how-much-has-the-choice-narrowed)). When answers agree, look for differences in how the models allow them to be obtained.

**At what level is the choice made?** A local model can establish that a disciplinary rule applies here. If the rule keeps its interpretation and the local model imposes no further constraint on the action, the action is still specified at L2. The fact of local adoption belongs to L1. Test the action separately from the scope of adoption. Selecting one permitted alternative can be a refinement. Dropping one of several simultaneous obligations can admit a previously forbidden performance. Several strict refinements can also occur within one named level ([§5.5](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr55---how-much-has-the-choice-narrowed)).

Distinguish what the method prescribes, the local conditions on its use and what someone did. Evidence that the work occurred and followed the rule must come from that performance. Two models of a system can also stand in strict refinement at the same physical scale. Moving to a constituent invokes the constructive relation under B.1. A change of composition scale gives a refinement claim only if the models can also be read for the same inquiry and pass §4.2. Use C.39.SA:4 if choosing which constituents and which model distinctions to keep is itself part of the work.

Core, DPFs and LPFs supply models that can participate in such comparisons. A publication or discipline does not itself have one abstraction level. Binding a parameter can refine a model without changing its language; changing professional vocabulary can preserve all its admitted answers. A richer representation language can also express a model applicable to more situations. Compare the interpreted assertions for the inquiry.

#### B.5.MR:4.4 - Compare models of models by the same test

A metamodel states conditions on admissible models, such as which field or relation can occur and how it is interpreted. Conformance asks whether a particular model satisfies those conditions. Refinement **of a metamodel** compares two such sets of conditions for the same inquiry about admissible models. A model can conform to both editions. A model conforming to a metamodel and that metamodel conforming to higher-order construction rules gives two separate conformance judgements. C.37.MM helps keep their participants and governing editions recoverable when the models are passed on.

### B.5.MR:5 - Archetypal Grounding

**What can a stricter recorder specification still guarantee?** A temperature recorder specification requires regular readings at a fixed interval of either one or two minutes. Requiring one minute preserves the units, clock and operating conditions. It retains the one-minute design and excludes two minutes. This is strict refinement for the question about permitted intervals. Conversely the earlier specification is an abstraction that still guarantees a reading in every hour of continuous operation. Did the recorder comply last night? Examine its operation.

Two recorders must use the same interval. Specifying their ranges independently retains (1,1) and (2,2) and adds (1,2) and (2,1). This strict abstraction preserves hourly coverage but loses agreement. To guarantee agreement, retain the shared setting and leave its value open. What if two designers separately fix the first interval at one minute and the second at two? Each restriction refines a separate specification, but together they leave no design satisfying the agreement clause. Return to [§4.2](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness) for the comparison and [§4.2.2](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr422---construct-or-select-an-abstraction) for what to retain.

**Now design a reporting method.** A supplier offers periodic recorders with intervals `p ∈ {2,3,4}` minutes. Specify which to accept and set one fixed report interval q of one to six whole minutes. Readings and reports start together at time zero. Each report must coincide with a reading. We can skip readings.

The first report after time zero requires q to be a multiple of p. This also suffices for every repeat. The shortest common interval for all three would be 12. How much choice can we leave the supplier? With q = 4 we retain {2,4}, and with q = 6 we retain {2,3}. These are all the maximal ranges. No permitted q is divisible by both 3 and 4. Any range missing either fits inside one of the two.

Suppose the scheduling tool offers only multiples of three minutes. It can still produce the second design. To keep both 2 and 4, only q = 4 would work. To recover that option, find where the three-minute rule entered generation and who can change it. Selecting again from the same output cannot give you q = 4.

Instead suppose the tool offers only 3 and 4. Now {3}, previously contained in {2,3}, is maximal alongside {2,4}. Retaining only the old maximal ranges and dropping the one we lost would hide this way to accept a three-minute recorder. Return to [§4.2.1](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr421---refine-a-model-for-a-further-decision) whenever the available methods change.

**Has the site narrowed the choice or abandoned a duty?** A work method screens requests under a criterion and then refers unresolved ones for a second judgement. A local revision adds a deadline to the referral while preserving the screening rule. A referral after the deadline was admissible under the earlier timing rule and now falls outside the local prescription. A second revision silently accepts some requests previously requiring referral. Compare that changed decision with the original rule before relying on it. An excellent record of one compliant case cannot settle the claim for the newly admitted cases.

To compare the local method with methods at other sites for their screening and referral duties, return to the prescription without the local deadline. It is an abstraction if every performance permitted by the local prescription satisfies it and at least one such performance is possible. The referral duty remains; the local deadline no longer follows. Removing that deadline from the model does not withdraw an actual site's deadline or establish that its workers performed the referral. Those are different assertions needing their own grounds. Use [§4.3](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr43---read-the-levels-of-model-abstraction-and-refinement) again if the question changes from a prescription to a performance.

#### B.5.MR:5.1 - Does the stock total settle the issue?

A certified stock total determines how much is owned at close of business. Two distributions compatible with that total can allow different quantities to be issued at a branch. For issue, the crate must be there and available at collection time. This tells us what to check. Finding out where the crates actually went takes evidence about their movements (C.39.SA:4). Return to [§4.2.1](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr421---refine-a-model-for-a-further-decision) for the assertion the branch needs before accepting a collection order.

#### B.5.MR:5.2 - Which timing requirements could we drop together?

Return to the two recorders in §5. Each can take readings at one- or two-minute intervals. The specification requires both to run at one minute and also states that they must run at the same interval. We need to preserve agreement. Dropping any single requirement preserves it. Dropping the agreement clause together with the first recorder’s one-minute requirement lets the first run at two minutes while the second runs at one.

Apply [§4.2.2](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr422---construct-or-select-an-abstraction). The pair (2,1) violates the first recorder’s requirement and the agreement clause. The pair (1,2) violates the second recorder’s requirement and the agreement clause. These are the only ways to disagree. Keep either the agreement clause alone or both one-minute requirements. Both choices are minimal by inclusion. The first also admits (2,2), so it leaves more freedom. Writing the two one-minute requirements as one sentence would not change the comparison.

Can we switch from (1,1) to (2,2) under the agreement clause? If we may alter only one interval at a time and they must always agree, either first move breaks the rule. A single control that changes both together lets us switch. The same two designs are admissible in both cases. To decide whether the recorders themselves can [change over together](../09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order), check what must work during the transition.

#### B.5.MR:5.3 - Which transfer does the total determine?

“I am using the two buffers’ **combined stock as an abstraction of their separate stocks** to find how much room a receiver needs for both.” Assume nonnegative stocks in the same additive units as the receiver’s usable capacity. Both transfers are lossless and finish before anything leaves. Nothing else enters or uses that capacity. Adding the two amounts identifies all distributions with the same sum. Every split of 6.4 units then requires the same 6.4 units of free capacity. Leaving the split open admits no new answer to this capacity question. For a transfer from the first buffer alone, that total supplies only an upper bound when any split is possible. Adding the quantities in the model leaves the material where it is. See MMP.Reference:4.1 for the transfer conditions. To apply [§4.3](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr43---read-the-levels-of-model-abstraction-and-refinement), identify what turns equal sums into equal requirements for the receiver. A common additive measure, full delivery and absence of intervening outflow are what make the sum answer the first capacity question.

#### B.5.MR:5.4 - Which claim does a delivery record settle?

An L0 model that identifies a delivery can contain its planned arrival. To decide whether that delivery met its deadline, use evidence that relates its arrival to the deadline in force. An authenticated indication that it arrived before the cutoff can settle the decision even when its exact arrival time remains unknown. To decide whether a scheduling rule at L2 guarantees all its deadlines, examine why the rule covers every permitted schedule. One admissible schedule that misses a deadline defeats the claim that every permitted schedule meets its deadline. For a target of 95 percent of actual deliveries on time, assess the eligible deliveries in the specified population and period. Count a late arrival when it occurred there. A calculation using the rule can check its consequences while leaving open who designed it. Carry the result to the decision through the grounds for that particular inference in C.39.QR:4.2–4.3. Return to [§4.3](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr43---read-the-levels-of-model-abstraction-and-refinement) when the claim changes.

#### B.5.MR:5.5 - How much has the choice narrowed?

Suppose a pump design permits either of two speeds with either of two impeller materials. For the inquiry “Which speed and material combinations may we supply?”, one model fixes the speed alone and another fixes the material alone. Each strictly refines the original. A permitted design on either branch can violate the other branch’s restriction. Both branches leave two combinations open, and their refinements are incomparable. Apply [§4.2](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness) at the same physical scale.

Two workshops adopt an L2 rule for inspecting impellers. Consider the first workshop. If it adds no restriction, the L1 model records the adoption but the workshop uses the L2 rule unchanged. If the rule permits a check at either site, specifying the first site excludes the second answer to “Where may this check take place?” If the rule instead requires inspecting the impeller at both sites, dropping one inspection abandons an obligation. Return to [§4.3](33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr43---read-the-levels-of-model-abstraction-and-refinement) to locate the choice.

### B.5.MR:6 - Bias-Annotation

A vivid individual case can conceal what the earlier assertion covered. Start with the intended inquiry and an admissible alternative. Looking only for a stricter result can hide agreement, a real conflict or uncertainty. Looking only for a simpler abstraction can conceal the loss of a conclusion the next decision needs.

### B.5.MR:7 - Conformance Checklist

- The inquiry, participants, force, assertions and common reading are recoverable.
- A refinement claim has at least one admissible completion of C and covers every completion of C for the inquiry. An abstraction claim uses the converse comparison.
- Call a model more concrete or more abstract only if the comparison exhibits a distinguishable answer that is admitted on the abstract side and excluded on the concrete side. Report when the models give the same answers for the inquiry or are incomparable under refinement.
- The receiving conclusion has been checked over the answers the selected model admits. Any reported loss identifies the conclusion and its missing premise; absence of loss remains a possible result.
- Claims of conformance, parthood, occurrence or empirical accuracy use the grounds for their own relations.

### B.5.MR:8 - Common Anti-Patterns and How to Avoid Them

A longer document may repeat the same assertions in a more useful form. Test which answers have changed. A project can also specify an individual that does not exist. If no candidate survives an attempted binding, reopen the identification.

A model abstracted from one successful performance can admit other performances whose success has not been established. Use the subject Method to justify the wider claim before relying on it. A simpler drawing or a shorter paragraph can preserve the same model; compare its assertions before assigning a different abstraction level.

### B.5.MR:9 - Consequences

A receiving practitioner can reuse preserved assertions, determine an open choice, or reopen a choice without losing track of the conclusions that depend on it. The comparison locates the premise to revisit when a model, correspondence or inquiry changes. A teacher can ask a learner to construct each direction and explain the retained and lost conclusions on an unfamiliar application.

### B.5.MR:10 - Architectural Rationale

One comparison serves many kinds of modeled entity because it concerns the assertions a model makes for an inquiry. Its converse supplies abstraction while leaving the construction of a suitable model to the receiving need and subject grounds. Kind-specific composition, physical similarity and performed work retain their own tests. This division lets the same model answer questions at different scales without assigning its file or language a single level.

### B.5.MR:11 - SoTA-Echoing

Specification theory compares models that satisfy stated sentences. It supports comparison across signatures when an interpretation specifies how a later model yields an earlier one. Under ordinary set inclusion, an empty class is included in every class. If the task is to show that a specification is infeasible, emptiness can settle it. A practitioner relying on a refined model to select a feasible design or action also needs a surviving completion. Section 4.2 therefore tests existence and preservation and asks which earlier possibility is lost when strictness matters. If the receiving inquiry changes what counts as the same answer, reconsider the interpretation and the comparison under it. Section 8 of Sannella and Tarlecki explains when refining the parts cannot introduce new models of the whole. Section 4.2 applies this to fixed joint conditions and checks feasibility as well. [Sannella and Tarlecki, *Specifications in an Arbitrary Institution*, §§2 and 8](https://homepages.inf.ed.ac.uk/dts/pub/inst-asl.pdf#page=40)

**Which requirements can we release?** Keeping every old realization possible establishes one direction of inclusion. It does not establish that a conclusion survives on the new possibilities. Section 4.2.2 derives the additional test from the conclusion to preserve. Find which assertions each defeating completion would violate. Trying each omission on its own is cheaper but can miss a loss under joint omission (§5.2). Reopen the selection if the background conditions or the required conclusion change.

Probabilistic program development also uses refinement and abstraction as converse directions while retaining probability-sensitive guarantees. A comparison of outcome sets alone loses that information; section 4.1 therefore keeps the probability claims relevant to the inquiry. The formal construction is a historical anchor, not a claim that every Method is a probabilistic program. [Morgan, *The Generalised Substitution Language extended to probabilistic programs*, §2](https://cgi.cse.unsw.edu.au/~carrollm/probs/Papers/Morgan-98.pdf#page=6)

### B.5.MR:12 - Relations

Use B.5.TC for comparisons of theoretical accounts, C.2.1 for the identity and grounding of epistemes, C.29 for a mathematical representation and its correspondence, B.1 for reasoning across composition scales, and C.37.MM for coordinating and handing on models. E.10.D2 governs the use of a description as a specification. F.19 helps recover assertions from their expression. F.17:12.6 and F.18:4.5 give the names for both directions and their ordered levels.

### B.5.MR:End
