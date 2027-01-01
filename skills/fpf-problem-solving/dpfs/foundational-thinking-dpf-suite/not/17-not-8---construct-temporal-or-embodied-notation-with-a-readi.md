## NOT.8 - Construct Temporal or Embodied Notation with a Reading Procedure

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### NOT.8:1 - Problem frame

**Use this when** a notation carries important distinctions through timing, sound, gesture or bodily position, and recognizing its individual signs does not yet let a reader follow or perform the intended sequence. The reader may lose the cycle, confuse a gesture's reference frame, or recognize a command without knowing how to enact it.

Start with the distinction the work needs: an onset within a beat, two simultaneous events, a body-relative direction or another stated relation. Choose how the carrier expresses it, provide its reference and segmentation, then construct the procedure by which a reader recovers and uses it.

The result is a temporal or embodied expression with a usable interpretation and reading procedure. It states what a prepared reader can obtain, what remains for performance or control, and how a consequential change affects the reading.

Rhythm, movement, laboratory signals and interaction traces supply different subjects; their subject methods determine which timing or motion relations matter. The notation designer needs that subject meaning and the relevant capabilities of the intended reader. NOT.1–.3 supply the general design, formation and interpretation methods.

Reuse a familiar adequate convention when it already supports the operation. An ordinary static expression may suffice when no temporal or embodied distinction matters.

### NOT.8:2 - Problem

How can a reader recover and manipulate relations that unfold in time or action, including those no longer immediately present when the next sign arrives?

A sequence of recognized sounds can lack a known starting point or grouping. A pause can mean a specified rest, an unobserved interval or a wait for an event. A gesture to the right can refer to the performer's body, a room or a drawing. These interpretations permit different continuations.

The carrier's behavior also matters. Playing a recording faster changes its audible duration, but need not change the duration represented by a coded timestamp. A score can specify a desired action while leaving its bodily or algorithmic realization to the performer. The reading procedure must make the relevant convention available.

### NOT.8:3 - Forces

| Force | What must be reconciled |
| --- | --- |
| Transient expression and continued use | A reader may need an earlier sign after it has ceased to be perceptible. |
| Relative and absolute reference | A beat, body direction and clock time support different comparisons. |
| Recognizable sign and interpretable relation | A clear tone or gesture can still have uncertain scope, participant or timing. |
| Compact direction and adequate preparation | A short score can rely on skills or an interpreter that must be available. |
| Replay and live enactment | Pausing or slowing can aid analysis while changing the physical process or coordination. |

### NOT.8:4 - Solution

*What must I pick out, keep track of or do? Where am I in the movement or cycle? What sets that reference? What can change while I read? What must I still know from earlier? By the time I can tell what comes next, can I still do it? What could I prepare before I know?*

#### NOT.8:4.1 - Select what is expressed and what the reader should do

Identify the subject relation and the needed operation. The work may be to recognize an order, reproduce a rhythm, compare two movements, locate a missing event or construct instructions for another performer. Choose the distinctions that operation consumes.

Say whether the expression describes an observed occurrence, proposes a future performance or presents a construction for analysis. The same cue sequence can serve these different uses, but a plan does not establish that its events happened.

Which properties of the sign carry the relation? Change the way of presenting it while keeping the intended meaning. What must the reader adjust for? Distinguish a sign’s identity from the duration or position it may specify. In a demonstration, establish which movements carry instructions, which give a reference and which belong to the performance being taught. A movement can do several of these jobs.

What must the reader already be able to perceive, maintain and coordinate? A reader who can tell two sounds apart in isolation may lose the distinction while keeping a pulse. Check the required discriminations in the combination in which they will occur. For a computational reader, identify the inputs it can receive and the operations it can perform on them.

#### NOT.8:4.2 - Establish the references that locate an occurrence

Give the origin, unit, frame or recurring reference needed to interpret the signs. For cyclic time, identify the cycle and position within it when occurrences across cycles must be distinguished. For movement, identify the participant, body part, spatial frame and starting condition that affect the interpretation.

