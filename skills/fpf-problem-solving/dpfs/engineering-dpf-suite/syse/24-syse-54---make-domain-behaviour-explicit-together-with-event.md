## SYSE.54 - Make Domain Behaviour Explicit Together with EventStorming

> **Type:** Method
> **Status:** Stable
> **Normativity:** Guidance for collaborative domain modelling in an engineering undertaking; constructed cases do not establish observed system behaviour.

### SYSE.54:1 - Problem frame

Use this pattern when participants in a service or product project give different accounts of what happens, why it happens or how the work could change. What decision would they make differently if another participant’s account were right? Start where the difference matters to someone who uses the result.

For example, a crew sets out on the strength of a confirmed equipment booking. Maintenance has withdrawn the kit. Can both accounts be accurate? Find out what the depot confirmed, what maintenance changed and when the crew could learn of it. The answer can change what the team offers crews and how it supports that offer.

The first useful result is a jointly corrected domain model: meaningful events, the decisions and actions
connecting them, relevant state, disagreements and examples that can change the proposed behaviour. It can
support an existing-process investigation or a proposed design. Identify which one is being discussed and
keep observed facts, participant reports and proposed rules distinguishable.

Begin with the participants who know different parts of the work. Have each describe a few significant occurrences in the language of the field. Which case does each description concern? What did each participant know, decide and do? What became possible for the next participant? Follow the work across the points where their accounts meet. Test the explanation together before choosing software boundaries.

This is EventStorming applied to engineering understanding and design of domain behaviour. Its surrounding
practice includes organizational discovery and professional facilitation; this pattern develops a bounded
route from exploration to a usable process account and, when needed, software-design questions. It assumes
access to people with relevant domain experience and a facilitator able to keep dissent visible. For a
sensitive or politically constrained inquiry, obtain suitable facilitation and safe participation; a board
filled by people unable to contradict the official account is a poor basis for reliance.

Use an adequate existing account directly. When one actor's interaction and expected result are
understood, `SYSE.2` and its use-case treatment can suffice. For a few unknown rules in one interaction,
you can clarify those rules and examples in a focused discussion. The wider practices of Domain-Driven Design, business transformation
and facilitation extend beyond this treatment.

### SYSE.54:2 - Problem

Participants see different parts of the work. They can each give an accurate account and still disagree about what the recipient can rely on. For example, one team records completion when it sends a result. Another can start only after receiving a usable result. If delivery can fail, calling both events “complete” hides the very failure the engineering team needs to address.

A list of requested features or one expert’s diagram can hide a wait, a refusal or a decision made elsewhere. A common timeline can help participants notice them. To explain why the work went as it did, establish what each participant used and what enabled or prevented the next action. To change the work, identify whose decisions, contributions and commitments would change.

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

**Follow the result through the work.** Start from the decision the model will inform. Locate a point where the accounts lead to different expectations or where nobody knows how the next result comes about. Work backwards from what the recipient needs to the events that would make it available. Then follow the same case forward. With the information and means available at each decision, what could each participant do, and what would the recipient actually obtain?

Compare the accounts at the point of disagreement. Establish whether the difference concerns the evidence for an occurrence, the way the work is done, or a proposed change to what the parties will do for one another. Several questions can arise at once. Section 4.2 gives the comparison. Resolve each as far as the engineering decision needs.

In broad discovery, a consequential disagreement and a way to investigate it can be enough. For a selected process, explain how the events connect and test a variation that could change the design. Add software structures only for a current implementation question. Revisit earlier judgements when a connection changes.

#### SYSE.54:4.1 - Choose the purpose and prepare participation

Choose among three EventStorming purposes. **Big Picture** locates important disagreements across a domain or business line. **Process Modelling** explains a selected behaviour, its alternatives and the decisions responsible for them. **Software Design** asks how state, consistency and interface boundaries can support that behaviour. These choices concern different questions. Within any of them, choose which events, parts of the work and timing or state distinctions the answer needs. A single transition can matter to a domain-wide decision. A common rule can settle a local software question.

