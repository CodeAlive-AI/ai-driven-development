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

**Three recognition cases.**

- A DJ is already performing. The current track is ending, the room response has changed, a promised genre constraint applies, and several known tracks remain possible. The question is what to play next, who will make the transition, and what cue would make the DJ abandon it.
- A case worker is handling an open case. New evidence may make the displayed case state stale, while policy and authority bound the allowed response. The question is whether to refresh, take the safe fallback, compare several live actions, or stop.
- A robotic maintenance system receives a recommendation during inspection. A sensor state has changed since the recommendation was produced. The question is whether the recommendation remains usable, needs refresh, or must give way to a safe response.

**What goes wrong if missed.** A plan, policy, score, case file, recommender output, dashboard, trace, or pattern body is treated as the chooser. Every cue is forced into a heavy decision record, or every adjustment is called improvisation. The team may also invent an option set after the real issue has become stale information, missing authority, missing capability, or no current Work at all.

**What this buys.** The user gets a supported continuation or a named blocker, with the domain Method, current Work, deciding System, intended performer when one is needed, and applicable authority, stop and feedback conditions clear. Familiar recognition, quick adaptation, explicit comparison, candidate generation, and tool-call planning remain different branches rather than one universal procedure.

**Not this pattern when.** Use the nearest applicable pattern instead:

- Before Work exists, use `A.15.2` for intended-work content and `A.15.5` for work-entry readiness.
- After an interruption, use `A.15.10` when the purpose, governing method or unfinished contribution must be recovered before a useful next action can be selected. If these are already available, continue here.
- When ongoing Work is blocked because a performer, support, or continuation-state relation is missing or unsupported—not because known candidates need choosing—use the actual-Work branch of `A.15.8` to repair that configuration or stop, then return here.
- For a settled short procedure with no material branch, use the applicable domain Method; consult its `A.3.2` MethodDescription when a description is needed.
- For a choice outside current Work when the chooser and `OptionSet` are already known, use `C.11`.
- For missing action candidates, use a subject-specific generation Method; use `C.18` only for an open-ended candidate archive and front.
- After the action is fixed, use `C.24` if calls to tools or services must be planned. An already prescribed action can enter C.24 before Work begins; it needs no A.15.7 decision.
- For intended-work content or plan revision before or during Work, use `A.15.2`; return here when current facts require a next-action choice.
- For retrospective Method recovery, use `A.3.1.MR`.

**Adapt to the domain.** Apply the steering Method to the domain facts, constraints and intended result that can change the next action. For example, a DJ tests a transition against the promised genre and live response; a maintenance practitioner tests an intervention against the equipment state and applicable safety conditions. The same steering operations can yield different actions because their domain premises differ.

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

Use the following steering Method. Keep the answer as small as the current decision permits, and stop as soon as a result or blocker is available.

#### A.15.7:4.1 - Keep the two Method positions distinct

The **domain Method** is the reusable way whose current enactment is being steered. It states the applicable way of doing, participant meanings, intended result or preserved condition, allowed variation, and stops.

The **steering Method** supplied here uses current facts to choose one next action within those limits.

One current Work occurrence may enact the domain Method and, when this steering Method is used, also enact the steering Method. Before either claim, use A.13 to identify the actual performer and A.15.1 to admit the dated Work independently.

If this account must also say under which assignment the Work was performed, check that relation separately through F.6. Ground each `enactsMethod` claim separately; neither follows from the other.

If the choice must be treated as a smaller Work occurrence, identify its own performer and Work basis and state its relation to the larger Work only when that relation obtains.

A domain Method may instead be an admitted composite containing the steering Method as a submethod. That requires the identity of both Methods and a composition relation under `A.3.1` and `B.1.5` or another composition rule. Method composition does not prove that a Work occurrence enacted the submethod.

Reading this pattern, consulting a MethodDescription, following a plan, or receiving a recommendation does not by itself establish those Method, composition, or enactment claims.

#### A.15.7:4.2 - Run the seven-step steering Method

