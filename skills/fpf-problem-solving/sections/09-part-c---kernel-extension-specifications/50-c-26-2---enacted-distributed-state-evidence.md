## C.26.2 - Enacted Distributed State Evidence

> Type: Architectural pattern
> Status: Stable
> Normativity: Normative unless marked informative

### C.26.2:1 - Problem frame

Use this pattern when you need to establish how a collective system acted or whether its participants were ready together (§4.7). Trace what its parts did and how their actions were connected. Did they make a joint decision? [Could anyone report it alone, and who recognised it](50-c-26-2---enacted-distributed-state-evidence.md#c26244---export-loss-discipline)? A single incident record can show one team sending a particular item and another receiving it. Several reports of activity can leave that same handoff open. Recover the actions and relations the claim requires, wherever their evidence is recorded.

If you need only to establish whether one participant used another’s result, follow the work in §4.3.1. One organisation can use another’s finding even if neither belongs to a system they operate together. To draw a conclusion about the state of a collective, establish what makes it a system and how the actions of its parts support that conclusion (§4.7). Distinguish what the observations establish about its organisation or behaviour from what explains it. Keep the uncertainty in each answer.

| Working surface | Value |
| --- | --- |
| Primary reader | Architect, incident lead, organizational analyst, or manager judging whether coordinated work, behavior, or trace patterns evidence a minimal collective-state reading. |
| Evidence-bound state reading | An evidence-bound state reading over a declared collective `U.System`. |
| Minimal state-reading move | Recover the collective pattern from its parts' observed actions and relations; retain the evidence, time and live interpretation limits needed by the receiving use. |
| Outside work | Unsupported group-mind or timeless-culture claims, a report mistaken for its subject, and questions already answered adequately by a routine, measurement or other subject account. |
| What changes in practice | The team can use coordinated work, behavior, or trace patterns as evidence without assuming one report faithfully exports the whole state. |

Plain glosses:
- `collective bearer`: the declared team, organization, service mesh, market slice, or other `U.System` whose coordinated work, behavior, or trace pattern is being read.
- `coordinated work or behavior`: role-work, service behavior, market participant traces, routine, commitment, artifact use, or coordinated action.
- `distributed-state reading`: a minimal evidence-bound interpretation of coordinated work or behavior.
- `carrier`: a log, trace record, dashboard, report, API response or other artifact that makes relevant work inspectable. A commitment, routine or change in work is distinguished from the record or observation used as evidence of it.
- `faithful-enough export`: a representation adequate for the required finding or action; when it is not faithful enough, state what was lost and any cause established.

### C.26.2:2 - Problem

Teams often need to talk about latent alignment, readiness, market posture, service-mesh behavior, or an enacted "we already decided" before one explicit representation exists. Without a pattern, they oscillate between two bad options.

One option is unsupported collective-state language: "the organization knows", "the culture decided", "the market wants", or "the service mesh understands", used as if the wording established the state. The other option is false reduction: a survey answer, policy sentence, dashboard, or report is treated as the whole state.

Both fail. Coordinated behavior may evidence a working state, but it does not automatically identify a durable mind, internal representation, causal mechanism, or faithful-enough export for the intended use.

### C.26.2:3 - Forces

| Force | Tension |
| --- | --- |
| Work evidence vs explicit report | Coordinated work may provide more direct evidence than any one report, but the report is often the only portable carrier. |
| Minimal evidence-bound claim vs useful claim | The pattern must say something useful without claiming group mind or durable hidden ontology. |
| Evidence vs measurement | Some cases have formal measures; many have traces, commitments, routines, and artifacts instead. |
| Export need vs export loss | The state often must be summarized for a decision, but the summary may lose the coordination that matters. |
| Primary source family vs QL lens | Distributed cognition, team cognition, routines and socio-technical evidence are primary. QL additionally requires C.26's named residual contextual-model obstruction. |

### C.26.2:4 - Solution

For a claim about a collective state, model the claim as evidence-bound `U.Episteme` over a declared collective `U.System`. Distinguish the collective's distributed state from the surveys, dashboards, reports and API responses used to examine it.

For a market slice or a service mesh, for instance, what have you identified? You may have established a delivery system, a population of traces or a set of records. Keep whatever the evidence supports, including any actual use of one result in another action (§4.3.1). To proceed to a collective-state claim under EDSE, establish the collective `U.System` (A.1). Two firms can coordinate a delivery without constituting a single acting system.

Ground the reading in observed coordinated work or behavior and its evidence. Distributed cognition, routine dynamics and team cognition supply the primary interpretive accounts. These can support an EDSE result without QL; add that lens only when the C.26 activation test establishes a residual contextual-model obstruction.

Recover the enacted pattern before asking how it arose:

1. Locate the participants, actions and relevant times in the available observations or records. Distinguish an observed action from a report, plan or copied statement about it.
2. Establish which contributions depended on each other, what connected them and which commitment or result they served together. If simultaneous observations fit a parallel response just as well, retain the local findings and seek the missing connection (§4.3.1).
3. State the narrow state claim those observations support for the declared bearer and window. A routine, command or shared stimulus may explain that same state rather than refute it. A claim about unspoken agreement, a new mechanism or durable culture needs the additional grounds that distinguish it from those explanations.
4. Examine serious alternatives only where they change the current reading or its use. Return the supported claim, or name the missing observation or relation that prevents it. If an existing routine or subject account already answers the receiving question, use it directly.

This separates two questions: what the collective was doing, and why it did so. The account need not posit an unexplained coordination residue.

*Follow a contribution to the step that used it (§4.3.1). Try to explain the same traces without that connection. For joint readiness check when the conditions overlapped and whether the participants could recognise and use the occasion (§4.7). Before relying on a report, see which of these distinctions the recipient can recover (§4.4).*

Identify the collective bearer, observed coordinated actions, supporting records and window (§§4.5–4.7). Use the shortest account that supports the conclusion. When the finding or decision depends on persistence, add what sustains the state, how support can decay and when to check again. If measurement or publication could affect the state, reconstruct its contribution with C.26.1. Keep the serious rival interpretations (§4.3), any loss and, where needed, its cause or remedy (§4.4), the minimal supported claim and its consequences for action. For a record see §4.8. Retaining a QL interpretation needs the further obstruction under C.26 §4.

#### C.26.2:4.1 - Minimal claim principle

Start with the narrowest claim that would answer the question or guide the action. Name the participants, what they did together and for how long the evidence supports it. Separate following a standing instruction, taking a decision together and responding independently to the same event. If the work fits several accounts, keep the result they all establish. To claim a decision, recover who could decide and how they exercised that authority. To claim a change in expectations, find what the participants anticipated and how you know. Compare the readings in §5 and §5.2.

#### C.26.2:4.2 - Finish conditions

Keep established actions even if coordination remains unresolved. A supported reading may require a further step.

| Result | Meaning |
| --- | --- |
| Minimal evidence-bound state assertion | State the collective bearer, the supported pattern of work or behavior, its observations or records and time window; add uncertainty, live alternatives and export limits when they affect the claim or use. |
| Export-loss repair | Keep the state reading minimal and add a bridge or publication note about what the attempted report, survey, API response, dashboard, or policy sentence lost. |
| Probe-coupled neighboring-pattern handoff | Apply `C.26.1` when the survey work, dashboard publication or use, interview, API operation, or publication act may have affected the interpretation of the output as evidence of state. |
| Measurement or evidence neighboring-pattern handoff | Route the main support requirement to `C.16` for a measurement's scale and method, `A.10` for evidence provenance and bounded reliance, or `B.3` for a named assurance claim; keep audit requirements under their direct domain pattern. |
| Work or authority question | Use the relevant work or authority pattern when the unresolved question concerns a command, routine, incentive or playbook. An adequate such account may already explain the enacted state. |
| State claim not established | Retain the supported observations and identify the missing bearer, relation, timing or evidence basis. Do not assert the distributed state that those inputs fail to establish. |

#### C.26.2:4.3 - Rival explanation rule

Consider these alternatives when they change the proposed claim. Explaining observed coordination does not erase the coordinated state.

| Possible explanation or alternative | Consequence for the reading |
| --- | --- |
| Policy, command, coercion or management pressure | A command may explain an enacted freeze; it does not establish voluntary agreement. Keep the supported freeze claim and use work or authority patterns for the distinct command claim. |
| Shared incentive or common external stimulus | The evidence may establish only parallel responses. Retain a collective coordination claim only when the needed relations among responses are supported. |
| Routine, habit, script or playbook | An observed routine can establish the current operating pattern. Its presence alone does not establish a new shared intention or durable culture. |
| Dashboard-following, metric gaming or social desirability | Check what the output establishes about collective action and whether the reporting arrangement helped bring it about. For earlier coordination, look for the connections in work during the period in question. To test whether coordination preceded even the expectation of reporting, look for them before participants had reason to expect a report. Use `C.26.1` for the unresolved probe question. |
| Copied artifact, template, policy sentence or API response | Copying the statement does not establish its enactment. Locate the observed actions and any export loss. Use `F.9` only for a cross-context sense correspondence, and the publication pattern only for a publication question. |
| Diffusion, contagion, media amplification or signaling | Keep the observed pattern and qualify the proposed mechanism or expectation claim according to its grounds. |

##### C.26.2:4.3.1 - Did the next participant use the result?

Start with the work that supplied a particular result and the work that could have used it (E.18.NET §4.7). Who did each job? The two performers may belong to one system or to separate organisations. The same agent may do both jobs at different times. Could the later work have used a common source instead? What evidence would distinguish the two accounts?

**Trace one dependence at a time.** When the result arrived, which step or choice could it still inform? Follow the value from production through dispatch, receipt and interpretation to the rule actually applied or the grounds of the decision. An answer arriving after commitment cannot have informed that commitment. It may still have guided a later revision. An earlier arrival establishes opportunity only. Applying a rule to the value can establish use even if a second condition independently settles the verdict.

**What survived the handoff?** Start with a distinction that could change the required finding, its grounds or the next action. Trace what carried the distinction through the handoff. Who or what stored it, changed its form, combined it with other results or left it out? Include what a participant could recover locally. At each transformation vary a detail the work requires, such as the version tested. Allow the accompanying details to change as the job requires. Try to find two inputs for which the recipient should proceed differently. Could two jobs require different versions but arrive under the same product name? If the two inputs leave the recipient with the same output and the same other evidence, can the recipient still do the required work (§4.4)? A copied identifier can link the records without showing that anyone consulted the result. Conversely, an earlier decision can shape the work of a later participant who never receives the original value.

**Did a proposal change the plan before anyone acted on it?** Find who anticipated a consequence, who could still revise the choice and how the forecast entered that choice ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). The revision may avert the very event the warning described. To establish collective coordination, connect the participants’ contributions to that revision. Establishing who used the warning leaves open what would have happened without it.

