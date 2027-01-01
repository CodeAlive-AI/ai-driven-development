## RHY.14 - Observe and Compare Rhythmic Performance and Response

> **Type:** Method
> **Status:** Stable

### RHY.14:1 - Problem frame

**Use this when** you need to establish what a performance or a response shows about rhythm. An existing observation may answer the question. A timing average can hide an unmatched attack. Equal attack positions can hide a break in continuous movement. A listener’s desire to move and the movement they perform may differ.

Identify the relation or response at issue and the passage in which it can be observed. Return the observation or comparison the evidence supports. If it leaves a material distinction open, name it. If further observation is being considered, weigh what it could establish against the work it would require.

Use MDPE.12 to combine different kinds of music-or-dance evidence for a wider question. For a rhythmic observation, match events, trace the course between them or examine the particular response at issue. Use the operation the question requires.

### RHY.14:2 - Problem

Observation selects what becomes visible. An onset detector can miss a quiet stroke or count a reverberation twice. A camera can show placement without revealing the pressure a partner uses. A request to tap changes listening into a task that includes producing an action.

Choose an observation that preserves the relation the question concerns. Examine any loss of information that could change the conclusion, such as a missed event or an interruption between two matched landmarks.

### RHY.14:3 - Forces

| Force | Practical tension |
| --- | --- |
| Resolution and relevance | Finer timestamps help when they measure the event relevant to the question on a suitable time reference. |
| Summary and continuation | A compact value can hide a missed event, changed grouping or interruption between landmarks. |
| Report and performed response | What a participant feels, intends and does can answer different questions. |
| Comparable conditions and actual use | Controlling a comparison can remove the partner, expressive variation or support needed by the real task. |

### RHY.14:4 - Solution

#### RHY.14:4.1 - Select the rhythmic result and an adequate observation task

Identify the rhythmic result needed. The question may concern event placement, duration, reference continuation, coordination, whether a partner can use a signal, effort, desire to move, pleasure or another specified response. Keep distinctions that can change the answer or its use.

Use an adequate observation if available. To design one, imagine the passage with and without the required contribution. Follow each version through the proposed recording or listener task. A shared report defeats a guarantee of telling the two apart from that report alone. For a decision in the passage include the other signs available in time. Check that the same information cannot occur both with and without the contribution over the range at issue. How can the observer use it to tell which occurred? Where both could give the same answer, look for another sign at the point of divergence or limit the finding to what that answer supports.

- For **event placement**, identify the events whose positions matter and what they are to be related to. The reference may be another observed event or one prescribed by the work.
- For **continuation**, examine the sound, movement or contact through the relevant span, including its preparation and release where they matter.
- For **interaction**, identify the joint result that matters. For an attributed response, establish whose cue was available, who could change the next action and what the receiver did with that information in this passage.
- For **experienced response**, use the participant’s account of that response under the stated listening or performing conditions. Ask for the account when it is needed and can be obtained.
- For **enacted movement**, identify evidence of the action in question. To judge its timing or coordination, relate it to the required reference.

Use RHY.4 if the target event or received landmark is unclear. Locate an attack, peak, weight transfer or judged perceptual position by a rule appropriate to that event. For a question about transfer or retention, RHY.13 identifies the conditions of the probe. Use the relevant observation here within those conditions.

#### RHY.14:4.2 - Match events without concealing omissions or additions

Start with the temporal relation the question asks you to compare. Select the passage, the events and a rule for identifying them. A question about how two performers end a freely phrased passage can be answered by the interval between their releases. If the task concerns a scored position, a pulse or another prescribed reference, establish which events should correspond to it and what ornament or displacement is permitted. Preserve ambiguities that could change the conclusion.

For a complete ordered phrase with one attack per place and no extras, check the counts and test the first against the first, and so on. For ornaments or missing attacks, keep the possible positions after each stroke. Advance by a match, omission or extra attack consistent with what you know. A single stroke may fit two windows. Count it twice only if it serves both parts by agreement. Discard assignments that cannot account for the rest of the phrase. Check which meet the performance requirements. Even if none pass, alternative accounts of a mistake can call for different corrections. Look for a distinguishing sound or movement and report any remaining ambiguity.