1. **Confirm current Work or close this entry.** Name the ongoing Work occurrence at the grain that changes the decision. When the performed-Work claim matters, use the full A.15.1:4.1 admission test, including the candidate occurrence's common construction and every actual performer's A.13 core. Ground the claimed domain-Method enactment as section 4.1 explains.

   If this steering account must also identify the assignment under which the Work was performed, check that assignment separately through F.6; F.6 identifies neither performer nor assignment. Its failure alone leaves independently admitted Work intact; if the same finding questions a premise of that admission, recheck that premise and the claims that depend on it.

   If Work has not begun, stop using this pattern: use `A.15.2` for intended-work content, `A.15.5` for work-entry readiness, or `C.11` only when a known chooser must compare an already formed `OptionSet`. Do not turn intended Work into a current occurrence or every small action into separate Work.
2. **Use only action-guiding information about current facts.** Name the relevant observation, participant response, available material, resource or safety limit, commitment, case fact, or time pressure. Recover the source and time conditions that can change its use. A missing timestamp or the age of a record alone does not defeat applicable information.

   When a changed condition or missing required support defeats a relied-on claim, retain the other qualified information and name the affected limit. Use `C.11.DUA` to compare a feasible, timely refresh with a supported narrower action, the declared safe fallback or stopping. Obtain the needed evidence for the selected use; do not act on an unsupported premise because refresh is costly.

   A directly checkable live cue needs an ordinary observation sentence, not a universal situation record or evidence dossier.
3. **Recover both Method positions.** State the domain Method and its relevant allowances and stops. When this steering Method is being used, keep that contribution clear. Add a separately grounded co-enactment or admitted-submethod account under section 4.1 only when that relationship is asserted or needed by the receiving use; an ordinary next-action answer need not assert either. Use a description, plan, policy, score, case model, recommendation or dashboard for the information it supplies to the deciding System.
4. **Which actions must you consider?** Keep to actions the domain Method and current constraints allow. If the Method requires one action and no material choice remains, follow it and stop using this pattern. If one workable response suffices, you can stop looking as soon as you establish one. To recommend it as the best, account for the alternatives you leave out (`C.11:4.2`).

   **Could the list itself guide the choice?** Before dropping an offer that nobody took up, ask how it got on the list. Try two cases in which the chooser took different actions. Could the chooser now get the same list in both? What else would let the chooser distinguish the two cases in time?

   Suppose a single decision will settle the matter. To keep the previous choices, first work out what the old rule would select in each case with the original inputs. Now group the cases by what the chooser can tell from the revised list and all other clues available by the deadline.

   Can you reproduce the old choices? For each group, check whether the old rule would select the same action in every case on the original inputs and whether that action remains available (`C.29.1:4.4`). If so, you can assign that action to the group. To guarantee a result, you can use any action that works throughout the group. Check every group.

   When a group has no such action, work back from the conflicting requirements. How could you divide the group so that each part admits a common response? Could you tell the chooser in time which part applies? Could you devise another response that works for the whole group?

   **Test the rule in use.** With the new inputs, what action will it actually select in each case? Will that meet the requirement in time? See §5.5 and `C.39:4.3.4`.

   When further candidate development is needed to make a supported choice, use a subject-specific generation Method; use `C.18` only when an open-ended candidate archive and front are needed.

   When the obstacle is a known constraint or missing required ground, resolve that question under its rule or stop; see step 6 and section 4.3. Do not hide invention inside choice.
5. **Use the lightest choice mode.** State the cue, comparison, quick forecast, value concern, or mandatory criterion that can change the answer. A reliable cue may support a familiar response after an applicability and consequence check. A claim that it is better than alternatives additionally needs the comparison rule and basis that establish that claim.

   An unfamiliar or consequential case may require diagnosis, adaptation, or a quick mental or physical forecast.

   When several live alternatives require comparison, pass the chooser, current `OptionSet` and comparison basis to `C.11`. Include an inquiry question only when it is live under C.11's conditions; an already supported choice needs no invented probe or omission account.
