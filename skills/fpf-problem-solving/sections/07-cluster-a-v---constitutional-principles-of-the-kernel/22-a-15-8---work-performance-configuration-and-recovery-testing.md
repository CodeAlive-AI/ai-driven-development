## A.15.8 - Work-Performance Configuration and Recovery Testing

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Design an arrangement that can maintain or restore the service due, or test how a particular arrangement holds up when something important changes.

**Reader.** A practitioner preparing or performing human, automated, biological, organizational, computational, or mixed Work whose result may depend on several Systems, tools, records, resources, and environmental conditions.

### A.15.8:1 - Problem frame

**When the difficulty is remembering**, go directly to §4.2.1. What can you recall about the past? What help will you need to remember an intention while you are busy with something else? Use that branch on its own, including when work has continued uninterrupted. You can check your recollection, arrange to recover past information later or make it easier to act on an intention in time.

**Use this when.** A recipient needs a service to continue or recover after interruption, handoff, delay, support loss or replacement. To design its arrangements, begin with the service due, the allowed disruptions and the time for recovery. Work back to the contributions, access and state needed under those conditions (§4.2). This can yield a reusable design before a particular shift has a plan. To assess an arrangement for a particular performance, choose the relevant branch:

- **Actual-Work branch:** start from one dated `U.Work` occurrence already admitted under `A.15.1`. Name actual performers, assignments, and attribution only where the rules governing those claims pass. If the only starting point is a reminder, a service call or a report, first use A.15 §4 to establish what happened and who used what. A reminder of intended work may still belong with the plan.
- **Present-WorkPlan branch:** start from one present `U.WorkPlan` under `A.15.2`. Intended performers and intended performance remain declaration-local plan content; they are not an existing future `U.Work`, obtaining assignment, or actual attribution.

For an assessment, say who performed the Work or whom the plan names, what supports the performance and how to recover what the next performer needs. Give the grounds for proceeding, revising the arrangement or stopping (§4.3).

**What to return.** For a design, describe an arrangement that can maintain or restore the promised service, the conditions it covers and what it needs. If the design relies on a handoff, explain how the next performer can take up the work in time. For a particular Work or WorkPlan, identify the performers or intended performers, supports and continuation state relevant to the decision. Return the supported conclusion and the conditions that remain open.

**What changes in practice.** A team can choose the support and state its service needs, identify a loss that defeats the promise or justify continued service under the allowed changes. It can then retain or repair the configuration, investigate an unresolved condition or stop the affected use.

**Cheap non-use.** Do not use this pattern merely because Work uses a tool, a person takes notes, software has state, a bacterium responds to its environment, or several Systems participate.

Stop when the available grounds establish the configuration and recovery conditions needed for the decision. A reusable design can settle a design commission. To settle an assessment of a particular performance or plan, the grounds must apply to that Work or WorkPlan.

If `A.15.5` has established an ordinary full kit and no interruption, handoff, support loss, or configuration ambiguity can change entry, stop there. If the configuration is adequate and only the next action during current Work is open, use `A.15.7`. For ordinary preparation and return after an interruption, use `A.15.10` when the purpose, method or unfinished contribution must be recovered; that use does not require a configuration test.

**Not this pattern when.** Use `A.1` to recognize a proposed System, and `B.2` when changed facts require comparison with an established prior whole; `A.2.2` for capability of one admitted holder; `A.15.1` for Work occurrence identity or resumption segmentation; `A.15.2` for the WorkPlan; `A.15.5` for ordinary entry readiness; `A.15.7` for next-action selection; `A.22` for one selected Structure; `C.30` for architecture; the pattern governing a representation; `A.2.4` for the first evidence-use or status-use classification and `A.10` when the bounded source-to-use account must remain replayable; or the applicable domain Method when only its test, threshold, algorithm, safety rule, or intervention is missing.

### A.15.8:2 - Problem

Performance often depends on relations among actual or intended performers, supporting Systems, physical resources, representations, records, services, models, environmental conditions, and state needed for continuation. A perfect run can hide that one dependency is stale, inaccessible, inconsistent, unavailable to a successor, or supported only by the current session.

Umbrella words conceal different objects. “Attention” may mean sensing, selection, monitoring, search, checking, or a holder capability. “Memory” may mean internal state, a record, model state, retrieval, cultural continuation, or a relied-on claim. “Work state” may mix world state, epistemes, carriers, and cues. Treating these words as fields on one composite performer hides the relation that must change and can incorrectly assign System identity, Work, capability, authority, or evidence.

Work back from what must still be supplied and by when. Which contribution, information or support would have to survive a loss or be restored in time? An observed failure can reveal the relation to repair. When the question concerns service across a range of disruptions, establish which conditions the failure or recovery mechanism covers.

### A.15.8:3 - Forces

| Force | Tension |
| --- | --- |
| Useful whole versus justified whole | A coupled arrangement can be a useful unit of analysis without being one admitted `U.System`, performer, Agent, or capability holder. |
| Actual versus prospective | Actual Work permits obtaining performer and support claims; a present WorkPlan permits only current claims about plan content and a proposed configuration. |
| Compact result versus separate ownership | A reader needs one short result, while System identity, Work, capability, representation, evidence, architecture, and choice remain independently governed. |
| Perfect-run success versus recoverability | Success in one live configuration does not establish recovery after interruption, handoff, staleness, or degraded support. |
| Transferable skeleton versus domain mechanism | Many domains share the configuration-and-probe move, but their checkpoints, cues, thresholds, safety conditions, and recovery mechanisms differ. |
| Recognition versus assurance | One credible failure can open the pattern; consequential use may require much stronger evidence, authority, and stop rules. |
| State availability versus state correctness | A carrier may be present while its value is stale, inconsistent, uninterpretable, inaccessible, or unsafe to use. |

### A.15.8:4 - Solution

For a question about remembering, use §4.2.1 directly. For the broader assessment, identify what service the recipient needs and which disruptions the arrangement has to withstand. To construct an arrangement, choose performers, supports and a way to recover or maintain the state. To assess a particular arrangement, take those facts from the actual Work or proposed WorkPlan. Follow the relevant dependencies through the disruption to the service the recipient obtains.

#### A.15.8:4.1 - Keep the focus and participating objects explicit

For a recurring service, the design describes proposed arrangements and the conditions under which they would work. The practitioner can compare them before choosing or scheduling a particular performance. For an assessment of actual Work the focus is one admitted `U.Work` occurrence. For an assessment of a particular plan it is the present `U.WorkPlan`, whose declaration-local content identifies the proposed performance.

