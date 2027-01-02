## NOT.5 - Translate between Notations while Tracking Lost Distinctions

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### NOT.5:1 - Problem frame

**Use this when** work must continue in another notation and you need to construct or repair the translation. A diagram may need a textual form, an ordered performance may need a compact score, or an expression may need a representation accepted by another reader or tool.

Start with the operation the receiving notation must support. Construct its expression from the source's interpreted parts and connections, then use it to answer the source question. Look at the originals that could yield the same target expression. For a value, can it differ between two of them? If any one solution will do, can the recipient carry out one that works across the whole group? If they must retain a choice, can they still recognise and exercise each promised option (§§4.3–4.4)? Retain the necessary distinction in the target, supply accessible context or specify the questions this translation supports.

The first result is a usable translation with an answer-recovery procedure, or a demonstrated loss and a concrete way to repair it. Recovering a needed answer, reproducing the source expression and carrying a target edit back are different demands; choose the ones the work requires.

The reader needs the two notations' formation and interpretation rules, supplied by NOT.2 and NOT.3 where they are missing. Subject knowledge establishes which consequences matter. The examples need directed connections, ordered sequences and elementary arithmetic.

Use an established translation directly when its conditions meet the need. NOT.4 handles transformations within one notation. NOT.6 handles continuing coordination of several representations and their changes. CMP.12 develops an effective translator and its execution-preservation argument when software must perform the translation. A.6.3.RT governs the underlying representation change and the claims it can preserve.

### NOT.5:2 - Problem

How can a change of notation make the next operation possible while keeping its answer connected to the source and exposing distinctions that can no longer be recovered?

Two source expressions can produce the same target expression. The target may still answer a useful question, but a reverse converter cannot infer which source was used from that target alone. A familiar default can conceal this loss. Conversely, requiring complete reversibility can exclude a cheap summary that is sufficient for the question at hand.

A target edit adds another difficulty. There may be several source changes consistent with it, each preserving different features of the earlier source. Successful conversion in one direction does not choose among them.

### NOT.5:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Receiving operation and source detail | A simpler target can make one operation easier while removing distinctions needed by another. |
| Meaning and expression form | The same consequence can survive different layouts or spellings; some work also needs those forms retained. |
| Recovery and retained information | Keeping extra source information enables a return but adds storage, access and maintenance work. |
| Forward translation and backward change | A forward rule can determine the view without determining which source update the user intended. |
| Composition and accumulated loss | A locally usable conversion can remove information that a later conversion needs. |

### NOT.5:4 - Solution

**Choose the receiving operation → construct the translation → obtain and return an answer → expose collapsed distinctions → repair the needed loss → establish the required return.**

#### NOT.5:4.1 - Choose what must remain possible

Name the source notation, target notation and intended reader operation. Specify the source expressions admitted for this use. Which features convey meaning under the relevant conventions? What else must the reader have to interpret them? Include that context (§§5.1–5.2).

Decide what the recipient must return: a value, a construction, an explanation, a reconstructed expression or a proposed change. These demands can require different information. An answer expressed in target units or names needs a way back to the source question.

If a source choice is unresolved, preserve the alternatives or the unresolved status that matters to the question. A default introduced by the translation is an added decision. Accept it only when making that decision is part of the intended work and its basis is available.

#### NOT.5:4.2 - Construct target expressions from interpreted source structure

Work back from what the reader must recover. For a translation by parts, take each needed source operation and try expressing its result with the target’s available signs and rules. Give the target construction for each required kind of part and a rule for combining the translations. If only the answer is required, a different operation on a summary can suffice (§4.4). Preserve operand order, connections, scope and reference where the interpretation uses them.

If you translate by parts, follow the construction of the source expression. Translate each part together with the relations that identify where it belongs. Use the composition rule to construct the whole. Check references after reassembly (§5.1). NOT.2 supplies the formation and reference rules and NOT.3 supplies the reading operations.

When a source ingredient has no target counterpart, check what the recipient can still do without it (§4.4). If the translation supports the intended operation and any promised return without that detail, you can omit it. Make the scope of the translation clear. Otherwise extend the target, carry an annotation, leave a visible unresolved part, or limit the admitted source expressions. Make any loss that could affect the next operation visible where it occurs. Guessing a counterpart can hide that loss.