6. **Keep choosing, authority, and acting separate.** Identify who makes the decision. For the selected action, establish any constraints on who may or can perform it. A decision can appoint a performer, authorize joint performance or leave allocation to a later choice. If timely availability is part of the promise, give grounds that such an allocation can work in time. If the choice depends on permission, responsibility, commitment, capability, or authority, establish that relation instead of inferring it from a system-role label or recommendation score.

   **By when must someone know who will act?** Work back from the last moment the action can start. Allow for preparation and any earlier deadline for reserving a performer. What will the chooser know by the time the choice must be made? Which performers could still take it on, with the necessary authority, access and time? If the choice must cover several possibilities still open then, find an allocation that works across them (C.39:4.3.4). If acting together is allowed, check that the participants can make their contributions together in time.

   For example, a team decides to have a second reviewer check a disputed reading. The assigned reviewer must inspect the original record. There are two possible laboratories of origin, each with a different reviewer. Only that laboratory’s reviewer can open the record in time, and only with a booking. The dispatcher can reserve just one reviewer. Suppose the dispatcher can learn the origin before booking and both reviewers will still be available in time for the check. The dispatcher can wait to choose. Now suppose the dispatcher learns the origin only after the booking deadline. Neither booking assures the check. The team could arrange for the dispatcher to learn the origin earlier. If the team can change the booking limit and reserve both reviewers, the dispatcher still needs the origin in time to route the reading and allow the reviewer to finish. If neither arrangement is possible, reconsider the promise. In general, keep the time of the allocation distinct from the time of the action.

   If you do not know whether the required authority, access or other condition holds, seek the needed information from an appropriate source, use a supported alternative, or stop.

   If the required relation is known not to obtain, choose an admissible alternative, repair the relevant conditions under their governing rule, or stop. An obligation for another System to supply information or make the repair needs its own ground.
7. **Return the supported answer and its continuation conditions.** When an action is selected, state the action, its grounds, any performer already chosen and any allocation still to be made under the decision. Include the stop, fallback, observation or return conditions the receiving use needs. If no action can yet be supported, state the blocker and the supported return or stop.

   If the choice revises a `U.WorkPlan`'s intended-work content, update that plan separately under `A.15.2`.

   If the receiving claim needs a distinct Work occurrence for the performed action, follow step 1 for its performer and independent admission; add F.6 only for assignment-bound attribution. Otherwise retain the action and observation at the current Work grain. Ground any asserted operation application separately.

   Use any resulting observation that bears on a subsequent choice. If it challenges an earlier Method-enactment or Work claim, recheck that claim and its dependents as in step 1; correct or retract the claim when the new grounds refute it. Preserve the actual performance history.

#### A.15.7:4.3 - Select the branch

| Situation | What to use now | Result and stop |
| --- | --- | --- |
| The domain Method already requires one action | Follow the Method or its selected description. | The required action and its existing stop; no steering or decision wrapper. |
| One familiar live cue points to one response and a quick consequence check passes | Use the recognition branch in this pattern. | The decision, its live cue, any performer condition and any stop or feedback condition needed for the continuation. |
| Several admissible actions remain and comparison can change the choice | Use `C.11`. Add `A.19` kernels only when their comparison or selection result matters. | For an action selected under the applicable constraints, return to §4.2 steps 6–7 to establish who will act or how that choice can be made later, and what feedback is needed. If the task accepts a set, distinguish ties, incomparability and uncertain comparisons and identify who may choose an action. If a single choice is still open, state what would settle it and who can decide. Follow any next question named in the `ChoiceResult`. |
| Adequate action candidates need to be developed | Use a subject-specific generation Method; use `C.18` only for an open-ended archive/front question. | New candidates or a failure to generate; no premature choice. |
| The action is fixed but calls to tools or services must be planned | Use `C.24`. | A call plan and checkpoint return; the call plan is not the underlying choice. |
| A changed condition or missing required support defeats an action-guiding claim | Keep the other qualified information; compare feasible, worthwhile refresh with a supported narrower action, the named safe fallback or stopping under §4.2. | Qualified information supports the selected continuation, with the affected limit stated. Age or a missing administrative time field alone does not invalidate an applicable claim. |
| A required safety, authority, capability, applicability, or current-Work condition is unresolved or fails | Use the pattern that defines or tests that condition—for example, `A.2.2` for capability, `A.15.1` for performed Work, and `A.15.5` only for work-entry readiness; keep safety, authority, and applicability with the pattern that defines them. | Retain the supported result: if a needed fact is unknown, name the gap; if the applicable test fails, name the failed condition. Obtain a needed basis, make a permitted repair, choose a supported alternative, or stop. An unresolved or failed condition does not establish action, permission, capability, Work, or a Method change. |

A current account may treat an unexamined outcome or recurring adjustment as ordinary, so that no question enters this choice. `B.5.PI` uses a selected demonstration, handover or other ordinary work occasion to compare a result with its use and develop a question or retain an early cue. It requires access and attention, not a prior diagnosis. Use it when that contribution is needed; ordinary next-action selection does not require auditing every action.