For a question about adherence to an intended time, compare each established match with its prescribed time, including deliberate offsets. A signed difference gives the direction of the deviation under the sign convention used. The absolute value gives its size. When the question concerns a stable offset or drift, examine how the intervals and differences change across the passage. Report any summary with its matched events and unresolved locations.

Before using a detector result to judge a performer, check event identifications that could change the judgement. A quiet attack, echo or changing sound envelope can affect detection. Use the recording or another suitable observation where it can distinguish a detector error from an event the performer produced. If it cannot, keep the identification open. Preserve confirmed performed events in the comparison.

For observations from different devices, apply RHY.4 to their time reference and recording delays. If an uncertain delay could explain an apparent timing error, state that limit on attributing the error to the performer. For a claim about a particular joint performance, also establish that the recordings cover that take. Check the origin of the records independently of their alignment (§5.1).

**Can the recording settle where the accent fell?** Suppose placement from fraction `u` through `v` of a beat is acceptable, with `0 ≤ u ≤ v ≤ 1`. Call the recorded times of the two beats `x` and `z`, with `x < z`, and that of the accent `y`. Find the time at each edge of the permitted range by going that fraction of the way from the first beat to the second. How far inside each edge is the accent?

    margin after the opening = y − ((1 − u)x + uz)
    margin before the close  = ((1 − v)x + vz) − y

Placement meets the requirement when both actual margins are nonnegative. A recording delay common to all three events cancels. A common positive change of time scale preserves both signs. To check recovery in seconds, establish the clock rate as well.

How accurately must we locate the events? Suppose each recorded time can still be off by at most `e` in the same units. Each edge can move by at most `e`, since its two weights are nonnegative and sum to one. The accent can move the other way by as much again. If both recorded margins are at least `2e`, the placement is within the agreed range. Could a smaller margin suffice? If all combinations of these errors are possible and the beats stay in order, the limit is exact. To reduce the first margin by `2e`, put both beats `e` later and the accent `e` earlier. Reverse those shifts for the second. Either margin below `2e` therefore allows a miss. If the errors are linked, [keep the combinations the recording permits](../../sections/09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir42---construct-the-jointly-compatible-cases).

**Did the time from beat to accent change between two takes?** On a calibrated clock subtract the time of the first beat from the time of the accent in each take. Each elapsed time can be off by `2e`. The difference can be off by `4e`. An observed gap greater than `4e` rules out equal elapsed times. With only these four timestamps, all combinations of errors in the closed ranges possible and admissible event order throughout, a smaller gap or equality still permits a common time. Each elapsed time can move continuously across its full error range, so the two ranges meet.

