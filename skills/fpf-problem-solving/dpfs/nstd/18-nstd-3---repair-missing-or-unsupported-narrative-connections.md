## NSTD.3 - Repair Missing or Unsupported Narrative Connections (Coherence and Event Models)

> **Status:** Stable

> **Type:** DPF pattern body

> **Primary EntityOfConcern:** the connections a reader needs to reconstruct events, mechanisms or dependencies from a narrative.

### NSTD.3:1 - Problem frame

Use this method when you need to assess or explain a connection in a narrative. A reader may be able to retell the events yet leave open what changed, how a mechanism worked, why a design choice mattered or how a proof step followed.

What must the reader connect? Read the words, scenes or records at both ends together. One sentence may suffice. What must be clear now, and what should the reader still have to discover? Give the grounds needed by this point, correct an unsupported claim or show what remains open. For passages that make sense separately, start with **Which parts of an explanation need to work together?** in §4. For a clear connection whose purpose escapes you, try **Why follow this relation now?**

To explain a past reading, examine what the reader said or did with the passage and what other information or help they used. An analysis of the text can establish what it made possible to infer under stated assumptions.

The comparison shows which connections the passage supports and which still depend on an unstated premise, a different source or a further observation.

### NSTD.3:2 - Problem

An event sequence can make a narrative easy to follow. A design dependency, mathematical definition or relation between a finding and its evidence can matter even when nothing happens in sequence. Turning such a relation into an episode can obscure what follows from it.

### NSTD.3:3 - Forces

| Force | Tension |
| --- | --- |
| Events and other structures | A reader may follow the episodes and still miss the dependency on which the explanation turns. |
| Causal wording and its grounds | A physical cause, a reason for acting, a proof step and a fictional motive require different grounds. “Because” can introduce any of them. |
| Mechanism and uncertainty | A clear account of the proposed mechanism can still give the impression that an untested or disputed step is settled. |
| Reconstruction and engagement | Ask what the reader should be able to reconstruct when that ability matters to the intended use. |

### NSTD.3:4 - Solution

Identify what changed, what depends on what, what explains an action or which condition limits a conclusion. For a single passage, compare it directly with the source or premises. A note like this can preserve grounds that several passages or collaborators will need.

```text
NarrativeEventMechanismSupport@Context:
  narrativeRenderingRef:
  sourceStructureKind:
  requiredReaderReconstruction:
  eventOrMechanismModel:
  participants?:
  dependencyOrConstraintRefs?:
  causalClaimBasis?:
  uncertaintyOrUnknownRefs?:
  reconstructionTaskRefs?:
  sourceReturnCondition:
```

Compare the intended connection with what the passage expresses or permits a reader to infer. Who should make the connection, and when? When a story leaves something unsaid, try following the action without filling the gap. Does the omission matter? If a familiar plot suggests what happened, which details invite that expectation and which would make the reader give it up? Keep both kinds of clue when the point is to overturn the expectation (NSTD.9 §4.3). If readers are to infer a step, try doing so from the clues available to them by that point. Add a missing clue where the source supports it. Give the step itself when the reader needs it stated. If the connection should remain open, follow each intended reading through the clues together. What supports it? Would a disclosure rule it out? Where the source leaves a factual question unresolved, make that limit clear when the reader needs to judge the facts. An action may be clear while two motives remain possible or its motive is wholly unknown. Use NSTD.9 to examine a disputed reading. If a fictional scene or an explicitly hypothetical real-world scenario needs a new event or constraint, use NSTD.10 to construct it under the chosen premises.