For a mathematical interpretation, MATH.18 develops preservation and reflection of the required constructions and assertions. For a bijective change of mathematical representation, MATH.7 transports the operations through the inverse. Use those arguments when their conditions hold.

#### NOT.5:4.3 - Perform the receiving operation and recover its answer

For one expression, perform the target operation and interpret its result. Relate each part of the answer back to the corresponding source item (§5.1). Give the return rule and show how to apply it to the expression. If the target numbers the parts, use the numbering convention or a retained key to identify the source part for each number. Check the correspondence after combining expressions, especially if numbering starts again in each part. A reusable translation must give this return for every admitted expression, including where expressions are combined. If it gives only a bound or a set of possibilities, state what that still lets the recipient conclude.

Compare this result with what follows from the source under its declared interpretation. A mismatch locates a failed translation rule, a missing premise or a target operation that answers a different question. Repair the affected correspondence before relying on that answer.

**Does the translation have to preserve a way of reaching the answer?** If so, start where the next choice is still open. Which participant can make it, using what information? Carry out the corresponding operation in the target notation. It may take several steps. Translate the result back at the next point where someone must choose, justify a step or revise it. Can the same participant still make the intended distinctions without using information that comes later? Follow each choice through its consequences. Keep the premises and choices carried into each branch with its results. Two locally plausible translations can rely on incompatible earlier choices. Try withdrawing a premise. Can the recipient still tell which steps need repair and which other argument, if any, still works (NOT.3 §4.3)?

Check both directions for the work at hand. Could the translation silently settle a choice the reader needed to make? Could it admit a continuation the source rules out? Keep alternative procedures when the commission leaves the procedure open. [A.6.3.RT.OE:4.3.1](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe431---express-and-reconstruct-a-line-of-reasoning) shows how to express and reconstruct the reasoning when that too matters. Agreement on the answer, or even the ability to reconstruct a valid argument, can leave its origin unsettled. Use [A.6.3.RT.OE.LR §4.1](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr41---what-would-count-as-getting-the-line-back) when the translation must let a reader distinguish the route actually taken from another possible route.

**Does the target admit extra possibilities?** Check the rule for admitting a target value. A column capable of storing fractions may still be restricted to whole counts. If every source possibility has a corresponding target and the property carries back, establishing it for the entire larger range settles it for the source. To return a particular feasible choice, find an admissible source counterpart for that choice. Extra possibilities can prevent the universal argument from succeeding even when the claim holds throughout the source (§5.1).

One successful expression establishes that case. A reusable translation needs an argument for its admitted family, such as a rule-by-rule construction over expressions. A separating example can refute a proposed general claim. Additional checking is warranted when its result can change the use or repair of the translation.

#### NOT.5:4.4 - Expose distinctions the target collapses

Keep the target expression fixed. Vary a source feature that matters to the receiving question. If necessary, offset the change elsewhere so that the same translation rule produces that expression. Check that both proposed originals are allowed and repeat the translation to verify the match. When the recipient needs an exact value or verdict, two such originals with different correct answers show that the target alone cannot determine that answer. Section :5.2 makes this failure visible through cue order.

If no admitted original fits the target under the supplied conventions, investigate the mismatch. For a value or verdict, show that the answer is the same within each group of source expressions that the recipient cannot tell apart. MATH.2 supplies the construction through equivalence classes when that form is useful. For a request to construct any admissible solution, return one that works for every source possibility in the group. Two originals may allow different sets of solutions with an option in common. Across three or more possible originals, each pair can have a solution in common while no solution works for the entire group. A request for all solutions would require recovering the full set. Establish the necessary property for each group covered by the translation.

Include assumptions, unfinished choices, references and reading context whenever they can change the answer. Compare what the reader can distinguish under the conventions in use. The same visible string can support several readings, and different layouts can support the same one (§5.1).

**Can I perform the next operation using only the translation?** Fix the instruction and everything the recipient can use by the time a response is due. Group the possible originals accordingly. If the recipient must decide whether the source step is available, that verdict must agree within each group. Include any required distinction between permission and feasibility. A guarantee of valid requests can narrow the group. A recipient asked to check validity cannot assume that guarantee.

