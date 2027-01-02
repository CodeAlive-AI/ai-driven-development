## A.15.7 - Situation-Responsive Work Steering and Next-Action Selection

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Choose the next action while Work is under way and current facts matter.

**Reader.** A person, team, robot, AI system, organization, or other deciding System that must choose what should happen next during ongoing Work, or someone supporting that choice.

### A.15.7:1 - Problem frame

**Use this when.** Use this pattern when you are in the middle of Work, current facts can change what should happen next, and a domain Method sets what is allowed.

**First useful result.** Give a supported next-action answer in ordinary language, with the content needed for its use:

1. **Decision now:** state the selected continuation and its grounds, or the limitation that requires a stop or return to another question.
2. **Performer.** Identify any performer conditions on the selected action. Name a particular intended performer when the decision appoints or requires one. A later choice between eligible performers can be part of the arrangement. Name the chooser separately when it matters.
3. **Stop and feedback:** retain the stop, fallback, reconsideration or observation condition that the selected continuation or receiving use needs.

For a reversible local choice, ordinary project language is enough. When a use needs to cite, compare, audit, or rely on an identified claim, use an existing sufficient episteme or identify one under C.2.1. Preserve access when later reliance requires it. The answer states the supported result and its grounds.

**What could change the choice now?** A new cue may favour a different action within the same limits (§§5.1–5.2). A change in the world can also leave a previously sound report or recommendation unusable now (§§5.3–5.4). If the means of finding out or acting in time have changed, check what is still possible (§§5.5–5.6).

**What goes wrong if missed.** A plan, policy, score, case file, recommender output, dashboard, trace, or pattern body is treated as the chooser. Every cue is forced into a heavy decision record, or every adjustment is called improvisation. The team may also invent an option set after the real issue has become stale information, missing authority, missing capability, or no current Work at all.

**What this buys.** You can tell who decides how to continue the current Work, what authority they have and what the domain Method allows. A familiar response or a quick adaptation may suffice. Compare actions, develop candidates or plan tool calls as the situation requires (§4.3).

**Not this pattern when.** Use the nearest applicable pattern instead:

- Before Work exists, use `A.15.2` for intended-work content and `A.15.5` for work-entry readiness.
- After an interruption, use `A.15.10` when the purpose, governing method or unfinished contribution must be recovered before a useful next action can be selected. If these are already available, continue here.
- When ongoing Work is blocked because a performer, support, or continuation-state relation is missing or unsupported—not because known candidates need choosing—use the actual-Work branch of `A.15.8` to repair that configuration or stop, then return here.
- For a settled short procedure with no material branch, use the applicable domain Method; consult its `A.3.2` MethodDescription when a description is needed.
- For a choice outside current Work when the chooser and `OptionSet` are already known, use `C.11`.
- If you lack candidates, compare what the next step needs with what you can supply now (§4.3, C.39.INV §4.4.1). Use a generation Method for the problem and `C.18` for the account of what was tried or retained, or for a front.
- After the action is fixed, use `C.24` if calls to tools or services must be planned. An already prescribed action can enter C.24 before Work begins; it needs no A.15.7 decision.
- For intended-work content or plan revision before or during Work, use `A.15.2`; return here when current facts require a next-action choice.
- For retrospective Method recovery, use `A.3.1.MR`.

**Adapt to the domain.** Apply the steering Method to the domain facts, constraints and intended result that can change the next action. Find the limits on variation in the promises made and in the rules for this work. Check what must remain true while you change course as well as what must hold at the end (§4.1).

### A.15.7:2 - Problem

Situation-responsive Work needs more than permission to vary. A practitioner must notice which facts can change the continuation, remain within the applicable domain Method, distinguish choosing from performing, and know when to stop or reconsider. `C.11` compares an already formed `OptionSet` for a known chooser. Steering selects a next continuation from current Work facts; planning records or revises intended-work content before or during performance. Tool-call planning begins after the underlying action has been fixed.

Without a steering Method, teams oscillate between two errors. They follow an obsolete plan as though nothing changed, or they call unconstrained variation improvisation and lose reviewability. In both cases the current fact, relevant Method limits, chooser, performer, and return condition disappear.

### A.15.7:3 - Forces