Supporting Systems and values may be inside or outside a selected containing-System boundary. Their contribution, dependency, access, update, control, or other relations must be declared and supported when the result relies on them.

An arrangement remains ordinary prose unless another use needs a `U.Structure` admitted under `A.22`. An architecture claim enters only through `C.30`. A configuration account can designate several independently governed Systems and values without making them one whole or using a plural EntityOfConcern.

#### A.15.8:4.2 - Follow the seven-step configuration-and-recovery sequence

1. **Identify the required service, the decision and its scope.** For a design, establish what must continue, for whom, in what circumstances and by when. For an actual occurrence use `A.15.1`. For a particular plan identify the present `U.WorkPlan` under `A.15.2` and the intended performance it describes. Use `A.15.5` when entry readiness is at issue.
2. **Choose or recover the performing arrangement.** Work back from the service due. Who could supply each contribution, when, with what access, discretion and authority? Respect appointments and requirements for personal performance. Compare eligible arrangements on the service, coordination effort and continuity required. Can the performer keep using local support? Can a replacement obtain the state, access and permission in time?

   For example, a contractor promises a museum a checked inventory by Friday. A robot scans identifiers, a service reconciles records and the museum decides disputed identifications. Can the contractor get readings and authorized decisions by then, or leave disputes open under the order? The contractor made the promise. Scan and reconciliation histories can identify who performed those operations.

   For actual Work, establish performers, supports and any required assignment or attribution. For a plan, look for intended performers in its declaration. People, machines, deployed services, organizational units and outside providers can contribute without forming one whole.
3. **Recover contributions and dependencies.** Translate words such as *attention*, *memory*, *computation*, and *checking* into sensing, selection, monitoring, operation, record, state, evaluation, communication, access, update, control, or other relations. For actual Work, retain only relations whose obtaining, loss, or change can alter continuation, result, or recovery of that occurrence. For a WorkPlan, retain only relations whose obtaining, loss, or change can alter the current plan, proposed configuration, or intended-performance content.

   For every attempted relation claim, name the participants and receiving use. When a current predicate definition, applicability condition, occurrence rule, or other governor can state or test it, apply that governor and preserve its result: use `factually unsupported` only when the available case basis is sufficient and the positive test fails, `missing-information` when a needed fact is unavailable, and an inapplicable or negative result only under the governor's own rule.

   Return `missing-governor` only when no current rule can state or test the attempted claim for those participants and that use. Name capability and authority only when their claims are current.
4. **What must survive interruption, delay or handoff?** Take two histories that leave the same record after support is lost. Give the successor the same later inputs. When would the successor first have to respond differently? Keep enough to tell those histories apart by then. Try a second change even if every first response agrees (A.3.3.PI:5.3). Ask where each needed value resides, who can update and use it, and how they establish that it is current and consistent. Distinguish the state of the world, a claim about it, its carrier and a cue to act.

   **If you need the minimum**, suppose a finite model prescribes one timely response, possibly silence, and one update for each state and input. Every input sequence is possible from every state. The successor knows the rule and how many inputs the promise covers, can execute it in time and has no other access to the past. Start with all states together for zero steps. For each extra step, group states that for every input give the same response and reach the same previous group. Stop at the required horizon or when the groups stop changing. Count the groups possible at handoff. One value per group suffices if the person or device preparing the record can identify and convey the group in time. Respond and update to the group for one fewer step. Count storage for later steps separately. Two different groups need different values because some common sequence forces a different response. With several acceptable actions, seek a common feasible choice and continuations for the whole group (C.32.LCA:4.4.2). Preserving one rule can require more distinctions than meeting the service promise.

   For example, request review once, on receiving the last of two confirmations. Each notice confirms A or B. Notices may repeat in any order, even after the request. There are no withdrawals. At handoff all notices received have been processed, including any request due. For one more notice, distinguish “waiting for A”, “waiting for B” and “stay silent either way”. For two notices the last group splits. On A followed by B, a case waiting for both needs a request on B. A completed case needs none. With all four starts possible, the minimum rises from three values to four.

   For n required confirmations, all possible starts and only the next r notices, the minimum is `1 + Σ C(n,j)`, summing the number of j-element subsets for j from 1 to min(n,r). Count one group for cases already completed or needing more than r confirmations. Give each other pending set its own value. Cross off each newly confirmed item and request review on crossing off the last. Any two different pending sets of size at most r can be separated by delivering exactly the members of one that leaves the other unfinished. The same sequence separates that set from the silent group.

   Even when `r ≥ n`, there is no need to construct a table of `2ⁿ` values. With space for one flag per confirmation, clear the corresponding pending flag on each arrival. A count updated only when a flag changes lets you recognize the last one. If the service can be extended, keep the pending set or ensure timely access to the register before merging cases that are silent only over the original horizon. When delivery of the review request itself is uncertain, check its fate before repeating it (§6.2).

   If each confirmation arrives only once over the entire case, including the handoff, count down instead. For n and r positive, `min(n,r+1)` values suffice. Merge counts above r. A completed case can share any value because no more notices can come and no status report is due. To see why fewer fail, take nested pending sets of sizes 1 through min(n,r+1). Completing the smaller of any two still leaves the larger pending. Check who prevents duplicates and at what cost. If the deadline runs from the event itself, allow for delivery time and possible loss. Timely access to a current register of confirmations and requests can replace the handoff record.
5. **Derive the conditions from the service required.** Which interruptions, delays, handoffs or losses can occur separately, together or in succession before recovery? Check what share a common support. Include a combination when the promise covers it, even if testing each loss alone gives the same successful outcome. For a question confined to one incident, retain its actual conditions. For a service guarantee, use the agreed range and recovery deadline.

   An observation can belong to the current Work. For a distinct test or later performance use step 6. Keep a proposed condition in the plan or probe claim.
6. **Establish recovery for the decision at hand.** Apply the relevant domain rule to the configuration. A dependency common to the allowed cases, a justified bound or adequate records can settle an assessment. One admissible loss that prevents the required service defeats a guarantee. Use a trial when its outcome would resolve a material uncertainty, or perform it when the order calls for that trial. Its setup, protected conditions, thresholds and observations come from the applicable domain Method.

   For a distinct dated test or later performance, establish each actual performer and the assignment that held (A.13, A.2.1). Admit the Work independently (A.15.1) and establish how it enacted the Method. To attribute the contribution to that same assignment, use F.6. If attribution fails, revisit admission and its consequences only if a premise of admission is also in question.

   Observe whether service resumes correctly in time, how the fallback works and where to stop. Extend the result only where its mechanism and conditions carry over. Choose cues, timeouts, checkpoints, interventions and safety thresholds for the domain.