Write out the conclusion the passage invites readers to draw from several statements. Try to keep each statement true while making that conclusion false. Check the connection in the sources ([RMP.7 §4.4](../rmp/38-rmp-7---synthesize-a-research-evidence-corpus.md#rmp744---perform-the-synthesis-the-question-permits)), then find where the reader first needs it. Establish which claims must concern the same occurrence. For a causal conclusion, ask what supports attributing the outcome to this action even if the identity and order of the events are already settled. If the question needs only the observed condition, stop when the observation establishes it (§5.1). If a conflict is said to force a revision, trace both accounts to the assumptions they use. Check the observations against the conditions for using them. Which changes to the disputed claim or its supporting assumptions, alone or together, could resolve the conflict? To claim that one change was necessary, establish what excludes the alternatives (§5.1).

The following questions support an assessment or revision. Keep the answers that another part of the work needs.

1. State the connection at issue and the source or premise on which it depends. Identify any uncertainty that bears on it.
2. Identify the kind of connection. An event order, mathematical dependency, physical cause and fictional motivation answer different questions. Establish the grounds appropriate to the one claimed.
3. Identify what a reader needs here, such as a state change, an explanation, a prediction or the point where an analogy stops.
4. Compare the passage with that task. What supports the intended reading? Does a word or omission suggest a different relation?
5. If readers cannot make the intended connection, restore the missing clue or explain the step, depending on what they should work out themselves. Correct a misleading claim or identify the relevant uncertainty. State an established conclusion at the strength its grounds support. Return to the subject source when a stronger answer is needed.

Start with a word that caught your attention or a connection the passage leaves unstated. Find the passages it connects and read them together. What would a later passage lead you to think about an earlier one? Try changing just the connecting words and then leaving them out. Does the sequence alone still suggest the relation? A single phrase can suggest several connections. Check the grounds for each (§5.5).

| Apparent relation and possible cues | Question about this passage | Repair when needed |
| --- | --- | --- |
| Succession (*then*, *after*) | Does the source establish this sequence, or is this only the chosen presentation order? | State the supported sequence or explain the ordering choice. |
| Explanation (*because*) | Does it introduce a cause, a reason, a proof dependency or a fictional motive? | Supply or qualify that relation. Use `C.28` only when its causal-use question is at issue. |
| Inference (*therefore*) | Which premises and inference make the conclusion follow? | Restore the missing premise or step, or state the remaining uncertainty. |
| Necessity (*had to*) | Did a rule oblige the participant to act? Was that the only way to achieve the result? | Cite the applicable rule or show why the available alternatives would fail. If the sources establish only a choice, report that choice. |
| Intention or choice (*wanted*, *decided*) | Whose motive or decision is asserted, and is it factual, fictional or interpretive? | Identify what warrants attributing the motive or choice. Use `NSTD.4` to decide whose viewpoint the account should convey and what readers should infer for themselves. |
| Evidential support (*shows that*) | Which observation, premise, argument or counterexample warrants the claim? Which step does the illustration clarify? | Match the conclusion to its grounds. For a rule, check whether the source supplies it or only reports an outcome. Could another admissible rule give that outcome (§5.4)? Use `A.10` when the connection to the evidence needs recovery or must be reproducible. |

When you invent a discovery sequence to explain an inference, distinguish the imagined events from the grounds that establish the result. To claim a particular discovery history, establish it independently.

Use the questions below first on the passage. Derive the connection from what is available by that point and the preparation you assume, or identify what remains open. For practice or evidence of a particular reading, leave readers the work their task assigns them. If the task names a dependency, they may still have to find the events it connects or the grounds for it. To ask for an explanation of a known relation, name it. To assess recognition, leave that choice open. Adapt the questions below to that choice.

- Name the proposed mechanism and the relation still unresolved.
- In a live account, identify an observation, an inference and a prediction.
- Point to the formal statement where the mathematical analogy stops.
- Explain the trade-off accepted in a design choice and the exception it left open.

If the required reconstruction cannot yet be stated, clarify what the reader needs to do with the passage. Entertainment or initial orientation can be sufficient aims. A use that depends on a mechanism or inference needs a recoverable account of that relation.

**Which parts of an explanation need to work together?** Before dividing the account into topics, try answering the reader’s question from the sources. Take a conclusion the reader might draw. Try to justify it with one passage at a time. Where a step needs another fact, look for it in the other passages. Check that it concerns the right participant, occasion or part. If the passages together still leave a choice, work out what follows on each reading. From each use of that conclusion, work back through the reasons the reader needs to what this audience knows or can obtain directly.

**Choose where to divide the account.** Keep evidence together for a direct comparison. If each finding needs its own explanation, bring the results together at the comparison. From each use, can the reader find the grounds and tell whether they still apply?

**Read forward through the account.** Where can the reader first combine the facts? What follows? One clause can restrict another. A section can supply a premise several sections later. Distinguish these scales of telling from the composition of the subject and the level of model abstraction. Recover what the subject consists of and what its model distinguishes before drawing either conclusion from the way the text is divided.

**Why follow this relation now?** As you read, notice when you have to compare something different, follow another participant or change scale. Pause at the first words that ask you to do so, even within a sentence. From the task and the account so far, what has been settled? Which questions are open? Where did each arise? Now read on. What does the writer now connect and which question does that answer? A writer can raise a new one here.

Keep the fact and what it contributes to the earlier question. Try omitting just the shift to another relation, even when the same clause does both jobs. What would the reader lose? Find where the account poses the new problem, uses the distinction or leaves it for the reader to work out. A contrast can show the range of a method. An exercise, a later argument or a reference entry can have a use of its own. Find the words or action that give the turn its purpose. Treat a use you have to invent as a proposed repair.

When the reader needs the turn here, make the reason clear. Naming the next operation can still leave its purpose obscure. If it matters later, try moving it there, keeping any earlier preparation the reader needs. Drop an idle turn, keeping the fact. If two passages do the same job, try the next cut on the revised text. When the opening question or thesis changes, follow even unchanged words through to their uses again.

**Try two conflicting answers.** Could readers accept each passage and still give incompatible answers to the question the account promises to settle? Keep the statements and try changing which event, object or time one description refers to. Follow each reading to the answer. Look back to where the reference was made for a name, date or other clue that rules one out. If the readings agree on the facts, compare the rules they use. If the source establishes which fact or rule settles the difference, give the reader those grounds by the first use. If the subject still needs investigation, identify the open question. Where the work invites several readings, show what sustains each and where they diverge. A collection of independent pieces can serve several purposes without a common conclusion.

**What if the answers agree?** When the account teaches a way to reason, start before the answer is given. Who faces the first unsettled choice? Which earlier passages let the reader see what the participant could know at the time? Try reaching the same conclusion by using a fact disclosed later or following another dependency. If the reader is to make the choice at that point in the story, make its grounds available there. If you want the reader to reconstruct the choice only after a later revelation, mark the return to that earlier moment. Which facts did the participant already have, and what has only the reader just learned? To preserve a particular way of reasoning across the account, use [A.6.3.RT.OE:4.3.1](../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe431---express-and-reconstruct-a-line-of-reasoning). For a change in what the reader should follow, [choose when to make it apparent](../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/22-a-6-3-nar---structure-to-narrative-rendering.md#a63nar431---show-where-the-reader-needs-to-change-what-they-follow).

**Choose how the reader can put the passages together.** Before writing or revising them, follow one question from the first passage that bears on it to the first place where the reader has to use several passages together. What can the reader do with each contribution on its own? What operation becomes necessary only when they meet? Try to perform it with the words, figures and means of returning to earlier material that the reader will have. The ability to perform it may be a new *reasoning prerequisite of the presentation* ([EXD.3:4.1.1](../exd/11-exd-3---coordinate-the-expression-of-an-explanation.md#exd3411---choose-how-the-reader-can-reason-before-writing)).

If the account supplies the facts but leaves a difficult connection to the reader, try telling that part by following one participant, object or claim through the passages. At each change of perspective, which earlier fact still holds for this one? If the point is to learn how to identify the connection, show how to find it and leave a later one to discover. If the account has lost the fact that would decide the matter, a more familiar way of telling the story will still leave it open.

**Where should I pause?** Locate the earliest sentence, caption or pairing that supplies part of the reader’s choice. What would the reader have to work out if you moved it past the attempt? Keep the grounds needed for the attempt available. Mark whose knowledge you return to when the account resumes ([C.27.RTA:4.3](../../sections/09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta43---reconstruct-what-could-guide-the-choice)).

If the same sentence supplies evidence and a comparison the reader should make, try separating them. Give the evidence in usable form and save the comparison for the return. Check what the selection or alignment already shows (§5.5). If the very evidence the exercise requires states the comparison outright, moving it cannot do both jobs. Where the task permits, change the material or leave a different step to the reader. When the task is to recover a finding, supplying the comparison can save work.

**Can the reader reach the answer but only by doing that work?** In an exercise the evidence may settle the answer entirely. For suspense you might want it to leave two endings possible (NSTD.2 §4). For practice, try deriving a justified answer with the intended operation, then without it. Count reading off a supplied match as a way around finding it. Keep any route the learner is entitled to use. If another route succeeds, you can still ask for the learner’s own comparison. The answer alone will not show it.

**Where should the attempt begin?** Suppose the passages are fixed and finite, only precedence constrains their order and adding material can only add ways to answer. Try sets of passages in order of increasing size. Can this set come first? Can the reader justify an answer from it? If so, try without the operation. If that works, skip all larger sets containing this one. The same shortcut would still work. To show that the operation is necessary, identify what every permitted way of answering would lack without it. If you cannot settle that, keep the question open for this opening. Each sufficient opening contains one that suffices and cannot be reduced further. If each such smaller opening has a shortcut, so does every sufficient opening. If one requires the operation, try it as the opening for practice. Check what the reader can [find and use in time](../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr451---what-must-the-reader-already-know-how-to-do). Where order, silence or attention can change the available ways, compare the actual sequences.

**After a change of telling, check both directions.** Work back from each promised use, even across sections. Which earlier relation would justify the operation the reader is about to perform? What else did the account allow?

For a count, identify the units the reader can observe and the units the conclusion concerns. To substitute one count for the other by matching units, check both directions. Each target unit needs exactly one match, and each unit counted must correspond to exactly one target. If that fails, look for omitted, repeated, combined or extraneous entries. Correct for them where possible or derive the count another way. If the correspondence is uncertain, compare the counts under all accounts consistent with the evidence, allowing for missing units. Agreement can settle the count while leaving identities open. Otherwise give the bounds the evidence supports and say what remains unresolved (§5.5).

Now read forward. Which answer arrives too early? Which step requires an untaught skill? Recover distinctions the earlier account supported, including those in deleted passages. What changes of fact, grounds or task, separately or together, could alter the conclusion or the reader’s choice? If the purpose changed, agree the scope again. Find an argument for each promised conclusion across that scope. One argument can cover many variations.

### NSTD.3:5 - Archetypal Grounding



#### NSTD.3:5.1 - Worked example: event support


A science narrative says that a failed experiment forced a theory to change. First find out what failed. Did the instrument give an unusable reading, or did a qualified measurement disagree with a prediction? Check the instrument record and conditions against what the measurement procedure requires. For a qualified disagreement, retrace the prediction and measurement. Try relaxing each assumption, or linked assumptions together, and see which accounts can now fit the evidence.

```text
NarrativeEventSupportRecord@ExperimentTension:
  narrativeRenderingRef: ScienceStory@v1
  eventOrMechanismClaim: a qualified measurement disagreed with the range predicted from the proposed mechanism and its auxiliary assumptions
  sourceStructureRef: measurement record, model expectation, uncertainty interval, alternative explanations
  relationStrength: observed discrepancy under the stated assumptions, with its explanation unresolved
  reconstructionTarget: distinguish the discrepancy, its possible explanations and the contribution of any later evidence
  overclaimRisk: stating that the discrepancy forced one particular theoretical change
  sourceReturnCondition: return to the measurement and model assumptions when a stronger conclusion is needed
```

Before:

> The experiment failed, so the old theory collapsed.

After:

> The measured value lay outside the predicted range under the stated assumptions. The discrepancy bears on the mechanism model and the assumptions used in measurement. The observed difference alone leaves the proposed replacements unresolved.

The passage states the discrepancy and leaves its explanation open. If readers need the alternatives, show which change to the mechanism or measurement assumptions could account for it. To distinguish the explanations, look for an existing result that would differ under them. A further experiment is one option when it could obtain such a result and the question warrants it.

**Time or cause (§4)?** A report establishes that an operator rolled back a setting. A log shows service returning a minute later. Establish whether the records concern the same incident. Even if they do, an independent restart might have restored service. “Service returned after the rollback” preserves the timing. To credit the operator with the recovery, establish the effect of the rollback. To answer whether service was available a minute later, a reliable observation at that time can suffice.



#### NSTD.3:5.2 - Worked example: franchise plot support


In a proposed continuation, a character betrays an ally “because the plot needs a darker turn”. This gives the author’s purpose. To explain the character’s choice, look for a motive supported by the selected canon and the circumstances of the scene.

```text
NarrativeEventSupportRecord@CharacterTurn:
  eventOrMechanismClaim: character changes allegiance under named pressure
  sourceStructureRef: selected canon constraint, prior motivation, current dilemma, consequence chain
  relationStrength: a proposed motive consistent with the selected fictional premises
  reconstructionTarget: reader can state motive, pressure, action, consequence, and canon-return condition
  overclaimRisk: author need or theme is treated as character cause
  sourceReturnCondition: consult the selected canon and the character’s available choices when a claim about the motive depends on them
```

If the story needs an intelligible motive, supply the pressure, choice or event that makes the betrayal intelligible, or revise the turn. An existing passage can support two plausible motives. Deliberate absurdity or an unexplained turn may also serve the intended work.



#### NSTD.3:5.3 - Comparing relation support


| Observation | Next useful move |
| --- | --- |
| Events are easy to retell but the needed relation is supplied only by a suggestive connector. | Find and express the missing basis or change the claim. |
| The relation is named but its conditions remain unclear. | Could the stated premises hold while the inference fails? Check what the source says about that possibility. Give the grounds the reader needs or show what remains open (§4). |
| The reader reconstructs the relation and its relevant limits. | Use that finding for the observed conditions. Pursue a further uncertainty if the question requires it. |
| A change of viewpoint or order may conceal the relation. | Compare the passages and report any loss that matters to the intended reading. If a revision is requested, restore the connection or use a version that preserves it. |

Use `NSTD.6` when the work needs a qualified assessment of reception or quality. The comparison can also answer a narrower question about the passage itself.



#### NSTD.3:5.4 - Connecting to the relevant subject method


“Because” may introduce a physical cause, a reason for acting or a mathematical dependence. Identify the particular relation. Consult its FPF or subject method when the source leaves a material question about that relation open.

Suppose a proposed module split removes one hand-off between teams for routine requests and routes exceptions through a shared interface. The design establishes this change of dependency. A prediction of lower coordination cost also depends on the frequency and cost of exceptions. Suitable experience with the implemented design can establish the time actually spent and, with an appropriate comparison, whether the change reduced it.

To write that a result forced a theoretical revision, establish which alternatives the measurement and other evidence excluded under the assumptions in use. The result may instead expose a discrepancy, reduce support for a hypothesis or suggest a mechanism to examine. Any of these can be the conclusion of the account.

For live commentary, trace each proposed explanation back to what an observer could see. In NSTD.2 §5.3 a replay might distinguish a gap between the lines, a missed challenge or a contribution from both. Report the limit when the evidence leaves the explanation open.

For a homotopy explanation, connect the image of deforming a loop to its permitted deformations. Identify the formal definition or argument that supports any claimed invariant, and what the learner should be able to recover from the image.

Use the source to decide how to revise a disputed sentence.

| Initial sentence | Source-support question | Replacement selected by the answer |
| --- | --- | --- |
| “The failed experiment revealed the true mechanism.” | Does the source identify the mechanism, rule out a prediction, or merely report a discrepancy? | If it reports only a discrepancy, state the measurement and prediction that disagree and leave the mechanism unresolved. If it establishes the mechanism, retain that conclusion and its supporting scope. |
| “The module split solved coordination.” | Does the source show a changed dependency, predict a cost effect or observe one? | For the proposed design above: “The split removes one required hand-off and routes exceptional requests through a shared interface. Its effect on coordination time has not yet been measured.” A measured reduction would warrant the corresponding observed claim. |
| “The character had no choice.” | Which alternatives do the fictional premises actually exclude? | If the scene establishes that both exits are locked and no other escape is available, say “With both exits locked, the character remained in the room.” If an alternative remains possible, describe the choice or pressure rather than inventing necessity. |
| “The proof idea is that loops remember holes.” | Which formal restriction or invariant does the image represent? | If the supplied definition requires a loop to remain in the punctured plane, explain that a deformation cannot pass through the missing point. Return to the argument for any claimed invariant; the image alone establishes no theorem. |
| “The team was outplayed because the press failed.” | What sequence is observed and what supports the tactical explanation? | With only the late midfield movement and subsequent loss of possession established, report both events and identify the tentative explanation. Use a stronger conclusion if later analysis distinguishes its contribution. |

Suppose the source defines f(x) = 2x and the task gives x = 3. Then f(3) = 6 follows by substitution. If the source records only the pair (3, 6), both f(x) = 2x and f(x) = x + 3 fit it. Where both rules are admissible the pair cannot distinguish them. The same numbers support a deductive conclusion in the first case and a limited observation in the second.

If the factual repair has reduced engagement that matters to the task, use `NSTD.5` to develop the presentation around the supported relation.

These notes illustrate three different uses.

```text
NarrativeEventMechanismSupport@ArchitectureTradeoff:
  sourceStructureKind: dependency and trade-off in a proposed software architecture
  requiredReaderReconstruction: which required hand-off the proposed design removes, where exceptional requests go, and why an observed time saving remains unknown
  eventOrMechanismModel: ordinary requests no longer cross the removed hand-off; exceptional requests still require shared-interface coordination
  dependencyOrConstraintRefs: before-and-after dependency diagram; rule selecting exceptional requests; shared-interface responsibility
  supportingBasis: the design shows the removed hand-off and the exception route. Their frequency and cost matter to the prediction of time saved
  uncertaintyOrUnknownRefs: realized coordination time unmeasured; other candidate designs outside this sketch
  reconstructionTaskRefs: reader distinguishes the design change, remaining exception work and unmeasured cost effect
  sourceReturnCondition: consult the dependency comparison for the design claim and observations for an actual cost claim
```

```text
NarrativeEventMechanismSupport@HomotopyAnalogy:
  sourceStructureKind: a deformation of loops in the punctured plane must stay in that plane at every stage
  requiredReaderReconstruction: distinguish intuitive deformation image from formal equivalence relation
  eventOrMechanismModel: follow the proposed motion of the loop. If it crosses the missing point, reject that motion. Ruling out every motion requires a further argument
  dependencyOrConstraintRefs: formal definitions; examples; counterexamples; theorem prerequisites
  basisForLearningEffect: a claim that the analogy helped learners would need evidence that distinguishes its contribution
  uncertaintyOrUnknownRefs: analogy may fail outside named examples
  reconstructionTaskRefs: identify where the image stops and which formal premise or argument is needed
  sourceReturnCondition: formal source statement for proof or exercise use
```

```text
NarrativeEventMechanismSupport@LiveCommentary:
  sourceStructureKind: live event stream with provisional interpretations
  requiredReaderReconstruction: observed event vs inference vs prediction vs official correction
  eventOrMechanismModel: state updates and tactical hypothesis under uncertainty
  participatingHolonOrRoleRefs: teams, players, officials, broadcast or event source roles when needed
  uncertaintyOrUnknownRefs: events outside the camera view and decisions still under official review
  reconstructionTaskRefs: listener can say what was observed and what was inferred
  sourceReturnCondition: official record, recording, statistics, or telemetry
```

For each use, retain the information needed to explain, compare or repair the connection.

#### NSTD.3:5.5 - Which matching entries give two direct readings?

An archival guide teaches editors to decide when agreement between two transcripts gives them a second direct reading of a letter. For each entry, they need to know what each transcriber worked from. The introduction says that Ada transcribed the whole letter from the original. A later source note reads, “Ben transcribed the date directly from the letter before seeing Ada’s transcript, then copied the body from her transcript.” In one sentence the reader can tell which part of Ben’s work depends on Ada’s. The note alone leaves open where Ada got her text.

An exercise following both passages asks about two matching entries, the date and a surname in the body. Combining the source note with the introduction gives the editor a reason to count two direct readings of the date. For the surname, a mistake by Ada could have travelled intact into Ben’s copy. An editor checking that spelling can now see why it is worth going back to the letter.

“Ben finished later” would fit both copying and direct transcription. Preserve the contrast between the two clauses of the source note so the editor can match each entry to Ada’s and compare their origins.

**A turn within one sentence.** In a variant, the editor asks whether Ben provides a second direct reading of the surname. The note says, “Ben copied it from Ada’s transcript before she corrected that entry.” Try ending the note after “transcript”. The answer is still no. If the editor later needs to identify which version Ben used, keep the timing. Compare the correction with the copying of this entry. Ben could have copied the old spelling and finished after the correction.

**Another telling of the archive example.** Return to the two matching entries. An editor used to tracing one entry can begin with the date. “Ben and Ada give the same date. Did Ben read those figures on the letter? Did Ada? Could one have copied them from the other?” Now let the editor choose what to trace for the surname. An account organized by transcriber makes a different demand. The reader has to match the parts of the two accounts before considering how each agreement arose. A table that pairs the entries in advance can help someone weighing the agreement. Someone learning to match entries will need a chance to do the pairing.

**Who knew this at the time?** In the same example, suppose an editor chose to inspect the letter before anyone found Ben’s source note. The narrator knows how Ben worked. If you want the reader to explain why that inspection was useful, you might begin with “Ben copied the surname. The editor would discover this later.” Ask what the editor could have known from the two matching transcripts alone. A reader can explain the benefit of the inspection without showing why the editor chose it.

If the reader is to decide what evidence to seek, try stopping earlier. “The two transcripts agree on the date and the surname. What would you check before counting each agreement as two direct readings?” Let the reader choose. Then show what the editor found. “Now use the introduction about Ada together with Ben’s note. Which entry still lacks a second direct reading? How could you obtain one?” The reader can now use evidence the editor lacked at the first decision.

**What if moving the sentence leaves the reader with too little to go on?** “Ben used different sources for the two entries” supplies the comparison but leaves open which source he used for the surname. Without that sentence or any other information about Ben’s sources, the matches alone leave both questions open. To practise matching an entry to the source that supports it, give Ben’s full note. The reader can place the surname in the body of the letter and trace the copying. The note already draws attention to the change of source. To find out who thought of checking the sources, look for the reader’s attempt before that suggestion (§4). Even asking whether there were two direct readings has already selected a question. To leave that choice open too, start with the editor’s original job and ordinary access to the material. To recover a finding, supplying the comparison may save work ([NOT.5 §5.4](../foundational-thinking-dpf-suite/not/14-not-5---translate-between-notations-while-tracking-lost-dist.md#not554---recover-the-source-of-each-entry-from-a-surviving-note) applies [NOT.5:4.5](../foundational-thinking-dpf-suite/not/14-not-5---translate-between-notations-while-tracking-lost-dist.md#not545---repair-the-loss-needed-by-the-work)).

The guide might ask the reader to use “then” to establish order and “copied” to establish dependence. Change the second clause to “then transcribed the body”. The order alone leaves the source of the second entry open. This is the separate test of each relation in §4.

**Count the right occurrences (§4).** A report may document several trials. If a later passage says “count the reports to find how many trials ran”, try two trials in one report. Could two reports describe one trial? Could a report record a cancellation? Trace each report to any trials that ran, using identifiers, execution records or other evidence distinguishing the occasions. Check back from known trials to the reports. Check whether a trial could have gone unrecorded. Count each established run once. Even if some matches remain uncertain, the count may be the same for every possible matching. If the count still varies, give the bounds the evidence warrants and say what else would settle it. The same caution applies here. Two matching entries can trace back to one direct reading.

### NSTD.3:6 - Bias-Annotation

A vivid episode can make a suggested cause or motive feel established. Compare the relation implied by the passage with the observation, argument or fictional premise that could support it. Separate what the text permits from what a particular reader actually reconstructed. Return to the subject source where the relation itself remains in question.

### NSTD.3:7 - Conformance Checklist

| Check | Passing condition |
| --- | --- |
| `CC-NSTD3-1` | The passage represents the relevant source relations without silently turning a dependency, constraint or proof step into a physical event. |
| `CC-NSTD3-2` | The assessment identifies what the passage makes recoverable under the assumed knowledge, or what remains uncertain. To report what a particular reader understood, use a response or action that reveals their interpretation of the connection at issue. |
| `CC-NSTD3-3` | Starting with the assumed knowledge, combine the evidence from the linked passages and show how far it supports the connection (§4). A turn to another relation has a discernible purpose of its own even when one fact serves both questions. Cause, dependency, necessity and motive each have grounds appropriate to the claim. |
| `CC-NSTD3-4` | An unknown, disputed or deferred relation remains visible when it affects the reader's conclusion or action. |
| `CC-NSTD3-5` | Learning or consequential use has a suitable way to check or recover the needed connection. A separate test or source note is selected for its value to that use. |

### NSTD.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What fails | Repair |
| --- | --- | --- |
| Fluent but unsupported explanation | A passage invites an explanation that its source does not support. | Supply the missing connection, qualify it or return to the unresolved source question. |
| Causal overstatement | An account attributes an effect on the strength of event order alone. | State the observed order and the support for any further causal inference. Use `C.28` if the particular causal claim needs examination. |
| Event forcing | A graph, proof dependency or architecture view is retold as an invented sequence of events. | Identify the source relation. If its presentation order needs changing, use `NSTD.2` to compare alternatives. |

### NSTD.3:9 - Consequences

The comparison can expose a connection the account suggests without grounds or one the source supports but the reader cannot recover in time. Restoring that connection may require bringing passages together, showing how to follow their shared subject or leaving the reader a comparison to make (§4).

### NSTD.3:10 - Rationale

Readers often use event models and causal expectations to follow a narrative. What a passage invites them to infer and what the subject evidence establishes can differ, including in an account of a mechanism, an architecture or a proof.

### NSTD.3:11 - SoTA-Echoing

Nguyen's [A Review of Mechanistic Models of Event Comprehension](https://arxiv.org/abs/2409.18992) (2024) compares accounts of prediction, hierarchy, updating and causal representation in comprehension. Hoffmann's [The Tensions of Scientific Storytelling](https://roaldhoffmann.com/sites/default/files/fromd6/Tensions%20ofScientific%20Storytelling%20as%20published.pdf) (2014) illustrates how scientific accounts organize mechanisms and unresolved tensions. Gatt and Krahmer's [NLG survey](https://arxiv.org/abs/1703.09902) (2018) distinguishes content selection and realization. This pattern's synthesis is to compare the connection the passage suggests with the relation its source or premises support.

[Mann and Thompson’s account of rhetorical structure (1987)](https://www.sfu.ca/rst/pdfs/Mann_Thompson_1987.pdf) examines how spans of text combine into larger units. [eRST by Zeldes and colleagues (2025), §3.2](https://aclanthology.org/2025.cl-1.3/) also represents relations that cross the divisions of a single tree. Use this distinction to look beyond adjacent passages. Whether their combined claims justify a conclusion depends on the subject matter.

The sources contribute different operations.

- Use event-comprehension models to identify event boundaries, dependencies or predictions that matter to a reading task. Evidence about the particular reading can then establish what a reader recovered.
- Scientific storytelling can make an unresolved tension intelligible. Distinguish the established observation from the explanations still possible.
- In natural language generation, compare the selected content as well as its expression. A smoother connective will leave an omitted premise missing.
- For evidence, inference or cause, inspect the complete claim before choosing how to substantiate it.
- In an architecture account, distinguish an accepted trade-off, residual exception handling and what operation measurements establish about the realized design.

A local wording change can suffice when the account suggests more than the source establishes (§5.1). When the source does establish the stronger connection, weakening the wording can instead destroy a useful inference. For several simultaneous connections, keep one fixed while varying another (§5.5). An outline that assigns one purpose to each passage can miss the other use. Check the combination before spending effort on a new order.

The source comparison in §4 and the examples in §5 adapt distinctions from event modeling and content planning. Scientific storytelling also shows how to make an open research question part of an account. Return to the passage if new evidence changes the source relation, the intended task changes or an observed reading reveals a different interpretation that matters to that use.

### NSTD.3:12 - Relations

Use `A.6.3.NAR` and `NSTD.2` for narrative form and order. Use `C.28` for a causal claim needing examination, `A.10` when the route from a source to a claim is unclear or must be reproducible, and `B.3` when reliance on the resulting claim needs qualification. `NSTD.6` can use `C.2.8` for structural recoverability and `C.33` for the adequacy of an architecture description. Use `C.34` when a claim concerns preservation or correspondence of an architectural structure, and `G.11` when a changed source or result may affect the maintained account. Use the Architecture and Narrative Work Bridge for an architectural dependency, the Source Use and Refresh Map for a source claim, and NSTD.Reference:11 for a technical term’s meaning and direct source. Qualify the proposed mechanism on its own grounds.

### NSTD.3:End