**Which time should survive a change of speed?** Identify what fixes the occurrence. If it is a fraction of a cycle measured in elapsed time, multiply that fraction by the duration of that cycle and add its start time. To recover the fraction, subtract the start time and divide by the positive duration. Keep track of the cycle as well as the fraction when counting occurrences. Changing duration preserves the fraction only if the elapsed offset changes in proportion. A deadline in seconds needs a separate check (§5.1).

A mark can prescribe a position without saying when the current cycle will end. For a live response, use only the timing information that reaches the performer in time (§4.4). For analysis afterwards, a later reference may settle the duration.

**What lets participants align their references?** Find a pulse they can follow together, an event they can each identify or a common clock. For separate records, match marks to the same occurrence using a shared identifier or a distinctive sequence (NOT.6 §4.4). Allow for missed or delayed signals. Use calibration data or shared events to relate the clocks.

Suppose the destination clock advances by a constant positive amount r for each unit on the source clock. If you know r, a simultaneous pair of readings at one shared event fixes the alignment. From any source reading subtract the source reading at that event, multiply the difference by r and add the destination reading at the event. At equal rates, r = 1 and the fixed offset is the destination reading minus the source reading at that event. To find an unknown r from shared events, use two such pairs separated in time. Divide the elapsed destination time by the elapsed source time.

If the rate ratio changes, find what you can establish about its variation over the interval you need. Keep all alignments still possible given the evidence, including uncertainty about when each participant could perceive the event. Infer order from separate records only where all admissible alignments give that order.

**Which way is the frame facing at this step?** Establish the axes at the instant the convention uses. To compare successive displacements in one fixed frame, express each along those fixed axes before adding it. After a turn, update the axes for the next body-relative instruction. Work back from the intended displacement to the available signs when choosing what to write. Can they express the required route from each allowed start? If the writer must choose before knowing the start, try the same sequence from all of them (§5.2).

#### NOT.8:4.3 - Segment and encode the needed relations

Choose units the reader can recognize and state how they combine. Mark a beginning, boundary or return to a cycle where losing it would change the reading.

Assign signs and their temporal or spatial arrangement to the selected distinctions. Make order, overlap and duration recoverable when the work needs them. Writing two signs successively does not express simultaneity unless a grouping or interpretation rule supplies it.

Where absence matters, distinguish an instruction to omit an event from evidence that it did not occur. For the latter, establish whether the observation covered the interval and would have detected the event. Give an uncovered interval a distinct mark or keep a coverage record that the reader can align with it. Compare the marks for an instruction to omit the event, a covered interval with no event and a gap in observation. Check whether the reader can tell which they have (§5.1).

At the intended speed, work out what can reach the reader given overlap, background sound, viewing direction or sensor coverage. Use the stated limits of perception or detection. Where those limits are unknown, give the reading conditional on the distinction the reader must be able to make (§4.5). Where a contrast disappears, can the reader get it from another available source? Where the distinction is needed, change the encoding or access until the reader can recover it, or state which uses remain possible. For each possible reading, find the first decision it changes and work back to when preparation for that decision is still possible (§4.4).

Work back from the required result to the constraints on movement. Establish which endpoints the task allows. Follow a possible route from the given start and check its intermediate positions, timing and contact with supports. Where the route is open, try changing it while keeping an allowed endpoint fixed. Specify the restrictions that rule a route out and leave the remaining choices to the performer unless the task assigns them elsewhere. Where different realizations would lead to different answers, identify who is to make the choice and what they will know (§5.2).

#### NOT.8:4.4 - Construct the reader's route through the expression

State how the reader establishes the reference, identifies the current part, combines it with retained information and obtains the next result. Make the necessary repetition, count, comparison, transformation or enactment available. A legend naming sounds or gestures may need this additional procedure.

For a transient carrier, choose how earlier parts remain usable: replay, a persistent companion record, a repeated reference, trained retention or another available means. Use only what the receiving conditions permit. NOT.6 connects a score, sound and event table when several forms remain necessary.