7. **Return the conclusion to the receiving decision.** A design identifies a proposed arrangement, the covered service and disruptions, what makes recovery possible and its limits. Plans for particular performances can apply that design. An assessment identifies the Work occurrence or WorkPlan examined, the relations the grounds establish, the window for that conclusion and what remains unresolved. State the continuation, repair or stop that follows for this use.

   Return System recognition to `A.1` and comparison with an established prior whole to `B.2`; Structure to `A.22`; architecture to `C.30`; capability to `A.2.2`; actual Work and resumption identity to `A.15.1`; plan content and plan change to `A.15.2`; representations to their governing patterns; first evidence-use classification to `A.2.4` and a needed replayable source-to-use account to `A.10`; a receiving choice to `C.11`; and next-action selection during current Work to `A.15.7`.

##### A.15.8:4.2.1 - Recover the past and remember what to do in time

**What do I remember? Will I remember to act?** Ask either question on its own. To answer both, trace the dependence in each direction. *What did I learn or decide then? Where could I encounter a reason to use it? From there, could I recover what applies to this case in time to act?*

**Who remembers what, and on which occasion?** For either memory task, identify the system (`U.System`) whose capability you want to assess, what it had access to earlier and what help it can use now (A.2.2). For a team, ask how another participant can recover and use what one participant learned. To assess an individual, check which of those contributions the individual supplies. A text can preserve a statement. A service can retrieve it or issue a reminder. The agent may still have to recognize its bearing on the work.

| What are you trying to identify? | How to tell what belongs together |
| --- | --- |
| An earlier episode and what the agent took from it | Identify the occurrence by what happened, to whom and on which occasion. For performed Work use A.15.1. Establish what the agent observed, learned from others or concluded at the time. Two accounts may refer to one episode. Identical statements can concern different episodes. |
| What the agent can recover now | Compare what the agent reports now with what the agent had learned earlier. Distinguish a statement, the copy available here and the occasion on which someone consulted it (C.2.1, C.2.6). A faithful memory of a mistaken belief can answer “What did we think then?” A fresh calculation can give the right answer today while leaving that question open. |
| An intention still in force | Trace who took on which future action, for which cases, through any revisions, completion or cancellation. Establish what counted as taking it on. A proposal, a decision to act and a record of that decision can have different histories ([A.15.2](16-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a1524---solution---uworkplan-as-an-account-of-intended-work-over-a-planning-horizon)). |
| One occasion to act | Identify it by what was to happen, when or for which case. Distinguish the occurrence, a sign available to the agent, the agent’s noticing it, recalling the intention and acting. Several notices can report one occurrence. One occurrence can matter to several intentions. |

**Which time matters?** Separate the time of the event under discussion from when someone learned about it, formed an intention, recalled it or could act. The time a report describes can be in the future even when the question is what you remember of an earlier prediction. Conversely, an intention to check a past event can fall due today. [C.39:4.3.5](../09-part-c---kernel-extension-specifications/99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning) shows how to signal a change in what you are following. To work out when the occasion becomes recognizable and how late a response can still help, [work back from the effect and forward from the evidence](../09-part-c---kernel-extension-specifications/54-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence).

**What makes this a memory question?** Identify what the agent encountered or took on earlier and how that past makes a difference now. Compare cases with the same present information but different histories. Should the agent recall a different fact or act on a different intention? Then hold the history fixed and change what the agent can notice in time. The first comparison tests dependence on the past, the second tests access to a cue. With no reason to distinguish those histories for the job at hand, it may suffice to establish the present fact or perform the work directly.

**Retrospective memory.** You may need to recall something learned or experienced without ever having intended to use it again. Decide what matters now. Do you need the content, its source, what happened on a particular occasion, or what someone knew at the time? Recovering the right words can leave their speaker or occasion in doubt.

*If you need a reliable answer*, consider what else might have happened. What trace would distinguish the accounts? Look where the difference would have been recorded or noticed. Check who had access to the event, how the trace came about, what it covers and what might have changed since. A later reconstruction can supply an answer for today's work. To attribute that answer to an earlier decision, look for grounds from that decision (C.2.6). Keep the conclusion the surviving material supports. When a missing fact could change what you do, seek it or choose a way that works across the remaining possibilities.

*If you need to know what a person remembers*, invite them to recall the relevant material in their own words before supplying an answer. If you are checking your own recollection, write it down before consulting the source. If needed, offer a cue to the occasion without giving the answer. Distinguish this from recognizing an answer among alternatives. Compare content and source separately with independent grounds. A cue can help someone recall the words yet leave them unsure who said them. When an attempt or the offered alternatives could teach the answer, compare kinds of help on fresh, comparable material.

*To make future recall easier*, ask where someone facing the later question would start. Give them a way from there to the content and its source. Include what would distinguish it from a similar episode. Try finding and interpreting it from that starting point. For connections to a question you have yet to formulate, see B.5.WN:4.3–4.5.

**Prospective memory.** You formed an intention to do something later. What will give you occasion to act? While doing something else, will you notice in time? Once you notice, can you recover the right intention? You can miss the occasion for an intention you recall perfectly when asked. You can also remember that something is due and act on the wrong instruction.

1. Identify whose intention it was, what they meant to do, for which case and on which occasion. What would fulfil it? You might intend to act once, to secure an outcome even if it takes several attempts, or to act on each new occasion. Work back from the last useful opportunity to a sign the performer can encounter in time. An event, the end of another activity or a time can serve. Will the ongoing work expose that sign? If the performer has to look elsewhere, choose who will check which source and how often, allowing time to respond. If the source can change and change back between checks, arrange to capture the event or signal it as it occurs.
2. Make the intended action and its scope recoverable from that occasion. If a single occurrence can matter to several decisions, trace each use (C.39.QR:4.6). Check which intention is still current and whether this is a new occasion, a repeated message or a case already dealt with. If the occasion is a change in your own reasoning, identify the first inference that depends on the new position. A heading can identify the position for a reader. When drafting without a heading, detect the change in the reasoning itself. Ask which premise you are about to use and where it first holds.
3. Check what has already been done for this case against what would fulfil the intention. If a second attempt could do harm, find out whether someone has already acted. Act or revise the plan as needed. Check the result against the intention. Close the reminder for a completed or cancelled case. For recurring work, keep the means to recognize the next case.

