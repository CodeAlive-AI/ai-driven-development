## B.4.1 - Publish Candidate Routes for a Stabilized Cue (RoutedCueSet)

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Candidate routes from an observed cue.

### B.4.1:1 - Problem frame
**Use this when.** A recipient needs a publication of possible continuations from a stabilized cue, or needs to receive a route choice with its grounds. Start with the action or question the cue bears on. An operator who only needs to choose a next action can use the reasoning in §4 and act within their authority. A promise to publish the recommendation also requires making it available as agreed.

The publication in `B.4.1` starts from a stabilized cue preserved in `PreArticulationCuePack` or an equivalent early form under `A.16`. Its grounds may suffice for action while the cause of the cue remains open. Keep an established anomaly, action claim or hypothesis under its own subject pattern.

### B.4.1:2 - Problem
A cue publication can lose its useful continuations when it is forced prematurely into a late form such as `AnomalyStatement`, `Characteristic`, or `ActionOption`. A route choice can also remain hidden in cue-pack prose, leaving the reader without its grounds or the subject pattern.

### B.4.1:3 - Forces
| Force | Tension |
|---|---|
| **Early capture vs endpoint discipline** | Preserve low-articulation cues without collapsing route discipline. |
| **Plural route set vs recorded selection** | Show which alternatives remain open. When publishing a choice, distinguish who made it from what is known of their reasons (§7). |
| **Useful publication vs extra kinds** | Make routes inspectable without introducing a new publication kind for every case. |
| **Route content vs reader presentation** | Preserve the meaning of the proposed routes and the grounds for choosing among them when selecting an MVPK face for the reader. |

### B.4.1:4 - Solution
Begin with the question the recipient needs to answer or the decision they can still make. Find when the result would still help. What was actually noticed, about which part, use or occasion? Try continuing the work with just what reached the recipient. For an open question, trace the cue back to what could have produced it. Compare the answers or actions those possibilities support. Where they differ, look for an observation that could distinguish them. If they know what to do but cannot do it, locate what is missing at that step. Trace the missing observation or means to a possible supplier. Follow the proposed contribution through to what the recipient could then do and check the time needed to obtain and use it. A standing instruction or a reliable result already available may settle which action to take. If you have been asked to devise the continuations, make that choice from the work before consulting the route names in §4.2. Applying a supplied route exercises a different decision.

Choose how far to follow the cue. Hold the local observation fixed and vary its use elsewhere. Then hold an overall reading fixed and vary the affected parts or occasions. Which variation changes someone’s next decision or invalidates its grounds? Retain that distinction and the link to the recipient’s use. A common instruction applicable to all remaining cases can settle the action while their identities or causes remain open. Where the answer differs, look for a timely way to distinguish the cases, explain to the recipient how the answer depends on what happened, or identify what remains undecidable on the available evidence.

