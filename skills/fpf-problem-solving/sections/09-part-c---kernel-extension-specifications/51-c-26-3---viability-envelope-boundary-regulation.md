## C.26.3 - Viability-Envelope Boundary Regulation

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.26.3:1 - Problem frame

Use this pattern when protecting a function across boundaries depends on several conditions holding together under disturbance. Start with what the recipient still needs to be able to do during a disturbance. Follow that work to a step that could fail. Use each failure to identify what state to assess, which effects the proposed method must sustain and what the operator would need to observe or change in time.

**What goes wrong if missed.** The team treats one dashboard value, stability slogan, or local metric as viability, while another envelope variable, intervention cost, boundary condition, or failure mode is already breaking the protected promise or function.

**What this buys.** The practitioner can derive the envelope from the work or promise being protected, locate the basis of its limits, and judge a disturbance or proposed change against all relevant constraints. A supported diagnosis can finish without a remedy; missing limits or effect grounds leave a bounded open question.

Use C.26.3 for the general envelope-regulation claim when several characteristics must remain inside a viable region under a disturbance and a candidate intervention, boundary condition, adaptation cost, or failure mode matters. Continue to use the direct control, quality, SRE, causal, measurement, boundary, and work patterns for the objects and claims they define; C.26.3 governs the resulting envelope claim.

QL is an optional coordination branch. Use `C.26` and its QL vocabulary only when a probe, frame, export, coarsening, order, incompatible representation, or measurement-changing-state issue remains after the ordinary patterns have carried their part and leaves a specific contextual-model obstruction that changes what may be inferred or done. FEP, allostasis, and active inference remain source analogies rather than a second entry condition.

| Working card | Value |
| --- | --- |
| Primary reader | Architect, platform lead, reliability lead, product manager, or operations lead preserving viability under changing conditions. |
| Primary EntityOfConcern | The viability bearer: either one System with its A.1 identity, one A.22 `U.Structure` identified by its four discriminators, or another subject identified under its direct identity rule. The primary result is a `C.2.1` episteme about that bearer, not a plan or the writing card. |
| Admissible move | Identify the bearer and protected result. Trace possible failures to the quantities involved and check the limits set by the work, the promises made and the available support. Compare observed or expected effects, including costs and changed conditions. |
| Outside work | One-metric quality tuning, generic control theory, biological proof, full FEP doctrine, and ordinary feedback without an envelope/boundary claim. |
| What changes in practice | The team stops treating one dashboard value as viability and checks the conditions together. Where needed, it designs a way to keep them satisfied. |

Plain glosses:
- `viability bearer`: a local lens position, not a kind or relation.
  - If the bearer is a System, cite that System's A.1 identity.
  - If it is a selected organization of systems, system-role kinds, and assignment occurrences, identify one A.22 `U.Structure` from independently identified constituents, selected obtaining relation occurrences, constraints as applied, and one named selection-use frame. Kind declarations or assignment occurrences listed together do not identify a Structure.
  - A population or market slice instead needs a declared domain and effective reference scheme, membership or scope, and identity basis.

  For any other subject, use its own identity rule. Stop if you cannot identify one object.
- `protected promise / function`: the separately governed `U.PromiseContent`, stakeholder-value claim, function claim, operating-regime claim, commitment payload, or delivery promise whose continued satisfaction or realization the regulation decision is meant to protect. It is not a slot or part of the object in the local viability-bearer position.
- `service` or market wording: the wording does not itself identify the viability bearer. Apply the A.1 System branch, the four-discriminator A.22 Structure branch above, the population/market-slice branch or the direct rule for another subject, as applicable. Keep claims about promise content, access points, assignments, commitments, Work occurrences, evidence, and direct relations separate. If no branch identifies one object, stop; do not turn the phrase or a list of role kinds and assignments into a bearer kind, situation kind, or bundle.
- `viability envelope`: the region of declared characteristic values within which the object remains inside the viability bounds stated for the current protected claim or use.
- `envelope variable`: one characteristic that must stay within bounds, such as latency, reliability, support load, compliance exposure, safety margin, energy, or operator attention.
- `actuator` / `candidate intervention`: *actuator* is a control-theory or source label, not an FPF kind and not a synonym for Work. Use *candidate intervention* only as a local prompt until its proposal-side object is recovered:
  - a Method;
  - a `U.MethodDescription` or policy episteme;
  - a proposed setting change;
  - a `U.WorkPlan`;
  - an access or permission claim;
  - a Bridge proposal or description.

  Separately identify any dated `U.Work`, independently grounded `U.Transformation`, obtaining relation occurrence, or resulting state claimed to exist. Keep these objects distinct.
- `allostasis`: preserving function through separately governed changes to settings, environment relations, boundary conditions, or operating regime when circumstances change.

### C.26.3:2 - Problem

Teams often collapse viability into one dashboard value or fixed target. They optimize latency and increase operator load. They improve availability and increase compliance exposure. They preserve one metric while exhausting the team, hiding risk, or making recovery slower.

A second failure is passive sensing. A metric, probe, dashboard, alert, or health check is treated as a neutral window into viability, even when its use or publication changes behavior through separately grounded Work, interaction, or governance, or hides unmeasured dimensions.

A third failure is static stability. Teams say "keep the system stable" as if stability always means holding one internal variable fixed. In architecture work, preserving viability may require a candidate intervention.

Recover whether the proposal concerns a Method or description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description. Separately identify any dated Work, actual change, obtaining relation occurrence, or resulting state claimed to exist; words such as caching, staffing, routing, protocol, and measurement design do not choose among them.

### C.26.3:3 - Forces

| Force | Tension |
| --- | --- |
| Bundle vs scalar | Viability usually concerns a bundle, but dashboards often expose one or two proxies. |
| Stability vs change | The system may preserve function by changing internal settings, external environment, boundary conditions, or operating regime. |
| Sensing vs intervention | A measurement value is not a change or Work. Its use may report, probe, or participate in a separately grounded behavior-changing Work, interaction, or governance claim. |
| General envelope regulation vs optional QL coordination | Use C.26.3 for the envelope-regulation claim and `C.25`, `A.3.3` (`U.Dynamics`), `A.6`, `A.15`, and `C.16` for its constituent claims and objects. Add `C.26` / QL only under the residual-obstruction condition in §1. |
| Light use vs dynamics detail | Rate, inertia, damping, latency, and effort of the recovered intervention object or resulting change matter only when load-bearing. |

### C.26.3:4 - Solution