**Was the intention adequate when formed?** Ask what would have happened if it had been fulfilled on time and exactly as intended. Compare that outcome with the original purpose, including the cases it had to cover. If the intended action already left part of the work out, [reconsider the choice of work](../09-part-c---kernel-extension-specifications/101-c-39-qr---return-results-to-the-original-question.md#c39qr46---put-the-return-into-ordinary-work) before improving the reminder. Where there is no evidence of a prior intention, a missed action alone cannot tell you whether anyone forgot.

**Which contribution needs help?** Observe ordinary work before asking about the intention. Include a plausible occasion for leaving things alone. Then, on comparable material, draw attention to the occasion without supplying the action, ask directly for the earlier decision, or make the original source accessible. Choose the comparison that would change the remedy.

| What goes wrong | What to try |
| --- | --- |
| The performer recalls the intention on request but misses the occasion | Could the performer detect the event in time? If access was missing, arrange it. If the sign was available, try drawing attention to it where the choice is made. Check both missed occasions and responses to lookalikes. |
| The occasion is noticed but the wrong decision comes to mind | Keep the occasion fixed and vary the prior decision. Give access to the source that distinguishes the cases. Check which version the performer actually uses. |
| The performer recalls the right intention too early to act, then misses the opportunity | What can be prepared now? What will bring the remaining action back when it becomes possible? Keep the intended action and deadline fixed. Compare an early reminder alone with a reminder at the opening of the opportunity. If preparation needs the early reminder, keep it and vary the later one. |
| The performer recalls the right decision and still misses the result | Check time, authority, available means and performance of the action. If notice came too late, find an earlier sign. |
| The action repeats after completion | Compare a duplicate notice with a genuinely new occasion. Check how the performer learns which case has closed. |

**Would different help improve the work?** When someone repeatedly sees the answer and misses what to do with it, try bringing back the original question and the evidence for the unfinished decision alongside the answer. Compare that help with access to the same amount of recent material selected by date. Keep the time available and the work in progress comparable. Observe action before prompting. For example, if you undertook to send a notice, a record of dispatch can settle whether you have finished. If you undertook to secure delivery, find out whether the notice arrived.

**What did the reminder change?** Distinguish a signal to check for news, a repeat of the plan and help in finding evidence for an open decision. Repeating a shortened plan supplies none of the omitted instructions. A participant may still notice the omission. To assess the effect of repetition, compare seeing that same plan once with seeing it again, keeping access to the original request the same. To assess the effect of content, change what the reminder says at the same opportunity. Use comparable independent cases when earlier exposure could teach the answer.

To assess the help, start from the decisions in force and the events that occurred. Identify all the occasions that called for action. Include events without notifications. Which occasions were missed or noticed too late? What happened unnecessarily, including after cancellation? Which decisions improved, and at what cost to the ongoing work? A more frequent check can find more events and also provoke more needless actions.

Compare work mentioned in the reminder with work left unmentioned. Check each against its own results without that help. Did more get done overall while a particular part was missed more often? How often did all the parts that had to work together succeed on the same occasion? For a repeated signal, distinguish noticing it from remembering whether you have already acted. If independent performance matters later, check again on comparable work after withdrawing the aid.

If helping with one intention leaves other work unattended, [work out what should guide the next observation](../09-part-c---kernel-extension-specifications/134-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4442---work-out-what-a-cue-needs-to-tell-you). Who can recognize the occasion before the performer turns away from the other work?

**Who supplied the action that counted?** Start also from credited actions. Trace each back through any retry, correction or substitution. Who noticed the occasion, proposed the response and actually used it? A scheduled service can complete the job even when the assigned performer gave no usable answer. If it changed what happened next, follow those consequences too.

For an AI agent, distinguish what survived in the session, what a service supplied, what the agent retrieved and what it used. You can assess compliance with an instruction without evidence that the agent adopted an intention. Keep normal aids to assess combined performance. To distinguish unaided recall, assisted retrieval and a fresh solution, vary support on comparable work or use independent evidence. If the routes remain indistinguishable, report performance with the available help.

**Was there a prior intention?** Use A.15.11 for noticing a chance to use a known method. Use B.5.PI for finding a question in ordinary work. Either can happen without a previous intention.

**Example of choosing help for two memory questions.** An editor wants to know which journals printed a disputed version of a figure. No one anticipated this question. Only journals A, B and C published the figure. To check the editor's own recollection, ask which printed that version before showing the issues. To settle the publication history, compare the printed figures with the disputed version. A and C printed it. B printed a different version.

The editor now intends to send a correction **once** to each affected journal when the data owner confirms the error. A request for clarification leaves the matter open. The confirmation arrives in time and appears among the replies the editor is reading. Work on a new issue continues. The editor takes no action but, when asked, recalls the intention and names A and C. Try placing the pending question beside replies from the data owner, with access to the verified list. On a comparable case, check whether the editor now notices the confirmation and acts in time.

After confirmation, suppose the complete dispatch log for this correction shows a message sent to A alone. Send to C. Once both messages have gone out, close the reminder. A duplicate confirmation calls for no further dispatch. If the intention had been to secure receipt, the editor would still need to check delivery.

The historical source settles whom to contact. The cue can bring the intention to mind when action is possible. What would fulfil that intention determines when to stop.

#### A.15.8:4.3 - Return the first result in plain language

The following prompts can help state the account; omit those the receiving decision does not need:

> **Focus:** service and range to design for … / actual `U.Work` occurrence … / present `U.WorkPlan` … and its declaration-local intended-performance designator …
>
> **Required result and receiving decision:** …
>
> **Performers and supports:** contributions and proposed sources for the design … / actual performers and supports of the Work … / intended performers and supports in the plan …
>
> **State needed to continue and where it is recovered:** …
>
> **Required conditions and grounds for recovery, including trial observations where applicable:** …
>
> **Relation result or blocker, and warranted next action or stop:** …

For a small reversible use, this ordinary prose is enough. Its conclusion is limited to the named configuration, condition, window and available evidence.

#### A.15.8:4.4 - Persist only the account another use needs

When a current or later use needs an identified account, reuse a sufficient episteme or identify one under C.2.1. Arrange durable access when later reliance requires it.

- An actual-branch account selects the `U.Work` occurrence as its one truthful EntityOfConcern.
- For an account assessing a particular plan, select the present `U.WorkPlan`. Its ClaimGraph can designate the intended performance. For a separately identified reusable design account use C.2.1 to identify what its claims concern under the chosen reference scheme. A proposal can be grounded before it has been enacted.
- The ClaimGraph may also designate independently governed actual or intended performers, supports, state bearers, relation claims, and the governor's result. It may record the ordinary A.6.RCD blocker `factually unsupported`, `missing-information`, or `missing-governor` only under that pattern's three-way split; these phrases are not new kinds or relation values. Probe observations, uncertainty, and the warranted next action or stop remain separate claim content.
- The effective reference scheme always supplies the designation and interpretation rules needed by those claims and adds only the measurement, comparison, or evaluation rules used. Any actual measurement, comparison, or evaluation occurrence remains under the pattern governing it.
- If one focus cannot truthfully carry the combined claims, keep claims local or use several epistemes. Do not invent a plural focus.

The account describes the configuration or WorkPlan; it is distinct from its focus and carrier. Its claims may support a named target claim under A.2.4. Use A.10 when the source-to-use account must remain replayable; establish each described relation or actual performance under its own rule and facts.

#### A.15.8:4.5 - Separate recognition from assurance

- **Recognition:** one actual or credible failure under interruption, transfer, support loss, or stale intermediate state is enough to open `A.15.8`. One ordinary sentence can name the affected relation and its consequence.
- **Assurance:** safety-, release-, compliance-, irreversible-, or high-impact use adds the applicable direct test, evidence, assurance, authority, and stop rules. A successful probe does not establish universal readiness or waive those rules.

### A.15.8:5 - Precision restoration

Recover the object or relation before relying on the umbrella word.

| Source phrase | Recover before relying on it | Do not infer |
| --- | --- | --- |
| *extended performer* | For a service design, establish which contributions would let it operate and under what conditions they can work together. For actual Work, establish the performer Systems and claims of assignment or attribution under their governing rules. For a WorkPlan, identify its intended performers in the declaration-local plan content. In each use, distinguish the supporting Systems and relations on which the result depends. | Coupled things form one System, Agent, mind, performer, or capability holder. |
| *attention* | Identify the observation, sensing, selection, prioritization, monitoring, search, checking, or capability claim on which the proposed service, specified Work or current WorkPlan depends. | One scalar resource or mechanism is shared by a person, model, robot, organization, and collective. |
| *memory* | For recall and remembering to act, start at §4.2.1. Recover the holder capability, internal state, model state, record or episteme, persistent runtime state, cultural-continuation claim, or retrieval, update, and forgetting relation that is current. | Storage, retrieval, capability, knowledge, model state, and cultural continuation are one value. |
| *computation* | Recover the operation, Method, performed Work, performing System, inputs, outputs, and resource relation when each is current. | A model, calculator, or service performs the containing Work merely because it computes. |
| *checking* | Recover the observation, monitoring, evaluation, verification, validation, assurance, or decision and its separately governed result. Identify dated Work only when that occurrence is part of the claim. | A checklist or score performs checking, supplies authority, or proves fitness. |
| *work state* | Recover sufficient world-side states, claims, intermediate results, commitments, configuration values, bearers, carriers, update/use relations, and currentness conditions for the named continuation. Minimise only when required (§4.2). | A record is identical to world state, or persistence proves resumability. |
| *cue* or *return point* | Recover the sign, representation, event, location, state condition, or source-finding aid; who or what interprets it; and the observation that it changes recovery. Use `A.2.4` for a claim used as evidence, `A.10` when its source-to-use account must remain replayable, and `A.15.4` when appearance-based reliance hides its owner. | A cue is evidence of correctness, a universal trigger, or an obtaining recovery relation by appearance alone. |
| *configuration* or *arrangement* | Recover the Systems, values, and obtaining or proposed relations needed by the branch. Use `A.22` or `C.30` only when a selected Structure or architecture claim is required. | A support list is already one Structure, architecture, whole, or performer. |

**Bias check.** Human-centered cognitive vocabulary and anthropomorphic AI vocabulary are easy to recognize and therefore easy to overgeneralize. Start with the service, Work or WorkPlan at issue and recover the participants, values and relations needed for the result.

### A.15.8:6 - Worked cases

#### A.15.8:6.1 - Literature qualification across a researcher, services, and files

**Situation.** A second researcher must be able to continue a literature assessment after the first session ends. A copy shows what the paper says. What establishes which edition the first researcher read and why they rejected the claim? In this constructed case `LiteratureQualificationWork-2026-08-27-AM` runs from 09:00 to 11:00 UTC on 27 August 2026 within the admitted containing System `ResearchService-3`, enacting the admitted `LiteratureQualificationMethod-2`. The independently identified performer System `Researcher-17` satisfies the local `LiteratureQualifierRole` criterion by controlling source selection and claim qualification. The declared `ResearchAssignment` species assigns `LiteratureQualifierRole` to a System when its question designation and authorized source access obtain. Those stipulated facts establish `RA-Researcher17-Question6` throughout this interval and complete the A.13 core.

This constructed case stipulates the full A.15.1:4.1 admission basis, including that core, the independent performance history, A.1:4.2 construction, and a declared containing-System relation covering the complete occurrence. Because this account also compares accountability, F.6 then checks attribution through that same assignment.

A search service, language-model service, repository, pinned papers, claim sheet, and unresolved-question note support the Work; none becomes a performer or constituent of a new whole merely by appearing in the configuration. A reviewer may continue later.

**Handoff.** Without the original session, the reviewer must recover the question, editions, grounds for acceptance and rejection, open uncertainty and next test. The papers are available. One citation leaves the edition open and the claim sheet omits the reason for rejection. Ask the source and record owners to recover those two connections. Suspend reliance on that qualification while retaining independently supported claims.

**What would reopen the assessment?** Suppose the first researcher promised a review when a missing comparison appears. Establish who took over that commitment and who will see the new edition in time. Asking for the old reason tests recovery on request. The reviewer might be reading it for the first time. Establish what the successor had learned and undertaken before the new edition arrived. To observe whether the successor spots the occasion, preserve the attempt with the new edition before asking about that comparison. A reviewer who first conceives the need for review on reading the edition can reach the same decision without recalling any such intention.

#### A.15.8:6.2 - Non-human distributed computation after worker loss

**Situation.** In this constructed case, `SettlementComputationWork-2026-08-27-Run42` runs from 08:00 to 12:00 UTC on 27 August 2026 within the admitted containing System `SettlementService-2`, enacting `SettlementMethod-5`. Its independently identified performer Systems `Worker-1` and `Worker-2` satisfy the local `SettlementExecutorRole` criterion through observed message processing and settlement-effect control. The declared `SettlementExecutionAssignment` species assigns that kind when registration for Run42 and connection to its queue obtain. Those stipulated facts establish `RA-Worker1-Run42` and `RA-Worker2-Run42` while each worker is registered and connected.

The full A.15.1:4.1 admission basis is stipulated, including A.1:4.2 construction and a declared containing-System relation covering the complete occurrence. The performance history establishes the Method enactment. No assignment-bound attribution is required for these workers.

They exchange messages and use an object store, configuration values, intermediate results, completed-effect records, and provenance records. Another worker must continue without duplicating an irreversible settlement effect.

**Probe.** The independently identified `RecoveryTestController-Run42 : U.System` satisfies the local `RecoveryProbeControllerRole` criterion by controlling worker removal and observing recovery. `WorkerLossRecoveryProbeWork-Run42-P1 : U.Work` runs from 09:15 to 09:20 UTC on the same date within `SettlementService-2`. The full A.15.1:4.1 admission basis is stipulated, including A.1:4.2 construction and a declared containing-System relation covering the complete occurrence. Its history establishes that it enacts the admitted `WorkerLossRecoveryTestMethod-1`.

The declared `RecoveryControllerAssignment` species assigns `RecoveryProbeControllerRole` when probe designation and connection to the control interface obtain. Those stipulated facts establish `RA-Controller42-P1` for that interval and complete the A.13 core. The comparison also uses which assignment covered the probe, so F.6 checks attribution through this same assignment.

After a message has been emitted but before its local completion record is available, the controller disconnects `Worker-1`. That assignment ends. `Worker-2` stays connected and attempts recovery from the selected state.

**Observation and result.** The process can restart. The channel state conflicts with the record of which message produced which effect. Could one history have settled the transaction and another still require payment? Replaying risks a duplicate in one, skipping risks omission in the other. If settlement is final, keep it. Before retrying, rule out effects already produced or still possible from any earlier or concurrent attempt, or ensure at most one effect across all attempts. Verify completion separately. Check what a checkpoint, Chandy–Lamport snapshot, event history or transaction protocol actually establishes about the effect. For a distinct repair Work apply §4.2 step 6. An ordinary correction can remain within the current Work.

#### A.15.8:6.3 - Equipped performer in a present WorkPlan

**Situation.** `ConcertPerformancePlan-2026-09-12` is one present `U.WorkPlan`. Its declaration-local content names a musician and a robotic prosthesis controller as intended performers for a proposed performance after device replacement. It also names an instrument, cue source, power support, control link, and allowed latency. None of this content is a future Work occurrence or obtaining assignment.

**Probe.** The current plan proposes a rehearsal under changed latency and a degraded visual-cue condition. Its material, timing, control, threshold, and stop rules are taken from the applicable music-performance, robotics, human-factors, and safety Methods. If the account identifies a dated rehearsal Work, first recover each actual performer through A.13 and admit that Work independently under `A.15.1`.

**Observation and result.** Current evidence leaves recovery after cue loss within the required timing window unresolved. The WorkPlan-focused account names the intended performers, support and control relations, return condition, uncertainty, and the planned probe. Obtain the needed recovery evidence through the planned rehearsal or another sufficient source, or stop the dependent use. Change the cue/control relation or narrow the proposed use when the result requires it. Capability claims for the musician, device, or any independently admitted whole stay separate.

**What changed.** The presenter can decide which service to promise. Suppose either an audible cue or a visual cue would suffice on its own and each uses the same powered receiver. If loss of that receiver is allowed and removes both of the only available cues, the plan cannot guarantee timely cueing. The two separate cue-loss rehearsals could both succeed. For an order limited to characterizing one rehearsal, report the observed timing in that rehearsal. For a separately commissioned new rehearsal, the order remains open until the rehearsal is carried out.

### A.15.8:7 - Conformance and practical checks

A use conforms to this pattern only when it passes the checks that its claimed result needs:

1. A cold reader can obtain the first result without deciding whether cognition or mind is extended.
2. A service-design claim states the promised result, proposed arrangement, recovery conditions and scope. A claim about a particular performance or plan identifies the admitted `U.Work` or present `U.WorkPlan` it concerns. Intended performance in the plan remains declaration-local content.
3. Actual performers, intended performers, supports, values, and environmental conditions remain distinct. Every attempted relation claim names participants and the receiving use, applies a current governor when one exists, and preserves its `factually unsupported`, `missing-information`, inapplicable, negative, or other result; `missing-governor` is used only when no rule can state or test that claim.
4. No arrangement becomes a System, performer, Agent, capability holder, Structure, architecture, or evidence merely by inclusion or wording.
5. Continuation-critical state names its concern, bearer or carrier, update and use relations, currentness or consistency condition, and return condition when each matters. For remembering, check the contribution claimed. Can the performer recover past content and its source when needed, even if the question first arose today? For an intention, can the performer notice when to act during other work, recover the current decision and recognize a case already settled? Identify any help on which the answer depends.
6. The service and its allowed disruptions determine the conditions the assessment covers. Where a probe is needed, use a domain Method for its mechanism, thresholds, safety rules and evidence. A commissioned new probe requires actual performance. For any dated probe Work, recover the actual performer through A.13 and let A.15.1 independently admit the occurrence; add F.6 only for a consumed assignment-bound attribution, whose failure alone preserves independent Work admission unless the finding also questions an admission premise.
7. A distinct test or later-performance Work asserted by the account has its own A.13 and A.15.1 basis; ordinary observations may stay within the current Work grain. A proposed condition remains a plan or probe claim.
8. The result states what the available evidence establishes for the conditions and window the receiving decision requires, any unsupported dependency and its reason, and the warranted next action or stop.
9. A relied-on account has one truthful C.2.1 focus and effective ReferenceScheme; incompatible focuses split instead of forming a plural EntityOfConcern.
10. Recognition and assurance remain separate; high-consequence use opens direct evidence, assurance, authority, and domain-stop rules.

**Recognition check.** Ask a reader to produce the compact result from one case in ordinary language. If the reader first needs a theory of attention, a new performer whole, a capability diagnosis, or a full architecture model, repair the entry and boundary.

**Assurance check.** For consequential use, identify the direct test, evidence, criterion, authority, protected condition, applicability window and stop that the proposed use requires. If a required basis is missing, retain the configuration observation and leave only the dependent readiness, safety, release or permission claim unsupported.

### A.15.8:8 - Anti-patterns

- **Composite by coupling.** Treating person, device, service, records, and environment as one performer because they jointly matter.
- **Future Work from a plan.** Giving intended performance, intended performers, or proposed relations actual Work identity or obtaining attribution.
- **Umbrella slots.** Adding universal attention, memory, cue, or Work-state fields instead of recovering objects and relations.
- **Carrier equals state.** Treating a note, trace, checkpoint, model context, or file as identical to the world state or claim it carries.
- **Perfect-run readiness.** Generalizing one successful live configuration to interruption, handoff, support loss, or changed conditions.
- **Probe as assurance.** Treating success under one probe as universal capability, safety, permission, release, or certification.
- **FPF as domain algorithm.** Inventing a universal timeout, checkpoint, cue, redundancy, practice, or recovery procedure in this pattern.
- **Configuration as architecture by default.** Naming a support list a Structure or ArchitectureRelation without the admission and selection rules.

### A.15.8:9 - Consequences and trade-offs

| Consequence | Practical effect |
| --- | --- |
| Named failure relation | Repairs target an assignment, interface, carrier, update rule, source pin, control link, support condition, or return condition rather than a vague lack of attention or memory. |
| Neutral transfer | The same entry and result work for people, software, machines, organisms, teams, and mixed configurations. |
| Preserved ownership | Work, plan, capability, System identity, representation, evidence, architecture, and choice remain independently checkable. |
| Better handoff and degraded-mode evidence | A representative interruption or support-loss probe can expose dependencies hidden by a perfect run. |
| Additional modeling cost | Identifying the needed relations and recovery conditions takes more effort than using one umbrella noun. |
| Bounded conclusion | A conclusion is bounded by the named configuration, condition, window and evidence available; further assurance or transfer needs its direct grounds. |

### A.15.8:10 - SoTA-echoing source effects

Use these source contributions to identify relations and select probes while retaining their domain limits.

| Source tradition | Use of the cited contribution | Action-changing contribution retained | Limit retained |
| --- | --- | --- | --- |
| Clark and Chalmers, [“The Extended Mind”](https://era.ed.ac.uk/items/4830feaf-cf19-4870-964e-df0a4a96699e/full) (1998) | Retain as historical lineage and a live contrast; reject constitutive extension as an FPF System-admission or performer-attribution rule. | Makes constitutive extension a live alternative and therefore forces an explicit boundary rather than an implicit “extended performer”. | Coupling or parity is not an FPF System-admission test, Work-attribution rule, or design Method. |
| Hutchins, [cockpit memory](https://doi.org/10.1207/s15516709cog1903_1) (1995), and Hollan, Hutchins, and Kirsh, [distributed cognition](https://escholarship.org/uc/item/8sb9s5rm) (2000) | Retain as historical cognitive-science lineage; adapt only the search for information propagation and material supports. | Inspect information propagation and material supports around activity, not only an unaided person. | An analytical unit is not automatically one System or capability holder, and the human-technology lineage is not universal ontology. |
| Hollnagel and Woods, [cognitive systems engineering](https://doi.org/10.1006/ijhc.1982.0313), and Fern, [NASA HMI study](https://ntrs.nasa.gov/citations/20160012462) (2016) | Retain human-factors and cognitive-systems-engineering lineage plus the 2016 NASA application; adapt only coordination/recovery search and stress-scenario use. | Add coordination, synchronization, interface, and recovery relations and use stress scenarios instead of component lists alone. | “Joint cognitive system” remains a source-local stance and supplies no general whole identity, authority, safety, or evidence rule. |
| NASA, [Objective Function Allocation Method](https://techport.nasa.gov/projects/95457), page updated 2024 | Adapt the cited official project record as a scoped systems-engineering and human-factors allocation example. | Compare alternative human, automation, and robotic allocations as performance configurations rather than by static stereotypes. | Allocation quantities and trade-offs remain systems-engineering and human-factors Methods. |
| ISO [6385:2016](https://www.iso.org/standard/63785.html) and ISO/IEC [CD 25589](https://www.iso.org/standard/90831.html) | Use the cited ergonomic standard as a scoped inventory reference and the cited committee-draft edition as a specialist contrast. | Make workers, equipment, space, environment, interaction, and current human-machine-teaming questions visible in the inventory. | One is ergonomic and human-centred; the cited edition of the other is a specialist draft. Neither creates a transdisciplinary `WorkSystem` or team kind. |
| Hodgetts and Jones, [interruption recovery](https://pubmed.ncbi.nlm.nih.gov/16938050/) (2006); Ratwani and Trafton, [cue association](https://pubmed.ncbi.nlm.nih.gov/21077561/) (2010); Ülkü et al., [resumption timing](https://pubmed.ncbi.nlm.nih.gov/39994973/) (2025) | Retain the 2006/2010 human-task studies as empirical lineage and adapt the 2025 study as a bounded probe source. | Make return cues and resumption conditions testable rather than inferred from perfect-run performance. | Bounded human laboratory tasks establish no universal cue, delay, mechanism, threshold, or transfer to unlike Work. |
| Chandy and Lamport, [distributed snapshots](https://doi.org/10.1145/214451.214456) (1985), and Marinho et al., [workflow provenance](https://doi.org/10.1016/j.datak.2021.101877) (2021) | Retain mature distributed-systems lineage and adapt the 2021 provenance result as a non-human recovery stress test. | Supply the non-human contrast: recovery may require consistent process, channel, control-flow, and provenance state. | Snapshot and provenance techniques are computing Methods, not universal FPF algorithms or proof that every Work needs a checkpoint. |
| Hu, Wang, and McAuley, [MemoryAgentBench](https://arxiv.org/abs/2507.05257) (ICLR 2026), and Liu and Gabriel, [PM-Bench](https://arxiv.org/abs/2607.12385) (COLM 2026) | Adapt these cited benchmarks only for their configuration-specific probe distinctions. | Separate retrieval, updating, long-range use, forgetting, deferred-intention execution, and environment monitoring into configuration-specific probes. | Benchmark labels are not FPF kinds or capability holders; the reported results do not transfer outside tested agent configurations without evidence. |
| Johnson, Hashtroudi and Lindsay, [Source Monitoring](https://onlineacademiccommunity.uvic.ca/lindsaylab/wp-content/uploads/sites/4861/2020/07/JohnsonHashtroudiLindsay1993_0.pdf) (1993), and [research on the effects of retrieval](https://www.nature.com/articles/s44159-022-00115-2) (2022) | A remembered detail and its origin can come apart. A retrieval attempt can change later memory. | Check content and source separately. Use fresh material when comparing aids that may teach the answer. | These studies concern human memory. |
| Simons and colleagues, [components of prospective memory](https://doi.org/10.1016/j.neuropsychologia.2006.01.005) (2006), and [review of completed intentions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7007322/) (2020) | Noticing an occasion, recalling the intended action and ceasing to respond after completion can fail separately. | Try the occasion, a direct question and a repeat after completion. | Human task results inform probe design. The relevant mechanism needs its own evidence. |
| [LongMemEval](https://arxiv.org/abs/2410.10813) (2025) and [TriggerBench](https://aclanthology.org/2026.emnlp-main.1319/) (2026) | Distinguish answering about prior interactions, accounting for updates and noticing a reason to act without a direct request. | Test both missed and unnecessary interventions with the actual agent, context and tools. | Report the configuration and task tested. |
| A. Gill, ch. 3, [summary by D. von Bidder](https://archiv.infsec.ethz.ch/intranet_secured/0/S/Gill.1.pdf#page=1) and [Renkin et al., pp. 6–7](https://arxiv.org/pdf/2206.10228#page=7) | Distinguish states by responses to future inputs. When several responses are admissible, each pair of states may share a response even though none works for all. | Derive the distinctions a successor must recover (§4.2 step 4). | The count for a fixed rule measures record values. Time, rights and the ability to implement the rule need separate grounds. |
| Bei and colleagues, [PRO-MEMORY §4.4](https://arxiv.org/pdf/2611.05731#page=7) and Liu and Gabriel, [PM-Bench Tables 2–3](https://arxiv.org/pdf/2607.12385#page=8) | Keeping an intention available, choosing evidence relevant to it, noticing changes and stopping repeat responses can affect performance separately. | Vary one aid at a time. Compare evidence at a similar reading cost. Test a missed event, a delay and a repeat after completion. | Use the actual purpose to decide when to stop. A response issued in a benchmark may leave the intended effect in the world outstanding. |
| Peper and colleagues, [*Timing Matters*, Experiment 3](https://bpb-us-e1.wpmucdn.com/websites.uta.edu/dist/1/5089/files/2026/10/Peper-et-al.-under-review-Timing-Matters.pdf#page=32), manuscript | In the block with assigned reminders, participants did better than without reminders when cued at the opportunity or six seconds before it. The study found no such improvement with a thirty-second lead. | Check what the performer still needs to remember between early preparation and action (§4.2.1). | These timings belong to the laboratory task. The result leaves open what explains any particular omission and when to prompt another performer. |
| [From Plan to Action, §§5.1.1 and 5.3.2](https://arxiv.org/pdf/2604.12147#page=6) and [PM-Bench, prompt details](https://arxiv.org/pdf/2607.12385#page=19) | Omitting a step, repeating the standard plan and prompting an agent to check information sources are different interventions. | Compare plan content, repetition and the occasion for checking separately. | The effect of repeating an incomplete plan cannot be inferred from a comparison involving repetition of the full plan. |
| [Spillover effects of reminder nudges](https://pmc.ncbi.nlm.nih.gov/articles/PMC11046690/), [output monitoring](https://pubmed.ncbi.nlm.nih.gov/43046687/) and [learning after offloading](https://pubmed.ncbi.nlm.nih.gov/42241083/) | In human studies, gains on prompted actions could coexist with losses elsewhere, repeated responses or poorer subsequent unaided performance. | Compare all three outcomes when they matter to the work. | Test the particular people, agents and tools involved. These studies give no estimate for an AI agent. |
| [Smith and colleagues on spatial transitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC5290035/) and [Speer and Zacks on narrative time shifts](https://bpb-us-w2.wpmucdn.com/sites.wustl.edu/dist/e/952/files/2017/09/speermemlang05-20ut2xs.pdf) | People can anticipate an occasion in a familiar sequence. A time shift can cue a new episode in reading. | Test which earlier facts remain available at the boundary and which intention, if any, comes to mind. | Slower reading alone cannot establish forgetting. Neither study tests shifts between engineering questions. |
| [Du et al.](https://aclanthology.org/2025.findings-emnlp.1264/) and [Panavas et al., §6](https://arxiv.org/pdf/2607.25398#page=8) | Successful retrieval can coexist with a subsequent mistake. | Check what the agent did with the recovered information. | These tasks do not identify the cause of a particular failure. |

### A.15.8:11 - Relations

A.15.8.MS develops the way performers obtain and apply methodological material. A shared Method Base is one possible arrangement. When interruption or support loss matters, use A.15.8 to design for the promised service or assess the particular Work or WorkPlan that relies on the material.

- **Builds on:** `A.1` for Systems, `A.13` for actual performers and `A.2.1` for the assignments that held; `A.15.1` for independent actual-Work admission; `F.6` for precise attribution to an assignment; `A.15.2` for present WorkPlans and declaration-local intended-performance content; `A.6.REL` and the patterns defining obtaining relations; `A.6.RCD` for the `missing-governor`, `factually unsupported`, and `missing-information` split; and C.2.1 when a use needs an identified account episteme.
- **Coordinates with:** `A.15.5` for work-entry readiness; `A.15.7` when the configuration is adequate and next-action selection during current Work remains open; `A.2.2`, `E.23.CAE`, and `E.23.CDI` for holder capability, the wider access/expression differential, and capability development; `A.22` and `C.30` for selected Structure and architecture; `C.27.TA` for temporal/currentness claims; `C.2.P.DR` and the patterns governing carriers and representations; `A.2.4` for first evidence-use classification and `A.10` for a needed replayable source-to-use account; `A.15.4` for appearance-based reliance repair; `C.11` for receiving decisions; domain patterns and Methods for probe mechanisms, thresholds, and safety rules; and subject patterns for authority and evidence. An `A.15.8` observation may support an `E.23.CAE` configuration disposition, while the Work/WorkPlan relation test remains here.
- **Informs:** domain patterns for equipped or joint performance, human capability development, organizational coordination, operations and service recovery, human factors, robotics, software and distributed systems, and biological Work when they retain their own quantities, mechanisms, evidence, and stops.

### A.15.8:12 - Didactic quick card

- **Is remembering the difficulty?** Go to §4.2.1. Can you recover what happened? Will you notice when an intention falls due, recall it and know when it has been fulfilled?
- **For a service, what is the commission?** Design for a service and its allowed disruptions, assess actual dated Work, or assess the intended performance described by a present WorkPlan.
- **Who can do the work?** In a design, choose how to provide the contributions the service needs. For a particular plan, identify its intended performers. For actual Work, establish the performers and any assignment-bound attribution on which the conclusion depends.
- **What supports the performance?** Which Systems and values supply the required functions, through which relations?
- **What must survive?** Keep enough state for the promised continuation (§4.2). Where does it reside? Who can read, update, check and recover it in time?
- **What would settle the recovery question?** Derive the allowed individual and combined changes from the service required. Use applicable rules, records or a trial to establish its limits. Carry out any separately ordered trial and identify a distinct dated probe Work under A.13 and A.15.1 when the occurrence is claimed.
- **What comes back?** What is supported, failed or unresolved for the named configuration and window, and the warranted next action or stop.

### A.15.8:End