**Which questions can one warning open?** For action, find a response the recipient can carry out in time under the conditions still possible. For an explanation, trace the consequences of each account. Can any be ruled out by the conditions already known? If the remaining difference matters, which inference, record or obtainable observation could distinguish the accounts? Check what each possible finding would still leave open. If you need accounts to compare, trace what could have produced the cue. For a report, trace an entry back to the observation, message, measurement or count it came from. If you cannot tell, ask how the entry was made or keep plausible origins open. Could different work have produced the same entry? Could the same work have yielded a different report through a change in selection, measurement or wording? Keep only accounts consistent with what you know of the work and the reporting process (B.5.2.0 §4.2.1). For a duty, identify the applicable rule or undertaking. [What made it binding on this party](../05-part-a---kernel-architecture-cluster/16-a-2-8---u-commitment-individual-duties-to-act-or-refrain.md#a2842---when-the-relation-obtains)? Establish whether the trigger occurred and the duty still holds. Where action could destroy evidence for a second inquiry, locate what can be observed or preserved before intervening without delaying a required response. Distinguish a predicted breach from a trigger that has already occurred. The terms may require action on the forecast itself.

**When the warning concerns elapsed time**, identify the start and end each report actually uses. For the same occurrence and end on a common time scale, subtract the shorter elapsed time from the longer. The common end cancels, leaving the interval between their starts. To attribute the whole interval to an activity, establish that it occupied the interval, accounting for any gaps. To count several periods of waiting, establish when the request was waiting and count each such period once. To intervene during the interval, work back from [when an intervention could still help](../09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report). Which signal could the recipient recognise and act on in time?

**What would make the recipient choose differently next time?** If the recipient will have to choose again, vary a ground for today's choice while keeping the published result fixed. What would tell them it had changed? Check that following the proposed route leaves them a way to learn that in time (§20.2).

Some continuations are alternatives. Others supply different results the recipient needs together. In that case establish how those results could be combined, by whom and by when. Choices that each participant could carry out alone may require the same unavailable hour or depend on information the participants cannot share in time. If asked for one justified continuation, give it with its grounds. If asked to identify every admissible continuation, establish why the set covers them. The publication sequence for a stabilized cue is:

`Observe -> Notice -> Stabilize -> Route`

For publication use the `RoutedCueSet` publication rules below, normally after `PreArticulationCuePack`. The resulting account states the routes and selection claims. C.2.1 governs its identity. Apply E.17 for any selected MVPK face.

The route publication should identify:

- the **originating cue pack**, if any, or the equivalent early form preserving the stabilized cue,
- the **candidate route set**,
- the **route decision state**,
- the **selected route**, if any,
- the **grounds for each live route**,
- any **conditions that would change the candidate set or its selection**,
- and any published **typed downstream publication**.

Reuse a publication that meets the agreed need and form. Establish separately any claims of an authorized choice, delivery of a recommendation, availability of the publication or actual intervention.

For specialization-sensitive routes, state the declared task family or utility target, any budget condition that qualifies the proposed continuation, any unresolved fact needed for its use or selection, and the downstream subject pattern with its entry conditions.

#### B.4.1:4.1 - `RoutedCueSet` shape
A conforming route account may include these fields:

- `sourceCuePackRef`
- `candidateRouteSet`
- `routeDecision?`
- `selectedRoute?`
- `routeRationale?`
- `routeSelectionStatus?`
- `multiRoutePolicy?`
- `publicationFaceRefs?`
- `articulationThresholdStatus?`
- `closureStatus?`
- `scope?`
- `GammaTime?`

`RoutedCueSet` is not the late endpoint. `articulationThresholdStatus` and `closureStatus` report guard state only; their governance remains with `C.2.4` and `C.2.5`, and route discrimination may cite `C.2.6` or `C.2.7` when source or use conditions or representation-factor differences affect the route choice.

`candidateRouteSet` is the core here. When reporting a selection, use `routeDecision`, `selectedRoute`, `routeRationale` and `routeSelectionStatus` to distinguish the decision, its status and what is known about its grounds. A record can identify a past choice while leaving the chooser's reasons unknown. Route decisions and their grounds do **not** belong in `PreArticulationCuePack`.

The status reports which candidate routes remain live and any selection made; endpoint admission, publication availability, current use or retirement, and any authority relation remain separate claims under A.16 and their patterns.

Use `sourceCuePackRef` when the originating early form is a cue pack; otherwise identify the equivalent early form and the stabilized cue it preserves.

Use `publicationFaceRefs` to identify any MVPK faces needed for publication or review. A face supplies rules of presentation. Check the route or downstream content against its own form.

One `RoutedCueSet` can describe several routes. For a lineage fork see §20.3. For publication availability use `E.24.PUB`.

#### B.4.1:4.2 - Starter route family and conditional extension species
The candidate route set may contain, among others:

- starter routes:
  - `EvaluativeRoute`
  - `ActionInvitationRoute`
  - `ProblemAbductionRoute`
  - `MethodWorkRoute`
  - `CommitmentInquiryRoute`. Use it to find out whether anyone undertook a commitment and what it covers. For an older `RequirementCommitmentRoute` entry, first recover the question under §15.4.
- conditional extension routes for bounded specialization or corridor discovery:
  - `TaskFamilySpecializationRoute`
  - `AdaptationProbeRoute`
  - `NonHumanUtilityRoute`
  - `SubstrateDiversificationRoute`

##### B.4.1:4.2.1 - Specialization-sensitive extension route family
These four routes are not part of the starter core. Use them only when the cue carries explicit bounded-specialization pressure, corridor-entry pressure, or substrate-fit doubt that subject patterns must be able to recover by value.

Use `TaskFamilySpecializationRoute` when the cue points toward acquiring one narrower higher-fit specialist lane for one declared task family under budget, where that lane may later resolve into one specialist method, portfolio, or competence bundle.

Use `AdaptationProbeRoute` when the next question is whether threshold-reaching specialization is attainable under the current budget.

Use `NonHumanUtilityRoute` when the cue suggests a promising utility target outside the current human-default solution corridor but tied to one declared task family or utility target.

Use `SubstrateDiversificationRoute` when the cue raises a question about whether the current method substrate, or a broader or different one, can meet the declared task or utility target.

Contexts may refine the route family locally, but they shall keep the distinction between early route publication and endpoint governance.

#### B.4.1:4.3 - Projection discipline
Here `projection` names route-bounded partialization. For a downstream projection under this section, publish the result in a **typed publication form**. The expression may also follow an existing MVPK face’s presentation rules. A recipient may carry out a selected action directly when authorized and its conditions hold. The subject pattern governs the downstream claim.

A routed cue set may support these continuations:

- publish `U.AbductivePrompt` under `B.5.2.0`,
- apply `A.6.P`, `A.6.A`, or `C.16.Q` under its entry conditions and produce the sentence, record, or other result that the selected pattern calls for,
- or publish another explicitly typed upstream projection.

For a proposed downstream projection, if no applicable typed publication form can be identified, keep the content in `RoutedCueSet`; an MVPK face supplies no such form.

### B.4.1:5 - Archetypal Grounding
Route publication requires a stabilized cue and a stated candidate route set.

**Service alert.** A latency rise warrants investigating the recent configuration change. Check the service, window and trigger for a duty under the response-time clause (§13.1).

**Two latency reports.** Distinguish the two starting events. Which earlier measurements can still be recovered and what will the next investigator be able to tell (§13.2)?

### B.4.1:6 - Bias-Annotation
The pattern favors preserving low-articulation cues and exposing real alternatives. In a route publication, state the grounds for each live route and for any asserted selection. A single decisive ground can warrant the requested continuation across the whole relevant range.

### B.4.1:7 - Conformance Checklist
- `CC-B.4.1-1` Observe output **SHALL NOT** be forced into `AnomalyStatement` when articulation threshold is not met.
- `CC-B.4.1-2` A routed cue set **SHALL** name its `candidateRouteSet` and explain how the stated continuations serve the receiving question in the applicable conditions. Support any claim of completeness. One justified route may suffice for a request for one continuation.
- `CC-B.4.1-3` A published selection **SHALL** identify the selected route and whose decision it was. For a past selection, state the grounds for attributing it to that person or system. Report their rationale when the evidence establishes it, and identify any rationale still unknown. A recommendation supplied by the author gives the author’s grounds. When publication is part of the assignment, establish availability to its intended recipients.
- `CC-B.4.1-4` Preserve the route account defined in §4 in any chosen presentation. Follow the presentation rules of the selected MVPK face. Use `publicationFaceRefs` as in §4.1.
- `CC-B.4.1-5` `RoutedCueSet` **SHALL NOT** be treated as establishing a late endpoint result.
- `CC-B.4.1-6` When a specialization-sensitive route is kept live, the route package **SHALL** name the declared task family or utility target, any budget condition that qualifies the proposed continuation, any unresolved fact needed for its use or selection, and the downstream subject pattern with its entry conditions.

### B.4.1:8 - Common Anti-Patterns and How to Avoid Them
- **Anomaly inflation.** Treat every early cue as an anomaly statement.
- **Cue-pack route smuggling.** Hide route decision or route rationale upstream in `PreArticulationCuePack`.
- **False single-route certainty.** Pretend one route is obvious when multiple candidate routes are live.
- **Projection capture.** Treat a typed downstream projection publication or its MVPK face as if it governed the endpoint family.

### B.4.1:9 - Consequences
Recipients can inspect candidate continuations, their grounds, and any selection before a downstream result is established. Where existing material suffices, recipients can use it directly. Otherwise, allow for preparing and maintaining the required publication (§4).

### B.4.1:10 - Rationale
Cue preservation and route choice answer different questions. A separate route publication makes the proposed continuations inspectable while retaining the cue pack as the account of the stabilized cue.

### B.4.1:11 - SoTA-Echoing
A.16 preserves what was noticed. To decide what to publish about possible responses, trace the cue to each question it opens for the recipient (§4). Evidence that warrants timely action can still leave its cause and any duty to act open. In §13.1 the operator can check who needs a warning even while the explanation of the delay is in doubt.

Existing content can serve as that publication when it exposes the needed distinctions. Reconsider the route set when its grounds or the receiving question change.

### B.4.1:12 - Relations
- Builds on: `B.4`, `C.2.2a`, `A.16`, `A.16.1`, `C.2.LS`.
- Coordinates with: `A.16.0`, `C.2.4`, `C.2.5`, `C.2.6`, `C.2.7`, `B.5.2.0`, `B.5.2`, `A.6.P`, `A.6.A`, `C.16.Q`, `A.15`.
- Constrains: pre-abductive route publication.

### B.4.1:13 - Worked Route Sets

#### B.4.1:13.1 - Multi-route operator case
**Which question does a warning justify asking?** Apply §4 to a change in the service. Which decisions can the operator justify from the observed increase alone?

After a configuration change, reported latency rises. The operator can publish these three routes if the recipients need all three inquiries:

- `ActionInvitationRoute`,
- `ProblemAbductionRoute`,
- and `CommitmentInquiryRoute`.

The investigator would need grounds for explaining the delay. The duty manager would need to know whether the clause applies and whether its trigger was reached within the window. An increase alone can occur entirely below a trigger. Use `A.2.8` for the resulting duty question. An authorized intervention can be appropriate before either the cause or the contractual duty is established.

Suppose the only question now is whom to notify. The record establishes that the trigger was reached at one of two service desks during the covered window, but leaves the desk unidentified. If the current rule sends alerts from both desks to the same manager, the operator can notify that manager now. If the rules require different recipients and restrict disclosure to the responsible one, the same record leaves the choice open until the desk can be identified or an authorized disposition valid in both cases is found. A commission to publish the continuations for later shifts still requires an available publication. Neither a route choice nor its publication establishes that the notification was sent.

#### B.4.1:13.2 - Inquiry case
Two reports measure “latency” from submission to reply and from worker start to reply. Match the same attempt and reply on a common time base. The difference is worker start minus submission time. If the request waited in one queue from submission until worker start, that difference gives its waiting time. If it left for a check and came back, exclude the time away. A counter of time spent waiting may suffice. Recover missing evidence for this attempt where possible. If another test is needed, arrange to capture what matters and leave any unresolved part of the earlier wait open. The editor can label the intervals as soon as their definitions are known.

Suppose a queue warning prompted the team to move waiting requests to another service. The next shift inherits the change and its rationale. If the new service records only worker start and reply, a long wait and no wait can now look alike. Match starts to original submissions to recover the full delays to start. To intervene within five minutes, the shift could use a warning from the submission service while the request is still waiting. Allow time for action after the warning. The recipient may never need the timestamp. To establish excessive **total** delay afterwards, submission and reply times alone may suffice.

#### B.4.1:13.3 - Invalid jump
It is invalid to treat a routed cue set as if it were a hypothesis, a gate, or a work plan. The route account records candidate continuations; the subject pattern governs the downstream result.

#### B.4.1:13.4 - Specialization-route and nonhuman-utility split
For a new task family, `ProblemAbductionRoute`, `TaskFamilySpecializationRoute` and `NonHumanUtilityRoute` may all remain live. Retain the facts required by CC-B.4.1-6 and any corridor entry conditions. The routes leave the prompt, selector and policy to be justified.

### B.4.1:14 - Keeping route plurality useful

State the grounds for the live route or routes, the selection status, and the basis for any current-use or retirement claim. Preserve the alternatives that still matter to the recipient.

#### B.4.1:14.1 - Minimal route package
Can the next recipient recover the cue, the live alternatives, what supports each, any choice already made and what could still change it (§4)?

#### B.4.1:14.2 - Selected route is not endpoint governance
Publishing the choice can complete the commission. For a further result apply the receiving pattern under its own conditions (§15.4).

#### B.4.1:14.3 - Review prompt and threshold reminder
Review the grounds for the recommended or reported choice. Choosing one suitable route can leave others suitable. Justify any exclusion. Which question, commitment or claim about work underlies the next step? Check the proposed form under §4.3.

#### B.4.1:14.4 - Deferred selection and route splitting
For deferred selection give the live candidates, grounds and consequential open conditions. Attribute an actual selection under CC-B.4.1-3.

If different cues in a cluster lead to different route sets, explain the split wherever a later choice depends on it.

### B.4.1:15 - Migration and worked continuation boundaries

Use §15.4 to identify the subject pattern and its entry conditions for any further work.

#### B.4.1:15.1 - Migration from anomaly-first prose
If a publication labels a cue as an anomaly before the anomaly's entry conditions hold, recover the stabilized cue. Publish its candidate routes when the receiving question needs them.

#### B.4.1:15.2 - Intervention vs inquiry split
An operator-facing disturbance may support both:

- an immediate intervention-oriented route,
- and a slower explanatory route.

When the publication must cover both needs, give both continuations with their grounds and selection conditions. An authorized operator can act on sufficient grounds while the explanation remains open.

#### B.4.1:15.3 - From a request to a question about commitment
A request for a faster response can prompt several inquiries. To establish the need, ask what an earlier reply would let the recipient do or learn. Work back from when they need it, allowing time to act where necessary. To investigate delay, trace the same request from submission through any handovers to the reply or the last event you can establish (§13.2). Compare explanations of the wait and of how it was recorded (§4). Has anyone promised a faster response? Take `CommitmentInquiryRoute` to check the terms and parties. The inquiry can establish that the parties have yet to agree on a deadline.

#### B.4.1:15.4 - Continue under the subject pattern
For a selected further question or task, continue under the subject pattern when its entry conditions are met. Typical questions and entry conditions are:

- relation-bearing wording whose relation, participants, direction, or required detail remain unresolved: `A.6.P`;
- evaluative wording whose sense, bearer, comparison, or consequence remains unclear: `C.16.Q`; use its ordinary repair sequence first, and apply C.16.Q:4.1 to articulate and interpret the claim when a transitional `qualityTermAscription(...)` is needed;
- affordance-like or action-first wording with enough context to compare its consequential meanings: `A.6.A`; recover the supported claim or question, or the fact that would distinguish the alternatives, then apply its subject rule;
- a declared prompt species, stable open question, scope, and provenance, with the articulation and closure conditions for rival answers to remain live: `B.5.2.0`;
- a request, an inferred need, a proposal or a clause whose force matters to the choice: use E.10:0.2b.1 to recover the claim, A.6.B for its force and A.2.8 for an individual commitment;
- or an alignment question involving Method, WorkPlan, or Work: `A.15`; use `A.3.1`, `A.15.2`, or `A.15.1` when only the Method, WorkPlan, or dated Work is in question.

`ActionInvitationRoute` lets the recipient pursue the action question. If the wording is still ambiguous and §15.4 applies, use A.6.A to recover the supported claim or question. An intervention needs its own grounds and authority. The route alone establishes neither those grounds nor an invitation occurrence. Leave a proposed use open if its entry conditions are unresolved.

### B.4.1:20 - Route Evidence and Discrimination Package

#### B.4.1:20.1 - Evidence-per-route rule
Each live route should cite the cue and other grounds supporting it. Where a needed fact is unknown, explain what warrants keeping the route open and what would justify taking it.

#### B.4.1:20.2 - Discriminator publication
Name the missing fact and the question it would resolve. For a recurring choice, carry the proposed response through to what the next recipient can observe before deciding. Among all situations with that evidence, which continuations work in each? One feasible, authorized response that meets the need in all those situations can settle the action question. If there is none, even agreement on a response for each pair may leave the recipient unable to choose. [Work back to a source of the missing distinction](21-b-4---coordinate-repeated-adaptation.md#b444---connect-neighbouring-cycles-without-collapsing-them) or find who could act earlier. A signal that a limit is about to be reached may suffice where reconstructing the elapsed time would require several readings (§13.2).

#### B.4.1:20.3 - Multi-route state is not yet a lineage fork
One routed cue set may keep several candidate routes live without forking lineage. A fork claim requires distinct successor epistemes or project records and the lineage relation under their identity and lineage rules. State the preserved and lost content needed for that claim. Publication availability and any responsibility or authority handoff remain separate claims.

#### B.4.1:20.4 - Projection restraint
A typed downstream projection publication or prompt may be shown as one admissible continuation; the other live routes, their grounds and any unresolved conditions relevant to their use or selection shall remain readable.

#### B.4.1:20.5 - Review test for false single-route certainty
Consider the alternatives permitted by the original question. Would the same cue, in a different covered use, require a different recipient, continuation or reason? If so, preserve the distinction or state which needed fact is missing. For one requested continuation one route suffices if its grounds cover every case still possible. For all admissible continuations, show coverage (§4). For an account of an actual choice or publication, what establishes who chose or what was made available to whom?
### B.4.1:End