| Force | Tension |
| --- | --- |
| Responsiveness versus method discipline | Current facts may require a different continuation, but the domain Method limits admissible action. |
| Speed versus truthfulness | Keep a supported choice as light as its consequences allow. When a changed condition or missing required support defeats a consumed premise, compare feasible refresh, a supported alternative, fallback or stop. |
| Recognition versus explicit comparison | A familiar cue may support one response without constructing an `OptionSet`; several live alternatives may require `C.11`. |
| Choice versus action | The deciding System and intended performer may be the same or different, and neither a score nor a document occupies either position. |
| Domain Method versus steering Method | The reusable way being performed and the Method for choosing its next action are distinct even when the same Work enacts both. |
| Feedback versus claims about past performance | A new observation can guide the next choice and reveal an earlier unsupported claim. Correct the claim while preserving the actual occurrence history. |
| Plain use versus durable reliance | Most local choices need a readable sentence; another use may need a separately identified claim-bearing episteme and supporting relations. |

### A.15.7:4 - Solution

What must the work accomplish or preserve? What could go wrong before I could correct it? What can I tell in time? What does the Method require or leave open? Who can still act, and when should we reconsider?

Keep the answer as small as its use permits. Once you can justify a next action or identify what prevents one, you can stop looking for actions. Complete any explanation or report due with that decision.

#### A.15.7:4.1 - Keep the two Method positions distinct

The **domain Method** is the reusable way whose current enactment is being steered. It states the applicable way of doing, participant meanings, intended results, when each condition must hold, including what must hold throughout and what is required only at the end, allowed variation and stops. Before choosing a pause, trace what others might need while the work is paused (A.3.1 §4.1).

The **steering Method** supplied here uses current facts to choose one next action within those limits.

One Work can enact both Methods. Establish the actual performer under A.13 and admit the dated Work under A.15.1. Ground each `enactsMethod` relation separately. For assignment attribution see step 1. If the choice itself merits an account as smaller Work, establish its performer, occurrence and any relation to the larger Work.

To claim that the domain Method includes this steering Method, establish both identities and the composition relation under A.3.1 and B.1.5 or another applicable rule. Composition leaves actual enactment open. Reading a description, following a plan or receiving advice alone establishes none of these relations.

#### A.15.7:4.2 - Run the seven-step steering Method