State the practical question and initial scope, the current or proposed situation, and the decision or learning
that would make the session useful. Obtain the consequential perspectives from the participants who hold them, including
those handling exceptions or receiving the result. A representative cannot fill an unknown fact by agreement.
Record the missing perspective and obtain it before relying on the affected claim. Arrange an account that everyone can follow and correct. A participant can edit the board directly or dictate an entry, hear or inspect what was recorded and correct it. Give remote participants the same opportunity to contribute and challenge the account. Provide direct editing when their task requires it.

Use a simple visible legend. Introduce events first; add another notation only when the discussion needs its
distinction. Labels as well as colour carry meaning. Agree how disagreements will be marked and revisited.
Start with the terms the discussion needs. The facilitator keeps the question in view and helps everyone participate, including those who disagree.
Domain participants describe and challenge the behaviour. If a design decision follows, identify who makes it and
under what authority.

#### SYSE.54:4.2 - Recover events and reconcile the stories

Collect significant domain events in past-tense language. Participants can contribute in parallel when the official account may be incomplete. For each ambiguous note, ask which occurrence it means and who would notice a difference. For example, “process booking” names an activity, “booking recorded” an event and “booking is active” a state that can persist. In a proposal, “booking recorded” describes what the participants envisage. Mark which notes concern a past case and what supports each report.

Arrange the events in time. Use separate lanes for different cases or simultaneous work when needed. Which operations made up the work being called complete? Which contributions came from other work? Trace what one participant supplied and how another used it (`E.18.NET:4.7`). If the same completion label can lead to different decisions, ask what each participant is entitled to do or expect on hearing it. Return to the result of the whole undertaking. Mark a **hot spot** where a disputed rule, risk or missing link affects it.

**Compare the accounts before reconciling them.** Ask the participants to tell the story, draw the connections or correct a shared written account. Locate where the work starts, what can interrupt it, what counts as a useful or failed ending and what happens next. Include a surrounding event or participant if it explains a cause or consequence the group missed.

- **Do the accounts concern the same occurrence?** Match the object, occasion and time. Ask what each participant observed and when they learned of it. If the claims still conflict, what record or observation could distinguish them? Retain both possibilities where the evidence runs out.
- **Do the participants work in different ways?** Give them the same starting situation and information. Ask each to show what they would do, by what method and what the next participant could then use. Compare with actual work. Identify where a difference in resources, permissions, local practice or purpose accounts for the difference. Check whether both ways serve the intended use. Where participants rely on each other, test how the two ways work together.
- **What would change under the proposal?** Identify what the recipient would rely on, who could provide it and who could agree to it. Establish the terms already in force, the act or circumstances that made them applicable and any open decision. Participants may agree on how to describe a proposal while still negotiating whether to adopt it.

Test the revised explanation against the disagreement that brought the group together. If it changes only what participants know about the work, identify which decision can now proceed. Where the work itself would need to change, take the missing contribution or conflicting decisions to those able to change them.

#### SYSE.54:4.3 - Explain decisions and changing state

For a selected flow, identify who requests which action, who is responsible for the response, who can accept or refuse, what each knows then and who performs the work. What does accepting the request change? What can remain undone? What observation would distinguish acceptance from completion, delivery and use? Keep the distinctions that change the answer.

For a further decision, ask who or what applies the rule, to which cases, on what information and with what authority. For example, a dispatcher can exercise judgement while a booking service checks for competing assignments. Establish when each decision takes effect and what the other participant can then learn or do.

| Element | Question that makes it useful | Distinction to preserve |
| --- | --- | --- |
| Domain event | What consequential occurrence has happened in this account? To which case or object? | Distinguish the report from the occurrence and qualify the occurrence claim. A future scenario can propose the occurrence. |
| Command or action request | Who asks whom to do what? What allows the recipient to accept, refuse or defer? | Distinguish the request, the response, any undertaking it creates and the Method for carrying it out. |
| Decision rule or policy | On learning of this event, who acts, when and in which circumstances? | Identify the rule in use, its exceptions and the grounds for applying it here. Mark any proposed replacement. |
| Information used for a decision, often called a read model | What information must be available to whoever makes the decision, where does it come from, and can it be stale? | A display of availability may differ from the state used to accept a reservation. |
| State-bearing domain object or system | What changes, which identity continues, and what must remain true? | The event “hold expired” differs from the interval during which a hold is active. |
| External participant or time condition | What can happen without this team's command, and how is it noticed? | For a supplier refusal, identify how notice reaches the responsible participant and how they respond. For a deadline, identify how expiry is detected and acted on. |