Use C.26.3 to assess or regulate a multi-characteristic viability envelope under disturbance. Use `C.25`, `A.3.3` (`U.Dynamics`), measurement, boundary, causal, and work patterns to state the qualities, changes, observations, relations, and Work on which the envelope claim relies. Add `C.26` / QL only under the residual-obstruction condition in §1. If no such obstruction remains, omit the QL fields and checks and retain an otherwise useful envelope-regulation result.

*What must remain possible, for whom and under which disturbance? → Which combination of conditions protects it? → What can I still observe or change? → Who can tell when to change course? → What must we have in reserve to find out and still act? → While I do that, which other condition could fail? → How will I know the protected result was maintained?*

Identify the viability bearer (§1) and protected promise or function. Derive the envelope variables and bounds together with their subjects (§4.5). Recover any service and access claims separately. Locate the disturbance, the sensors and the effects of probing. Name the failure condition. For a proposed intervention, identify its direct object, any change in access, ownership, interface, promise or environment, the trade-off and the cost of adaptation (§§4.6–4.7). A short account can suffice. Use C.26 only for a further contextual-model obstruction.

#### C.26.3:4.1 - Homeostasis and allostasis reading

**Which condition are we keeping stable?** Name the function and the disturbances it must survive. Which bounds must continue to hold? Within them, which settings, relations or ways of operating can we change? For a homeostatic reading, follow the regulation of a variable or bundle within its viable range. For an allostatic reading, follow how a change of regime or conditions keeps the function possible. The same arrangement can invite both questions. Acting in anticipation is compatible with either.

If the new regime is temporary, what will let us leave it? Work back from the condition in which normal work can resume. Preserve the means of getting there while the temporary regime is in use. If a different lasting regime is acceptable, establish which function and bounds it preserves and who can accept the change (§§4.8, 5.2).

#### C.26.3:4.2 - Finish conditions

State what is known about each required bound. One established violation can settle failure while another limit is unknown. Identify any further work that depends on the missing limit.

| Result | Meaning |
| --- | --- |
| Envelope claim | State the bearer, protected result, variables and justified bounds, disturbance, observations and failure condition. Include sensors/probes and boundary conditions where they affect the conclusion; a proposed regulation also needs its candidate change, trade-off and adaptation cost. Ordinary prose may carry these claims. |
| Candidate-intervention recovery or redesign | Recover the direct object first. Revise only the current proposal—its Method or description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description—and identify any dated Work, actual change, obtaining relation occurrence, and resulting state separately. A fixed F.9 Bridge is not an intervention object: after an endpoint sense or profile changes, test another F.9 candidate and identify it only if the predicate obtains. |
| Measurement/probe redesign | Redesign a dashboard, alert, health check, readiness score, or review process because it distorts the envelope it reports. |
| Neighbor coordination without QL | Keep the C.26.3 envelope-regulation claim and use `C.25`, `C.16`, `A.6`, `A.15`, `A.3.3` (`U.Dynamics`), `C.18`, `C.19`, or `A.19` for the neighboring objects and claims. Omit `C.26` / QL when no contextual-model obstruction remains. |
| No envelope claim | Drop the viability-envelope wording when the bearer and its identity basis, protected promise/function, bounds needed for even a limited conclusion (§4.2), disturbance, or failure mode cannot be stated. A proposed regulation also needs at least one candidate intervention recovered under its direct pattern and its adaptation cost. An envelope diagnosis with no intervention yet may retain only the supported diagnostic claim. |

#### C.26.3:4.3 - Metric-induced distortion

Name sensors, probes, dashboards, alerts, metrics, disturbances, and candidate interventions in the envelope claim when they matter. They participate only in world-side relations defined by their direct patterns; C.26.3 does not infer a generic viability relation from their appearance in the same card. A probe or dashboard may still affect behavior, but that effect needs its own grounded claim.

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Metric-as-envelope | A proxy is treated as the whole envelope. | Recover the viability bearer and the pattern used to identify it, protected promise, full envelope, unmeasured dimensions, and admissible use. |
| Goodharted viability | Actors optimize measured slots while damaging unmeasured survivor relations or future adaptability. | Use `C.26.1` if a possible effect of probing matters to the interpretation; identify who can change the work in response to the incentive. Compare what they would do with and without it, including any change to the rule a service follows. Check the effects on each required condition missing from the score, including work displaced or omitted. Seek an independent source if the change could hide those cases. |
| Intervention overfit | A proposed or enacted move preserves one parameter while pushing another cost, latency, boundary relation, or promise outside bounds. | Add the trade-off condition, authority, latency, adaptation cost, and failure mode; recover any Method, description, plan, Work, change, setting, or relation under its subject pattern. |

#### C.26.3:4.4 - Conditional dynamics detail

Start with the condition to protect and when it must hold (§4.5). Trace the disturbance and the response. How soon can the response take effect, at what effort and with what strength? Could the same final state be reached with and without an earlier breach? Where losses accumulate, count them through the wait, the change and its aftermath under the same rule and over the same period as the limit (§4.5.1). If the course of the change matters, answer the questions below that bear on the claim:

- what rate or acceleration matters;
- what slows or speeds the change;
- whether the rate of change itself is changing, rebounding, overshooting, or damping out;
- which inertia is useful and which is harmful;
- which recovered intervention object is proposed, what Work, relation, or setting change can lawfully realize it, and which independently grounded actual change affects the envelope fast enough;
- which evidence shows the dynamic state.

If those variables are not load-bearing, the short recognition note or the full envelope-regulation record is enough.

#### C.26.3:4.5 - Claim identity and operational sequence

Identify an envelope account under `C.2.1` when its claim-bearing identity is used: its EntityOfConcern is the viability bearer, its claim content states the envelope, and its effective ReferenceScheme determines how that content is read. A record is one possible presentation.

Keep the object of a proposal clear. A setting or policy proposal may be part of that account's claims; mentioning it does not require another episteme. A separately identified proposal, `U.WorkPlan`, Method, description or relation retains the identity supplied by its direct pattern. In particular, a modal F.9 proposal designates possible endpoints and a profile; it does not establish an obtaining Bridge.

Start with the function to protect. Trace how the disturbance could prevent its use and which conditions must therefore hold together. A favourable reading on one measure can leave another failure undetected (§4.2).

Envelope-regulation sequence:

1. Starting from the work or result to be protected, follow a possible failure to the participants and connections that can affect it. Identify which object the viability claim concerns.
   - For a System, cite its A.1 identity.
   - For selected organization, cite one A.22 `U.Structure` through independently identified constituents, selected obtaining relation occurrences, constraints as applied, and one named selection-use frame; a role-kind/assignment list is insufficient.
   - For a population or market slice, state its declared domain and effective reference scheme, membership or scope, and identity basis.

   For another subject apply its own identity rule. Then name the separately defined promise or function being preserved. If no branch identifies the bearer, stop.