When an available method repeatedly goes unconsidered at a relevant moment, use `A.15.11` to connect it with an occasion in the work. This can make a useful candidate available to step 4; the current constraints determine which actions are admissible.

#### A.15.7:4.4 - Keep the first result light

For a reversible local use, speak plainly: “Choose track B because the room response changed and it satisfies the promised genre constraint; the DJ performs the transition; abandon it if the next cue shows the transition is failing.”

When a current or later use needs an identified claim-bearing episteme, reuse a sufficient one or identify one under `C.2.1`. State the decision or observation it concerns and the distinctions on which that use relies. Arrange durable access when later reliance requires it.

### A.15.7:5 - Archetypal Grounding

#### A.15.7:5.1 - DJ performance

The DJ is already performing. Follow the choice of the next track to distinguish a method for steering ongoing work from the particular action selected as the music and crowd change.

In this constructed case, assume the full A.15.1:4.1 admission basis is independently established for one performance from 20:00 to 21:00 UTC on 20 July 2026, including that occurrence's A.1:4.2 common construction. Its complete history satisfies the declared local containment predicate's boundary, window and applicability conditions for the admitted System `EventService-1`. The independently identified performer System is the DJ. The local `SetPerformerRole` criterion requires control over track selection and transition; the observed behavior satisfies it independently of the Work label. The declared `SetPerformanceAssignment` species assigns that kind when event designation and control of the set's playback obtain. Both stipulated facts establish `RA-DJ-Set1` for the stated set and window.

The performance history shows the DJ following the independently identified `EventPerformanceMethod-1`. With admission established, identify `SetWork-1 : U.Work` and assert its grounded domain-Method enactment and containing-System relation. No assignment-bound attribution is requested.

The DJ is already performing under that Method. The current track is ending, the DJ hears that room response has fallen, one promised genre constraint applies, and three known tracks fit the remaining time. In this set the promised dance genre must continue through the transition. One track would change genre. Of the two tracks in that genre, one opens without a beat. The other opens with the four-beat pulse the DJ can still hear the dancers clapping. In the headphones the next downbeats align. The DJ chooses the track with that pulse and will hold the current loop if the decks drift apart before the change.

The genre condition eliminates one track. The crowd cue and the check in the headphones give the DJ a reason for this choice between the two eligible tracks. Losing alignment changes the next action. The described selection, cue check and stop condition supply the separate basis for saying this Work also enacts the steering Method. The performance history supplies its domain-Method enactment; neither claim follows merely from the other. The playlist supplies the available material; the performance and selection facts above ground the two enactment claims.

#### A.15.7:5.2 - Social dance or jazz

During one performance, a participant recognizes a familiar phrase ending and chooses a contribution that fits the domain Method and the other participants' current response. A quick forecast is enough because the contribution is reversible and the next cue arrives immediately. If several materially different contributions need comparison, the chooser forms a current option set and opens `C.11`; otherwise no formal comparison record is needed.

The performers, deciding System, musical or movement material, interaction, Methods, and Work occurrence remain distinct. “Improvisation” is a retrieval word here, not a universal Method or permission for random variation.

#### A.15.7:5.3 - Case handling and stale information

A worker is performing one case-handling Work occurrence under a domain Method. A displayed case state predates newly filed evidence. The new evidence changes a fact consumed by the displayed state, so the worker refreshes that affected claim before relying on it. If refresh is unavailable, the worker uses the declared safe fallback or stops. The case file conveys the claims used by the worker; any authority or performed-Work claim keeps its own grounds.

The worker also uses an identified procedure whose version and applicability remain unchanged. The displayed copy has no separate expiry field, and this use requires none. The worker retains that procedure while refreshing the case-state claim affected by the new evidence. The result names the next action and its limits, with no separate certificate for retaining the unaffected procedure.

If the organization's admitted case-handling Method already includes this steering Method, state that composition separately. Do not infer it from the case model or a repeated workflow label.

#### A.15.7:5.4 - AI recommendation

An AI system using a model proposes the next inspection action, but a sensor condition changed after the model's input window closed. The model and recommendation remain separate from the deciding and performing Systems. The responsible deciding System refreshes the input, tests the recommendation under the current Method and safety constraints, uses a safe fallback, or stops. A confident score establishes neither currentness, authority, capability, nor the action.

#### A.15.7:5.5 - Can we remove a service nobody books?