To connect an event to an action, explain what brings it about. A physical change can affect another System directly. A participant acting on a report depends on when the news arrives. For example, a payment notification may arrive after the bank has transferred the money. Which event lets the recipient release the goods under the current agreement? If notice can be late or absent, follow the waiting, alternative and failure cases. Check any timing rule, including working days and the need for further information.

**Can each participant make the decision the joint account gives them?** Ask the participant to explain what they could do with just the information available to them at the time. The group can see events on the board that the participant may learn of only later. If the rule calls for different actions in situations the participant cannot yet tell apart, could one action work in every situation still possible? If so, test it. If the choice depends on knowing which situation applies, consider moving the decision, arranging earlier notice or revising the proposal. Check that any wait leaves time for the work that follows.

Track one object through the relevant events to expose illegal transitions and missing information. For
concurrent requests, ask what must be decided together. When exploring software, an **aggregate** can be a
candidate consistency boundary around domain objects whose invariant one operation must preserve. Derive
that boundary from behaviour and invariants; it is not a synonym for any important project subject or alpha.
A **bounded context** sets the limits of a model and its language. Does “confirmed” let a dispatcher send the crew, or does the depot promise only to hold a kit? Clarify the common meaning if the rules agree. Where both meanings are needed, specify what passes between them and what else must be known before acting. Neither the language boundary nor an aggregate determines one
service, one database or one team. Compare those architecture choices separately with `SYSE.5` and `SYSE.6`.

Some parts of the domain are conversational: negotiation, diagnosis or design can revisit questions in
many orders. Mark that region and the events or conditions allowing it to finish. Model consequential rules
and the ordering constraints needed by the decision. If exact concurrency or temporal guarantees
matter, return that question to an appropriate formal or specialist method; the workshop model does not
prove them.

#### SYSE.54:4.4 - Challenge the account and produce a usable return

When developing a flow, first complete a simple meaningful path. Keep deferred objections visible as hot spots. Then ask which fact could change the recipient’s decision while leaving the information they see unchanged. Try a variation that exposes the difference. For example, delay a notice, let two requests overlap, or interrupt the work after acceptance. Include refusals and expiry where relevant. Use named cases and quantities when they expose the rule. Follow each branch to a stable result, a wait with a way to resume, or an open question. If the variation contradicts the group’s account of current practice, check what actually happened. If it defeats a proposed rule, change the proposal and try the original case again. Take any change to an existing commitment to the parties who can agree it.

For proposed behaviour, describe what is initially true, what the participants can know, the triggering action or event and the observable outcome. Include a refusal or delay where it matters. Ask participants to explain why the outcome follows and when they would choose differently. These examples can suggest acceptance criteria. Identify which criteria the parties have adopted. To judge an implementation, examine tests, observations or other evidence covering the behaviour in question.

Resolve the hot spots that prevent the receiving use. An open question can go to a source able to answer it,
with the decision it affects and the condition for continuing. The authority for a rule may have defined it already,
or an operating record may show when a notification arrived. A blocking contradiction leaves the flow in dispute.
An exploratory session can preserve what the participants learned and choose a bounded investigation where one is needed.

Keep enough of the account for the work that will use it. Broad discovery can return consequential meanings,
disagreements and a grounded next inquiry; process modelling adds the selected flow, rules and variations;
software design adds candidate consistency and interface boundaries. In each case preserve the question,
scope, grounds, uncertainties and affected engineering use. Preserve participant
understanding as well as an accessible description; test whether a receiving practitioner can retell the
consequential relation. A photograph alone may omit the discussion that made a note intelligible.