For every eligible original, carry out the source step and translate its result. If a single translated answer is due, all the answers in the group must agree. The recipient must give the same answer on the same evidence. Conversely, assign the common answer to that evidence. One can tabulate the assignment in a finite case or calculate with any compatible original when one is obtainable. For a choice among acceptable outcomes, find one that works throughout the group (§5.2).

This gives a rule for the answer. Which available target operation can deliver it? Try the original instruction where it is available. If it is missing or fails the comparison, construct a replacement from the common answers. Check the proposed operation on every group for the answer, effects and timing required. A rule for the answer can exist even when the target provides no permitted means to enact it.

**Will the rule still work after an edit?** Carry forward the choices and obligations left by the edit. Try the next request with only the information that will survive to that choice. A supplement may still describe the old original. Different future demands can share a response. If no response works throughout a group, find what the recipient must be able to tell apart by then (§4.5). For a sequence of choices, check that one procedure works for every permitted sequence, using only what is available at each choice. Include what the editor can observe and update at each step. NOT.4 §§4.3, 4.5 show when the old operation itself still works and how to find the missing distinctions for a finite family. For a chain of translations check each step against the final use. A later format can restore a discarded distinction only with additional information.

#### NOT.5:4.5 - Repair the loss needed by the work

Choose the least burdensome repair that restores the operation. Retain the original expression when an occasional return is enough. Add the missing distinction to the target when that expression must support the operation on its own. When the performer can consult a permitted key or other supplement in time, give them the supplement and a usable recovery rule. A person working independently may use such a key.

A *complement* supplies information that, together with the target, permits the required recovery. Specify what to retain and how to use it. If only some original features must remain fixed after editing, say who can decide what else to change (§§5.2–5.3).

Keep the target and its supplement associated with the same source. After an edit, check whether the supplement still identifies the intended parts and allows a valid reconstruction. Find out who can revise it. If it must stay fixed, try the same mark through every change. If it can be rewritten, give the editor a way to obtain the next mark from what they will then have. If the rule fails, seek an authorised repair from adequate evidence or state what remains unresolved. Two different earlier choices can lead to the same current display. Try a later request that needs the difference (NOT.6 §4.5).

**Can I decide what to leave out before I know which source will still be available?** A later note can complete a translated record. What will identify the note, its subject and its place in the earlier record? Try losing just that identification (§5.4).

**Which mark will suffice?** For each possible history, identify what the writer can observe when marking and what evidence the reader could have later, including a missing note. Include the later request in that evidence if it can vary. Give the same mark whenever the writer has the same observations. First suppose the choice of mark leaves the other evidence unchanged.

* **For an exact answer**, including a complete set of options, take any two histories that require different answers but can leave the same later evidence. The writer must distinguish them and give their observations different marks. If the observations coincide, no mark based on them can work. Separating every such pair suffices. Given the mark and the later evidence, all remaining histories then agree on the answer (§5.4).
* **For any one acceptable action**, try an assignment of marks. For each possible combination of mark and later evidence, collect all the histories that fit both. Which actions work in every one of those histories? If there is one, assign it to that combination. Otherwise every choice fails in some history. Even when every pair shares an action, the whole group can still fail ([C.29.1 §4.4](../../../sections/09-part-c---kernel-extension-specifications/61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer), §5.5).

**How many different marks?** For a finite, nonempty list of possible writer observations, suppose you can assign marks freely and decide whether an assignment passes. Try one mark for all, then all assignments with two marks, and so on. The first size that passes is the minimum. One common mark needs no distinguishing message. If even a distinct mark for each observation fails, regrouping can only combine histories the reader already has trouble telling apart. This argument relies on the other evidence staying fixed. If marking affects what is kept, sent or discovered, work out the possible histories and evidence under each proposed rule and test the resulting groups. Check that both participants can use the rule in time.

