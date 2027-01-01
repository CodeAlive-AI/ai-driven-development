## SYSE.54 - Make Domain Behaviour Explicit Together with EventStorming

> **Type:** Method
> **Status:** Stable
> **Normativity:** Guidance for collaborative domain modelling in an engineering undertaking; constructed cases do not establish observed system behaviour.

### SYSE.54:1 - Problem frame

**What functions does the enterprise perform, and how do they work together?** Use EventStorming when you need to discover or change the operations behind a product or service. A list of tasks can miss the very operation that makes the next task possible.

Choose an outcome the work depends on. What had to change or stay true for the work to continue? In which object? [Work back from that change or continuing condition to its possible causes](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse544---solution). Follow the effect into the next operation. Sketch the connections so that those who know the work can correct them. Whose account or records could expose a missed dependency? When accounts differ, ask what you would do differently if the other account were right.

The first result is a functional model of the part of the enterprise you can explain, or an unanswered question that would change the design. Keep what happened, what people say happens and what you propose to change distinct. [§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding) follows a disagreement through to a proposed change in the service.

Use an existing account, clarification of a rule, a direct check or a few [stories of how the work is done](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5442---recover-events-and-reconcile-the-stories) if that settles the question. If the interaction and the expected result are clear, [express them as a test](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). This application of EventStorming covers domain modelling for engineering decisions, including changes to work without software. In sensitive inquiries, arrange safe participation before relying on apparent agreement.

### SYSE.54:2 - Problem

A process description follows the work. A life history follows one object, often through several processes. One can omit a change the other takes for granted. Reconstructing the operation that connects them can reveal a missing function, even in work that succeeds.

People can also give accurate accounts and disagree about what the result allows them to do. Is the difference in what they observed, how they work or what they want to change? Each calls for a different investigation.

### SYSE.54:3 - Forces

- Broad participation exposes missing behaviour, while too much scope prevents a usable explanation.
- Loose initial language lets different perspectives emerge; a design commitment requires enough precision
  to distinguish actions, conditions and outcomes.
- A typical path gives people something to discuss; consequential alternatives can defeat that path.
- A common timeline helps coordination, while concurrent work and negotiation do not have one fixed order.
- Software boundaries can clarify consistency and responsibility, while premature technical partitioning
  can silence the domain questions that should determine those boundaries.
- Collective understanding has value even without a polished artifact. A later user needs a recoverable
  account of the distinctions and decisions on which the engineering work relies.

### SYSE.54:4 - Solution

**Find a domain event or a condition that must hold.** Start with a result someone uses or would like to use. Follow the recipient to the step that uses it. Try that step with the result missing or withdrawn just before use. Identify what the recipient could no longer do, with which item or under which agreement. Check also for a substitute that would hide the loss. Compare the different answers those who know the work can give. What evidence could establish what each participant received or could still use then? Let the events and the conditions that matter to the work suggest how far the process extends.

**Read the same event in two directions.** In the history of an object, what became true or ceased to be true? In the process, what brought about that change and which further operations depend on it? Match the two accounts at the same occurrence. If the next operation needs a state you cannot account for, check the starting state, look for a missed change or an alternative source of the result, and question the dependency itself. What if the condition was already present and held throughout? What could have disturbed it? Trace what would have happened to the object under that disturbance. Look for work that kept the disturbance away or compensated for it. Could one protection take over for another? In the model, follow a disturbance past one missing protection. Each time another would stop it, trace what makes that response possible. [Which losses could occur together](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse5411---construct-the-joint-functioning), perhaps through one shared supply? If the condition would hold with those protections and lapse without them under the same disturbance, you have found a function to account for even if no single operation is indispensable. Check the mechanism and its limits. Where comparable disturbances occurred, compare the histories with that protection available, absent or late. The condition might have persisted on its own. A change you cannot explain and a change you expected but never saw can both reveal overlooked work.

[Build the two accounts](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5442---recover-events-and-reconcile-the-stories) to the extent the engineering question needs. In broad discovery, finding a consequential gap or disagreement and a way to investigate it can suffice. For a selected process, [reconstruct the functions](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state) and [try a variation](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5444---challenge-the-account-and-produce-a-usable-return) that could change the design. Add software structures only for an implementation question.

#### SYSE.54:4.1 - Choose the purpose and prepare participation