1. **Identify the ongoing Work.** Which performance needs a decision? For a Work claim apply A.15.1:4.1, including common construction and each performer's A.13 core. For that claim, check performance, enactment of the domain Method (§4.1) and containment through the stated cutoff. Recheck at closure.

   For attribution under a particular assignment apply F.6 separately. It presupposes both performer and assignment. If attribution fails, retain independently established Work. Recheck any challenged admission premise and its consequences.

   If the Work in question has yet to begin, stop here. If the work is still to be chosen, [work back from the result to the operations and possible performers](15-a-15---system-role-method-work-alignment.md#a154---solution). If the way to obtain the result is missing, [find or develop one](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394---solution). Where the division of a method differs from that of its performance and support, [trace how they fit together](../09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa4---solution). Use A.15.2 to plan, A.15.5 to assess readiness or C.11 for a known chooser comparing a formed `OptionSet`. After completion identify any later Work separately (A.15.6:4.6).
2. **Use the facts needed for the action, its grounds and any required report.** Name the relevant observation, participant response, available material, resource or safety limit, commitment, case fact, or time pressure. Recover the source and time conditions that can change its use. A missing timestamp or the age of a record alone does not defeat applicable information.

   Check what the current action needs to succeed and when the Method requires a stop. Try changing one condition or a combination the current cue could miss. Keep the other known facts and dependencies intact. Even when the action would work, the cue may reveal an opportunity. Compare what the proposed continuation could achieve with what the current one would deliver. Trace what else could reveal it and when. [Work back from when a correction must take effect](../09-part-c---kernel-extension-specifications/141-c-41-of---fit-a-checklist-to-its-occasion-of-use.md#c41of41---locate-an-occasion-that-can-change-the-work) to choose what to ask or observe now. A cue can be accurate about a condition that no longer holds (§§5.3–5.4).

   When a changed condition or missing required support defeats a relied-on claim, retain the other qualified information and name the affected limit. Use `C.11.DUA` to compare a feasible, timely refresh with a supported narrower action, the declared safe fallback or stopping. Obtain the needed evidence for the selected use; do not act on an unsupported premise because refresh is costly.

   An observation sentence suffices for a directly checkable cue.
3. **Recover both Method positions.** What does the domain Method allow or require? Where must you stop? What do you use to choose within those limits? Draw on descriptions, plans, policies, scores, case models, recommendations or displays for the information they supply. Add the §4.1 account of co-enactment or composition only when claiming or relying on it.
4. **Which actions must you consider?** Keep to actions the domain Method and current constraints allow. If the Method requires one action and no material choice remains, skip comparison. Check that the work can be allocated and performed in time, including any joint action or later appointment (step 6). Respect the Method’s stops. If one workable response suffices, you can stop looking as soon as you establish one. To recommend it as the best, account for the alternatives you leave out (`C.11:4.2`).

   **Could the list itself guide the choice?** Before dropping an unused offer, ask how it got on the list. Could two cases that led to different actions now give the chooser the same list?

   Suppose one decision settles the matter. Group the cases by the revised list and everything else the chooser can tell in time (§5.5). Apply the rule in use to the revised inputs. Where it leaves the choice open or gives no response, identify what would settle the choice before predicting it. To reproduce a particular old choice for each case, use the old rule on the original inputs if it determines that choice. For a choice someone actually made, trace the evidence of what they chose. Within each group the required choice must be the same and must remain available (C.29.1:4.4). For a guarantee of the result alone, look for an action that works throughout each group. In either task, if you can set and use the responses independently in time, choose one per group. Otherwise show how one permitted rule can meet the task across all groups in time. Where no action covers the group, locate the condition that defeats each available response. Can you change that condition before acting? Otherwise [derive what an additional action must achieve](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do) or divide the group so each part admits a common response and signal the part in time.

   **How many different messages will we need?** Ask what the recipient must still be able to report as well as do. For finitely many possible cases and actions, use complete lists of feasible actions that would secure the result in each case. An empty list rules out a guarantee. For this count assume that sending or omitting the message changes only what the recipient knows. Suppose the sender knows the case and can choose and reliably send any agreed value before the choice. The recipient knows when to act and can apply any agreed rule in time. For the action alone, with no other clues, find the fewest actions that together cover all cases. A feasible cover gives an upper bound. Cases with pairwise disjoint lists give a lower bound. If the bounds meet, the count for the action is settled. Keep the cases and answers for any reporting duty. Otherwise, for a small list, start at the lower bound. For each candidate set start with the full list of cases and cross off those served by at least one action in that set. If none remain, stop. If all sets of that size fail, increase the size by one. The first successful size is minimal. Each message value can select only one action. Conversely, the sender can name a suitable action from that cover (C.39:4.3.4).

   If the recipient must also recover a fixed earlier answer for each case, group cases by that answer. Let `k(g)` be the minimum number of actions covering group `g`.

   * From the message alone, the recipient needs the **sum of the minima** `Σ_g k(g)`. Different answers require disjoint sets of values. Send the answer together with the local action number.
   * If the recipient already knows the answer and nothing else about the case, the **largest minimum** `max_g k(g)` suffices and is necessary. Reuse the numbers in each group. Any smaller range fails in a group that needs that many actions.

   With one value, the recipient can act without a signal. What if the recipient has other clues? Group situations only by what the recipient will know independently of the message when deciding. Within each group, what action and what answers must the message enable? If the sender knows which group the recipient is in, find the fewest message values that suffice within each group. When you can choose the code for each group independently, reuse the same values. The largest of the resulting minima is necessary in its own group and suffices across the groups (§5.5).

   **What if the sender knows less?** Give the same message to situations the sender cannot distinguish. For each message and each set of clues at the recipient, try one action and any required report that work throughout the remaining cases. Try other assignments of messages where this fails ([C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). Check against the actual means of signalling. What will the rule in use choose, and will it work in time?

   When further candidate development is needed to make a supported choice, start with the gap between what you can supply now and what you need next (§4.3). Use a generation Method for that problem and `C.18` if you need a generation account, an archive or a front.

   When the obstacle is a known constraint or missing required ground, resolve that question under its rule or stop; see step 6 and section 4.3. Do not hide invention inside choice.
5. **Use the lightest choice mode.** State the cue, comparison, quick forecast, value concern, or mandatory criterion that can change the answer. A familiar response fits when the cue reliably identifies conditions for that response and the expected consequences serve the recipient’s purpose and meet any mandatory criterion. A claim that it is better than alternatives additionally needs the comparison rule and basis that establish that claim.

   **How far ahead must you look?** Project each proposed action through the next opportunity to detect and correct a departure. Include what could change before the correction takes effect (§5.2). For a guarantee, keep an action only if every course still possible respects the intervening limits and admits a workable continuation. Can those entitled to decide choose compatible continuations using only what each will then know? Check that those who must act can carry them out. Cover every choice left free under the promise. If that fails, locate the first lost opportunity to intervene. An earlier cue can help only if a permissible response can still take effect. Otherwise change the initial action or preparation, or use the required stop. If the action takes you away from other work, [what could safely wait until you return](../09-part-c---kernel-extension-specifications/150-c-44-br---decide-what-can-wait-until-you-return.md#c44br41---what-would-i-be-leaving)?

   When several live alternatives require comparison, pass the chooser, current `OptionSet` and comparison basis to `C.11`. Include an inquiry question only when it is live under C.11's conditions; an already supported choice needs no invented probe or omission account.
6. **Keep choosing, authority, and acting separate.** Identify who makes the decision. For the selected action, establish any constraints on who may or can perform it. A decision can appoint a performer, authorize joint performance or leave allocation to a later choice. If timely availability is part of the promise, give grounds that such an allocation can work in time. If the choice depends on permission, responsibility, commitment, capability, or authority, establish that relation instead of inferring it from a system-role label or recommendation score.

   **By when must someone know who will act?** When could the action still start in time? [Would finishing exactly at the deadline suffice](../09-part-c---kernel-extension-specifications/153-c-45---design-how-signs-guide-thought-and-action.md#c4542---work-back-from-a-choice-that-can-still-help)? Match what the task needs to what the possible performers could supply. Work back from when the result is needed. Allow for getting the job to each participant, preparation, execution and delivery of the result. Check for an earlier booking deadline and verify authority and access. Compare when the chooser can expect the information needed to assign the job with the opportunities to commit in time. Allow for late or missing answers. If the choice must cover several possibilities still open then, find an allocation that works across them (C.39:4.3.4). For support needed before the demand is known, [check what must already be reserved](24-a-15-8-ms---configure-methodological-support-for-work.md#a158ms41---pattern-use-unfolding). If acting together is allowed, check that the participants can make their contributions together in time. Where one workable allocation suffices, you can stop looking once you establish one. If someone is entitled to choose later, cover every option you must leave open (steps 4–5).

   If no single reservation will do, check when the chooser can learn what distinguishes the needs. Can the choice wait, can notice arrive earlier or can you reserve more than one performer? Even a reservation for each possibility leaves the task of getting the work to the right performer and completing it in time (§5.6).

   If you lack a fact needed for the assignment, look for a source that could supply it in time. If permission is missing, check whether anyone can grant it in time. If the equipment or time is lacking, try a different allocation or way of doing the work. For other obstacles, check what the participants can do and may change. Establish separately any duty of another System to supply the information or remove an obstacle. Use a supported alternative or stop if necessary.
7. **Return the supported answer and its continuation conditions.** When an action is selected, state the action, its grounds, any performer already chosen and any allocation still to be made under the decision. Include the stop, fallback, observation or return conditions the receiving use needs. If no action can yet be supported, state the blocker and the supported return or stop.

   If the choice revises a `U.WorkPlan`'s intended-work content, update that plan separately under `A.15.2`.

   If the receiving claim needs a distinct Work occurrence for the performed action, follow step 1 for its performer and independent admission; add F.6 only for assignment-bound attribution. Otherwise retain the action and observation at the current Work grain. Ground any asserted operation application separately.

   Use any resulting observation that bears on a subsequent choice. If it challenges an earlier Method-enactment or Work claim, recheck that claim and its dependents as in step 1; correct or retract the claim when the new grounds refute it. Preserve the actual performance history.

#### A.15.7:4.3 - Select the branch

| Situation | What to use now | Result and stop |
| --- | --- | --- |
| The domain Method already requires one action | Skip comparison. Check timely allocation and performance under step 6. | Follow the Method or its selected description with its existing stop. |
| One familiar live cue points to one response and a quick consequence check passes | Use the recognition branch in this pattern. | The decision, its live cue, any performer condition and any stop or feedback condition needed for the continuation. |
| Several admissible actions remain and comparison can change the choice | Use `C.11`. Add `A.19` kernels only when their comparison or selection result matters. | For an action selected under the applicable constraints, return to §4.2 steps 6–7 to establish who will act or how that choice can be made later, and what feedback is needed. If the task accepts a set, distinguish ties, incomparability and uncertain comparisons and identify who may choose an action. If a single choice is still open, state what would settle it and who can decide. Follow any next question named in the `ChoiceResult`. |
| Adequate action candidates need to be developed | Compare what you can supply now with what is needed next (C.39.INV §4.4.1). Use a subject-specific generation Method; use `C.18` for a generation account, an archive or a front. | New candidates or a failure to generate; no premature choice. |
| The action is fixed but calls to tools or services must be planned | Use `C.24`. | A call plan or, after a route probe, a checkpoint return; the call plan is not the underlying choice. |
| A changed condition or missing required support defeats an action-guiding claim | Keep the other qualified information; compare feasible, worthwhile refresh with a supported narrower action, the named safe fallback or stopping under §4.2. | Qualified information supports the selected continuation, with the affected limit stated. Age or a missing administrative time field alone does not invalidate an applicable claim. |
| A required safety, authority, capability, applicability, or current-Work condition is unresolved or fails | Use `A.2.2` for capability, `A.15.1` for performed Work and `A.15.5` only for readiness to start. Use the governing pattern for each condition of safety, authority or applicability. | Retain the supported result. Identify the missing fact or the condition that failed. Obtain a needed basis, make a permitted repair, choose a supported alternative, or stop. An unresolved or failed condition does not establish action, permission, capability, Work, or a Method change. |

A current account may treat an unexamined outcome or recurring adjustment as ordinary, so that no question enters this choice. `B.5.PI` uses a selected demonstration, handover or other ordinary work occasion to compare a result with its use and develop a question or retain an early cue. It requires access and attention, not a prior diagnosis. Use it when that contribution is needed; ordinary next-action selection does not require auditing every action.

If a useful method keeps going unconsidered, find where it would still change an action. What can the chooser already notice there? [Connect the method to that occasion](27-a-15-11---make-methods-noticeable-in-work.md#a151142---explain-the-relevance-relation) and check whether the cue itself supplies a choice the performer was to make. The current constraints determine whether the newly recognised action is admissible.

#### A.15.7:4.4 - Keep the first result light

For a reversible local choice give the action, its grounds and stop, and who will act or how to assign the work in time (§§5.1, 5.6).

When a current or later use needs an identified claim-bearing episteme, reuse a sufficient one or identify one under `C.2.1`. State the decision or observation it concerns and the distinctions on which that use relies. Arrange durable access when later reliance requires it.

### A.15.7:5 - Archetypal Grounding

#### A.15.7:5.1 - DJ performance

The DJ is already performing. Follow the choice of the next track to distinguish a method for steering ongoing work from the particular action selected as the music and crowd change.

In this constructed case the set is scheduled for 20:00–21:00 UTC on 20 July 2026. Take the moment of choice as the cutoff. Assume the A.15.1:4.1 grounds for admitting `SetWork-1 : U.Work` through that point, including the A.1:4.2 construction. The DJ has performed under `EventPerformanceMethod-1` since 20:00. The history so far meets the local containment conditions for `EventService-1` throughout that interval. Recheck at closure.

The DJ controls selection and transitions, meeting the local `SetPerformerRole` criterion. Event designation and control of playback establish `RA-DJ-Set1` under the local `SetPerformanceAssignment` rule. No assignment-bound attribution is requested.

The DJ is already performing under that Method. The current track is ending, the DJ hears that room response has fallen, one promised genre constraint applies, and three known tracks fit the remaining time. In this set the promised dance genre must continue through the transition. One track would change genre. Of the two tracks in that genre, one opens without a beat. The other opens with the four-beat pulse the DJ can still hear the dancers clapping. In the headphones the next downbeats align. The DJ chooses the track with that pulse and will hold the current loop if the decks drift apart before the change.

The genre condition eliminates one track. The crowd cue and the check in the headphones give the DJ a reason for this choice between the two eligible tracks. Losing alignment changes the next action. The described selection, cue check and stop condition supply the separate basis for saying this Work also enacts the steering Method. The performance history supplies its domain-Method enactment; neither claim follows merely from the other. The playlist supplies the available material; the performance and selection facts above ground the two enactment claims.

For a short answer under §4.4, call the track with the matching beat B. “Choose track B. It keeps the promised genre and its beat matches the dancers’ pulse. If the decks drift apart before the change, hold the loop.”

#### A.15.7:5.2 - Social dance or jazz

During a performance, a participant recognizes a familiar phrase ending. A brief response fits the domain Method and the others’ current contributions. A quick forecast suffices here because the next cue will come in time to adjust the continuation and the response respects the limits until any adjustment can take effect. A later adjustment cannot undo a missed entrance. If the timing of this entrance matters, check it before committing (§4.2, step 5). Compare materially different contributions under `C.11` when that comparison could change the choice.

The performers, deciding System, musical or movement material, interaction, Methods, and Work occurrence remain distinct. “Improvisation” is a retrieval word here, not a universal Method or permission for random variation.

#### A.15.7:5.3 - Case handling and stale information

A worker is performing one case-handling Work occurrence under a domain Method. A displayed case state predates newly filed evidence. The new evidence changes a fact consumed by the displayed state, so the worker refreshes that affected claim before relying on it. If refresh is unavailable, the worker uses the declared safe fallback or stops. The case file conveys the claims used by the worker; any authority or performed-Work claim keeps its own grounds.

The worker also uses an identified procedure whose version and applicability remain unchanged. The displayed copy has no separate expiry field, and this use requires none. The worker retains that procedure while refreshing the case-state claim affected by the new evidence. The result names the next action and its limits, with no separate certificate for retaining the unaffected procedure.

If the organization's admitted case-handling Method already includes this steering Method, state that composition separately. Do not infer it from the case model or a repeated workflow label.

#### A.15.7:5.4 - AI recommendation

An AI system proposes an inspection action. A sensor condition has changed since the model's last input. The deciding System can refresh the input and check the proposal against the current Method and safety constraints, use a safe fallback or stop. Keep the model and proposal distinct from the Systems using them. Identify who proposed the action and who can decide. Check who may and can carry it out in time, allowing for later allocation (§4.2, step 6). For an account of the decision or performance, establish who actually decided or acted, even if one System did all three. A confidence score establishes neither those roles nor current validity, capability or authority.

#### A.15.7:5.5 - Can we remove a service nobody books?

**Example of a list that guides the choice.** An automatic dispatcher must book one service per parcel before collection. Parcels go east or west. Only the offers reveal the district. The booking service always lists A and B in that order at fixed rates. Of those two carriers, only A delivers on time in the east district and only B in the west. Every eastern parcel also gets a courier offer. No western parcel does. The dispatcher books A when the courier appears and B otherwise.

During a shift the service announces it will hide the courier offer because nobody books it. Both carriers remain available. Can dispatch continue as before? Compare an eastern parcel booked with A and a western one booked with B. The dispatcher would now see identical lists and book B for both. No rule for choosing A or B from those lists alone can guarantee timely delivery.

The supervisor can ask the service to keep the offer visible until a replacement works. For example, naming the district instead of listing the courier would let the dispatcher reproduce the old choices. Its present rule would still book B for both. A developer can change it to choose A for east and B for west by district. If only timely delivery matters, the supervisor could arrange for one carrier serving both districts in time.

**Suppose the dispatch rules change again.** Only A and B are available. The service knows the district and parcel size. Only A delivers on time for eastern parcels and small western ones. Only B does for large western ones. All three cases occur. The dispatcher relies on the service’s message alone. Any reliable code can be agreed in time. Booking takes two values, one per carrier. To report the district too, the dispatcher must distinguish three combinations, east with A, west with A and west with B. If a separate label already gives the district alone, two values again suffice. Both are needed in the west.

What if the dispatcher sees only the parcel size in addition to the message? Suppose every size can go to either district. For small parcels the booking is A in both districts, but the district still has to be reported. For large parcels knowing the district also settles the booking. The service can send the district in both cases. Two values suffice and one cannot do the job. If instead the sender learns only which carrier would be on time, even a full report from that sender fails. With a small parcel and the answer A the dispatcher still cannot report the district (§4.2, step 4).

A booking history may show which carrier was booked each time. Who selected the carrier, using which inputs and which rule? Who placed the order? To investigate who recognized that the offer revealed the district, compare the developer’s original assignment and the material available then with the first proposed rule. The assignment itself might have supplied the clue. If only the installed rule survives, its origin may remain open (FPF.Reference §4).

**Back to your decision.** What can the chooser still work out after the change? What will the chooser actually do with the new information? If you need to know who devised the replacement, recover what each participant had already been given before they proposed it.

#### A.15.7:5.6 - When must the dispatcher learn which reviewer to book?

A disputed reading came from one of two labs. Only the originating lab’s reviewer can check the record in time, and only with a booking. The dispatcher may book one reviewer. If both reviewers are available for booking and the dispatcher learns the origin in time to book the right one, one booking suffices. If either lab could be the origin and the dispatcher has no way to tell which until after booking closes, neither single reservation guarantees review. Seek earlier notice or permission to book both. Even with both booked, allow time to route and complete the review once the origin is known. If neither arrangement works, reconsider the promise. Return to §4.2, step 6, when either the booking deadline or the means of finding the origin changes.

### A.15.7:6 - Bias-Annotation

- **Optimization bias:** do not force every responsive choice into a fully enumerated optimization problem.
- **Human-only bias:** deciding and performing Systems may be people, teams, robots, AI systems, organizations, or other equipped or combined arrangements.
- **Automation bias:** a recommender output, score, dashboard, or case file informs a decision only through current and applicable claims; it does not become the chooser.
- **Improvisation romanticism:** responsiveness remains bounded by the domain Method, constraints, and stop conditions.
- **Record inflation:** durable records are optional and use-driven; an observation sentence can be enough.

### A.15.7:7 - Conformance Checklist

- **CC-A15.7-1 — Current Work.** Is ongoing Work identified, or did the user stop and take the remaining question to the appropriate method in §4.2, step 1?
- **CC-A15.7-2 — Method limits.** Is the applicable domain Method and the relevant allowance or stop explicit?
- **CC-A15.7-3 — Action-guiding information.** Does every stated fact matter to the action, its grounds or a required report, and is the observation, report, recommendation, or other information current enough when that matters?
- **CC-A15.7-4 — Method relation.** Are domain and steering Methods distinct, with co-enactment or composition asserted only from its own basis?
- **CC-A15.7-5 — Available actions.** Are mandatory action, recognition, comparison, generation, and tool-planning branches kept separate? If the list of actions changes, what can the chooser still infer? How will the rule in use respond?
- **CC-A15.7-6 — Chooser and performer.** Does the account identify the deciding System and distinguish a named performer, a jointly allocated action or an authorized later choice according to what was decided? Do any claimed authority and capability have their own grounds?
- **CC-A15.7-7 — First result.** Does the answer state the supported continuation or blocker and its grounds, with any stop or feedback condition needed for its use?
- **CC-A15.7-8 — History and corrected claims.** Are later observations, plan changes, performed actions and Method changes kept at their actual times, with any refuted earlier claim corrected and its dependents rechecked?
- **CC-A15.7-9 — Plain use.** From the plain answer and the practitioner’s knowledge of the work, derive what to do or why to stop. Can you tell who may act or how to assign the work, and when to reconsider, without using later definitions?

### A.15.7:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “The dashboard chose the next action.” | Name the deciding System; state which current dashboard claim it used and why that claim remained applicable. |
| “We improvised.” | State the limits of the domain Method, the current fact and the action chosen. What was decided about who would act? What would call for a stop or another look? |
| “Every cue needs a decision dossier.” | Keep a reversible live cue in ordinary language unless another use relies on a durable claim. |
| “The steering Method is obviously part of the domain Method.” | Assert composition only with the admitted Methods and an obtaining composition relation. A needed co-enactment claim instead requires two separately grounded enactments. If neither relationship is asserted or needed, retain the ordinary next-action answer without adding one. |
| “The recommendation was recent enough.” | Establish that the action-guiding claims remain applicable. When a consumed premise is defeated, refresh it, use a supported alternative or safe fallback, or stop. |
| “The plan already contains the action, so Work occurred.” | Keep plan revision, next-action answer, and performed Work separate. |
| “Several options might exist, so use C.11 first.” | Recover the current Work, relevant Method limits, facts, and available actions first; use `C.11` when the live alternatives need comparison. |

### A.15.7:9 - Consequences

| Benefit | Cost or caution |
| --- | --- |
| Responsive Work remains methodical without becoming rigid. | The practitioner must identify the few facts that can change the next action. |
| Familiar cue recognition stays lightweight. | High-consequence cases require grounds adequate to the consequence. An already supported choice may suffice; uncertainty in a consumed premise can require comparison, refresh, fallback, or stop. |
| Choosing, authority, and acting remain visible. | A recommender cannot absorb accountability merely because it supplies a score. |
| Feedback can improve later choices or Methods. | Preserve the actual occurrence history. Correct or retract an earlier claim when new grounds refute it, and recheck dependent conclusions. Preserve an earlier claim edition when the receiving use needs it. |
| `C.11`, candidate generation, and `C.24` keep clear entry points. | The user must stop this pattern when another question becomes current. |

### A.15.7:10 - Rationale

This pattern supplies a reusable Method for a common working question: which continuation is warranted during current Work, under which conditions can it proceed, and what remains to allocate? Identify the deciding System and any performer it appoints. Keeping the steering Method distinct from the domain Method permits separate enactment or composition claims when the use needs them and their grounds hold.

The pattern begins before late-stage option comparison and ends before tool-call planning or performed-action recording. That placement keeps the first result small and makes explicit comparison, generation, planning, evidence, and assurance conditional rather than universal burdens.

### A.15.7:11 - SoTA-Echoing

| Source line | Contribution | FPF adoption |
| --- | --- | --- |
| Reviews of [high-risk decision-making](https://pmc.ncbi.nlm.nih.gov/articles/PMC10564111/) (2023) and [recognition-primed decision-making in sport](https://pmc.ncbi.nlm.nih.gov/articles/PMC9252097/) (2022) | Distinguish direct recognition, diagnosis or adaptation, quick simulation, rule-based response, analytic comparison, and adaptive response in different situations. | **Adopt the plurality of choice modes.** Do not turn one occupational model into a universal law; use the lightest mode for the current case. |
| Mature representation standard: [OMG CMMN 1.1](https://www.omg.org/spec/CMMN/1.1/About-CMMN) (2016) | Represents discretionary, event-centered case work whose later actions can depend on changing case information. | **Use as a representation contrast, not as current universal practice.** A case account can name or describe its deciding System. That System's agency and authority, and the next-action Method used, require their own grounds; notation alone does not establish them. |
| [OMG Essence 2.0 Beta 2](https://www.omg.org/spec/Essence/2.0/Beta2) (beta, March 2026) | Offers a beta proposal for describing and composing engineering-method elements. | **Use only as neighboring beta Method Engineering.** Its beta status and method-description purpose do not make it a stable next-action doctrine. |
| Method Engineering lineage: the [2010 situational Method Engineering review](https://www.jucs.org/jucs_16_3/situational_method_engineering_state.html) and a [2023 review](https://doi.org/10.1016/j.procir.2024.06.001) | Describe ways to construct or adapt Methods for a situation. | **Keep as neighboring Method Engineering.** Constructing or describing a Method and choosing the next action during its enactment are distinct activities; a claim about a dated Work occurrence of either requires its own A.15.1 basis after A.13 identifies the performer. |

### A.15.7:12 - Relations

- **Builds on:** `A.3.1` for domain and steering Method identity; A.13 for each actual performer; `A.15.1` for independently admitted current Work and each separately obtaining enactment; F.6 when the result must also identify the assignment under which that Work was performed; and `A.10` when a source-to-use account must remain replayable.
- **Coordinates with:** `A.15` for SystemRole–Method–Work alignment before next-action selection; `A.15.6` for recovery of the subject from project, process, or case wording before live Work steering; `A.15.2` for intended-work content and a separate WorkPlan change; `A.15.5` for work-entry readiness; `B.1.5` for admitted Method composition; `C.11` for comparison among a current `OptionSet`; `A.19` to choose which characteristics to retain for a state description or forecast, or for a comparison or selector result; `C.18` for a generation account, an archive or a front; `C.24` for tool-call planning after the action is fixed; and `G.11` for scoped refresh.
- **Keeps separate:** chooser, intended performer, authority, capability, MethodDescription, plan, recommendation, performed action, result, and later Method or description change.

### A.15.7:End