**How early must I be able to tell?** Start from the event the performer must bring about. Work back through the movements and preparation it requires. Compare the preparations for the instructions that the performer cannot yet tell apart. Try a shared step, such as readying a control. Keep it only if it is allowed before the cue and leaves every required response possible. Defer any commitment that would rule one out. Include the time to perceive and interpret the cue. Reading a sign correctly when the event is due can be too late.

Try one common preparation at a time. Suppose the prepared performer can wait, and after recognizing an instruction needs a fixed time to carry it out. Suppose the only remaining constraint is when to finish. For each instruction, subtract its execution time from its finish limit. The performer must recognize the instruction by the resulting time, or strictly before it if the finish must precede the limit. To admit any of several instructions at one recognition time, keep times that work for them all. Compare preparations by what they leave possible, including recovery for the next event ([RHY.11 §4.4.1](../../rhy/24-rhy-11---coordinate-simultaneous-rhythmic-layers.md#rhy11441---keep-a-common-time-while-allowing-different-actions), §5.2).

What if the cue leaves several readings open? Try a next action that works for all of them (NOT.1, NOT.5 §4.4). Follow each possible continuation, including the absence of a cue where possible. At the next choice, group histories again by everything the performer can still tell. They may have lost an earlier distinction. Choose the same next action in histories the performer cannot distinguish. Include what each action reveals or conceals. For a finite task with finite lists of actions and histories, assign actions together at all choices, using only what each participant can distinguish then. Test each assignment on every permitted start and every continuation it can encounter. Any workable rule supplies such an assignment. If none succeeds, reconsider the early preparation, move a cue earlier or change the permitted movement or tempo.

Connect the decoded instruction to a method available to that performer. If keeping the reference and carrying out the movement compete for attention, try practising each separately and then together. Which parts can the performer already supply? What must an interpreter compute, what must it remember and which movements could a controller actually produce? Keep the choice of trajectory with the controller when every admitted route serves. If support or contact along the way matters, encode that constraint or supply it through a linked model and check it during the movement. CMP.12 constructs an effective interpreter. B.5.MPC connects the abstract construction to preparation, execution and interpreted observation.

If a demonstration supplies a missing convention or shows how to apply it, keep it available and specify which step depends on it. Trace how that step can be performed with each combination of training and aids you plan to support. Compare records of performance if the question concerns actual use. Someone who knows the convention may use the expression without that help.

**When may I give a cue?** A teacher or controller may have to let someone try unaided and still help them make the next move. Which sending times leave the attempt free of help? Include any advance sign that could give the answer away. Work back from the next move to when the performer must understand the cue. With a fixed delay from sending to understanding, subtract that delay. If the cue must be understood strictly before the limit, send it strictly before the resulting time. If equality suffices, sending at that time still works for the next move.

For one cue with no other constraints, mark the sending times that meet both requirements in each possible situation. A single preset time works exactly when it belongs to [all those sets](../../../sections/09-part-c---kernel-extension-specifications/153-c-45---design-how-signs-guide-thought-and-action.md#c4546---find-who-needs-a-sign-from-whom). For a finite list of nonempty closed intervals, take the latest opening. Any earlier time would be premature in at least one situation. If this opening falls after any closing, every later time misses it too. Otherwise it works. A sender who can see the attempt end may be able to act on that event instead. Check when the sender can actually tell and how long it takes to respond (§5.1).

**Could the timing itself cue the performer?** Could every time still early enough to help on one possible course be too early to intervene on another? What could the teacher or controller detect in time to tell them apart? Now take the performer’s side. If the player knows that any wrong entry would already have brought a signal, silence alone confirms the entry. Use [C.43 §4.6](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4346---use-subsequent-evidence-to-revise-the-relevant-dependency) to find a way for the sender to choose when to signal using those observations while keeping the agreed alternatives open for the performer. If how to help is also undecided, [choose the offer and timing together](../../../sections/09-part-c---kernel-extension-specifications/153-c-45---design-how-signs-guide-thought-and-action.md#c4546---find-who-needs-a-sign-from-whom).

Where the performer can revise an earlier choice, follow the return signal as well. Find when they could still change course. Allow for detection, matching the signal to the right occurrence, transmission and the performer's response. If the demands conflict, separate the trials or change the timing. Record which help reached the performer before attributing a result to unaided work.

#### NOT.8:4.5 - Challenge the relation with a meaningful change

For a specified signal, derive what the reader can recover from the marks, timing rule and available reference. For a convention, establish the required distinctions throughout the range claimed. A derivation covering all admitted cases can suffice. If a reading is disputed, choose a change that could distinguish the readings. Try shifting a sign, turning the frame or delaying access to the reference (§§5.1–2). Can two uses requiring different readings still look or sound the same? Can the performer still act if the reference arrives later? Hold the other conditions fixed where possible. Where changes depend on one another, find which combinations can occur and check the reading and action under those conditions.

Distinguish reading from successful physical performance. A correctly decoded sequence can still be infeasible for a particular body or controller. Locate that missing realization contribution rather than changing the meaning until the observed performance appears correct.

For replay, establish which relation the replay preserves. A change of speed can aid segmentation. Return to the original timing for claims about speed or coordination. Check what continues to change while the reader pauses. Align the live processes on their own timing evidence before claiming that they stayed together.

A worked interpretation supports its stated use. Claims about human fluency, learning or transfer require their own basis. C.2.8 and the applicable capability-development method characterize the relevant recovery or performance. Keep a sufficient result for the question it answers. Carry out any required trial. For a question about actual performance, use earlier work under comparable conditions first. Consider an optional trial only if the remaining uncertainty can change the choice and the expected gain warrants the cost (NOT.1 §4.4).

#### NOT.8:4.6 - Retain the expression with its operative convention

Keep the reference, segmentation, interpretation and needed reading procedure available with the expression. A short local convention may suffice; reusable performance material may also need a demonstration, an interpreter or an accessible alternative carrier.

Where the expression leaves a choice to the performer, say which alternatives remain available. Where evidence is missing, identify which parts can still be read and what information could settle the rest. Specified endpoints can support a check of the destination while the route remains open. Use the observed segments of a recording and leave the order inside an uncovered interval open unless other evidence settles it.

Stop when the selected operation is supported or the missing contribution is located. Use NOT.7 if the interpretation is determinate but difficult to follow. Reopen the affected convention when the reference frame, timing, medium, required observation or reader capability changes.

### NOT.8:5 - Archetypal Grounding

#### NOT.8:5.1 - Recover a cue's place in a beat

Choose a beat divided into four equal positions. In the Takadimi convention these positions are voiced as ta, ka, di and mi. For this example, a dot in the written grid means no new onset at that position; it does not specify how long an earlier sound continues.

| Position within the beat | 0 | 1/4 | 1/2 | 3/4 |
| --- | --- | --- | --- | --- |
| Position syllable | ta | ka | di | mi |
| First onset pattern | ta | . | di | . |
| Shifted onset pattern | . | ka | . | mi |

Following §4.2, establish a steady beat, divide it into four and keep the beat's start identifiable. The first pattern has onsets at 0 and 1/2. A shift of one quarter-beat, within this one-beat example, yields onsets at 1/4 and 3/4. The new syllables identify the new positions. Repeating the same two spoken syllables without their reference would not express this change of placement.

At a beat duration of one second, the first onsets occur at 0 and 0.5 seconds; the shifted ones at 0.25 and 0.75 seconds. At a beat duration of half a second, the corresponding times halve while the relative positions remain. A requirement for an onset at an absolute 0.5 seconds is therefore a different requirement.

If the sound between two known positions is unrecorded, do not replace that gap by a written dot claiming no onset. Use `?` for an uncovered position in the observation record. Keep the prescribed pattern available separately. If the next operation asks how long notes are held, add the needed duration convention: the onset grid alone does not answer it.

A held tone might indicate how long to sustain a movement. Here the syllable locates the beginning of a sound. Stretching the recording changes its audible length. A timestamp in the original record still gives its original time (§4.1).

The grid gives the onset positions. Voicing the pattern requires maintaining the beat and coordinating speech. The teacher can mark the beat by hand while the learner speaks. To check timing, compare the learner’s onsets with their intended positions on the beat grid, using the help allowed in that performance. To find out which beat the learner can sustain without the hand signal, use a passage performed without it. In either comparison give the observer a timing reference. Check which other cues the learner could use. Vary those cues if their contribution is in doubt. For a claim about unaided performance before the demonstration, use evidence from an earlier unaided attempt. For a performance on an instrument, observe the strokes. To investigate the choice of strokes, ask the player how they chose them. Correct syllables alone leave that contribution open (§4.4).

**Can I compare two recordings?** Suppose the same beat starts at readings 3 and 10. Calibration tells me that the second clock advances two units for each unit on the first throughout the passage. Reading 5 on the first corresponds to `10 + 2 × (5 − 3) = 14` on the second. Without that calibration the single pair would also fit equal rates and give 12. If the rate ratio is constant, two distinct shared beat starts determine it (§4.2). With varying rates their readings give only the ratio of elapsed times over that interval.

Suppose the learner must first locate a beat without help. A hand signal can then help with a later entry. In one exercise the unaided response is recorded at 0.40 seconds and the signal must be understood by 0.65. In another the times are 0.62 and 0.82. From sending to understanding takes 0.10 seconds. The teacher may signal as soon as the response is recorded. The two windows for sending are 0.40–0.55 and 0.62–0.72 seconds. No single preset time works. To respond to the recording, the teacher has at most 0.15 seconds in the first exercise and 0.10 in the second. Can the teacher tell in time that the response has been recorded and still signal by the deadline? Include any delay before the teacher can tell. Check before relying on a hand signal. Waiting 0.12 seconds after recording works in the first exercise but misses the second deadline by 0.02 seconds. An earlier signal could help the entry and spoil the observation.

#### NOT.8:5.2 - Read a movement relative to a changing body frame

A tabletop movement score uses two signs. `R` means move one grid unit to the performer's right without turning; `F(2)` means move two units forward without turning. The signs describe successive completed displacements. The starting position is (0, 0), with east as positive x and north as positive y.

A performer initially facing north reads `R; F(2)` as an eastward unit displacement followed by two northward units. The endpoint is (1, 2). The reading procedure first recovers the starting orientation, translates each body-relative direction into the grid frame, updates the position and continues from there.

Now the performer starts facing east. The same score yields one unit south and two units east, ending at (2, -1). Treating R as page-right would give a different route. If the intended task is to preserve the original ordered displacements in the grid frame regardless of orientation, the current signs cannot do it. Facing east, neither sign moves north. Use the grid-relative instructions in the Readme or extend the movement vocabulary.

Now allow the performer to turn between displacements. Starting north and turning to face east just after the first move gives (3, 0). The same signs and initial orientation no longer settle the endpoint. To leave the turn free while allowing a reader to reconstruct the result, record the orientation used for the second move (§4.2).

A player can use the score to move a token. A robot following the same instructions needs a trajectory and speed. Suppose it must now carry out just one of the two moves. Its controller learns which at 0.3 seconds and must finish by 0.6. From rest it needs 0.2 seconds for R and 0.4 for F(2). The controller can wait. It must perform just the requested move and may begin as soon as it recognises the cue, never earlier. Recognition by 0.4 works for R, but F(2) needs the cue understood by 0.2. Reading the cue at 0.3 tells the controller exactly what to do and still leaves one command too late.

What if the controller can prepare before the cue? A setting chosen at the start can shorten F(2) to 0.3 seconds while leaving R unchanged. Suppose the setting is ready before recognition and imposes no other constraints. Now the same cue time works for either move. A setting that also slowed R to 0.4 would fail. Compare the whole choice the score is supposed to leave open (§4.4).

### NOT.8:6 - Bias-Annotation

Expert fluency can conceal the reading procedure. A musician or dancer may supply pulse, segmentation and bodily realization without noticing those contributions. Recover them before expecting another reader to use the same expression.

A familiar carrier can also invite the wrong relation. Spoken order can be mistaken for event order, silence for a rest and a facing gesture for a room-fixed direction. Use a consequential contrast to determine which reference the notation supplies.

### NOT.8:7 - Conformance Checklist

When the expression needs checking, use the questions that bear on the required finding or decision.

- Are the represented relation and intended reading or performance operation recoverable?
- Are the needed origin, unit, cycle, participant and frame available?
- Can the reader segment occurrences and distinguish the relevant order, overlap or duration?
- Is a specified absence distinguishable from missing information where it matters?
- Does the reading procedure identify the retained state or replay that it needs?
- Can the performer perceive and interpret the cue in time to prepare and act, or prepare before the cue and still choose the right continuation?
- If someone must wait for an unaided attempt, what lets them tell when it is over? Can they still give useful help then?
- Does a meaningful change preserve the intended relation or reveal the required repair?

### NOT.8:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| Providing a list of sounds or gestures without their temporal or spatial reference | Establish the beat, origin, participant or frame needed to interpret occurrences. |
| Equating recording silence with a specified rest | Distinguish an observed silence from an unrecorded interval. Use the score to establish a prescribed rest. |
| Reading body-right as page-right | Recover the frame and transform directions, as in :5.2. |
| Counting correct sign recognition as successful enactment | Connect the decoded result to a capability or control method that can realize it. |
| Claiming original-speed competence from slowed replay | Limit replay to the property it preserves; inspect performance under the required timing when that claim matters. |
| Giving every score maximal movement detail | Express the constraints the receiving use consumes and retain the performer choices compatible with those constraints. |

### NOT.8:9 - Consequences

Temporal and embodied expression can become a manipulable part of reasoning: readers can locate occurrences, vary a relation, compare performances or hand an interpretable instruction to another agent. A score can retain useful constraints while allowing more than one realization.

The method exposes preparation and access costs that a fluent practitioner might leave tacit. Additional references can burden performance; a persistent companion representation can help analysis while requiring coordination. Some expressions remain useful only with a trained performer or an available interpreter.

### NOT.8:10 - Architectural Rationale

Temporal or embodied expression adds reference and availability problems to ordinary formation and interpretation. What a sign means can depend on phase, orientation or the reader's retained state. The convention specifies which phase, orientation or retained state to use. Its value for a given reading can come from the pulse, starting pose or earlier signs.

Segmentation serves the receiving operation. An action can be described by its intended result, selected intermediate constraints or a detailed movement account. Those descriptions require different contributions from a performer. Keeping that distinction permits transfer between people and machines while exposing what must be reconstructed.

Reading and enactment are connected methods. To connect them, decode what the score requires, determine what the performer must supply, obtain that method and interpret the resulting action. This retains the relation between mathematical structure, algorithms and physical realization.

### NOT.8:11 - SoTA-Echoing

| Source and contribution | Adoption and limit |
| --- | --- |
| Nelson, [Solkattu Manual](https://www.weslpress.org/9780819574480/solkattu-manual/), Introduction, pp. 2–3 | We adapt the distinction between speaking a pattern against a recurring hand reference and learning how to play it. In §§4.2, 4.4 and 5.1 identify who supplies the reference and what still has to be learned for the instrument. A fixed substitution of strokes for syllables would miss that work. |
| [Takadimi Basics](https://www.takadimi.net/basics.html) and [Teaching with Takadimi](https://www.takadimi.net/teachingWithTakadimi.html) | We adopt the relation between an attack point and its syllable for simple metre in §5.1. In §4.2 distinguish position within a beat from elapsed time. The convention assigns positions. Learning and live coordination still need evidence. |
| Salaris, Abe and Laumond, [A Worked-Out Experience in Programming Humanoid Robots via the Kinetography Laban](https://doi.org/10.1007/978-3-319-25739-6_16), 2016, §1 and pp. 346–348 | We adapt the move from a scored action in physical space to tasks for a controller. In §§4.3–5 separate what the movement must achieve from the means of producing it. In §5.2 we add a test of cue timing across possible commands. The reported simulation tests the implementation under its model of the humanoid. A physical performance needs its own evidence. |
| Djukić, Oros, Penčić and Lu, [Application of domain-specific modeling in kinetography and bipedal humanoid robot control](https://pubmed.ncbi.nlm.nih.gov/40567678/), 2025, abstract | The authors extend movement descriptions with details of the foot, sensors and actuators. In §4.4 decide which constraints must reach the controller and which choices it can supply. The construction leaves open whether a particular performer can meet a cue deadline. |
| Guerreiro, Amaral and Goulão, [Unleashing the Power of Sound](https://arxiv.org/abs/2304.08654), 2023, §§III and VI.D–E | Use auditory context and discrimination to propose alternatives in §4.3. In §VI the baseline was designed to violate the proposed principles. Participants preferred the baseline for Association Class, and the comparison for Composition was inconclusive after adjustment for multiple tests. For a claim about perception in use, check the evidence for those contrasts at the required timing (§4.5). These judgements of preference and relevance leave comprehension of the sequence open. |

**Choosing a form for the same operation.** In :5.1 the reader must locate and shift two onsets within a beat. Compare a static position grid with a sounded score, for a reader who knows the syllables and can count the four positions. The grid already answers the question and remains available for inspection. Keep it when that is the whole task; adding voiced practice would cost effort without improving this answer. A familiar convention also needs no extra account when its references and reading operations are already available to the reader.

To follow the onsets in performance, readers of either form must keep their place. In §§4.2 and 4.4 we combine Nelson’s recurring reference with the positional reading of Takadimi. A legend can identify each syllable yet leave the performer unable to locate it in the current beat. A prepared reader may keep the reference while reading the grid. Where a sounded or embodied reference helps, weigh that gain against the attention or practice it requires. Then work back from execution to find when that reference must be available. If the next cue arrives too late, a different preparation can sometimes keep every choice open (§5.2). If the reference reveals a distinction the performer must make independently, when could you give it after their attempt? Which sending times also let the performer understand the cue in time to act (§4.4)? Separate demonstrations can preserve both uses at the cost of another trial.

The beat calculation in :5.1 shows the information gained from the reference; it does not compare human performance speeds. The source table supplies the limits of transferring this reasoning to movement and audible interfaces: a recovered instruction still needs its performer method, and preferred sounds need not improve interpretation. Reopen this choice if a simpler available convention supports the same operation and timing with less burden, or if the chosen reference or reading procedure fails under the receiving conditions.

The synthesis uses these different practices to expose recurring design operations. A position syllable, a stroke-associated syllable and a motion sign can carry different relations. Reopen the construction when a relevant contrast is not perceptible, a reader lacks an assumed operation, a new realization cannot supply the omitted work or a receiving use needs a previously unexpressed relation.

### NOT.8:12 - Relations

| Pattern | Contribution to the working method |
| --- | --- |
| NOT.1–.3 | Supply distinction selection, expression formation and operative interpretation. |
| A.6.3.RT.OE | Constructs an expression around the operation it should make possible. |
| NOT.4–.5 | Preserve selected temporal or embodied uses during transformation and expose translation losses. |
| NOT.6 | Coordinates transient expression with a score, event record or other complementary form. |
| NOT.7 | Repairs difficult reading or manipulation after the interpretation is established. |
| CMP.12 | Constructs the effective interpreter or translation when a computational reader is needed. |
| B.5.MPC | Connects abstract relations and computation to preparation, physical execution and interpreted observation. |
| C.2.8 | Characterizes structure recovered under the intended reader's preparation, access and available operations. |

### NOT.8:End