Choose the EventStorming format by the question. **Big Picture** reveals connections, gaps and disagreements across a domain. **Process Modelling** explains a flow, its alternatives and the decisions behind them. **Software Design** asks how to support that behaviour with state, consistency rules and interfaces. In any format, keep the distinctions the decision turns on. A single transition can matter across the enterprise. A general rule can settle a local software question.

Set a provisional scope for the inquiry. Are you explaining current behaviour or proposing a change? You can trace a change yourself. For a shared model, [involve the participants who can explain or challenge the missing connections](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/45-b-5-sd---construct-an-answer-through-substantive-discussion.md#b5sd42---select-the-construction-and-its-capable-performers). If a service supplies part of the result, who can establish what it received and did? Include those who handle exceptions and those who rely on the outcome. Where a perspective is missing, mark what needs checking with its source. Agreement among those present cannot supply a missing fact.

Work on a shared surface that everyone can inspect and correct, including at a distance. Participants can dictate and check notes unless their task requires direct editing. Give them that access where needed. Use words as well as colours. With newcomers, begin with events and add symbols to a visible legend as the need arises. Experienced participants can use the notation they share. Agree how to mark and revisit disagreements. If the group needs help keeping the question in view or bringing out dissent, enlist a facilitator. Establish separately who can authorise a change.

#### SYSE.54:4.2 - Recover events and reconcile the stories

Who does what with which object? Walk through one way of doing the work at a time. Invite corrections. If those stories answer the question, [Domain Storytelling](https://domainstorytelling.org/quick-start-guide) suffices. Where stories meet, what change in one enables or interrupts the other? [What has to stay true for the work to continue](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse544---solution)?

To find **domain events**, pause wherever an operation becomes possible or has to stop. What is true now that was not true before? What else changed that someone relies on? Name each such occurrence in the past tense. Invite participants to contribute events in parallel, in their own terms, before agreeing on common wording. For an ambiguous note, follow each reading to what it would allow next. Where the history leaves consequential alternatives open, ask the contributor which occurrence they meant. Does the note name an activity, something that happened or a state that can persist? What event establishes the state and what ends it? Mark which notes concern a past case and what supports each report. For a proposal use the past tense for what you expect to have happened by that point ([§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding)).

Follow the same object across operations and processes. What identifies it through a change? Could two changes with one name occur separately? Trace each if so. A new name or a new representation need not mean a new object. If a record can change independently of what it describes, follow both histories.

Arrange the events in time. Keep distinct cases and concurrent activities visible. Where an event changes the direction of the work, use it to separate stretches of the process. What had to happen for that event to be possible? Tell the story backwards to find gaps. What else had to happen outside this process? Mark a **hot spot** wherever a missing connection, risk or disagreement affects the result.

**Compare the accounts before reconciling them.** Several differences can matter at once. Ask participants to retell or correct the story from the start through interruptions to a useful or failed ending. What did each operation contribute and how was its result used ([E.18.NET §4.7](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/60-e-18-net---network-of-transformation-flow-structures.md#e18net47---keep-descriptions-demonstrations-architecture-and-work-outside-identity))? Where a completion means different things, what is each party entitled to expect? Follow causes and consequences outside the original scope where needed to explain the result.

- **Do the accounts concern the same occurrence?** Match the object, occasion and time. Ask what each participant observed and when they learned of it. If the claims still conflict, what record or observation could distinguish them? Retain both possibilities where the evidence runs out.
- **Do the participants work in different ways?** Apply each stated method to the same starting situation and information. Compare what each would leave for the next participant. Check what the participants actually did from their work. If a consequential difference is still unexplained, ask them to show how they would proceed and why. A demonstration can clarify the method without establishing past use. Identify where a difference in resources, permissions, local practice or purpose accounts for the difference. Check whether both ways serve the intended use. Where participants rely on each other, test how the two ways work together.
- **What would change under the proposal?** Identify what the recipient would rely on, who could provide it and who could agree to it. Establish the terms already in force, the act or circumstances that made them applicable and any open decision. Participants may agree on how to describe a proposal while still negotiating whether to adopt it.

Return to the question that led you to model the work. If accounts differed, does the explanation resolve the difference? If it changes only what participants know about the work, state what is now established and which decisions, if any, can proceed. Where the work itself would need to change, take the missing contribution or conflicting decisions to those able to change them.

#### SYSE.54:4.3 - Explain decisions and changing state

If a condition held throughout, [what could have disturbed it and what, if anything, kept it true](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse544---solution)?

**What could have produced this change?** Compare the state of the same object just before and after the event. Who or what could have made that difference? Look back along the process for a command and across its boundary for an external action. Check what would happen simply with the passage of time. Look for an earlier event to which some part of the enterprise responds by rule. Ask what else each explanation requires. Several conditions may have to hold together. A trigger can prompt an attempt without ensuring success.

**Where do the explanations part company?** Start them from the same known circumstances. If two possible triggers coincided, look for occasions when one came first or was absent. What could still change if the operation were delayed, refused or never attempted? Compare the predicted and observed effects on each object. Check permissions against the applicable rule even if nobody exercised the option. Drop only explanations inconsistent with the evidence. If none fits, revisit the history and assumptions. Repeat for remaining differences that matter. Where the triggers cannot be separated, use independent evidence of how the change occurs or keep the alternatives open ([§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding)).

**What follows from the change or the continuing condition?** Trace what it enables, requires or prevents. When a response seems automatic, ask whether it follows every time and immediately. Exceptions can expose a selection rule; a delay can reveal a wait for information or a further decision. Compare occasions with the same trigger and different reactions. Could the same operation respond differently to different loads, or could a condition change without any choice? Where a choice was made, trace it to the decision maker, the information available by then and the response it permitted. Check which information was actually used. To find a new use, look for work that waits for the same state, checks it again or recreates it. What would change there with timely notice, permission to act or access to the object itself? Check that possibility [in the work that would benefit](23-syse-2---develop-linked-use-and-system-concepts.md#syse241---start-with-one-decision-changing-use-situation).

**What does the enterprise itself do?** First check that at least one account fits the evidence and that the alternatives cover the ways the result could have arisen. If none fits, examine the conflict. With an incomplete list, qualify the inference or use a ground independent of the disputed accounts. For each explanation still possible, trace which operations [produce or maintain the effect](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse5411---construct-the-joint-functioning). Which parts of the enterprise, if any, contribute alone or together? What does each do to which object and under what conditions? If an outside system supplies the result or a condition becomes true with time alone, what must the enterprise notice or do in response? Attribute a contribution to the enterprise only if every remaining explanation supports it.

Try omitting a proposed or observed operation from ordinary and exceptional paths. What might no longer happen? What forbidden action could now succeed? What might happen too early or too late? Could another part provide the same function? Check what it could still do under the combined demand. Reconsider earlier omissions if you plan to retire several operations together. Check against actual use and outstanding commitments before deciding to retire an operation.

| Element | Question that makes it useful | Distinction to preserve |
| --- | --- | --- |
| Domain event | What consequential occurrence has happened in this account? To which case or object? | Distinguish the report from the occurrence and qualify the occurrence claim. A future scenario can propose the occurrence. |
| Command or action request | Who asks whom to do what? Who owes an answer? Who can accept, defer or refuse, and on what grounds? | What does acceptance commit anyone to? Who would do the work and how? What would distinguish acceptance from completion, delivery and use? |
| Decision rule or policy | Who or what responds, when and on what authority? | Check why the rule applies here, its exceptions, what it leaves to judgement and what the system enforces. Mark proposed changes separately. |
| Information used for a decision, often called a read model | What information must be available to whoever makes the decision, where does it come from, and can it be stale? | Compare what the participant can see with the state on which the decision takes effect. |
| State-bearing domain object or system | What changes, which identity continues, and what must remain true? | Separate each change of state from the period for which its effects hold. |
| External participant or time condition | What can happen without this team's command, and how is it noticed? | Distinguish the time of effect from the time of notice and the first possible response. For a deadline, establish what has to happen by then and how expiry is detected. |

A change can act directly on another system. A decision based on a report depends on when the news arrives. Under an agreement, what authorises action: the change, notice of it or a further decision ([§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding))? Check the clock and calendar used. If information arrives late or never, follow the wait, the alternative course and possible failure.

**Can the decisions be made as modelled?** Hide what the decision maker cannot yet know. Try an action permitted in every situation still possible. For a guarantee, [check whether it leaves a way to finish](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) after every response beyond the decision maker’s control, including every choice left to others. At each later decision, use one action for all cases still indistinguishable then. Allow time to act after any wait. If no continuation works, reconsider the earlier action, the information available or the decision point.

**What needs to stay consistent?** Trace all operations that can change the same object or affect a condition shared across objects. Which transitions are forbidden? What must hold after each change? Combine the changes that can occur together before those deciding can take account of one another’s actions. Could they break the rule, even if every pair of changes complies? Include withdrawals between checking and acting. Take the conflict and the rule to [SYSE.6 §4.4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6444---which-decisions-must-take-effect-together) to decide what, if anything, has to be settled together. Which effects must occur at most once despite interruptions or repeated reports? Match reports to the occurrence and check how the work prevents a duplicate effect.

For software design, draw a boundary around the objects whose joint condition one operation must preserve. This is a candidate **aggregate**, not a name for everything whose state you track. Move the boundary. Can you now uphold the rule inside each boundary independently? If not, what would have to cross the boundary or be decided together? Check each proposed change through the life of the objects ([§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding)).

A **bounded context** sets the limits of a model and its language. If a term crosses that boundary, try acting on it on each side. What does it entitle each side to expect? Clarify the shared meaning if the rules agree. Where both meanings matter, specify what passes between them and what else needs checking. Neither boundary determines one team, database or deployed service. Compare [ways to allocate the functions](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse54---solution). Distinguish [the structures involved](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6441---identify-which-structure-each-name-constrains) and [trace the effects of crossing each boundary](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6443---follow-state-compatibility-and-change-across-the-boundaries).

**Where does order matter?** For a conversation that could unfold many ways, mark the region on the timeline. Work backwards from each event that could end it. Keep any intermediate event that changes what someone can or must do before the conversation ends. Show the deadlines and order constraints it imposes. Leave the rest of the order open. Obtain any required formal guarantee separately. A workshop sketch does not prove it.

#### SYSE.54:4.4 - Challenge the account and produce a usable return

**Try to break the proposed flow.** First try to reach a useful ending by a simple path. If you cannot, locate what prevents it. At each step, what becomes possible, harder or too late, and for whom? Could another way of doing the work keep the benefit without that loss? Mark objections as hot spots even where the outcome is acceptable.

What could change the right response without changing what the decision maker would know? Where allowed, try the same event just before and just after a decision, then just before and just after the action takes effect. Vary together what can happen together. Compare what each participant could know, do and still be authorised to do ([§5](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse545---archetypal-grounding)). Include refusal, expiry and interruption where relevant. Use names, times and quantities to expose the rule. If a result is due, follow each branch through any waits and resumptions to that result or to a failure. An open question marks where the explanation stops.

Check claims about current practice against what happened. If a proposed rule fails, revise it and try the original path again. Take changes to existing commitments to those entitled to agree them.

**What should the new system take over?** Take an effect the intended use needs. Trace it under each account still open. Which contributions will be available again, by whose undertaking and under what conditions? Even if one service supplied the effect before, a different one may be due to supply it next time. Treat each proposed assignment as a design choice. Compare keeping the provision, building the function into the product and changing the work that needed it.

Can one arrangement meet the agreed use under all those conditions? If so, the designers can proceed on that basis even while the past attribution remains unsettled. Otherwise, where do the demands on the proposed system first conflict? Look for a difference the designers can establish before committing, a signal the operator could use later, or a way to remove the dependency. If a past event matters only to the explanation, [investigate it for that purpose](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use).

**Which scenario should become a test?** Follow the proposed change into the work that uses its effect. If plausible rules differ, choose conditions that would expose the difference there. Which outcomes still serve the intended use and respect commitments in force? Keep the freedom to choose among those that do. If none would serve, reconsider the design or the proposed use.

Express the expected behaviour directly as [linked acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). State the initial conditions, what the participants can know, the triggering action or event and the range of observable outcomes allowed by the time specified. Include the effects of delay and refusal. [Vary the contribution](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) to check what would suffice for the whole. Revisit the history and the proposed reactions wherever the new test changes the expected effect. Identify which terms have been agreed. Test actual behaviour under those conditions.

**What can we use now?** Revisit every hot spot. Identify what would settle each open question and where the work can resume. Find the applicable rule or obtain the missing observation before relying on a disputed claim. An unresolved contradiction blocks any design choice that depends on resolving it. For discovery a question worth investigating can suffice. For a process retain the flow, rules and consequential variations. For software design add the consistency and language boundaries to try. This work need not result in event sourcing, a message broker or separate services.

From the model, its accompanying material and what the recipient can know in time, reconstruct the events and the grounds for each disputed step. Where two accounts fit, compare what each would justify doing (§5). Check both against the evidence and terms in force. For a proposed rule, derive what would follow if it were adopted. Preserve the scope, any uncertainty and what would reopen the question. For a claim about independent recognition, look for evidence from the recipient’s work before a hint. Return the result to the decision about [behaviour in use](23-syse-2---develop-linked-use-and-system-concepts.md#syse24---solution), functions and their interactions (SYSE.5), architecture alternatives (SYSE.6) or what the observations establish (SYSE.10).

### SYSE.54:5 - Archetypal Grounding

**Can the crew count on a kit?** This fictional case shows how to infer what a booking does and design a change to the service. A crew has set out. Dispatch says “confirmed”, the storekeeper says “still here” and maintenance says “withdrawn”. Can all three be right?

**One history ([§4.2](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5442---recover-events-and-reconcile-the-stories)).** “Process booking” names an activity, “booking recorded” an event and “booking active” a state. Participants place “request submitted”, “booking confirmed” and “kit collected” in a row. For the same crew and kit, suppose the booking log shows a hold and a later inspection records withdrawal from service. Dispatch saw the earlier confirmation. The kit is in the store. All three reports fit. Has the crew ever collected it? Check handover and return records or ask witnesses.

**Two practices ([§4.2](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5442---recover-events-and-reconcile-the-stories)).** Dispatch sends the crew on confirmation. The storekeeper would first check maintenance clearance. Withdrawal in between can waste the trip even if everyone follows local practice. Mark the [decision to send the crew](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state) as a hot spot. What does confirmation entitle the crew to expect? When would dispatch and the store learn of a withdrawal?

**What ends the right to collect ([§4.3](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state))?** Take an unused hold on a different, cleared kit. Here the deadline, the clerk’s cancellation request and a change to the booking record all fall at 10:00. Does the right end automatically at the deadline, or only on effective cancellation? Suppose a cancellation cannot take effect before the clerk requests it. Can the clerk end the right at any time or only from the deadline onwards?

Keep other conditions fixed. Move the first cancellation request to 10:05. Of these rules, only automatic expiry ends the right at 10:00. Now ask whether the clerk could end it on the same grounds *before* 10:00. An early request alone proves no such power. Distinguish when the right ends, when the service clears the hold and when the crew learns of it. Check the terms and actual practice separately. Even automatic expiry might coexist with early cancellation. Both questions matter.

**Design the change.** Suppose the depot promises a hold for a named crew until a deadline, subject to maintenance withdrawal. While crews and the service owner negotiate a promise to supply a substitute, design the procedure for the existing one.

On this proposed timeline, “booking recorded” says what should happen, not what anyone saw. Crew C2 requests K7 for immediate use. Dispatch sees “available” in a catalogue up to a minute out of date and asks for a hold. The booking service checks current availability before accepting or refusing. Suppose it grants hold H31 until 10:00. The depot allows one active assignment per kit. A held kit blocks competing bookings.

On a pickup request, the storekeeper checks the crew’s identity and K7’s clearance. The service may accept pickup only while H31 is held for C2 and the agreed clock reads before 10:00. In accepting, it checks the assignment and moves K7 from held to handover pending in one operation. Now suppose H31 goes unused. The right to collect under it expires at 10:00, but only the expiry worker can free K7 and it runs at 10:05. For five minutes C2 cannot claim K7 and nobody else can book it for immediate use. Nothing has to run at 10:00 for the right to end. The service must check the deadline when deciding whether to accept pickup and separately release the unused kit.

**Where to check ([§4.3](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state))?** Checking each crew’s bookings alone would let two crews hold K7. Check and assign by kit instead. This settles neither the crew’s itinerary nor maintenance clearance.

If C2 leaves before handover, recording “collected” at pickup acceptance would send dispatch looking for K7 with the crew. Record collection at handover. Until then the storekeeper can stop issue. After an interruption reconcile custody and assignment before offering K7 again. If clearance is uncertain, stop and check. If maintenance withdraws clearance after the check, what can still stop handover in time?

| Challenge | Expected behaviour in the proposed model | Consequence for design |
| --- | --- | --- |
| Another crew wants K7 immediately while H31 is held | Refuse or offer another kit. | Check and assign K7 in one indivisible operation. |
| [Acceptance test](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd): C2 asked before 10:00, decision at 10:00 or later, H31 still held | Refuse pickup under H31 even before the expiry worker runs. | Use acceptance time, not request time. |
| The expiry worker runs after timely acceptance | Preserve the assignment through handover and collection. | At or after 10:00, check both the hold’s identity and its state. Release H31 only if still held. An old release cannot cancel a new hold. |
| Maintenance withdraws K7 before handover | Bar issue immediately, even if notice is late. On learning of withdrawal, stop any pending handover, alert the crew and ask dispatch about a replacement. | Can the store enforce the bar at handover? Maintain it past hold expiry while clearance is absent. |
| A withdrawal notice arrives twice or late | Identify the kit, withdrawal and time of effect. If the kit has left, locate and notify the holder. Reconcile custody and clearance. | Was issue already barred at handover? Leave this open if the order is unknown. If only one replacement is allowed per withdrawal, check for an existing approval and, if absent and warranted, grant and record one in the same indivisible operation. On a repeat, retrieve any prior approval instead of granting another. Separately prevent two issues under one approval. |

**What can the crew count on?** Show “reserved”, “handover pending” and “collected” separately. After withdrawal dispatch seeks a replacement decision and informs the crew. “Awaiting replacement decision” helps the crew decide whether to leave only if they learn of it in time. For a guaranteed substitute, which kits qualify, who can allocate one and when can it reach the crew? Which existing bookings, if any, would that promise cover?

**Test both scales.** Besides the deadline test above, try interrupting handover after timely acceptance and delaying a withdrawal notice. Check the implementation and actual depot practice separately. [In the crew’s work](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together), when would a hold suffice? When is a replacement essential? If another crew needs K7 after an unused hold, how late can release be? [SYSE.6 §4.4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6444---which-decisions-must-take-effect-together) asks which actions need coordination to prevent double booking and what can still stop a barred handover. [SYSE.6 §5.2](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse652---booking-equipment-without-distributing-the-reservation-invariant) compares two deployments that both keep the booking decision indivisible.

**Vary the time of notice ([§4.4](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5444---challenge-the-account-and-produce-a-usable-return)).** Suppose dispatch and the store have only a nightly export. Yesterday’s file looks the same to dispatch and the store whether K7 is still cleared or was withdrawn this morning. It cannot tell them when to issue and when to withhold. Waiting for a fresh check may prevent a barred issue. Can the crew still collect in time? A joint check at handover comes too late to prevent a wasted trip. Checking before departure can prevent some trips but misses later withdrawals. Compare a provisional booking with an arrangement securing a usable kit through handover. Where the depot already owes a usable kit despite withdrawal, secure it or seek agreement to new terms. The existing promise holds while negotiations continue.

**When does notice itself matter ([§4.3](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5443---explain-decisions-and-changing-state))?** A bank transfers money before notifying the seller. If transfer authorises release of goods, can the seller verify it another way in time? If the agreement requires notice, earlier verification alone cannot authorise release.

**A conversation without fixed order.** A design consultant and client revisit scope, cost and alternatives. If a price change requires immediate review, show that reaction without prescribing the order of unrelated exchanges. Follow acceptance, withdrawal and expiry of the response period. Which permits scheduling work and on what terms? A few stories of their exchanges may already suffice.

**Will the model travel ([§4.4](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5444---challenge-the-account-and-produce-a-usable-return))?** A photograph of the depot board preserves “confirmed” but may lose what it means. Keep the same photograph. The booking could still stand, or maintenance could have withdrawn clearance after confirmation without notice reaching dispatch. The photograph alone cannot establish clearance for the trip. Use the accompanying terms to find who may stop issue and who, if anyone, owes a replacement. A promise still under negotiation gives no such assurance. Check what else dispatch can learn before sending the crew. The missing answer may call for better evidence, a change to the service or a new agreement.

### SYSE.54:6 - Biases to watch

The loudest participant can make a preferred story look shared. Seek the exception handler's and receiver's
accounts, and preserve dissent at the affected step. A facilitator's plausible completion of a gap is a
hypothesis until someone supplies grounds. Familiar software objects can also dominate interpretation:
ask about domain behaviour before mapping a sticky note to a class, table or message.

Once the facts agree, return to the original objection. Would participants now act alike? They may still propose different changes or disagree about what to promise ([§4.2](24-syse-54---make-domain-behaviour-explicit-together-with-event.md#syse5442---recover-events-and-reconcile-the-stories)).

### SYSE.54:7 - Conformance checklist

| ID | A conforming use... |
| --- | --- |
| CC-SYSE54-1 | states the receiving question, current or proposed situation, scope and required perspectives. |
| CC-SYSE54-2 | checks the explanation with those who know the domain. For EventStorming the participants construct and challenge the account together and correct it where needed. |
| CC-SYSE54-3 | distinguishes events, states, reports, requests, decisions, performed work and evidence wherever these affect the answer. Identifies what, if anything, the parties have undertaken. |
| CC-SYSE54-4 | for a selected process or software design, identifies each consequential change and each condition that must persist. Relates each to the affected object, the operations that depend on it and what could produce or maintain it. Compares plausible alternatives, including external decisions and deadlines, and checks when each participant can learn of a change and act. Tests whether the proposed decisions can be made with what each participant can know then. Checks what each affected party gains or loses as the work proceeds. |
| CC-SYSE54-5 | tests consequential interpretations with concrete examples; when developing a flow, challenges its meaningful path with an action-changing variation and retains a blocking uncertainty as such. |
| CC-SYSE54-6 | derives any software consistency or language boundary from the behaviour and keeps its deployment choice open. |
| CC-SYSE54-7 | returns the model, proposed tests or a question to investigate, with grounds and limits. States which engineering choice it informs, what remains open and who could settle it. |

### SYSE.54:8 - Common failures and repairs

| Failure | Repair |
| --- | --- |
| A wall of department tasks | Recover meaningful occurrences and the behaviour connecting them; use activities when asking how an occurrence is produced. |
| Every request becomes success | Add refusal, waiting and failure outcomes; identify the condition governing acceptance. |
| Timeline treated as causal proof | Find where possible triggers can occur separately. Check the rule or physical dependency and what actually took effect. |
| Every sticky becomes a service or event-store record | Trace changes to the same object and changes to different objects that could together break one rule (§4.3). Try each proposed boundary with all the changes that could take effect before the participants learn of one another’s actions. Establish what must remain true, what each participant means by the change and when the running system must enforce the rule. Compare implementation boundaries on that basis. |
| A tidy happy path hides dissent | Revisit the attached hot spot from the missing perspective. Keep the starting facts fixed and ask what each account would permit or lead someone to do. Look for an occasion that could distinguish them. If the disagreement concerns what to promise, return it to those who can agree the terms. |
| Negotiation explodes into arrows and loops | Show the conversational region, consequential rules and exits; formalize only the required guarantee. |
| Workshop consensus substitutes for permission | Obtain the relevant decision and authority before changing actual work or promises. |

### SYSE.54:9 - Consequences

Participants gain a shared explanation they can challenge and use to revise a concept, propose an amendment to agreed terms or change an
architecture question. The method can reveal hidden coordination, ambiguous promises and missing information
before implementation commits to them. Learning and corrected relationships can be valuable even when the
next result is an inquiry rather than a design choice.

It takes time and effort to involve people with the relevant experience, maintain a useful level of detail and preserve
the reasoning for later users. Missing access, unsafe participation or unresolved professional questions limit
reliance. A general claim that workshops reduce defects, delivery time or conflict needs evidence of those effects in practice.

### SYSE.54:10 - Rationale

The history of an object constrains the process model: to explain a successful operation you have to account for the state that allowed it. The process in turn predicts which changes should be visible in that history. Looking for that change across the whole enterprise can uncover work that a single team never sees. Different processes can produce the same history, so ask where their effects would diverge.

A corrected domain flow can change a linked use and
system concept in `SYSE.2`. An available concept can supply the question for a narrow modelling session. The method also
specializes the collaborative reasoning of `B.5.SD` with a particular subject grammar and constructive route.


### SYSE.54:11 - SoTA and source use

**Finding the functions.** Adapt Anatoly Levenchuk, *Systems Engineering* (R8, ch. 4, “Use scenarios”, EventStorm), for functional reverse engineering. In §§4.2–4.3 use the onset of a state to look for the operation that produced it. For a continuing condition, look for what could have disrupted it and which operation, if any, prevented or offset the disruption (§4). The four prompts about origins suggest possibilities. A command may fail, and a change to a record need not change the object it describes. Use [Przychodzki’s reverse narrative at Allegro](https://blog.allegro.tech/2022/07/event-storming-workshops.html) to find gaps. Here we connect these approaches by following one object across processes and asking where the possible triggers could come apart.

**Choosing the scope.** Adopt [Brandolini’s three formats](https://www.avanscoperta.it/it/eventstorming/) according to the decision in §4.1, including work without software. The formats distinguish the scope and depth of modelling. In [Buzi’s account of EventStorming at ING (2026)](https://medium.com/ing-blog/facilitating-shared-understanding-at-ing-using-eventstorming-23e0b8b0164d), use the questions about what an existing system does and which features can be retired (§4.3). The migration scenario illustrates a possible partition. It does not establish that separate services are the right choice.

**Finding the rule.** [Brandolini, Collaborative Process Modelling with EventStorming (2022)](https://medium.com/@ziobrando/collaborative-process-modelling-with-eventstorming-17ed363650c0) connects commands, the information needed to decide, resulting events and reactions to them. Asking about exceptions and delays in §4.3 can reveal an unrecognised decision. Follow the gains and losses for those affected at each step (§4.4), even on a successful path. The EventStorming patterns
[Chaotic Exploration](https://www.eventstorming.com/patterns/chaotic-exploration/),
[Incremental Notation](https://www.eventstorming.com/patterns/incremental-notation/),
[Rush to the Goal](https://www.eventstorming.com/patterns/rush-to-the-goal/),
[Raise the Bar](https://www.eventstorming.com/patterns/raise-the-bar/), and
[Extract Acceptance Tests](https://www.eventstorming.com/patterns/extract-acceptance-tests/)
explain different moves, not one mandatory workshop script. **Adopt** their conditional uses in §§4.1–4.4.
[Conversational System](https://www.eventstorming.com/patterns/conversational-system/)
shows how to model a conversational process without imposing a fixed order. The depot in §5 illustrates the method. It supplies no observations of effectiveness.

For the software-design question, [Microsoft's tactical DDD explanation](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design),
“Aggregates”, connects a consistency boundary to domain invariants. **Adopt** that question when modelling
conflicting state changes. The boundary can contain one entity or several; it is not inferred from the
number of event notes. This use of DDD does not require microservices or make an aggregate, bounded context
and deployed service identical.

An alternative is [Hofer and Schwentner's Domain Storytelling quick-start guide](https://domainstorytelling.org/quick-start-guide),
especially its scenario and workshop sections. It develops concrete stories of actors, activities and work
objects, with immediate correction and retelling. Prefer that route when a few representative interactions
supply the needed understanding with less notation. EventStorming becomes useful when comparing event-centred
accounts and the rules joining multiple reactions exposes the live difficulty. Neither method is generally
superior; both require participants who know the domain. For a bounded interaction use [the existing scenario as an acceptance test](23-syse-2---develop-linked-use-and-system-concepts.md#syse241---start-with-one-decision-changing-use-situation) when it suffices. [SYSE.2 §4.5](23-syse-2---develop-linked-use-and-system-concepts.md#syse245---when-to-expand-the-account) shows when to expand it.

The current official [resources](https://www.eventstorming.com/resources/) provide further facilitation and
software-design material, including the inventor’s book and workshop formats. They can help a facilitator prepare.
Reopen
the selected route when its notation hides relevant behaviour, the participation burden exceeds its useful
contribution, or an adequate existing account answers the question more cheaply.
When the practice or its sources change, reassess the advice that depends on them.

### SYSE.54:12 - Relations

- `SYSE.2` consumes a compatible domain account when it changes a use or system concept; it can also supply
  the bounded situation being modelled.
- `SYSE.5` uses the explained contributions, state and coordination conditions to construct bearer alternatives.
  `SYSE.6` chooses among sufficiently developed architectures.
- `SYSE.7` keeps the resulting description compatible with other engineering accounts. `SYSE.10` assesses
  the observations or tests used to support claims about actual behaviour.
- `B.5.SD` explains how to develop a joint answer and distinguishes an explanation, a proposal, an inquiry and an agreement. Use `A.2.8` where the decision depends on whether a particular commitment is in force.
- When an explicit state-change rule is needed, use `A.3.3.TR` to specify what an action reads, changes and
  leaves unchanged, and to distinguish jointly active conditions from alternative actions. Return the usable
  rule or missing condition to the domain account. An adequate qualitative account needs no additional rule.

### SYSE.54:End