A compatible account can supply a scenario and changed premise to `SYSE.2`, functional contributions and
coordination questions to `SYSE.5`, or software alternatives to `SYSE.6`. A hypothesis about current functioning
may instead need observation assessed through `SYSE.10`. Use only the receiving relation that is needed now.
Building an event model does not require event-sourced storage, a message broker or a microservice architecture.

### SYSE.54:5 - Worked case: a promised kit that maintenance has withdrawn

This example shows how the explanation of a disagreement can change the service offered and the work that software has to support. A field-service crew wants to know when it can count on having a kit. The dispatcher says “confirmed”, the storekeeper says “still here” and maintenance says “withdrawn”. Which statements could hold together? What could the depot undertake to do for the crew? The case and its records are illustrative.

**Reconstruct the reported incident.** Participants first place “request submitted”, “booking confirmed” and “kit collected” in one row. They compare the records for the same kit and crew. Suppose the booking log records acceptance of a hold, an inspection record shows that maintenance withdrew the kit later and the storekeeper finds the kit on site. The dispatcher was looking at the earlier confirmation. These observations fit one account. To settle whether the crew ever took the kit, check the handover and return records or ask who witnessed the exchange.

**Compare the practices.** The dispatcher would send the crew as soon as the depot accepts a hold. The storekeeper would first ask whether maintenance still permits issue. If a withdrawal occurs in between, a crew can make a wasted trip even when everyone follows their usual procedure. The participants mark a hot spot at the decision to send the crew. They need to decide what a hold secures and how withdrawal reaches dispatch and the store.

**Try a proposed rule.** Suppose the depot has promised to keep a booked kit for the named crew until a deadline, subject to maintenance withdrawal. The crew asks for a replacement if a kit is withdrawn. The participants can design a reservation procedure for the existing promise while the service owner and crews negotiate the additional provision.

For example, crew C2 requests kit K7. A dispatcher sees “available” in a catalogue that can be a minute out of date and asks for a hold. The booking service checks current availability and either accepts or refuses the request. Suppose it accepts hold H31 for C2 until 10:00. The proposed rule allows only one active assignment for K7 at a time. A hold keeps another crew from taking it.

When C2 asks to collect K7 under H31, the storekeeper checks the crew’s identity and the kit’s clearance. The booking service can accept pickup for C2 only if H31 is still held for C2 and the agreed clock reads before 10:00. It checks and changes that assignment in one operation. Acceptance moves K7 from held to handover pending. At or after 10:00 the expiry worker can release H31 only if its state is still held. It cannot release the kit during handover.

What if the crew leaves before the storekeeper hands over the kit? A system that records “collected” at acceptance would now direct dispatch to look for K7 with the crew. Instead the proposed procedure records collection on handover. Until then, the storekeeper can stop the issue. After an interruption, establish who has the kit and reconcile the assignment before offering it again. At handover the storekeeper can issue K7 only while maintenance still clears it. If clearance is uncertain, pause and check with maintenance. How can the store and maintenance coordinate to prevent a withdrawal from taking effect unnoticed between the check and the handover?

| Challenge | Expected behaviour in the proposed model | Consequence for design |
| --- | --- | --- |
| A second crew requests K7 while H31 is held | Refuse the competing request for K7 or offer another kit. | Check and assign in one operation for competing requests. |
| C2 asked before 10:00 but acceptance would occur at 10:00 or later | Refuse pickup under H31 even if expiry processing has yet to run. Release H31 only if the assignment is still in the held state. | Use the acceptance time and the current assignment for that hold. |
| The expiry worker acts after pickup was accepted in time | Preserve the assignment during handover and after collection. | Check the identity and state of H31. A delayed release for H31 cannot cancel another hold. |
| Maintenance withdraws K7 before handover | The proposed rule bars issue from the moment withdrawal takes effect. On learning of it, the storekeeper stops any pending handover, alerts the crew and asks dispatch to arrange a decision on a replacement. | Can the store prevent issue even if the notice is late? Keep the kit unavailable after the hold expires for as long as maintenance bars issue. |
| A withdrawal notice arrives twice or late | Identify the kit, withdrawal and time of effect. Check what has already happened. If the kit has left, locate the holder and notify them. | Was the bar in force at handover? If the records leave the order unclear, keep that question open. Decide and register atomically to prevent duplicate approvals. At issue, protect against handing out two replacements under one approval. Reconcile custody and maintenance status. |