**Before recording, how far apart can we count on the contacts being?** For beats of lengths `S` and `L`, with `S ≤ L`, compare the latest allowed short-beat contact `vS` with the earliest long-beat contact `uL`. If placement alone constrains the player, the smallest difference in elapsed times between successful attempts is `D = max(0, uL − vS)`. Overlap permits a difference of zero. If preparation and recovery restrict the choice further, this remains a lower bound. For a tighter bound, keep only timings the player could actually combine. How close can those contacts come? Can they reach that separation ([RHY.13 §4.2](26-rhy-13---test-transfer-retention-and-support-dependence-of-r.md#rhy1342---build-a-rhythmic-contrast-that-can-answer-the-question))? Check that the player can succeed in both attempts.

Suppose successful performances must differ by at least `D`. Could the record alone rule out a fixed time, even without assuming success when interpreting the record? In the least favourable direction the recorded gap could shrink by `4e`. If every successful pair is more than `8e` apart, every recorded gap will exceed `4e`. Even allowing `2e` either way on each observed elapsed time leaves the two ranges disjoint. A separation `D > 8e` suffices. What if the separations approach `8e` from above but never reach it? Every pair still passes this test, though we can promise no fixed extra margin. If the player can attain a separation of `D` and all those errors are possible, `D ≤ 8e` allows a recorded gap of at most `4e`, since the errors can reduce the gap by any amount up to `4e` or to zero. Then a fixed time could also explain that record if no further evidence excludes it.

For an actual record, extend each observed elapsed time by `2e` in each direction. Where the two ranges overlap, a fixed time still fits the four readings under these assumptions. To establish placement, check both margins for each take. At an exact edge, even a fine recording can leave success open. To guarantee a favourable reading under every allowed error, allow an actual margin of at least `4e` at each edge. Each recorded margin will then be at least `2e`. Conflicting observations call for checking the clock, event identification and error bounds. A common delay, linked errors or independently established beat times can change both bounds. Check what the available clock and observation procedure actually allow (§5.1).

#### RHY.14:4.3 - Preserve the relevant course between landmarks

When the question concerns sustained sound, continuous movement, changing pressure or a shaped envelope, select the portion that must continue or change. Observe that portion at a resolution that can reveal the consequential interruption, peak, release or reversal.

A few snapshots may establish the sampled positions. To assess a break between frames, compare the gap between observations with the shortest break that matters. If such a break could fit unseen, check first for a justified model or bound for the movement. For a quantity that must stay within a band, could it get outside and back between these two readings at its fastest possible rate of change (SOM.3 §4.3)? If the answer is still open, closer observations can help when available for that passage. More frequent images alone cannot establish changes in pressure that the camera cannot detect. State which features it supports. Equal starts, ends and peaks permit different paths between them.

For a human or partnered passage, a short demonstration, recording or observation of the partner’s response may answer the question. If continuation was lost, locate where it became unavailable. Visible motion may continue while contact pressure is lost. Use an adequate observation of pressure for that claim, or report what the partner experienced on the basis of their account.

Return the relevant trajectory, marked span or qualitative contrast with its reference. Use RHY.7 to compare structural properties when needed. Seek further samples if they can resolve a question worth the additional work.

#### RHY.14:4.4 - Elicit the response actually needed

For an experienced response, use an existing account or ask for the participant’s response to this passage. When the intended use can depend separately on pleasure and on the urge to move, ask about each. A single rating can hide opposite preferences (§5.3). Explain a scale if you use one. A participant’s description can suffice for a rehearsal.

Keep response tasks distinct when combining them changes what is measured. Tapping adds a performed action. Continuous rating takes attention during the passage. A body map reports where a sensation was felt. Asking afterwards reduces some competing demands and relies on recall. Interpret each response under the conditions in which it was obtained.

For movement, observe the entry, alignment with the beats, continuation through a gap or a stop. A partner's timely entry can establish that a duet met its target. If the question is whether the partner read a particular gesture, consider other ways they could have entered, such as a known count or another player's sound. A reliable participant account or a change communicated in time only through that gesture, followed by an identifiable response to the change, can support the reading. A camera may show the hand without showing what the player could see. Reconstruct the view, the moment the alternatives became distinguishable and [what the player did while the choice was still open](22-rhy-9---arrange-rhythmic-actions-and-timing-cues.md#rhy944---try-the-receiving-relation-while-the-passage-continues). A later trial may show what the pair can do now while leaving their earlier entry unexplained. Keep the live partner when assessing mutual adjustment. The producer's confidence and a listener's desire to move answer questions about their own experience.

Include differences in familiarity, reference interpretation, preparation, arrangement and opportunity to move when they affect the comparison. Someone instructed to remain still has a different opportunity to act from a freely moving participant. Use only the personal information needed for the comparison.

#### RHY.14:4.5 - Compare the observations and keep their consequences distinct

Compare observations under conditions appropriate to the claim. Identify the condition under comparison, whether deliberately changed or found in earlier performances, and other differences that affect the claim. A within-person or within-pair comparison may settle a local question. A population or causal claim needs a design adequate to it.

Choose the unit from the use of the result. A count of performers who made their entry can settle a participation threshold. A count that includes entries anywhere in the phrase can be the same for simultaneous and staggered entries. To accept a joint entry, use evidence that the required performers entered within the agreed timing in the same take. A report already made under that condition may suffice. Inspect particular events or responses when their order, distribution or relation can change the answer. Include missed actions, interrupted continuation and receiving responses when they affect interpretation. A smaller timing error for the matched attacks may coexist with an unusable sequence. Different listeners or purposes may favor different passages.

Use suitable grounds for timing, perception, interaction and burden. C.16 and A.19.CPM guide measurement and comparison. Use MDPE.12 when the result must be combined with wider performance, recognition or cultural evidence. If a choice is needed, use the method and authority that apply to it.

Report what was observed, under what conditions and what it establishes. State material limits on a comparison. A reference to an accessible observation, a short annotated recording or demonstrated contrast can suffice when the recipient can use it for the question at hand.

Finish when the evidence answers the question or the remaining limit is clear. Use C.11.DUA when deciding whether to seek another observation. If the event convention, detector, passage, participant, support or observation task changes, reconsider conclusions whose use depends on that change.

**In practice:** identify the relation or response at issue. Interpret the events, continuous course or participant’s account under the conditions observed. State what the evidence supports.

### RHY.14:5 - Archetypal Grounding

These constructed observations show how to interpret and calculate a rhythmic result.

#### RHY.14:5.1 - A smaller average hides an unmatched attack

The intended passage has five attacks at 0, 0.5, 1, 1.5 and 2 seconds, with no additional attacks. The local task accepts a deviation up to 0.10 seconds for event matching. It requires all five attacks.

Recording A contains attacks at 0.02, 0.52, 1.20, 1.52 and 2.02 seconds. Inspection confirms five performed attacks. The rule matches four, each 0.02 seconds late. The expected event at 1 has no match in its window. The performed attack at 1.20 falls outside every window. The two unmatched entries describe the failed correspondence under this rule. One displaced attack can account for both.

Recording B has exactly five attacks, all matched. Their signed deviations are −0.04, 0.03, −0.02, 0.04 and −0.01 seconds, giving a mean absolute deviation of 0.028 seconds. A’s mean of 0.02 seconds covers four matched attacks. B meets the complete-sequence criterion. A misses it.

Select B for this five-attack passage. If repair of A is wanted, examine the attack observed at 1.20 seconds. A task permitting that displacement as an ornament would need matching and success conditions that reflect it.

**An ambiguous correspondence.** Another fragment requires attacks at 0 and 0.12 seconds and allows a deviation of 0.10 seconds. The recording contains one confirmed attack at 0.06 seconds. It falls inside both windows and can satisfy only one expectation. The fragment fails the two-attack requirement. For a repeat of the whole fragment, that is sufficient. If the correction depends on which action was omitted, inspect an identifiable sound or movement in the recording. Where it gives no distinction, report the unresolved match.

**Can the recording settle the placement (§4.2)?** Two tracks from different rehearsals can both follow the same click. First establish which records belong to each take. Return to [the 1.20 s beat](24-rhy-11---coordinate-simultaneous-rhythmic-layers.md#rhy1154---move-an-accent-without-moving-the-pulse). At 0.54 s from the first beat the accent is exactly at the 45% opening. A common recording delay leaves that judgement intact. If the contact alone could have happened a little earlier, the recording now allows a miss as well as a success. Check what the detector used to mark contact before asking the player to move it.

Now compare [the 1.00 s and 1.30 s beats in RHY.13 §5.2](26-rhy-13---test-transfer-retention-and-support-dependence-of-r.md#rhy1352---relative-timing-transfers-to-a-changed-beat-period) under the same 45% to 55% rule. Suppose the performer actually lands at 0.55 s and 0.585 s, the closest two successful times. Use only the start and contact times in each take, with errors of up to 5 ms on each timestamp in any combination. The first elapsed time could read 0.56 s and the second 0.575 s. The apparent difference is 15 ms. The two ranges, 0.550–0.570 s and 0.565–0.585 s, overlap. A fixed 0.5675 s fits these four readings. It would miss both targets. Relying on successful placement to exclude it would assume part of what we wanted to test.

With errors bounded by 4 ms instead, any two successful times are at least 35 ms apart. Their recorded difference is at least 19 ms. A fixed timing could account for at most 16 ms. This resolves the timing difference whenever both attempts succeed. To establish success from an actual record, still check both placement margins in each take. If the recording gives the two edge times exactly, the corresponding margins are zero. With errors still possible, both placement judgements remain open. To infer use of the partner’s gesture, return to [RHY.13 §4.2](26-rhy-13---test-transfer-retention-and-support-dependence-of-r.md#rhy1342---build-a-rhythmic-contrast-that-can-answer-the-question).

#### RHY.14:5.2 - Sampled peaks do not show continued support

Two recorded movement variants have the same initial position, peak at the accent and final position. The receiving task needs a continuing sweep through the accent.

The video shows the motion between the three landmarks. A continues the sweep through the accent. B stops, accents and restarts. The intervening motion distinguishes the variants.

A meets the visible-continuation requirement. If the partner reports a loss of contact pressure, the report supplies the partner’s account of what they felt and the video still establishes visible motion. For a claim about pressure itself, use a suitable contact observation. A partner-response comparison can answer a question about how the partner received the contact. If that evidence is unavailable, state the corresponding limit.

#### RHY.14:5.3 - A listener's preference does not yet show movement

Ask “How much did you want to move?” and “How much pleasure did you experience?” A seated listener compares two passages using the same five-position scales for desire to move and for pleasure. Suppose the listener rates A at 5 for desire to move and 3 for pleasure, and B at 2 and 5 respectively. Movement was not observed.

This listener reports a stronger desire to move for A and greater pleasure for B. If that listener wants to try the passage that gave them the stronger desire to move, their ratings favour A. If they want to repeat the one they enjoyed more, their ratings favour B. Choosing what matters today, or how to weigh the two experiences, is still up to the listener. Claims about coordinated movement or another population require evidence for those outcomes.

For a session with other participants, the organiser can offer A for an exploratory trial when that is the decision entrusted to them. A claim about those participants' preferences requires evidence relevant to them. To establish that they moved together, examine the actions and their timing in the same session. Individual reports can still answer a question about the reported experience of those who responded.

#### RHY.14:5.4 - Equal endings leave internal coordination open

Two ensemble versions begin and end together. In A, a marked middle entry is also coordinated; in B, one player's entry comes after the others have passed the receiving cue. The recording preserves that middle passage.

The endpoints tie. The middle entry distinguishes the versions and A meets the coordination requirement at that cue. If B is to be repaired, use RHY.9 or RHY.10 to examine the cue or adjustment. Other internal relations can be assessed when they matter.

For a booking requiring only that final release, an adequate record of the endpoints can settle the timing criterion for both versions. If the next job requires the bassist to follow an unannounced change by the drummer, use evidence that distinguishes the bassist responding to the drummer, the drummer adjusting to the bassist and both following the same count. When a signal changes, trace the information and the following action in the same take. An adequate earlier take can qualify that contribution without a separate solo exercise.

### RHY.14:6 - Bias-Annotation

A timestamp, questionnaire score and participant’s observation each support claims about the task that produced them. Before treating a number as a measure of rhythmic quality, examine what matching, filtering or averaging discarded. Preserve differences between participants when they change the conclusion or its use.

### RHY.14:7 - Conformance Checklist

- The observation addresses the stated rhythmic question. Where it leaves important alternatives unresolved, the account identifies them.
- An event comparison reports unmatched expectations, unmatched observations and ambiguous correspondences that could change its interpretation.
- Continuous-course claims have observations or explicit assumptions adequate to their interval.
- Claims about an arrival, a participant's experience and who adjusted to whom have grounds for the particular result attributed. A joint timing criterion can be settled with individual adjustments still unresolved.
- The account describes comparison conditions and any recording or delivery effect that limits the result.
- The result answers the question within the conditions examined or states the material limit. A change in conditions calls for reassessment where it affects reliance on the result.

### RHY.14:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Useful correction |
| --- | --- |
| Ranking timing after discarding unmatched events | Report timing for the matched events and describe the expected and observed events left unmatched under the rule. |
| Inferring uninterrupted movement from its beginning and end | Use evidence of the intervening course or a justified bound or model. If it is insufficient, identify the missing information. |
| Calling the fastest detector timestamp the perceived beat | Use the receiving landmark and task selected through RHY.4. |
| Treating pleasure, desire and movement as one response | Use reports of pleasure or desire for those experiences and evidence of movement for the action at issue. |
| Treating endpoint agreement as whole-passage synchrony | Use evidence of the internal relations covered by the synchrony claim. |

### RHY.14:9 - Consequences

A local observation can establish a rhythmic difference, explain a performance or inform a choice. Preserve its conditions of use. To extend the conclusion to another passage or population, or attribute an effect to a cause, establish the grounds for that extension.

### RHY.14:10 - Architectural Rationale

A calculation can establish the structure of a passage. Observing the performance can establish which events or movements took place. A participant’s account can establish what they experienced. To compare these results for the same passage, match the relevant events, examine the intervals at issue or elicit the particular response the question concerns.

Use RHY.4 to establish a timing relation or the correction required, and RHY.7 to compare rhythmic structures. Use the present method to establish a performance or response observation they need. MDPE.12 guides a wider comparison of music-or-dance evidence. General measurement and evidence rules apply to the claims made.

### RHY.14:11 - SoTA-Echoing

| Source or supplied contribution | Adopted operation | Limit and serious alternative |
| --- | --- | --- |
| London et al., [comparison of perceptual-center methods](https://doi.org/10.3758/s13414-019-01747-y), as used in RHY.4 | Tapping and aligning a click can yield different information about perceived timing. In §4.1 keep the task with the estimate and choose the one appropriate to the desired response. | A physical event timestamp is sufficient for a physical-event question; perceived placement may require another task. |
| [Body maps of the sensation of musical groove (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12503160/) | The online study asked about desire to move, pleasure and the locations of felt sensations. Keep questions separate when their answers serve different uses. | The reported body locations concern sensations. Evidence of movement is needed to establish which parts moved. The selected tracks limit conclusions about genre preference. |
| Lau et al.'s [robot ensemble integration](https://doi.org/10.7717/peerj-cs.2632), used in RHY.9 | Preserve the distinction between endpoint and within-passage coordination. | Reuse a sufficient endpoint result for an endpoint question; inspect internal relations only when the task needs them. |
| MDPE.12, with RHY.4 and RHY.7 | Use task-specific rhythmic observations in a wider comparison of performance and response when needed. | A timing or structural measure can answer its own question. A claim about a receiving participant’s response needs evidence of that response. |

If the organiser may choose by pleasure or desire to move, preserve both preferences. One overall rating can conceal a difference in ranking, even for the same listener (§5.3). If the distinction matters, use separate reports or ask for the missing response. The body-map study describes separate tasks. Use §4.4 to choose what to ask and §4.5 to interpret the answers. If the additional time affects the choice of task, use available estimates of the burden or establish what it would take (§4.5).

A single overall judgement suffices when it is the choice criterion. If only pleasure or only desire to move matters, use an account of that response or ask if needed. For a question about coordinated movement, use appropriate movement observations and account for the preparation and performance a new observation would require. Reconsider the response task if the aim, participants or relevant distinctions change.

For §4.2 we adapt the [measurement comparison in C.16.RM §4.3](../../sections/09-part-c---kernel-extension-specifications/30-c-16-rm---repair-a-measurement-model-or-arrangement.md#c16rm43---compare-changes-by-their-predicted-contribution). Compare all reports two performances can produce when selecting the observation. For a given recording compare all performances it still permits. The two error limits in §4.2 follow from the stated timing assumptions. The change from a possible common timing to a detectable difference in §5.1 depends on what the recording preserves. Choose the detector, response scale and criterion for rhythmic quality to suit the observation needed. If the material, observation task, population or detector behaviour changes, check whether the procedure and its source still support the comparison being made.

### RHY.14:12 - Relations

Use RHY.2 and RHY.5–RHY.6 for the rhythmic structure and representation, RHY.4 for event and received timing, and RHY.7 for structural comparison. Arrangement and coordination findings can inform RHY.9–RHY.11. Use observations in RHY.12 for human practice or in RHY.13 for its specified capability question. MDPE.12 combines wider performance and cultural results. For general measurement, comparison, evidence and grounding, see C.16, A.19.CPM, A.10 and C.2.1. Use C.11.DUA when deciding whether to pursue further checking.

### RHY.14:End