Could you lose access to the source, or lose the link between a surviving note and its subject? Try a different supplement before deciding you need a full copy. If the record has to teach the reader how to discover a relationship, check what your supplement has already worked out for them ([EXD.3:4.1.1](../../exd/11-exd-3---coordinate-the-expression-of-an-explanation.md#exd3411---choose-how-the-reader-can-reason-before-writing)).

A narrower use may already suffice. Retain what the target establishes and identify the extra information needed for a stronger return.

#### NOT.5:4.6 - Establish the return that the work requires

For an unchanged round trip, translate and reconstruct the source at the required level. Must the reader recover the original expression, its interpreted structure or a particular consequence? Show which returns are possible (§§5.1–5.3).

**Which source change will produce the requested view?** Write the translation rule with the source left open. Substitute the requested values on the view side, leaving fields free where the recipient accepts variation. Work backwards through the rule. For a copied value, constrain its source. For a many-to-one operation, keep all the ways its inputs could produce an acceptable result. Intersect those conditions wherever they concern the same input. Include the source’s own validity conditions and anything the edit must preserve (MMP.10).

If other views also constrain the change, combine their conditions before choosing a revision (NOT.6 §4.5). For an ordinary return with no further change requested, keep a source that already meets the whole request. Where a choice remains, use the agreed update policy or return the choice. A contradiction establishes incompatibility. Show the editors which changes conflict and what you held fixed. Follow any applicable rejection rule or take the alternatives to those who can decide what may change. An unsuccessful search alone leaves compatibility open. Translate the selected revision forward and check the requested view. With an unchanged view and no further requirement, this procedure returns the source unchanged. Section 5.3 illustrates the choice of policy.

When several views constrain a shared source, distinguish the user's changed requirement from values merely copied from the earlier view. NOT.6 handles their propagation and possible conflict. An unchanged value in a submitted view is not necessarily an instruction to freeze it.

Include any effects of conversion on the reader or the world in the return claim when they matter. Asking a reader for a missing fact can itself suggest the distinction they were to discover. Follow each message or prompt to whoever could receive it. Check what reached them before their choice. Look for evidence of their earlier work before attributing an answer to independent discovery. Before repeating a conversion, check what another prompt or message would do. To claim reversal, check whether the relevant earlier state was restored, including what the recipients knew. Restoring a value alone settles neither question (§5.3). CMP.12 supplies the computational correspondence for an executable implementation.

Stop once the chosen operation and required return work within their stated conditions. Retain the translation rule, any supplement and the loss that changes later use where the recipient can find them. Reopen the affected construction when the receiving question, source interpretation or admitted edits change.

### NOT.5:5 - Archetypal Grounding

#### NOT.5:5.1 - Translate a dependency drawing without inventing geometric meaning

A drawing has named nodes A, B, C and D. An arrow X→Y means that Y takes X's result as its direct input. Box positions carry no meaning. In one drawing the arrows are A→B and B→C; D is isolated. The receiver must determine C's direct input using ordinary text.

Construct this textual notation:

```text
nodes: A, B, C, D
direct-input pairs (supplier, receiver): (A, B), (B, C)
```

The reading rule selects the pair whose receiver is C and returns its supplier, B. Translating back draws one node per declared name and one arrow per pair. This recovers the named directed structure, including isolated D. It need not recover the original layout. A reader can say, “Here B is the supplier whose result C needs directly. Moving B’s box above C would change the picture only.” If A, B and C represent planned manufacturing operations, the drawing can tell the planner which input to arrange for C. The receiving worker or a handover record can establish whether the input actually arrived.

**Example of two operations on the same pairs.** To trace where a change at B could propagate, start with B as supplier and follow its outputs. To find what must be ready for C, start with C as receiver and follow its inputs. Both readings visit the pair B→C. Showing that pair in the answer leaves the direction of inquiry open. Add the single pair D→C. Tracing possible effects from B still leads only to C. Tracing dependencies back from C now also leads to D.

**Return to the translation.** If the recipient needs the inquiry itself, preserve its starting question and the rule for continuing from each pair.

Return to the original drawing with D isolated. A list of node names alone fails. The second drawing with A→B and A→C would give the same list but a different answer for C. Retaining the pairs repairs that loss. Retaining only pairs would create a different loss: isolated D would disappear from a reconstructed drawing.

Now suppose horizontal position additionally records a planned start time. The earlier translation still answers the direct-input question, but it cannot reconstruct that timing. Add a start-time value for each node if timing is now needed. That extension follows a changed interpretation or question; it is not evidence that the original drawing already specified times.

**Return a bound or return a plan (§4.3)?** Suppose a planning calculation admits every real value from zero to three for the number of direct inputs. The source permits only whole counts in that range. A proof that every admitted value is below four covers all those counts. A proposed plan using one and a half inputs has no counterpart. Conversely, that value refutes the claim that every value in the calculation is an integer, although every source count is one.

#### NOT.5:5.2 - Keep cue counts and recover order when needed

A toy score is a sequence of four equally spaced cue positions. D and T name two distinct sounds; there are no rests. Translate a score into the counts of D and T. Both `D T D D` and `D D T D` become `D:3, T:1`.

The target answers how many sounds are required: four. It cannot answer which sound occurs second. In the first score it is T; in the second it is D. No reverse choice made from the counts alone can recover both originals.

For this family with one T, retain its position as a supplement. Counts plus `T-position:2` reconstruct `D T D D`: place T at position 2 and fill the remaining positions with D. This permits both the count and the second-cue question. If the score may contain several T cues, retain their positions, check that they are distinct and within the score, and check that their number agrees with the count. If rests or unequal intervals become relevant, the chosen description needs further distinctions.

The counts suffice for inventory. Recovering tempo would require a time scale the score never supplied.

**Edit the counts without the score (§4.4).** Suppose the desk knows only the counts. Replacing every D by T changes the counts to zero D and four T for either score. To replace only the second cue by D, the first score requires four D and no T. The second still needs three D and one T. The desk must learn whether T was second. With a single T its position also lets the desk carry the change through to the score. Remove its position from the supplement if no T remains (§4.5).

Now admit “replace the second cue by D” only when that cue is T. The first score permits it and the second does not. A desk asked to check the request cannot do so from the counts. Given `D:3, T:1` and a guarantee of a valid request, the desk can report four D.

Finally rotate the cues by one place. The inventory stays the same for every score. A desk that can edit only counts has no positions to rotate. Leaving the counts alone answers the inventory question. It does nothing to move the cues in the performer’s score.

#### NOT.5:5.3 - Choose what a backward update preserves

A plan describes two successive phases by `[A:3; B:5]`, in whole minutes. A summary notation shows only their total, 8. The recipient changes that total to 10. Several source plans fit: `[A:3; B:7]` and `[A:5; B:5]` both do. The new total does not choose between them.

Suppose the work requires A to remain fixed. Retain A's duration, 3, and reconstruct B as `new total - 3`. The requested total 10 gives `[A:3; B:7]`. Returning the unchanged total 8 recovers `[A:3; B:5]`; summing the updated plan returns 10. If instead B must remain fixed, the other update policy gives `[A:5; B:5]`.

Assume phase durations must be nonnegative. A requested total of 2 is incompatible with retaining A at 3. Report that conflict. If the total can change, a total of at least 3 permits A to stay fixed. To keep 2, check whether shortening A to at most 2 is permitted and would still let its work be done. Substituting B = -1 would preserve the sum while violating the admitted source plan.

If submitting the edit also sends the team a message, changing the total back to eight cannot by itself recall that message. Check what the team has received and whether it already acted (§4.6).

#### NOT.5:5.4 - Recover the source of each entry from a surviving note

Take the [archive exercise](../../nstd/18-nstd-3---repair-missing-or-unsupported-narrative-connections.md#nstd355---which-matching-entries-give-two-direct-readings) and change the task from [establishing the connection](../../nstd/18-nstd-3---repair-missing-or-unsupported-narrative-connections.md#nstd34---solution) to retaining it. Ada read a date and a surname directly from a letter. For each entry Ben either read it directly or copied Ada's entry. I can see both source notes now. All four histories are possible. Later I must recover which source Ben used for **each** entry. I will have my mark and exactly one of the two notes. The note will say only which entry it concerns and which source Ben used for it. Either note can survive in every history. I cannot choose which.

What would defeat a mark that just records the source of the date? I could get the date note again. Vary the surname's source alone. These two histories need different marks. Vary the date's source alone and the same argument works with the surname note. Can I reuse a mark when **both** sources change? Yes. Whichever note I receive will distinguish the histories. Mark whether Ben used the same source for both entries. The labelled note gives me one source. My mark says whether to keep it or switch for the other entry. Two marks suffice and one cannot.

**Now drop the entry label.** The surviving note says only “direct” or “copied”. A mixed history could give either word. It therefore needs a mark of its own, distinct from that of every other history. There are two mixed histories. The two uniform histories can share a third mark because the word then identifies both sources. If every history also allows both notes to disappear, I need four marks. The same silence could accompany any of the four histories.

Suppose I see only the date note now. Two histories could differ just in the surname's source and leave me the date note again. I could neither mark them differently now nor distinguish them later. The two-mark construction depended on my access to both notes when writing.

If the reader is to discover whether Ben used different sources, a mark that says “same” or “different” would give the discovery away. Leave both labelled notes available for comparison. With just one and no other evidence, the other entry could have either source. Thus the surviving note alone cannot settle the question. To assess who actually discovered the relation, look for the first attempt before the mark was shown and what help was available then (NOT.7 §4.5).

#### NOT.5:5.5 - How many marks suffice for one acceptable action?

Take the editions in NOT.1 §4.2. I can see which edition is in force. Later you have only my mark. The first two editions allow {A,B} and {B,C}. You can choose B without a message. Admit the third edition, {A,C}. No action now works throughout. Two marks suffice. Keep B for the first two editions and mark the third separately for A. To recover **all** the options you need three marks because the three sets differ.

Suppose you will choose one action and may later have to answer “Is A allowed?” The mark for the first two editions would hide the answer. Could I still use just two marks? Group the first and third editions for A and keep the second for B. Now the first mark also gives “yes” and the second “no”. If I kept only the old mark, I could not always tell which new mark to write.

### NOT.5:6 - Bias-Annotation

A familiar target can look more definite than its source. Preserve the source's unresolved choices and restrictions where they affect the receiving use. A translator's chosen default is additional content.

Conversely, fear of information loss can make every conversion retain a complete original. Start with the question the translation must answer. The cue inventory needs counts; an editable score needs more. Retain the extra information when it opens a needed operation.

### NOT.5:7 - Conformance Checklist

When the translation needs checking, use the questions relevant to its declared use.

- Can the target be constructed from the source parts, connections and required context? If the recipient is to construct it, can they do so with the agreed support?
- Can a target result be returned as an answer to the source question at the stated strength?
- For an exact value or verdict, could two source cases give the same target and require different answers? For a request to supply any one acceptable solution, does the offered solution work in every source case that the recipient cannot distinguish here?
- What can the writer distinguish when choosing a supplement? Given the mark and later evidence, what rule lets the reader recover the required answer or choose one action that works throughout the remaining group? Can they associate the supplement with the right source?
- Can the recipient carry out the operation with the available means, update the supplement and still make the choices required next?
- When reasoning matters, can the recipient recover the required dependencies and distinguish a possible argument from evidence of the route taken?
- Is the round-trip claim about expressions, interpreted structures or selected consequences?
- For an edited target, is the backward policy explicit, including incompatible edits?
- Does a changed question or translation stage require a distinction already discarded?

### NOT.5:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| Matching labels while losing their connections or scopes | Translate interpreted structure; the node/pair construction in :5.1 retains the required relation. |
| Recovering an arbitrary source and calling it the original | Exhibit the collapsed alternatives and retain the information needed to distinguish them. |
| Treating a useful summary as a complete substitute | Keep its successful use and add the missing information for the new question. |
| Returning a target answer outside the source's admitted cases | Restore the source restriction and the return argument. |
| Accepting a target edit by silently changing a protected source feature | Declare the backward policy and expose incompatible edits, as in :5.3. |
| Assuming a later format restores an earlier loss | Trace the needed distinction through the translation sequence or return to a retained source. |

### NOT.5:9 - Consequences

The recipient gains a usable expression and can tell which answers, reconstructions and changes it supports. A loss becomes a reason to choose a supplement, a richer notation or a narrower use instead of an unexplained conversion failure.

Retained information has an access and maintenance cost. A more restrictive reverse policy can protect a source feature while excluding useful edits. These trade-offs remain choices about the work; a round-trip law alone does not settle them.

### NOT.5:10 - Architectural Rationale

Translation changes the means through which an operation is performed. Its success therefore depends on both interpretation and the receiving operation. Two expressions may be interchangeable for counting and different for performing an ordered sequence.

One reading must serve every original the recipient cannot distinguish. An exact answer can fail on a pair. For a choice of action the failure can require a larger group. A supplement helps when the recipient can use it to obtain the required result.

Backward change is a further construction. Keeping one source feature fixed and changing another can realize the same target edit as a different policy. This is why two-way translation needs its own use conditions, and why continuing coordination of shared views belongs with NOT.6.

### NOT.5:11 - SoTA-Echoing

| Source and contribution | Adoption and limit |
| --- | --- |
| Foster, Matsuda and Voigtländer, [Three Complementary Approaches to Bidirectional Programming](https://janis-voigtlaender.eu/papers/ThreeComplementaryApproachesToBidirectionalProgramming.pdf), 2012, §§2–3 | Retain the historical construction of recovery from a view and a complement, and its treatment of partial backward updates. This grounds :4.5–4.6 without requiring complete invertibility of the forward view. Its pure-function setting does not cover every interactive conversion. |
| Xie, Schrijvers and Hu, [Effectful Lenses: There and Back with Different Monads](https://lirias.kuleuven.be/4268513), ICFP 2025, §§2.1–2.2 and 2.5 | Their effect-sensitive round-trip relations extend the pure setting. Use the consequence in :4.6: state which effects the return claim covers. Recovering the same values need not reverse external actions. Implementing the authors’ formal framework is a separate computational construction. |
| Matsuda, Nguyen and Wang, [Lenses for Partially-Specified States](https://link.springer.com/chapter/10.1007/978-3-032-22723-2_2), ESOP 2026, §1 | Their shared-source problem shows why a copied value and an intended update constraint differ. Preserve that distinction in :4.6 and return multi-view coordination to NOT.6. The paper's stronger compositional results need its formal partial-state construction; this pattern does not infer them for arbitrary notations. |
| Meng and Ramamoorthy, [Quantum advantage in zero-error function computation with side information](https://arxiv.org/pdf/2402.01549#page=3), 2025 revision, Definition 1 and [Definition 3](https://arxiv.org/pdf/2402.01549#page=5) | Adapt their classical separation of observations and assignment of labels to a single message of fixed length for an exact answer (§4.5). First check whether the writer's observation and the reader's later evidence together determine that answer. For a choice among acceptable actions use the test for a common action across the group in §4.5. Pairs can miss a conflict (§5.5). This count of marks leaves rates over repeated messages open. |

**Choosing the translation method.** A bijection with transported operations is a strong choice when both notations express the same required information and a suitable inverse exists. It unnecessarily restricts a useful summary that deliberately omits detail. For that case, construct the receiving answer and retain only the information needed by the required return. A lens-style backward policy becomes useful when edits must propagate; it adds conditions and design choices that a one-way question need not carry. The pure view-and-complement account remains adequate for pure single-view conversions. The stronger approaches can help when the return must account for an external effect or an update must reconcile constraints from several views.

**Which loss can a later edit expose?** We use the same distinction in both directions. To operate on a summary, find a result that works for all the originals the user still cannot distinguish. If the task calls for every alternative, recover the entire set (§4.4). To change the original, retain every revision meeting the intended requirements until the preservation policy selects among them (§4.6). A correct answer today can leave either return unavailable tomorrow. Reopen the choice when the receiving operation, access to a supplement, edit conditions or external effects change.

### NOT.5:12 - Relations

| Pattern | Contribution to the working method |
| --- | --- |
| A.6.3.RT | Governs representation changes, preservation of the claimed content and disclosure of loss or narrowed use. |
| NOT.1–.3 | Supply the needed operations, expression construction and operative interpretations used by the translation. |
| NOT.4 | Supplies justified transformations within a notation that can be combined with translation. |
| MATH.2/.7/.18 | Supply quotient-based independence, reversible transport, and preservation/reflection through mathematical interpretations when those constructions apply. |
| C.29.1 | Supplies correspondence and result return when using a mathematical representation for the original problem. |
| CMP.12 | Constructs an effective interpreter or translator and the required relation between executions. |
| NOT.6 | Maintains complementary representations and propagates changes through their shared references. |
| NOT.7/.8 | Develop reading-effort redesign and temporal or embodied representations when the target has those demands. |

### NOT.5:End