**Return to the crew’s question.** The participants propose showing “reserved”, “handover pending” and “collected” separately. When the storekeeper reports a withdrawal, dispatch seeks a decision on a replacement and keeps the crew informed. The status “awaiting replacement decision” can help the crew decide whether to leave only if they receive it before departure. The proposal excludes other bookings of K7 while the hold applies. To offer a substitute, the service owner would also have to establish which kits qualify, who can allocate one and when it can reach the crew. If the crew needs certainty before setting out, check when it will learn about a withdrawal and what the depot can still provide.

Using `SYSE.2:4.3`, the engineers can work out what the reservation procedure could secure under the existing terms and what it would take to provide a replacement as well. If the parties adopt the new offer, which existing bookings will it cover? Use `SYSE.6:4.4.4` to identify which software decisions must stay together to avoid double booking. A further question concerns the physical issue of the kit. Can the store act on maintenance decisions before handing it over? The proposed tests include a request made before the deadline but considered after it, a timely acceptance followed by an interrupted handover and a delayed withdrawal notice. Check actual depot practice and the implementation separately.

**Vary the time of notice.** Suppose maintenance supplies only a nightly export. Dispatch sees the same booking whether K7 is still cleared or was withdrawn this morning. If the store also relies solely on the export, the storekeeper faces the same uncertainty at handover. A rule to issue a cleared kit and withhold a withdrawn one calls for a distinction the export cannot supply. Waiting for a check in either case can prevent a barred handover. Would it still let the crew collect in time? Even if a joint check with maintenance at handover works, the crew may already have travelled. Compare a provisional reservation, a check before departure and a provider arrangement that secures a suitable kit through handover. A pre-departure check can avoid a trip after a known withdrawal. It still leaves time for a later withdrawal. In a different agreement where the depot has promised a usable kit even after withdrawal, seek the missing provision or take revised terms to those entitled to agree them. Keep the existing undertaking in view while they decide.

**Example of a process with no fixed order of discussion.** A design consultant and client revisit scope, cost and alternatives in different orders. Model the conversation as a whole. Follow what happens on acceptance, withdrawal or reaching the response deadline. Which of those events allows the consultant to schedule work, and on what terms? If a representative exchange of work objects already answers the question, Domain Storytelling may suffice.

Return from the examples to the practical choice. Preserve the distinctions that change what participants can rely on. Use evidence to establish what happened. Trace how the participants’ contributions combine to produce the intended result. Check which terms the parties have accepted and who had authority to agree to them. These answers tell the team whether to revise its account, redesign the work or negotiate a change.

### SYSE.54:6 - Biases to watch

The loudest participant can make a preferred story look shared. Seek the exception handler's and receiver's
accounts, and preserve dissent at the affected step. A facilitator's plausible completion of a gap is a
hypothesis until someone supplies grounds. Familiar software objects can also dominate interpretation:
ask about domain behaviour before mapping a sticky note to a class, table or message.

Choose a variation that could overturn the proposed design. Recheck the reason for any remaining disagreement. Better evidence can settle a factual dispute. To choose between practices, compare their effects on the intended use. To change what one participant has promised another, return to the parties entitled to decide.

### SYSE.54:7 - Conformance checklist