2. Trace what the recipient needs to do through the operating procedure or the work itself. A promise can identify a result to protect. A current failure can reveal whose work depends on it even if nobody asked for a change. Follow what must remain possible: successful outputs, necessary inputs, supporting work, resources and timing. For each relevant way it can fail, identify the quantity or condition that distinguishes continued operation from that failure. Keep the subject of each constraint explicit; support-team load is not automatically a characteristic of the service System.
3. Obtain each bound from its governing basis. If someone asked for a particular value, check what it would enable and whether the parties agreed to it. For a limit imposed by the work itself, compare the range the next operation can handle with the values it could receive. Use any applicable commitment, safety or operating limit, or established resource constraint. Where the constraint is capacity, relate the demand in the stated window to the people, equipment, time or other provision actually available under that same workload and service condition.

   A historical average describes performance; it does not set acceptable performance. If a limit has yet to be set, vary the quantity and show which work would fail or what a tighter limit would cost. Take that comparison to whoever can set the limit or make the trade-off. Until then, a proposed threshold remains a scenario assumption: return the effects or feasible range and identify the unresolved acceptability question.
4. Identify the disturbance or regime change and the observations needed to locate the current state against those bounds. Use existing observations where adequate. Recover what each sensor or probe measures, including timing, coverage and a supported behavior-changing effect; use `C.26.1` for a material unresolved interpretation. Match the observation to the time covered by each bound. A total over a longer period can conceal a breach within it. Where the limit applies to every interval in the claim, one verified breach in any of them refutes the claim. To confirm compliance throughout, cover all the intervals by observations or by a justified bound on the unobserved ones.
5. If regulation is needed, follow the threatened or failed operation back to what supplies its inputs, capacity and permission. Look for settings or arrangements that the procedure or design leaves open, or ask the responsible participant which changes they could make. If the means are still missing, work back from the required effect and forward from the means available (C.39.INV §§4.1–4.3). Where the disturbance comes from outside, trace it across the system boundary. What arrives, what gets through, and how does the system respond? Work back from the range the protected function can tolerate. Could someone change what the environment supplies, limit what crosses the boundary or change the response inside? Compare the combinations. A narrow range for the internal setting can make an external change decisive. Who could make it in time and what else relies on that exchange? Consider changes to the mechanism, resource, operating rule or boundary condition for disturbances of either internal or external origin. Reuse a suitable domain Method. When the dependency is unresolved, `C.28.CM` develops the causal account; `C.28.MR` derives consequences of a specified mechanism change, and `C.29` contributes when formulation or transfer needs mathematical work. Recover the proposal's object and distinguish it from any performed Work, actual transformation or obtaining relation. An F.9 endpoint/profile change requires testing the resulting Bridge candidate; Work does not revise a fixed Bridge occurrence.
6. Follow the proposed change to every affected constraint, including displaced work, transition time and adaptation cost. First derive what the constraints imply. For remaining effects use an appropriate model, case evidence or other justified grounds. State the conditions and uncertainty of a prediction. Claims of actual change and outcome require evidence of those events. To claim restoration, show that the changed value falls within its bounds and that all other bounds hold with it. Show those who can still revise the proposal where it threatens the protected work ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). Where protection depends on several participants, [design a division of decisions](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) from what each can learn in time (§4.5.1). [Establish readiness for the joint response](50-c-26-2---enacted-distributed-state-evidence.md#c26247---operational-evidence-sequence) on evidence about the actual participants.
7. Return the supported diagnosis or conditional proposal. A known violation can rule out restoration of the envelope even while another effect remains unknown. A positive viability claim needs all its required conditions supported; an unresolved limit or effect may instead warrant a restricted action, further inquiry or no change. Carry out required checks. Weigh what further optional inquiry could add to the finding, decision or its grounds against its full cost (C.11.DUA §4.2).
8. Add rate, inertia, damping, latency, resistance, acceleration or a reprobe condition only when it changes that result.

Ordinary output: explain the viability bearer, variables and bounds, disturbance, observations and failure condition. When regulation is proposed, add the identified proposal, trade-off and adaptation cost. A record is useful when its layout helps recover those distinctions; ordinary prose can preserve them.

For a diagnosis, return the supported state and any limit on that conclusion. To design a way to regulate the service, work back from a threatened condition to a change within the responsible performer's reach. Establish which observations can arrive before action is needed. For a guarantee, determine whether an available response protects the result across the situations still indistinguishable at that time. If they require different responses, find a timely distinguishing observation or another way to protect the result. For a risk or frequency target, assess the response under the conditions and tolerance that target specifies. A qualified existing operating method may already supply the answer. For an operating assignment, use the resulting method in the work, observe the protected result and respond to departures while the obligation lasts. The proposal, its actual performance and the service obtained each have their own grounds.

##### C.26.3:4.5.1 - Can we afford to find out?

**What would still work without another reading?** Start from all the conditions the service has to meet, through the observation, the response and what follows. Include the cases that never reach a second check (C.26.1 §4.4.1). Fix one attainable preparation (C.24 §4.1, A.3.1.QM §4.1.1). Which observations, reports and actions does it leave open? Look for a response that protects the whole service on what the performer can already tell.

For one decision on a finite table, group the situations the performer cannot tell apart by decision time. Include silence if possible. In each group discard any response that would breach another condition anywhere in it. With one limiting resource and the same reserve left throughout, find the greatest requirement of each surviving response in that group. Keep a response with the least such requirement. Once the entries are known one scan suffices. The largest of these group minima is necessary, since one group requires it, and sufficient, since whichever report arrives we can follow its instruction. This assumes the requirements are attainable, surplus can remain unused and all the instructions can be prepared together and used in time. Subtract the full cost committed before the report from the reserve in every case. Count recognition and execution in each case. If the instructions compete for preparation, compare feasible preparations separately (C.26.3.OR §4.1). If any group has no surviving response, this arrangement fails.

If the remainder varies, include whatever the performer knows of it when grouping. Before eliminating any alternative on cost, compare each response with the actual remainder in each situation. For an addition that remains available one for one throughout and changes nothing else, [apply the same calculation to the shortfalls](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or42---what-can-we-still-do-on-this-report). Include earlier needs. With several limits keep each plan’s requirements together. Only a plan meeting them all will do.

**Which cases must we distinguish?** For a group whose least demanding feasible common response needs R units under the fixed preparation, at most B − R of a shared reserve B can be tied up in checks throughout that response. This applies even to checks made for other groups. Above that expense some members must be distinguished. When no response protects them together even with the entire reserve, a split is necessary even at zero expense. An individual case we cannot serve defeats that preparation. For fixed possibilities and definite readings independent of the other checks, [select the checks and recompute the groups](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or43---which-checks-must-we-make). A cheaper set may [free enough capacity to use a common response](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or51---could-we-just-use-the-spare-channels). If announcing or making a check changes what anyone can observe or do, start at that change ([C.26.1 §4.4](49-c-26-1---probe-coupled-boundary-interaction.md#c26144---boundary-interaction-under-concern-and-operational-sequence)). [Derive the new possibilities](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) and [compare the continuations](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or47---what-if-the-next-observation-depends-on-what-we-do).

**Can we wait for the next reading?** To keep the function going, find when a change of operating mode could still take effect without a break. Include the cost of watching and the time to bring the new mode into use. For one prepared switch, [find the starts the operator can recognise and use](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence). An opportunity in each possible course can be useless if no one can tell when to take it. Could a [different warning](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4442---work-out-what-a-cue-needs-to-tell-you) recover a start? Would the resources left after arranging it still cover the switch? When reviewing an incident, distinguish [readiness at the same time](50-c-26-2---enacted-distributed-state-evidence.md#c26247---operational-evidence-sequence) from evidence that the participants actually used the opportunity.

**Work back from the last tolerable loss.** Use the actual counting rule and period of each commitment. For a limit on the fraction of failures, determine the allowed count from the eligible volume. Count failures already incurred. For each possible continuation count further failures while waiting and preparing, during the switch and afterwards, including any return. Count each failure once. Compare with the allowance for that same continuation. If volume varies, use its own denominator and the rule for periods with no eligible events. For a moving window account for events leaving as well as entering it. A longer window with known traffic tells us how much of its allowance has gone. A shorter one can reveal whether rapid loss continues. A recent rate alone gives no bound on what comes next.

If a delay would leave too little room, what could start earlier? Separate preparing to switch from committing to the new regime. Find which starts of the steps will work together. Use one preparation wherever the cases still look alike at that decision. [Check concurrent demands](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or41---what-draws-on-the-same-reserve) on the same performers, equipment and other shared resources. Each later decision, including the return, needs a [continuation on the evidence then available](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or47---what-if-the-next-observation-depends-on-what-we-do). The latest starts taken from different plans might not be compatible. Include the time to recognise the need, obtain authority and bring the change into effect. A bound on further loss can justify a start. To rule out a later start altogether, show for each permitted plan starting that late an allowed course on which it would fail. If waiting can improve the options, test later opportunities too (§5.2).

**When is it worth waiting?** If one operator can choose when to switch, what could they still do on the evidence available at each possible start? Include the cost of waiting, keeping the service going and returning from the temporary regime. Continuing unchanged may suffice. For one decision with full memory, fixed means of observation and finite alternatives, [find the least reserve and the first affordable opportunity](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or44---how-long-can-we-wait-and-still-afford-the-response). How much can the warning itself cost while leaving that reserve? Compare whole preparations, including [which sources to use](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or441---which-sources-could-give-us-a-usable-occasion) and what we could do without a new observation.

**Who must know?** Pooling reports for free gives a lower bound when a single chooser could imitate the team. [Link the choices](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) wherever each participant has the same evidence. If the available joint responses cannot respect all the links, [find a conflict that tells us whom a check could help](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or45---who-needs-to-learn-the-difference). [Counting messages](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca441---can-the-team-still-do-every-job-it-could-guarantee-before) leaves open who can afford to call. When the observer also acts, [choose the message and the local action together](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or46---can-the-observer-afford-to-call-and-act). Check that the sender and each recipient can still act on their own timely information for every permitted outcome of delivery, [including a missed call](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or54---which-fault-should-trigger-a-call).

An existing operating rule can give a sufficient reserve without a search for the least one. A single admissible case exceeding a hard limit can rule out that response. If a search stops short, say which guarantee is still open (C.16.IR §4.3).

#### C.26.3:4.6 - Viability envelope record

When a record is useful, it can present the envelope claim and its grounds. Retain only the fields consumed by that claim or receiving action, while keeping its subject and any needed episteme identity recoverable.

```text
object in the local viability-bearer position and pattern used to identify it: ...
protected promise or function: ...
envelope variables: ...
viable region: ...
disturbance: ...
sensors or probes: ...
candidate intervention and recovered direct object: ...
authority and latency for the applicable Work, setting change, or relation: ...
boundary condition: ...
trade-off condition: ...
adaptation cost: ...
failure mode: ...
re-probe or destabilization condition: ...
```

Changing the ClaimGraph content changes the claim and therefore identifies another episteme under `C.2.1`. A new layout, publication occurrence, form, or carrier can leave the episteme unchanged. New evidence can change the support for the claim without changing that claim; if the asserted ClaimGraph changes, the result is another episteme.

Well-formedness constraints:

- the local viability-bearer position points to one object and introduces no kind or relation: a System has its A.1 identity; an A.22 `U.Structure` has independently identified constituents, selected obtaining relation occurrences, constraints as applied, and one named selection-use frame; a population or market slice has its declared domain and effective reference scheme, membership or scope, and identity basis; a list of system-role kinds and assignments satisfies none of these branches;
- service or access wording names each current object and relation separately—the viability bearer, promise content, system, system-role assignment, commitment, Work occurrence, evidence, or another direct relation—through the pattern that defines that object or relation; the wording creates neither a root bearer nor a bundle;
- this pattern's multi-characteristic branch keeps every dimension needed by the protected result; if one characteristic already answers the question, use the adequate single-characteristic account;
- at least one candidate intervention is named when the text proposes regulation rather than only diagnosis, and its proposal-side Method, description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description is recovered under the subject pattern; any dated Work, actual transformation, obtaining relation occurrence, or resulting state is identified separately;
- authority and latency are stated only for an object to which they apply; keep descriptions, Methods, plans, setting labels, Bridge descriptions, and resulting states distinct from actors and Work;
- when regulation or adaptation is proposed, its adaptation cost is named, because allostasis hides cost when phrased as "stability through change";
- the failure mode is named to show what would count as loss of viability.

#### C.26.3:4.7 - Sensor, probe, candidate-intervention, and metric split

Do not let one dashboard value stand for the whole envelope.

| Item | Viability-facing question |
| --- | --- |
| Envelope variable | Which quality, resource, promise, risk, or operating dimension is inside/outside viable range? |
| Sensor / observation source | Which instrument, observation procedure, trace or report supplies a reading, and what quantity or condition does that output represent? |
| Probe | Which deliberate query, measurement, review or experiment supplies information, and does its interaction with the subject affect the needed interpretation? |
| Candidate intervention | What change is proposed? Recover whether cache, throttle, routing, staffing, protocol, escalation, access, bridge, or context-split wording denotes a Method or description, setting proposal, plan, access or permission claim, or Bridge proposal or description. Separately identify any dated Work, actual transformation or other change, obtaining relation occurrence, or resulting state claimed to exist. |
| Boundary condition | Which access, ownership, context, interface, promise, environment, or information constraint shapes the envelope? |
| Adaptation cost | Which latency, risk, support load, or compliance exposure is incurred, and which effort, attention, energy, trust, or future flexibility is spent, reduced, or put at risk? |

A metric value or dashboard carrier is neither Work nor an actual change. Its use, publication, or a surrounding governance routine may participate in a separately grounded behavior-changing claim. When Work is asserted, recover each actual performer's A.13 core and independently admit the dated occurrence under A.15.1. If the claim must also identify the assignment under which the Work was performed, name that assignment and check the relation separately through F.6. Name any changed setting, actual transformation, access or permission relation, or boundary relation separately. Repairing one envelope variable may still damage another.

#### C.26.3:4.8 - Homeostasis, allostasis, and architecture work

Homeostatic wording is useful when the claim concerns keeping a variable or bundle inside a stable range. Allostatic wording is useful when preserving the named function requires one or more separately governed setting, boundary, environment, access, staffing, routing, protocol, cache-policy, or operating-regime changes. The wording does not decide whether each item is a Method, description, plan, Work, transformation, relation, or resulting state.

Use the minimal reading that carries the case:

| Reading | Use when | Practical output |
| --- | --- | --- |
| Scalar quality repair | One characteristic or Q-bundle dimension is enough. | Use `C.16` for the Characteristic/measurement claim, `C.25` for an engineering-quality bundle when needed, and evidence patterns for the reliance. |
| Homeostatic envelope | The target is to keep a bundle inside a stable range under disturbance. | State the variables, range, disturbance, relevant observations and failure mode. For any proposed intervention identify its direct object and cost. |
| Allostatic envelope | Function is preserved through one or more separately governed changes. | For a proposal state its Method or description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description; separately state any dated Work, actual transformation or other change, obtaining relation occurrence, resulting state, and moved cost. |
| Probe-coupled viability | The measurement, dashboard, review, or readiness check may change the conditions it reports in a way that matters to the assessment. | Coordinate with `C.26.1`. |
| Enacted viability state | The envelope assessment depends on how parts of a collective actually worked together. | Use `C.26.2` to establish what the observed activities and their connections warrant. |

**Can we get back in time?** Identify the last service event that may rely on the temporary arrangement. What has to be ready before its protection ends? Follow the return through the first event that must use the successor. Check which resources and permissions both arrangements will need during the handover. What would tell us it is safe to withdraw the temporary protection? If that evidence might arrive late, secure a longer overlap, provide another way to cover the interval or rule out this transition. Recheck the limits for work already accepted and for obligations that run beyond the disturbance (§5.2).

#### C.26.3:4.9 - Check what the remedy could put at risk

**Does the proposed remedy protect the whole function?** Follow what each changed operation supplies to the work that uses it. Trace what would change elsewhere, including in work competing for the same resources. Check each affected limit (§4.5). Across the operating situations and disturbances the function must withstand, try to find a case where one measure improves while another goes outside its bounds. Trace what the participants could observe before they lose the chance to change course. To conclude that the other bounds hold, show what keeps them intact across the stated conditions. Identify any effect still unknown. If the work concerns only one variable, an assignment, a correspondence of meanings or the evidence for a claim, use its own method. Return here when those findings bear together on preserving the function. Compare the [cases in §5.1](51-c-26-3---viability-envelope-boundary-regulation.md#c26351---what-else-would-we-have-to-protect).

#### C.26.3:4.10 - Source-to-pattern translation

Allostasis, active inference, FEP, Markov blankets, and computational-boundary sources are useful here only after translation into FPF architecture terms:

| Source-side term | FPF-facing translation |
| --- | --- |
| Homeostasis | Keep one parameter or bundle inside viable bounds. |
| Allostasis | Preserve function through one or more separately governed changes to settings, environment, boundary condition, or operating regime; the source term does not determine Method, description, plan, Work, transformation, relation, or resulting state. |
| Active inference / perception as action | Measurement, sensor placement, and action have cost and can change later state estimates. |
| Markov blanket or computational boundary | Statistical or probabilistic boundary-lens cue only after recovery. Accepted local Markov dynamics stay with `A.3.3`; lens use stays with `C.29`. Use C.26 when quantum-like, probe, frame, or measure-model-act wording exposes the required contextual-model obstruction; use C.26.3 when the envelope-regulation question in §1 remains. Physical boundary, interface module, component, functional element, boundary description or publication, and agency threshold require their subject patterns; Markov wording does not admit them by itself. |
| Criticality / metastability | Stability may be regime-bounded and fluctuation-bearing, not one final fixed point. |
| Expected free energy / precision control | Information gathering, action, and confidence have cost; use only when those costs change the architecture decision. |

Where would changing our position or means of access change what we could learn? Trace how to get there, what we would disturb and whether we could still act. For a conditional independence claim, identify the variables and conditioning set. What observations of the work would supply each value? Compare the conditional law of the outcome given the stated information with its law given that information and the additional observation. For conditional independence these laws must agree except on a set of conditioning values of probability zero. With continuous readings, a single value can have probability zero even when the set of values where the laws differ has positive probability. In finite tables compare the outcome distributions for each fixed value of the given information across the additional readings possible there. Use only combinations of positive probability. A reading determined by the given information leaves the conditional law unchanged. With samples check selection and uncertainty. A finding about readings carries over to the quantities of interest only with grounds for that correspondence. A claim about changing the controls needs grounds for that intervention. To infer a practical limit on action, establish which outcomes the participants can actually affect over the required time and distance. Reopen the choice if either the observations or this reach changes.

### C.26.3:5 - Archetypal Grounding

In this constructed case, a platform team must preserve checkout service during a traffic spike. Customers need to know in time if a payment has failed. The team traces a proposed increase in cache duration: serving more requests from cache may reduce delay, while retaining old status longer can mislead customers and increase support contacts.

`CheckoutSystem-1` is independently recognized under A.1 as the deployed System. `CheckoutPromiseContent-1` states the checkout outcome and reliability on which customers may rely. Suppose the team assesses the service against two stipulated limits. The highest five-minute p95 for latency in the incident hour must be at most 250 ms and at most 1% of statuses in that hour may be stale. Four specialists can each handle up to five comparable contacts during the hour, so total handling cannot exceed 20. Suppose all four can each handle five in that same hour with the equipment, access and time reserved for them. This makes 20 jointly attainable and establishes the support bound used below. A shared resource could lower the attainable capacity while leaving the upper bound valid.

Compare two matched one-hour windows under the stipulated spike condition, before and after the cache-setting change:

| Constraint and subject | Required bound | Before cache-setting change | After cache-setting change |
| --- | --- | ---: | ---: |
| CheckoutSystem-1 request latency, highest five-minute p95 within each hour | <=250 ms | 350 ms | 180 ms |
| CheckoutSystem-1 stale payment-failure statuses over the incident hour | <=1% | 0.2% | 3% |
| Incident support demand: customer contacts requiring handling during that hour | <=20 | 10 | 45 |

In this constructed case the highest five-minute p95 falls from 350 to 180 ms. In the second hour the status and support bounds are both exceeded. The service and its support therefore fall outside the joint bounds for that hour. The hourly stale count together with the eligible volume settles a limit on the hour as a whole. A single five-minute p95 above 250 ms establishes a breach of the latency limit. To confirm compliance with that limit, cover every required interval by readings or justified bounds. A fast final interval cannot undo a breach in an earlier one (§4.5).

The decision combines properties of CheckoutSystem-1 with demand on the incident-support team. The support figure counts contacts requiring handling; a count of completed handling would concern actual support Work. Operator attention, if added, would concern the people handling those contacts. Fulfillment of CheckoutPromiseContent-1 still needs its own evaluation.

Suppose the acceptable stale-status bound is missing. Demand of 45 already exceeds even the upper bound of 20 contacts the specialists could handle. That is enough to rule out serving all demand that hour, even if their exact attainable capacity is unknown. Keep the observed stale-status rate of 3% and recover the applicable limit and its grounds (§4.5) when deciding whether that rate also fails or which remedy to pursue.

Before using the dashboard as a passive observation, check whether the query or publication could have affected demand or the reported service (C.26.1 §4.4). An unresolved effect limits the conclusions that depend on it.

For this hour the team can report that service fell outside the required bounds. To decide whether changing the cache setting caused the difference or would restore service in another spike, examine how the setting affected reads and updates and what else differed between the two hours. That account can guide comparison of a shorter cache duration and a bypass for payment-failure updates, including their effects on upstream work and latency.

Recover the proposal's object, adaptation cost, applicable authority and realization latency before choosing it; a planned enactment belongs in a WorkPlan. Missing intervention evidence leaves the diagnosis useful.

If support can instead handle 50 comparable contacts per hour under the same conditions, the same demand of 45 fits that capacity. The 3% stale-status rate still exceeds the stipulated 1% limit.

Suppose the team is also asked to operate checkout through the next spike. An alert calculated at the end of the incident hour comes too late to prevent stale replies in that hour. Work back from those replies to the reads that can return an old payment status. The team can consider bypassing the cache for those reads while keeping it for other requests. To use this rule, establish that these reads can be recognized before the response and that the source reached by the bypass is current often enough to meet the 1% stale-status limit for the service. Check that latency and support demand also meet their bounds over the load conditions the service promises to cover. Once those conditions are established, the authorized operator can enable the rule in time, check the three bounds in use and respond when conditions change. A claim about the service actually delivered during the spike relies on observations or bounds covering that period.

#### C.26.3:5.1 - What else would we have to protect?

Return to §4.9. Follow the change from the improved measure into the other work it might disturb.

| Case | Supported C.26.3 reading | Near miss / reroute |
| --- | --- | --- |
| Checkout cache under spike | After the setting change, latency meets its limit while stale status and support demand exceed theirs. | If only cache latency is at issue, use ordinary performance and quality-bundle patterns. |
| Smart-building energy control | Under the specified weather and occupancy, check the energy and comfort limits together with the rules governing what the operator may learn and disclose (§4.5). | If the question concerns only measuring temperature, use ordinary control/measurement language and state any actual setting change separately. One setting can affect several bounds. |
| Incident staffing | A proposed staffing intervention may preserve recovery time while increasing coordination overhead and error risk; recover whether the proposal concerns a Method or description, staffing or assignment-setting proposal, or WorkPlan. Separately identify any dated staffing Work, changed assignment relation, other actual change, or resulting state claimed to exist. | If staffing is merely a work-allocation issue, use `A.15` and planning patterns. |
| Compliance exposure | A fast remediation path lowers outage time but increases evidence gaps and audit risk. | If audit evidence is primary, use `A.10` for evidence reliance and `B.3` only for a named assurance claim; keep C.26.3 only for envelope trade-off. |
| Service boundary split | Splitting a service may reduce deployment coupling while changing endpoint senses and increasing operational support-transfer cost. | If only cross-local semantic correspondence is at issue, resolve the senses and test the resulting F.9 candidate; if the split changes the viability envelope, use C.26.3. |
| Body-temperature analogy | Function may be preserved by clothing, room air, activity, or exposure, not only internal heat production. | Use only as explanatory analogy; do not make biology the proof for software. |

In the building example, two high loads can look alike at the community desk. One building is full and the other is losing conditioned air. If a proposed reduction would violate the comfort limits set for the occupants of the full building, the load reading alone cannot justify it. Can the local operator check occupancy in time and report whether the proposed reduction is feasible? Check what even that reply would reveal under the agreed privacy terms. A permitted answer may let the community choose another building without receiving the occupancy figures. If no allowed reply would arrive in time, test a common response on the possibilities still open (§4.5.1).

#### C.26.3:5.2 - When must the team prepare, switch and return?

Consider a later spike with the same checkout and support limits. There will be exactly 10,000 eligible statuses in the incident hour. The limit permits 100 stale replies. At the warning 90 have already gone out. The last minute accounts for two of those 90. A quiet minute now would still leave only ten. Conversely, that recent rate could rise. The team needs grounds for a bound on further loss (§4.5.1).

Suppose decisions are made on minute boundaries. Ten minutes remain in the hour. On the service conditions under consideration at most two stale replies can go out in each further minute before bypass takes effect, and that rate could persist for the next six minutes. The bypass prevents further stale replies while in use. Preparation takes two minutes and switching takes three more. If the team starts now it can cover all five minutes. Waiting one minute before preparing would allow a total of 102. That possibility defeats the guarantee.

**Can the team wait for confirmation?** Suppose the warning could also be a false alarm. Once switching starts on a false alarm, even cancelling it would overload support. Preparing alone is allowed and leaves the other work intact in either case. Until a reliable report arrives, neither the operator nor the team can tell a false alarm from a course with two stale replies per minute. The report arrives two minutes after the warning, in time to decide at that boundary. Start preparing on the warning. On confirmation switch immediately. Otherwise release the provision, provided the normal route meets all three conditions. Check latency and support capacity on the dangerous course too, from the warning through the switch. If the report takes a third minute, the dangerous course can already require the switch while the false alarm still rules it out. Under these choices and bounds we need earlier evidence or a different response. If the check itself occupies the only worker who can prepare, this schedule fails even with the two-minute report. [Check the actual overlap](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or41---what-draws-on-the-same-reserve).

**Can we stand down?** Suppose the bypass has to be released at the end of the hour. Refreshing the cache and checking it before reuse takes two minutes of work and the bypass must stay available until the check passes. If the work can proceed while the bypass runs, a start at minute 58 suffices only if a result available at minute 60 can still be used before release. Start earlier if interpreting or acting on it takes time or an earlier result is required. If the check can fail, provide for continued service on that branch too (§4.8). A command to resume normal operation at minute 60 does not establish readiness. Before approving the plan verify the latency and support limits during the change, during the overlap and once the cache is back in use.



### C.26.3:6 - Bias-Annotation

This pattern emphasizes constraints that a favorable scalar can hide, including damage to another envelope dimension.

It also biases authors toward actionable architecture work. The pattern asks which direct object a boundary, access, protocol, staffing, cache, throttle, bridge, or measurement proposal denotes and how quickly its separately governed effects can matter. For a particular dated Work claim, establish each actual performer's A.13 core and independently admit the dated occurrence under A.15.1. Add F.6 attribution only if the account must also identify the assignment under which that Work was performed. Any actual transformation is grounded separately.

For a quality claim that needs several contributors together, C.25 can suffice. Use C.16 for a measurement question. Stay here when you need to establish or restore viability under disturbance.

### C.26.3:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| CC-C26.3.1 | The viability bearer is one System under A.1, one A.22 `U.Structure` under all four identity discriminators, or another subject under its direct identity rule; the local position introduces no kind, relation, or configuration object. |
| CC-C26.3.2 | The protected promise or function is named. |
| CC-C26.3.3 | The variables distinguish ways the protected work can fail. Each bound has grounds in the work, a governing rule or promise, or the means actually available (§4.5). Observations, proposed targets and justified acceptability criteria remain distinct; an unknown required bound limits the viability conclusion. |
| CC-C26.3.4 | Disturbance class and scenario/window are named. |
| CC-C26.3.5 | Sensors/probes and their possible behavior-changing or dimension-hiding effects are named when measurement carries the envelope claim. |
| CC-C26.3.6 | Each candidate intervention is recovered as a proposal about a Method, description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description; dated Work, actual change, obtaining relation occurrence, and resulting state remain separate. A fixed F.9 Bridge is never the object revised or ended by Work; an endpoint/profile change opens a new candidate that must pass F.9 independently. |
| CC-C26.3.7 | The boundary condition is stated. When regulation is proposed, the trade-off condition and adaptation cost are stated. |
| CC-C26.3.8 | The failure condition is stated; a reprobe or destabilization condition is included when the receiving use depends on it. |
| CC-C26.3.9 | Metrics or dashboards are not treated as the envelope itself. |
| CC-C26.3.10 | The QL cue / formal cue is named if QL wording is retained. |
| CC-C26.3.11 | QL wording appears only when probe, order, export, coarsening, or incompatible frame interaction remains load-bearing and satisfies C.26's contextual-model obstruction condition. |
| CC-C26.3.12 | Rate/inertia/damping/effort and second-order dynamics variables appear only when load-bearing. |
| CC-C26.3.13 | Homeostasis, allostasis, active inference, and Markov-boundary wording are restored into FPF subject patterns before they carry the claim; Markov-blanket wording does not by itself create boundary, interface, component, agency, or viability authority. |
| CC-C26.3.14 | The diagnosis or proposal identifies any unresolved bound or effect that matters to the protected result. An operating method identifies the timely information and actions it needs. A claim that regulation took place or maintained the required service has grounds for that work or outcome. |

### C.26.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| One metric as viability | Availability, latency, or score stands for the whole envelope. | Identify the bearer under its subject pattern. Trace where the protected function or promise could fail despite that reading, derive the other limits and check which hold together (§4.5). |
| Fixed setpoint thinking | Stability means one variable must never move. | Ask whether allostasis preserves function by changing settings, environment, boundary, or regime. |
| Passive sensor assumption | A dashboard is treated as neutral even after it changes behavior. | Use `C.26.1` if a possible effect matters to the finding or the decision; use evidence patterns for its support. |
| Candidate intervention without a recovered object, predicate, or applicable authority | The text recommends a change without recovering its proposal-side Method, description, setting proposal, WorkPlan, access or permission claim, or Bridge proposal or description; fails to identify separately any dated Work, actual transformation, obtaining relation occurrence, or resulting state on which it relies; or claims Work no system can perform in time. | Recover the proposal-side object first; identify every actuality separately under its subject pattern; state authority and latency only for the applicable Work, change, or relation. |
| Biological proof jump | Homeostasis or FEP language is used as proof for software or organizations. | Treat it as modeling discipline and apply existing FPF patterns to claims. |
| Markov-blanket collapse | A statistical separation, physical interface, interface module, functional element, component, boundary description, and agency threshold are all called the Markov blanket. | Split the source phrase through `A.6.RSIR` using the routes below. |

**Markov-blanket routes:**

| Pattern | Claim or use |
| --- | --- |
| `C.29` or `C.26` | Lens use. |
| `A.1` plus the direct relation pattern | Holon delimitation or boundary crossing. |
| `A.6.P`, `A.6.0`, and `A.6.5` | Relation, signature, or slot claims. |
| `A.6.M` | Module-interface claims. |
| `A.6.F` | Functional claims. |
| `A.14`, `C.13`, `B.3.5` | Test component status under A.14. Use C.13 to explain the assembly and B.3.5 when its assurance profile applies. |
| `C.2.1` | Description content. |
| `C.30.AD` | Architecture descriptions. |
| `E.24.PUB` | A publication occurrence or form. |
| `E.17` | Multi-view publication when it is current. |
| `A.13` | Agency criteria. |
| `C.16` | Measurement construction. |
| `A.19` | A `CharacteristicSpace` or reusable `CharacteristicSpacePredicate` over it. |

### C.26.3:9 - Consequences

The envelope account makes trade-offs visible: preserving one characteristic can violate a constraint supplied by another claim. It supports diagnosis and comparison of proposals. To devise a response, trace a threatened operation to what a participant can change (§4.5). Check whether the warning leaves time and means to act while the other limits still hold (§4.5.1). The direct subject patterns continue to govern the proposed objects and any actual changes.

An envelope account requires more detail than an account based on one metric. That detail is warranted when the metric hides another envelope dimension, an intervention cost, a boundary condition, or a failure mode.

### C.26.3:10 - Rationale

Ordinary quality-bundle work does not always show boundary conditions, candidate interventions and their recovered direct objects, disturbances, adaptation cost, and failure modes together. C.26.3 coordinates those elements while preserving ordinary FPF patterns.

When information costs the same resource as action, [selecting observations to separate conflicts](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394342---what-can-i-make-of-an-attempt-that-fell-short) needs one further judgement. A group can lose its common response through the cost of finding out about a different group. The limit in §4.5.1 follows from the requirement to preserve an attainable response in both.

The QL lens is secondary. It matters when the way viability is probed, exported, or coarsened leaves a contextual-model obstruction that changes the state reading or admissible use of the representation.

### C.26.3:11 - SoTA-Echoing

| Practical question | Evidence and alternatives | What to do | Limit and reason to reconsider |
| --- | --- | --- | --- |
| What must stay stable? | [Conceptual foundations of physiological regulation incorporating the free energy principle and self-organized criticality](https://www.sciencedirect.com/science/article/pii/S0149763423004281) treats recovery as part of stability through change. [Situating homeostasis in organisms](https://doi.org/10.1113/JP286883) examines anticipatory regulation within accounts of homeostasis. | Adapt both in §§4.1 and 4.8. Distinguish keeping a variable in range, changing regimes to preserve a function and being able to leave a temporary regime. Anticipation alone cannot decide among them. | Use the simpler fixed-range account when it settles the question. Fluctuations or a new regime can be compatible with the function. Recheck its bounds and any required recovery after a change. |
| Can we use the next reading as if we had done nothing? | [Active inference as a theory of sentient behavior](https://www.sciencedirect.com/science/article/pii/S0301051123002612) links predictions, observations and action. | Adapt the question to §§4.3 and 4.7. Find what the act of obtaining or publishing a reading changes. If it affects later choices, follow the changed courses in §4.5.1. | Use a passive observation when its grounds hold. A new effect of the check requires a new comparison. The theory supplies no service-specific effect size. |
| Must every observation reach a central operator? | [Active Inference for Energy Control and Planning in Smart Buildings and Communities](https://arxiv.org/abs/2503.18161) models local and community decisions with partial observation. Shared load information can leave different causes open. | Adapt the division of work in §§4.5.1 and 5.1. Determine whether a local choice or an allowed report can protect the bounds with less disclosure. | Compare direct sharing if permitted and timely. Model performance under the tested conditions supplies no guarantee for a different building, disturbance or disclosure rule. |
| What does the boundary tell us? | [The Computational Boundary of a Self](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02688/full) asks which goals a system can pursue and on what scale. [The Markov blankets of life](https://pmc.ncbi.nlm.nih.gov/articles/PMC5805980/) considers conditional independence of internal and external states given intervening states. | In §4.10 distinguish reach in the work from a dependence claim in a statistical model. | Reject a direct inference from either description to installed interfaces or actual authority. A change of variables, interventions or required reach can change the assessment. |
| How could we get a better observation? | [Connecting the free energy principle with quantum cognition](https://www.frontiersin.org/articles/10.3389/fnbot.2022.910161/full) considers moving to see a different aspect of the object. | Adapt that move in §§4.5.1 and 4.10. Compare changing the viewpoint with using the present evidence. Charge the move and check what remains possible. | The cost and benefit have to be established for the work at hand. Recompute them if access, delay or disturbance changes. |
| Would an alert leave time to act? | [Google SRE SLO / error-budget practice](https://sre.google/workbook/implementing-slos/) relates an objective to the permitted loss. [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) combines longer and shorter windows to identify a significant loss that is still proceeding rapidly. | Adopt the two questions in §§4.5.1 and 5.2. Work back from the remaining allowance to when preparation could still start. Check whether using the entire allowance is permitted. Check each other condition in the quality bundle (C.25). | An alert at the end can support diagnosis after the chance to intervene has passed. Revisit the warning for a different traffic profile, counting rule or delay. |

Apply these source contributions:

- state the envelope before importing source terminology;
- use a source analogy only through the subject claim and relations it supports;
- keep sensors, probes, metrics, candidate interventions, and every recovered direct object distinct;
- state the failure mode and the cost of any adaptation;
- apply ordinary quality and measurement patterns to one-scalar quality concerns.

### C.26.3:12 - Relations

**C.27 temporal-claim relation.**

- C.27 may flag: braking, throttling, cadence, recovery, or stabilization moves in claims such as slow rollout protecting support capacity, request throttling preventing collapse, or cadence change preserving attention/team health.
- This pattern keeps: viability bearer, protected promise/function, viable region, disturbance, sensor/probe/candidate-intervention/direct-object split, adaptation cost, and failure mode.
- Non-admissible use: stabilization wording is not a viability envelope, and C.27 is not the pattern for all stability-through-change claims.
- Exit: if the claim being made is only better quality, healthier team, or more resilient service without a declared viability envelope, use C.25, E.13, or the relevant quality/proxy/value pattern rather than C.26.3 or a C.27 profile.

**General relations.**

- Builds on: `C.26`, `C.25`, `A.3.3` (`U.Dynamics`), `A.6`, `A.15`, `C.16`, `A.10`, `B.3`, `A.3`, `A.19`, `C.18`, `C.19`.
- Coordinates with: `C.26.1` if a possible effect of a probe matters to the interpretation; `C.26.2` when the observations of parts and their connections must support a claim about the collective. For the [joint choice of observations and responses](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or4---solution), the reserve can be the only constraint to resolve. Bring the resulting plan back to §4.5.1 whenever other conditions must hold with it.
- Does not replace: ordinary quality-bundle patterns, generic control theory, full FEP doctrine, or biological homeostasis claims outside FPF bridge and loss discipline.
- Name: `Viability-Envelope Boundary Regulation` names architecture work over a viability envelope and boundary/action conditions.

### C.26.3:End