**Example of a list that guides the choice.** An automatic dispatcher must book one service per parcel before collection. Each parcel goes to the east or the west district. All the dispatcher knows about the destination comes from the complete list of offers it gets before booking. The booking service lists carriers A and B in that order at fixed rates for every parcel. Of these two, only A delivers on time in the east and only B in the west. The service adds a courier option for every eastern parcel and for no others. The dispatcher books A when the courier appears and B otherwise.

During a shift the booking service announces it will hide the courier offer because nobody books that service. Can dispatch continue as before? Compare an eastern parcel for which the dispatcher booked A with a western parcel for which it booked B. Both bookings remain possible. With the shorter list, the dispatcher would book B for both. Even a new rule for choosing between A and B could not guarantee timely delivery. The dispatcher would have exactly the same information in both cases.

The shift supervisor can ask the service to keep the offer visible while a developer prepares a replacement. For example, the service could drop the courier offer and include the district in every reply before booking. That would give the dispatcher enough information to repeat the old choices. Its present rule would still send both parcels by B. The developer can change it to select A for the east and B for the west using the district directly. If only timely delivery matters, the supervisor could instead arrange for one carrier that delivers on time in both districts and use it for every parcel.

A booking history may show which carrier was booked each time. Who selected the carrier, using which inputs and which rule? Who placed the order? To investigate who recognized that the offer revealed the district, compare the developer’s original assignment and the material available then with the first proposed rule. The assignment itself might have supplied the clue. If only the installed rule survives, its origin may remain open (FPF.Reference §4).

**Back to your decision.** What can the chooser still work out after the change? What will the chooser actually do with the new information? If you need to know who devised the replacement, recover what each participant had already been given before they proposed it.

### A.15.7:6 - Bias-Annotation

- **Optimization bias:** do not force every responsive choice into a fully enumerated optimization problem.
- **Human-only bias:** deciding and performing Systems may be people, teams, robots, AI systems, organizations, or other equipped or combined arrangements.
- **Automation bias:** a recommender output, score, dashboard, or case file informs a decision only through current and applicable claims; it does not become the chooser.
- **Improvisation romanticism:** responsiveness remains bounded by the domain Method, constraints, and stop conditions.
- **Record inflation:** durable records are optional and use-driven; an observation sentence can be enough.

### A.15.7:7 - Conformance Checklist

- **CC-A15.7-1 — Current Work.** Is ongoing Work identified, or did the user stop and name `A.15.2`, `A.15.5`, or `C.11` for the question that remains?
- **CC-A15.7-2 — Method limits.** Is the applicable domain Method and the relevant allowance or stop explicit?
- **CC-A15.7-3 — Action-guiding information.** Does every stated fact matter to the action, and is the observation, report, recommendation, or other information current enough when that matters?
- **CC-A15.7-4 — Method relation.** Are domain and steering Methods distinct, with co-enactment or composition asserted only from its own basis?
- **CC-A15.7-5 — Available actions.** Are mandatory action, recognition, comparison, generation, and tool-planning branches kept separate? If the list of actions changes, what can the chooser still infer? How will the rule in use respond?
- **CC-A15.7-6 — Chooser and performer.** Does the account identify the deciding System and distinguish a named performer, a jointly allocated action or an authorized later choice according to what was decided? Do any claimed authority and capability have their own grounds?
- **CC-A15.7-7 — First result.** Does the answer state the supported continuation or blocker and its grounds, with any stop or feedback condition needed for its use?
- **CC-A15.7-8 — History and corrected claims.** Are later observations, plan changes, performed actions and Method changes kept at their actual times, with any refuted earlier claim corrected and its dependents rechecked?
- **CC-A15.7-9 — Plain use.** Can a cold practitioner understand what to do before meeting the formal distinctions?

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
- **Coordinates with:** `A.15` for SystemRole–Method–Work alignment before next-action selection; `A.15.6` for recovery of the subject from project, process, or case wording before live Work steering; `A.15.2` for intended-work content and a separate WorkPlan change; `A.15.5` for work-entry readiness; `B.1.5` for admitted Method composition; `C.11` for comparison among a current `OptionSet`; `A.19` only for a comparison or selector result; `C.18` only for an open-ended candidate archive/front; `C.24` for tool-call planning after the action is fixed; and `G.11` for scoped refresh.
- **Keeps separate:** chooser, intended performer, authority, capability, MethodDescription, plan, recommendation, performed action, result, and later Method or description change.

### A.15.7:End