| ID | A conforming use... |
| --- | --- |
| CC-SYSE54-1 | states the receiving question, current or proposed situation, scope and required perspectives. |
| CC-SYSE54-2 | constructs and tests a shared account with participants, who correct it where needed. |
| CC-SYSE54-3 | distinguishes events, states, reports, requests, decisions, performed work and evidence wherever these affect the answer. Identifies what, if anything, the parties have undertaken. |
| CC-SYSE54-4 | for a selected process or software design, explains what connects the events, including any external decision or deadline and when each participant can learn of a change and act. Tests whether the proposed decisions can be made with what each participant can know then. Identifies what differences in practice or proposed behaviour mean for the recipient. |
| CC-SYSE54-5 | tests consequential interpretations with concrete examples; when developing a flow, challenges its meaningful path with an action-changing variation and retains a blocking uncertainty as such. |
| CC-SYSE54-6 | derives any software consistency or language boundary from the behaviour and keeps its deployment choice open. |
| CC-SYSE54-7 | returns the usable account, proposed examples or bounded inquiry with its grounds and limits. States which engineering choice it informs, what remains open and who can settle it. |

### SYSE.54:8 - Common failures and repairs

| Failure | Repair |
| --- | --- |
| A wall of department tasks | Recover meaningful occurrences and the behaviour connecting them; use activities when asking how an occurrence is produced. |
| Every request becomes success | Add refusal, waiting and failure outcomes; identify the condition governing acceptance. |
| Timeline treated as causal proof | State the rule or physical dependency; obtain evidence for a claim about actual behaviour. |
| Every sticky becomes a service or event-store record | Recover the invariant, language and runtime question before comparing implementation boundaries. |
| A tidy happy path hides dissent | Revisit the attached hot spot with a concrete counterexample and the missing perspective. |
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

An event gives different participants a shared point from which to ask what preceded it and what it changes.
Requests, decisions and state then explain the connections that chronology alone leaves open. Collective
construction makes incompatible perspectives visible; concrete variations test whether their reconciliation
survives a consequential change. The result is a domain explanation, with implementation and assurance
questions made more precise.

A corrected domain flow can change a linked use and
system concept in `SYSE.2`. An available concept can supply the question for a narrow modelling session. The method also
specializes the collaborative reasoning of `B.5.SD` with a particular subject grammar and constructive route.


### SYSE.54:11 - SoTA and source use

The practice question is how a mixed domain and engineering group can make behaviour understandable and
challengeable before relying on it in design. **Adopt and adapt** EventStorming's progressively corrected
shared account. [Brandolini's current overview](https://www.avanscoperta.it/it/eventstorming/), especially
“Main recipes” and its three format sections, distinguishes broad discovery, process modelling and software
design. The overview also permits paper-based processes and simpler software architectures. The useful
contribution is the relation between purpose, depth and modelling operations; promotional claims about
universal effectiveness are not evidence for this pattern's results.

[Brandolini, Collaborative Process Modelling with EventStorming (2022)](https://medium.com/@ziobrando/collaborative-process-modelling-with-eventstorming-17ed363650c0)
develops the request, decision-information and reaction-rule grammar. The current official patterns
[Chaotic Exploration](https://www.eventstorming.com/patterns/chaotic-exploration/),
[Incremental Notation](https://www.eventstorming.com/patterns/incremental-notation/),
[Rush to the Goal](https://www.eventstorming.com/patterns/rush-to-the-goal/),
[Raise the Bar](https://www.eventstorming.com/patterns/raise-the-bar/), and
[Extract Acceptance Tests](https://www.eventstorming.com/patterns/extract-acceptance-tests/)
explain different moves, not one mandatory workshop script. **Adopt** their conditional uses in §§4.1–4.4.
[Conversational System](https://www.eventstorming.com/patterns/conversational-system/)
shows how to model a conversational process without imposing a fixed order. The kit case, its engineering returns and the distinction
between proposed behaviour and evidence are the present synthesis; they are not reported source experiments.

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
superior; both require participants who know the domain. Another smaller answer is the use-case route in
`SYSE.2:4.5` when the question is already a bounded actor interaction and its implementable, testable slice.

The current official [resources](https://www.eventstorming.com/resources/) provide further facilitation and
software-design material, including the inventor’s book and workshop formats. They can help a facilitator prepare.
Obtain the domain knowledge from participants who hold it. When choosing a facilitator depends on their competence, use evidence of their ability to do the work. Reopen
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