**Did the way of working change?** Recover what the participants expected to do, how they used that understanding to organise or explain the work and what they actually did. Look for a departure. Who noticed it? What did they retain, teach or revise? Follow it into the next occasion on which the old and revised ways would lead to different choices. Check which one guided the work and why. A departure can be confined to one performance. A revision can also spread before anyone updates the written rule.

Trace the effects on neighbouring work. If a participant can change the order, timing or content of a handoff, which adjustments are the others relying on? Can they tell that an adjustment is needed while it is still possible? A local improvement can remove a recipient’s opportunity to act. To claim that a group can absorb the change, show how the participants can continue together on what each can tell in time (§§4.7, 5.1).

**What would changing the performer or the rule contribute?** Identify who chose, configured, applied and could revise the rule. Compare performers under the same rule where possible. Compare rules with the same performer. Trace the contribution to the step that uses it. Hold fixed the relevant starting conditions, the work arriving and what that step needs from the performer ([E.18.NET §4.7](../11-part-e---the-fpf-constitution-and-authoring-guides/60-e-18-net---network-of-transformation-flow-structures.md#e18net47---keep-descriptions-demonstrations-architecture-and-work-outside-identity), [B.1.5.EW §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew43---follow-constituent-and-encompassing-work)). These comparisons isolate different changes. If a pairing is impossible, record why. Use [causal grounds](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm44---inspect-the-whole-relevant-structure) before attributing an observed difference to the change.

If both are to change, follow the **proposed pairing** through to use. The new performer may need information the new rule omits. On one additive scale, subtract the old rule’s result from the new rule’s result for each performer. Take the change for the new performer minus the change for the original performer. A nonzero difference means that the gain or loss from changing the rule depends on the performer. To recover the joint result, add this difference to the original result and both gains measured separately from the original pairing. This calculation requires all four comparable results or grounds that determine them. To decide whether the new pairing itself suffices, it can be enough to check directly whether the pair supplies what the receiving step needs under that workload (§5.1).

**If the records have lost their links**, first check whether failures, retries and repeated deliveries are visible. Keep only matches allowed by identity, version, time and the handoff rule. Try to break the claimed connection while preserving the records. One feasible connected history and one feasible parallel history leave the distinction open. If both orders stopped on failure, C.26.1 §4.4.1 can settle a lower bound on conflicts even without names. To infer use, follow the actual choice. A conflict count cannot identify its chooser.

For transfer, give the next developer the relation needed for the change. A count can be enough for a load limit. To reconsider a particular exclusion, preserve its input or a way to recover it, the applicable rule and the ground for the exclusion. From the recipient’s authority, access and time, trace a permitted way to revise or replace the rule and obtain the result the change needs. Use the applicable mechanism or existing records where they determine it. For a missing trial, identify how to run it in the required state (C.26.1 §4.4.1). Distinguish that ability from actually resuming the search.

#### C.26.2:4.4 - Export-loss discipline

To establish a loss in export, identify

- what export was attempted;
- what would have counted as faithful enough for the current use;
- what state, coordination, evidence path, timing, role alignment, option structure, survivor relation, or use limit was lost.

First check that at least one history fits the records. To test what the recipient can recover, try to reconstruct the claimed relation from the report and what else the recipient can use together by the deadline. Could it hold in one compatible history and fail in another? If so, find what distinguished the histories before export. If the source already left it open, check whether other available evidence settles it and whether the distinction matters to the intended use. A new observation can help with an earlier connection only if some trace of it survives. Consider what the observation itself could change (§4.7). If the recipient needs only an action, check for one feasible response across the entire group of histories still possible ([C.22 §5.2](41-c-22---task-typing-and-tasksignature-assignment.md#c2252---tasksignature-declaration-and-assignment)). Two histories indistinguishable at that point requiring incompatible actions suffice to refute the report’s adequacy. Even when each pair permits a common response, the whole group may lack one. Trace any loss back through the timing, roles, measurement, translation and changes of state before prescribing a remedy. Could a different message, observation or window preserve the distinction? Check that the sender can make it in time and may disclose it.

**Did the group decide?** Which acts together would settle the matter under the group’s way of working? Establish which occurred and apply the rule to find what, if anything, the group settled. A standing rule can produce coordinated action without a new decision (§5.2). To establish whether the decision guided later work, follow the contributions the next action depended on (§4.3.1).

**Could anyone have told us the outcome alone?** For this occasion take each participant in turn. Recover the information that participant actually had by the deadline, including what they knew about the others’ actions. Later evidence can help you establish what they knew then. Could a different outcome, including no decision yet, have left that participant with the very same information? If so, it does not settle the outcome. To establish that limit for everyone on this occasion, find such an alternative for each participant, always starting with their information on this occasion. The alternatives may differ. Two histories that look alike to a participant but give different outcomes defeat a general guarantee of recognition on those grounds. They need not tell us what was possible on this occasion.

Try the same comparison on the combined evidence. Which accounts concern the same decision? Could the intended recipient get and use them together in time? Even if the outcome follows for someone, find how they could work it out and whether they could report it. If the question is what one participant could have found out, start with what that participant could tell and use before asking. Which inquiries could they make and use together in time, with the help allowed? Trace each reply back to the decision in question. Could asking have prompted a new decision? For a guarantee, choose each next inquiry on what the participant could tell then and check every possible reply or silence (§4.7, C.26.3.OR §4.7). To establish who actually recognised it, look for the distinction each participant made before the inquiry could suggest it (C.26.1 §4.3). Which response depended on that distinction? An agent can recognise the decision yet lack permission to disclose it. One such recognition refutes a claim that nobody did. A failed survey leaves that claim open.

#### C.26.2:4.5 - Compound-state decomposition card

When the reading depends on relations among parts, recover that organization explicitly. The table helps distinguish local observations, their supported connection and any explanation or uncertainty that matters.

| Field | Question |
| --- | --- |
| Whole system | Which collective `U.System` is being read, and under what boundary? |
| Subsystems | Which locally readable Systems participate as subsystems? Use teams, roles, services, markets, routines, artifacts, or work lanes to locate them while retaining each clue's own kind. |
| Local state readings | What state reading does the evidence support for each part? |
| Correlation or coordination evidence | Which traces, timing, work transfers, commitments, artifact uses, or role-work alignments show coordination? |
| Explanatory basis | Which routine, policy, stimulus, incentive or other mechanism is supported, and what part of the current claim does it explain? |
| Collective pattern | Which relations among the observed activities support the proposed state reading? What remains unresolved? |
| Minimal supported claim | What evidence-bound claim survives for the declared time window and carrier set? |
| Supported action or use | Which planning action, communication action, incident action, routing action, bridge use, evidence use, or decision use may now be taken without exceeding that minimal claim? |

#### C.26.2:4.6 - Evidence-bound state reading and claim floor

The evidence-bound state reading is a `U.Episteme` reading over coordinated work, behavior, or trace patterns by a declared collective `U.System`. The pattern does not govern an inner group entity, a culture substance, a market mind, a hidden service intelligence, or a reusable kernel state kind.

The useful state claim retains the collective bearer and boundary, the observed pattern, the evidence supporting it and its time window. Include persistence, probe or export conditions, serious alternatives and further subject work only when the receiving claim depends on them.

Which timing condition does the claim require? Some decisions combine separately completed checks. For an ordered handoff, follow the same item from completion by one part to receipt by the next. For joint readiness, identify the required instant or period. A single observation can establish the joint state at an instant. Observations made at different times can also suffice when other evidence establishes the necessary overlap. One verified interruption during a period of required continuous readiness defeats that claim. When every history compatible with the observations satisfies the specified timing condition, accept it. When every such history violates it, report failure. When some satisfy it and others do not, retain the local readings and leave joint readiness open. If the observations conflict so that no history fits them, resolve that conflict before using them together.

A group may act together before any participant describes what it is doing. Start with the work even when the description arrives later. To carry a conclusion from the first window into the next, identify what had to persist, what could disrupt it and what evidence covers the gap (§5).

#### C.26.2:4.7 - Operational evidence sequence

1. Name the collective bearer as a declared `U.System` and state its boundary; a bare social label does not establish that System.
2. Name the coordinated work, behavior, or trace pattern being read: actions, routines, commitments, role-work, service behavior, market participant traces, artifacts, or timing. For a particular dated Work claim, use the `A.15` alignment route through `A.13` and independent `A.15.1` admission; add `F.6` only when the receiving use needs precise assignment-bound attribution through the same obtaining assignment.
3. Identify the observations or records and what each supports. Use `A.10` when a replayable source-to-use account is needed; the empirical claim always retains its required support.
4. State the time window and any serious alternative that changes the reading. Add persistence support, decay/refresh conditions and reprobe cost only when they affect the claim or receiving action, following :4.11. When considering another observation, weigh what it could add against its effects on participants and on the evidence. Could asking reveal who contributed or change what anyone will do or report next?
5. Connect the observed actions under the declared bearer and formulate the smallest supported collective-state claim. Keep its causal explanation distinct; a supported routine or command may explain that state.
6. When an attempted export carries the claim, state its fidelity criterion and loss. Otherwise retain the supported local reading.
7. State the supported use and any material limitation. Name another subject question only when it remains needed.
8. Add `B.3` assurance only when a named assurance claim is current; `QLP-3` requires that claim and a `B.3` assurance result for the target claim and receiving use. Check whether a domain rule calls for that claim given the stakes or its use in audit, release or accountability.

Return the supported distributed-state reading and its necessary qualifications, or the gap that prevents it. A useful result may preserve only observations or a narrower trace-population claim when collective-system identity or coordinated organization remains unestablished.

**Were the participants ready together?** Establish that some history fits the evidence (§4.6). Identify the conditions required for the same work and the evidence for the periods when each held. Intersect those periods, accounting for endpoint conventions. Any common instant suffices for momentary readiness. For a required duration, find an uninterrupted common interval that long. A gap in the evidence can leave readiness open. If the timing is uncertain, check whether the necessary overlap occurs in every compatible history. This can establish that there was an overlap without locating an instant common to all histories.

**Could they tell in time?** Who could start the joint work? For each history that fits the record, recover what each participant could tell and do at each opportunity. For every participant restore the alternatives they could rule out only later. If several must act, can their local rules secure a start together throughout those histories, each choosing on what that participant could tell in time (C.26.3.OR §§4.5–7)? If one agent can give the instruction, would it have reached everyone in time in every situation that agent still had to allow for? A record compiled afterwards can establish overlap even if nobody could have identified a usable occasion. To [arrange a start next time](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence), repeat the comparison for the courses the new arrangement must handle and the evidence it will supply. Did someone else have the missing observation by then? [Could an earlier message have sufficed](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4442---work-out-what-a-cue-needs-to-tell-you), and what would sending it have taken away from the work? To establish actual use, follow the instruction into the work (§4.3.1).

For a finite set of opportunities, suppose one participant who remembers earlier observations can start once or wait, and waiting for the next observation leaves a known set of possible courses. At each opportunity consider all courses still possible **then**, including those a later record rules out. Can one permitted instruction start the work in time on all of them? Account for delivery, preparation and the duration required after the start.

If the only choices before starting are to wait or to start, start at the first such opportunity. For a guarantee that the work can begin, every possible course of waiting must reach such an opportunity. Otherwise any rule serving that course would have to act where some course still indistinguishable would defeat it. Earlier decisions to wait would also have been the same there. The first safe start suffices when starting once fulfils the demand and no further choice among starts matters. If a choice of how to prepare, ask or wait affects later opportunities, [compare the continuations](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or47---what-if-the-next-observation-depends-on-what-we-do). For a missing opportunity in an incident record see §5.

#### C.26.2:4.8 - Well-formed EDSE record

When a record is useful, the following shape can carry the account. Optional fields are included only for a claim or action that consumes them.

```text
EnactedDistributedStateEvidence(
  collectiveBearer = ...,
  boundary = ...,
  observedCoordinatedWork = ...,
  evidenceCarriers = ...,
  probeOrExport? = ...,
  timeWindow = ...,
  persistenceSupport? = ...,
  ordinaryRivals? = ...,
  explanationBasis? = ...,
  unresolvedInterpretation? = ...,
  exportLoss? = ...,
  minimalSupportedClaim = ...,
  boundedActionSupported? = ...,
  unsupportedUse? = ...
)
```

A decision-use record retains the distinctions on which its supported claim or action depends. For an explicitly momentary, local use, follow :4.11 and omit persistence, decay, or reprobe-cost detail when those values cannot change the claim or action.

Well-formedness constraints:

- `collectiveBearer` is a declared collective system, not a metaphorical subject.
- `evidenceCarriers` make the relevant work inspectable through observations, traces, logs, commitment records or other work-result records; the claimed occurrence is not identified with its record.
- `timeWindow` bounds the claim; persistence beyond that window needs its own support.
- `ordinaryRivals`, when needed, contain serious alternatives that change the current reading.
- `minimalSupportedClaim` states the collective pattern established by the observations and relations. A causal explanation is an additional claim with its own grounds.
- `unsupportedUse`, when needed, identifies a live use that exceeds those grounds.

#### C.26.2:4.9 - Carrier, probe, report, and state split

The pattern keeps four objects separate:

| Object | Role in the claim |
| --- | --- |
| Enacted work | What people, service-providing systems, or market participants did in coordination, including routine enactment and artifact use. |
| Evidence carrier | The log, trace, ticket, meeting note, deployment record, dashboard export, report, API response, or policy text that makes some part of the work inspectable. |
| Probe / approximation | The survey, dashboard query, interview, trace query, report request, metric, or publication act that frames the state reading. |
| Distributed-state reading | The minimal `U.Episteme` claim inferred from coordinated work or behavior under carriers, window, rivals, and export limits. |

Follow the use of the same object in each role. A record of a rule can guide action and become evidence about what someone saw. Establish separately whether the rule was applied and what effects followed. When the inquiry itself could have changed the answer, [reconstruct the operation](49-c-26-1---probe-coupled-boundary-interaction.md#c26144---boundary-interaction-under-concern-and-operational-sequence).

#### C.26.2:4.10 - Test the connection separately from its explanation

**Which rival account could change the finding or the next action?** Try to reproduce the observations without the proposed connection. Then keep the connection but change the explanation. A reading can survive the second test even when the explanation fails. If your finding or advice depends on a difference that appears only under other conditions, look for an occasion that could reveal it. In [the cases in §5.2](50-c-26-2---enacted-distributed-state-evidence.md#c26252---how-much-can-the-observations-support), compare what you could report immediately with what you would need to establish separately.

#### C.26.2:4.11 - Evidence posture and confidence

EDSE claims become useful when the text says how much consequence the evidence can carry.

| Evidence posture | Admissible use | Additional support requirement |
| --- | --- | --- |
| `QLP-0` recognition | Flag a possible enacted state for discussion or triage. | Name bearer, work, carriers, and time window. |
| `QLP-1` local working use | Adjust local planning, incident response, or communication. | Retain live alternatives, export loss, persistence and reprobe conditions only where they change that use. |
| `QLP-2` decision-bearing use | Use the distributed-state reading for a named decision whose answer needs more than the current local account. | Retain the needed case comparison, live rivals, near misses, and evidence-carrier distinctions; reuse adequate existing contributions. |
| `QLP-3` assurance use | Answer a named assurance question about the distributed-state reading, its empirical adequacy, or comparative advantage. | Apply A.10 for evidence provenance and bounded reliance and B.3 for that assurance claim and receiving use. Apply C.16 only if measurement is claimed, and keep authority or work requirements with their direct patterns. Reuse adequate existing support and its limits. |

Publication or reuse under unchanged assumptions does not by itself raise the evidence posture. Select additional support from the receiving conclusion under C.26:12b.

For a momentary claim, name the bearer, observations or carriers, window and minimal supported reading. Add the temporal, alternative or export detail needed to support the reading or the receiving action; local use, reuse or a fuller form alone does not create that need.

The ordinary EDSE claim is minimal but actionable. It says: "this coordinated work or behavior supports this bounded reading for this use."

### C.26.2:5 - Archetypal Grounding

To infer a coordinated response from several teams’ actions, look for the connection among those actions during the period in question. In this incident example, the independently identified incident-response System includes Release, Support and Operations teams. Between 14:00 and 14:30, their deployment logs show non-critical releases held, support-routing records show incident traffic redirected, and rollback artifacts are prepared. No written freeze decision is found for that interval. Later survey answers about whether "we had decided to freeze release" conflict.

The bearer is that incident-response System during the stated half-hour. Preparing rollback and changing support routing are observed work; logs, messages and artifact records make those actions inspectable. The observations are not replaced by the later survey.

The incident coordinator can report the three actions as consistent with freeze preparation during this half-hour. To report a coordinated response, use work records that connect them. For example, one incident entry could link the release hold to the request to redirect support traffic and to the rollback prepared for the held deployment. Check who supplied the link and what it records. A common incident tag assigned afterwards could group independent responses. Evidence that teams acted on an instruction linking their tasks would support coordination even if the actions occurred in sequence. A claim that all three teams were ready together has a different test: a trustworthy joint observation can establish readiness at its recorded instant. To report readiness throughout the half-hour, establish how long it held.

An unwritten directive, playbook, shared alarm or dashboard effect remains a rival explanation; the case does not establish a separate causal mechanism. If a playbook fully explains the actions needed by the receiving use, retain that ordinary account.

If a next-day plan relies on the posture persisting, obtain the additional support for that later window. The half-hour reading supplies neither persistence nor release-readiness assurance.

**Could the coordinator have started the rollback?** For this incident require a hold, support rerouting and preparation for the held version, all in force together. Suppose execution records tie all three to the same instruction and confirm that they held at 14:18. This establishes coordination and readiness at that instant. Three survey answers saying that each happened during the half-hour would also fit preparation after the hold ended.

Now suppose that, before receiving the records, the coordinator had just two opportunities to issue a start, at 14:10 and 14:18. The coordinator must issue it once while all three teams are ready. Delivery is immediate. The teams cannot defer an early start. In one possible course they are ready only at the first opportunity, in the other only at the second. Until 14:20 the coordinator has only a display that is identical in both courses. A usable occasion exists on each course, yet the coordinator can neither safely start at 14:10 nor safely wait. The later record settles which course occurred.

One trustworthy indication at 14:10 of whether all three are ready then would suffice if these are the only two courses. It tells the coordinator to start or wait. If readiness could also disappear before delivery, check each order through receipt and use again (§4.7). Before asking the small team for a further report, check what the request could disclose about individual responses and how it might affect the next one.

#### C.26.2:5.1 - Which team needed the compatibility result?

One team tests compatibility and another measures performance. A shared morning list and independent checks could yield the same afternoon list of joint successes as screening by the first team. Suppose only passing proposals advance under screening. Pick a proposal that passed compatibility and went on to performance testing. If performance testing started before the compatibility result existed, that result could not have admitted the proposal. It could still have affected a later choice. A later start alone leaves both accounts open. For a proposal that failed, a performance test on that same version would rule out strict screening regardless of the time. If the test never started, we still need to find out why.

Now the scheduler’s trace shows a compatibility verdict read and used to admit work. That establishes use by the scheduler. The performance team sees only the filtered queue. Each entry used to name the version tested. A team member once left out the version and sent just the product name. The recipient recovered the tested version from a local index. To distinguish a workaround from a change in routine, inspect the next job with two candidate versions. Did both teams agree to rely on the index and actually use it, or did they resume sending the version? Use §4.3.1 to trace what travelled with the work.

**Which change could we keep?** For a controlled comparison, use the same ten requests for each pairing. Each requires the release version tested for compatibility. Count how many versions can be identified in time. With a product name alone, the original team can recover all ten versions from its index. A replacement team has access to the right index entry for only six. No other source can identify the other four in time. Both can use explicit version numbers.

| Performance team | Send product and version | Send product alone | Change in versions identifiable in time |
| --- | ---: | ---: | ---: |
| Original | 10 | 10 | 0 |
| Replacement | 10 | 6 | −4 |

Starting at the top left, either change alone leaves all ten versions identifiable. Changing the rule with the replacement leaves four unidentified. Its effect differs by −4 − 0 = −4. If all ten jobs are required, retain the version in the handoff or restore timely access for the replacement. To claim actual completion, follow the identified versions into the tests. A successful lookup establishes only that the team could select them.

#### C.26.2:5.2 - How much can the observations support?

| Case | Supported C.26.2 reading | Near miss or neighboring-pattern handoff |
| --- | --- | --- |
| Incident release freeze | Teams stop releases, prepare rollback evidence, redirect support work and change escalation. | A clear command can explain the freeze. It changes what may be inferred about spontaneous agreement, not whether the observed freeze occurred. |
| Service-mesh throttling regime | Route changes, saturation traces, retry patterns and on-call routines show a coordinated throttling state under policy P. | A controller rule may adequately explain the same state. Reuse that account when it answers the receiving question. |
| Market expectation shift | Pricing, support inquiries, partner messages and risk notes move together after a public signal. | A shared stimulus can account for parallel movement without establishing changed expectations or coordination among participants. Preserve only the supported claim and the bearer's established kind. |
| Team "already decided" posture | Backlog changes, review comments and assignments can establish what the team is doing. The same pattern may follow a standing rule or a newly adopted decision. | For a claim about the practice, use the traces covering it. For a claim that the team made a decision, establish who could decide and what they did, or leave that history open. |
| Survey of culture | Survey answers conflict, but work traces show a stable escalation habit. | Treat the survey as a probe and state any export loss in its answers. Check them against the work. |
| Dashboard-following organization | Teams coordinate around the public metric after it becomes visible. | The induced pattern can still be an enacted-state claim. Use `C.26.1` when the metric's output is being taken to describe an unaffected state. |

Return to §4.10. In the market case, were the prices quotes or prices of completed trades? To report a change in transaction prices, establish which trades took place and when. To attribute a shift of expectation to participants, seek evidence of what they anticipated and how this entered their choices. A common public signal could have produced independent changes.

### C.26.2:6 - Bias-Annotation

This pattern biases authors toward minimal evidence-bound claims and explicit evidence. This makes distributed-state language usable.

It also biases authors to keep primary grounding in distributed cognition, team cognition, organizational routines, socio-technical work, and evidence practice. The QL lens is secondary and additionally requires C.26's contextual-model obstruction test; ordinary export loss or changed probing alone is insufficient.

### C.26.2:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| CC-C26.2.1 | A collective-state claim identifies its `U.System` bearer. If only a population of records can be identified, report what those records establish about that population. |
| CC-C26.2.2 | For a claim of coordination, identify the actions or traces and the relation that connects them. If the evidence leaves that relation open or rules it out, state that result and retain the supported local observations. |
| CC-C26.2.3 | Evidence carriers and time window are named. |
| CC-C26.2.4 | The QL cue / formal cue is named if QL wording is retained. |
| CC-C26.2.5 | Persistence, decay/refresh conditions and reprobe cost are retained when the claim or receiving action depends on them. |
| CC-C26.2.6 | The minimal supported claim is stated. |
| CC-C26.2.7 | Serious alternative readings are considered when they change the claim or its use; no rival is invented merely to fill a field. |
| CC-C26.2.8 | A load-bearing collective reading states the local observations and relations supporting the pattern. Its causal explanation is separately qualified and need not leave an unexplained residue. |
| CC-C26.2.9 | Any survey, dashboard, report, API response, or policy sentence is typed as representation, carrier, or export, not as the distributed state itself. |
| CC-C26.2.10 | For a measurement or export state the fidelity needed, what is preserved and any consequential loss. Establish a cause or remedy where the question or decision calls for one, or state what remains open. |
| CC-C26.2.11 | Identify any loss in a report that matters to the claim. To rule out reporting by any one participant on an occasion, check each participant’s information and means on that occasion (§4.4). For a claim about who recognised the decision, establish what they understood at the time or leave it open. |
| CC-C26.2.12 | The evidence and uncertainty qualifications needed by the receiving claim remain recoverable. |
| CC-C26.2.13 | Formal measurement uses `C.16`; a needed replayable source-to-use account uses `A.10`; a named assurance claim uses `B.3`. `QLP-3` retains the B.3 result for that target claim and use. A cross-context sense Bridge uses `F.9`. |
| CC-C26.2.14 | QL use inherits the separate C.26 activation condition and `QL-NQ`. |

### C.26.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Group mind claim | The text says the team, market, service, or organization knows or wants something without evidence for that claim. | Recover observable activities and when they occurred. Assert a collective state only as far as the evidence connects them. |
| Survey-as-state | A survey answer is treated as the distributed state. | Treat the answer as a probe result or other emitted output that can serve as an evidence carrier, and ask what the probe changed or the output lost. |
| Tacit skill overreach | A tacit skill or team vibe is called distributed state. | Recover the coordinated work, its evidence and window, and any serious alternative that changes the proposed claim. |
| Routine overread | Enactment of a playbook is used to infer unspoken agreement or durable culture. | Keep the supported current-state and routine claims; the stronger interpretation needs its own grounds. |
| Timeless culture | A momentary observation becomes a durable culture claim. | State window, persistence support, decay, and reprobe condition. |

### C.26.2:9 - Consequences

The evidence may establish a connection among the participants’ actions even when its cause remains open. Conversely, apparently coordinated actions can be independent responses. For joint work, distinguish evidence that the participants were ready together from evidence that someone could tell in time to start (§4.7).

The cost is that many claims become narrower. Minimal evidence-bound claims are often more useful than confidently asserted claims that lack support.

### C.26.2:10 - Rationale

Existing FPF patterns can carry parts of the support requirement, but no single ordinary pattern makes the combined minimal distributed-state claim easy to write. `A.15` carries Work alignment, `A.10` carries source-to-use evidence accounts, `B.3` carries named assurance claims, `F.9` carries cross-context semantic Bridge loss, and `C.16` carries formal measurement. C.26.2 uses those contributions to establish what the actions of the parts and their connections show about the collective system. A report that already establishes the needed connection can supply that evidence directly.

### C.26.2:11 - SoTA-Echoing

| Pattern claim | Practice source | Pattern implication | Adoption stance |
| --- | --- | --- | --- |
| Who used the result, even if its form changed? | [Hutchins, How a Cockpit Remembers Its Speeds](https://pages.ucsd.edu/~ehutchins/documents/CockpitSpeeds.pdf) follows transformations across people and equipment. | In §4.3.1 follow the distinction into the next choice. A copied identifier can connect records without showing use. Reopen when another source could supply the same information. | Adapt the reconstruction. The cockpit study supplies no finding about another team. |
| Has a routine changed or did someone depart from it once? | [Feldman and Pentland on routine and performance](https://socialecology.uci.edu/sites/socialecology.uci.edu/files/users/feldmanm/Feldman_and_Pentland_2003.pdf#page=14) and [Sailer, Loscher and Kaiser on interdependent routines](https://doi.org/10.1111/joms.12960). | In §§4.3.1 and 5.1 trace what guided the next performance and what became possible in related work. Reopen when the next participant, timing or handoff changes. | Adopt the two directions between understanding and performance. Adapt the comparison across routines. The project study establishes no general direction of effect. |
| Would two successful substitutions work together? | [NIST/SEMATECH §5.2.1.2 on interactions](https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm). | In §4.3.1 compare the two changes of rule and test the proposed pairing through to use. Derive what that pairing supplies from the available rule and the performer's means where possible (§5.1). A further trial can be worth its cost if a dependence still left open by the separate results could change the comparison. | Adapt the interaction contrast for a performer and a rule. Recheck comparability if a combination cannot be tried or a previous trial changes the next. |
| Probe/export conditions can change or thin the state reading. | [Quantum-like modeling in biology with open quantum systems and instruments](https://www.sciencedirect.com/science/article/pii/S0303264720301994) / [arXiv](https://arxiv.org/abs/2010.15573) and [Open Systems, Quantum Probability, and Logic for Quantum-like Modeling in Biology, Cognition, and Decision-Making](https://www.mdpi.com/1099-4300/25/6/886). | Examine the probe/export effect under its ordinary subject account; retain QL only when C.26's separate obstruction test is met. | Adapt as secondary modeling support. |
| Contextual judgment and previous judgments can alter the state being reported. | [Quantum Cognition](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-033020-123501). | Treat surveys, interviews, reports, and dashboards as possible probes of enacted state, not faithful copies by default. | Use as probe/export caution with ordinary evidence routes. |
| Some sequential data can be carried by classical instrument models. | [Quantum-like Cognition in Process Theories: An Analysis](https://arxiv.org/abs/2604.08604). | EDSE is a useful FPF evidence pattern; it does not establish that only QL formalism works. | Use as rival-model discipline. |
| Carrier plurality is normal in operational evidence. | Observability, incident-management, audit, work-trace, and assurance practice. | Use logs, trace records, dashboard outputs, meeting notes, commitment records and other artifacts as evidence of work and operational changes; recover what their content supports about the collective state. | Adopt through `A.10` evidence-provenance accounts and `B.3` when a named assurance claim is current. |

Apply these source contributions:

- ground the claim in coordinated work before QL vocabulary appears;
- state the evidence carriers and time window before stating the state reading;
- examine alternatives where they change the state claim or receiving use;
- distinguish the survey, report or dashboard output from the probe, the record carrying the output and the state it concerns;
- escalate to measurement, evidence, assurance, or authority patterns when the use requires measurement, evidence, assurance, or authority support.

### C.26.2:12 - Relations

- Builds on: `C.26`, `A.15`, `A.10`, `B.3`, `F.9`, `C.16`, `E.17.EFP`, `C.11`.
- Coordinates with: `C.26.1` when a possible probe effect leaves the reading in question; `C.26.3` when the coordinated state is part of viability-envelope regulation.
- The distributed-state reading concerns the declared collective bearer and remains bounded by its supporting observations and time window.

### C.26.2:End
