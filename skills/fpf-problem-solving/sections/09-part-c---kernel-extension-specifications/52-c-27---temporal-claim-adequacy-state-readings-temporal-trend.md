## C.27 - Temporal Claim Adequacy: State Readings, Temporal Trends, and Intervention-Sensitive Change

> **Type:** Claim-adequacy pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.27:0 - Use This When

Use this pattern when you need to establish what a claim about speed, rhythm, throughput, recovery, convergence, rollout, adoption, braking, coasting, redirection or stabilization supports. The assessment can answer a request to explain a temporal pattern or inform what someone will do.

The practical question is:

> Are we only reading a state, only reading a rate, or claiming that an intervention changes a rate, rhythm, recovery, or regime?

If the claim is only a state or rate reading and that answers the receiving question, stop. For an intervention-sensitive claim, recover the proposed input, relevant time, resistance or cost, and grounds for the predicted change. Return the supported use and any material limitation; add a reopening condition when later reliance needs it.

**What this buys.** The practitioner distinguishes a trend from an intervention model. Braking, pausing, stabilizing, redirecting, coasting, widening, narrowing, or slowing rollout remain available when acceleration would be the wrong move.

**Primary working object.** The temporal claim whose adequacy matters to the conclusion, explanation or action the recipient needs. Recover its content and subject from the available plan, report, model, observation or other account. An exact C.2.1 episteme or `ClaimAddress` is needed when the receiving use relies on that independently referable identity. Here `ClaimAddress` means exact edition plus intrinsic claim identity declared by that edition's ClaimGraph.

When an adequacy assertion is independently identified under C.2.1, its EntityOfConcern is the source episteme or addressed claim, not the reference used to designate it. An ordinary assessment can state its conclusion directly. Publication under E.24.PUB is separate from that claim and identity.

**First useful move.** Recover what is claimed to change over time, for which subject and conditions. Use `C.27.TA` when its temporal meaning needs clarification, then classify the claim:

| Reading | What the claim treats as sufficient | Normal result |
| --- | --- | --- |
| Dyn0 | a state or snapshot | ordinary prose; C.16 only when measurement construction matters |
| Dyn1 | a rate, trend, trajectory, flow, throughput, tempo, or cadence | ordinary prose or a C.16 result |
| Dyn2 | effort, input, policy, timing, resistance, feedback, or constraint is claimed to change a rate, rhythm, recovery, or regime | one small C.27 account, in ordinary prose or the card below |

Dyn0, Dyn1, and Dyn2 classify authored claims. They do not classify Systems, teams, services, Methods, or practices as kinds of things.

**Not this pattern when.**

- The temporal wording is ordinary explanation and changes no practical use.
- The result needed is only a positive temporal-aspect claim. Use C.27.TA.
- To reconstruct what someone could have known in time to choose or to prepare for a future choice, use [C.27.RTA](54-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta4---solution).
- The question is measurement construction or comparability. Use C.16.
- The question is a transition law, simulation, prediction, or control model. Use A.3.3.
- The question is a bounded transformation. Use A.3.4.
- The question is planned or performed Work. Use A.15.2, A.15.1, and F.6 as applicable.
- The question is causal use, benchmark parity, a promise, assurance, value, harm, viability, scaling, adaptation, search health, publication, or residual QL. Use the direct pattern for that question; keep C.27 only if a separate temporal-claim adequacy question remains.
- The reader has only a cue such as braking difficulty, rhythm mismatch, demand accumulation, divergent event traces, or more activity without better results. Keep the cue through A.16, A.16.1, B.4.1, or B.5.2.0 until a temporal claim can be stated.

### C.27:1 - Problem

The recurring failure is:

> An author measures or names a rate and then assumes that this is enough to know how to change that rate.

Typical consequences include:

- a past slope is used as a future control law;
- visible throughput rises while hidden queues, rework, quality loss, service demand, or burnout worsen;
- a local rate change is projected across scale without an aggregation relation or bearer continuity;
- rhythm is used without an identified bearer, temporal reference, window, or supported use;
- a planning assumption substitutes for the grounds needed for causal proof, benchmark superiority, a release gate, a public promise, or an assurance claim;
- more reviewers, data, tokens, tool calls, model capacity, or parallelism is assumed to produce linear improvement;
- slowing, braking, pausing, or recovery is treated as failure merely because speed is the implicit value;
- probe, frame, token, dashboard, or active-sensing language activates QL before ordinary patterns have carried their questions.

C.27 repairs one authored-claim failure. It is not a dynamics model, a measurement calculus, or a physics analogy promoted into FPF ontology.


Faster is not automatically better. A temporally adequate claim is not automatically valuable, safe, legal, ethical, feasible, promised, or assured. Direct value, quality, harm, promise, legal, safety, and assurance patterns carry those claims.

### C.27:2 - Forces

1. **Cheap recognition versus costly overformalization.** Keep the state, rate and intervention-sensitive distinction easy to recover. Use C.27 when a temporal distinction can change what the recipient may conclude, explain or do.
2. **Effort profiles versus derivative words.** Interventions can be impulses, scheduled pushes, feedback policies, adaptive regimes, brakes, pauses, coasting periods, or redirections. The useful question is what input occurs over which window.
3. **Domain-specific resistance.** Lag, queue pressure, habit, coordination cost, technical debt, service demand, physical inertia, or another domain-local resistance can matter. None becomes a new mass or force kind.
4. **Temporal meaning and coupling.** Preserve the temporal claim's bearer, predicate and timing under C.27.TA; add an exact separate reference when needed. Cross-bearer phase, synchronization, coupling or entrainment appears only when the receiving use relies on that relation.
5. **Readable practice versus hidden claim inflation.** Ordinary actor and practice wording should stay readable. Exact System, assignment, authority, Work, causal, benchmark, promise, and assurance details appear only when the current claim relies on them.
6. **Preservation versus copied neighboring schemas.** Rare uses need trigger questions, but C.27 should cite the result of C.16, C.28, G.9, C.26.3, or another direct pattern instead of reproducing its schema.
7. **Value neutrality versus acceleration bias.** C.27 must allow acceleration, deceleration, braking, redirecting, coasting, pausing, stabilizing, recovering, sustaining, widening, and narrowing without deciding which is valuable.

### C.27:3 - Solution

Establish the temporal conclusion the recipient needs. An explanation of the observed course can be complete even when the same course of action remains appropriate. A recommendation to change that course also needs grounds for the expected effect.

1. Recover the temporal claim from the available account, keeping its subject, quantity or condition and relevant time explicit. Cite an exact episteme or ClaimAddress when that identity is consumed by the use.
2. Resolve what the timing means: a dated observation, elapsed duration, order, recurring cadence, validity condition or another temporal property. Use `C.27.TA` if this is unclear; a separate temporal-aspect artifact is unnecessary when the claim already states it adequately.
3. Classify the claim as Dyn0, Dyn1 or Dyn2. For timing specified by a proposed schedule, derive the interval from the scheduled events. To establish when the events occurred, use observations that cover them. Two dated counts of the same stock under the same counting rule can establish its net change. If duplicate entries were removed between counts, establish how much of the recorded change came from the correction before crediting it to completed work. The same endpoints can follow a steady decline or a rise followed by a sharper fall. To judge the path between them, use records or a supported model of the intervening period. To attribute a change to an action, compare what the relevant quantity would do under that action and under its alternative.
4. For Dyn0 or Dyn1, return an adequately grounded snapshot, duration or rate when that answers the question. An agreed start and finish time can settle whether one completed case met its deadline. When a shared window or end-to-end guarantee must be derived from the activities, use C.27.TA to relate their timings and handovers to the time promised for the whole. Use C.16 when the measurement is still in question.
5. For Dyn2, connect the proposed input to the claimed temporal effect. Recover the baseline, relevant window and resistance or cost; identify whether the basis is observation, a planning assumption, a model consequence or a causal result. Reuse adequate grounds. When the effect is the unresolved causal question, use C.28 and its construction or mechanism-replacement method as needed.
6. Return the supported conclusion and only the neighboring result on which it depends. Unknown resistance or another missing premise can justify a narrower or unresolved result.
7. Add more detail only when it can resolve a remaining receiving question; an incomplete form is not itself a reason to open a larger profile.

#### C.27:3.1 - A Sufficient Dyn2 Account

A compact account states the input, proposed temporal change, relevant window, resistance or cost and grounds. Its length follows the explanation needed by the receiving use.

For example: "Adding two reviewers is expected to increase completed reviews during the next two weeks. That forecast assumes sufficient independent review capacity; the shared approval bottleneck remains unmeasured, so doubling throughput is not yet supported."

The optional record below is useful when separately identified claims must be referenced or reviewed:

~~~text
Dyn2TemporalClaimAdequacyCardClaimContent
sourceTemporalClaimRef:
positiveTemporalAspectClaimRef:
move:
claimedInterventionOrInput:
interventionWindow?:
resistanceOrCost:
reasonForReading:
supportedUse:
unsupportedUse?:
reopenTrigger?:
~~~

When an independently identified C.27 adequacy episteme uses this record, its EntityOfConcern is the source episteme or addressed claim denoted by `sourceTemporalClaimRef`.

- `positiveTemporalAspectClaimRef` identifies the temporal claim used by that reference-bearing account. Ordinary prose may instead state the temporal aspect directly, keeping its meaning under C.27.TA.
- move names the claimed temporal change, for example accelerate, brake, coast, recover, stabilize, widen, narrow, or a domain-local move.
- claimedInterventionOrInput says what is claimed to affect the temporal behavior. It does not assert performed Work, authority, capability, or causal effect.
- interventionWindow is omitted when the C.27.TA window is enough. Add it only when the input occurs over a different interval.
- resistanceOrCost names the relevant lag, constraint, stored work, queue pressure, coordination cost, residue, or another domain-local obstacle. Unknown is an acceptable local answer.
- reasonForReading names one exact evidence relation, measurement result, model assumption, planning assumption, diagnostic judgement, or direct neighboring result. These alternatives do not become one generic evidence kind.
- supportedUse states the result's practical reach; unsupportedUse names a live overreach only when it needs to be excluded explicitly.
- reopenTrigger is included when continued reliance needs a condition for revision, new evidence or another direct result.

One local window may stand for claim, sampling, intervention, rhythm, and validity when the difference changes neither the claim nor the receiving action. Split them when, for example, evidence is sampled over a different interval, input precedes the observed outcome, comparison needs a baseline, follow-up occurs later, or validity expires sooner than the trace.

Unknown resistance can support a local diagnosis or planning discussion. It cannot support durable acceleration, causal, benchmark, promise-like, gate, or assurance use without the direct evidence or assumption boundary required for that use.

#### C.27:3.2 - Readable Actor and Intervention Boundary

Ordinary practitioner prose may say, for example, “the engineer slowed the rollout” when it recognizably names the System acting in the situation.

If the receiving claim relies on performed Work, identify the actual System actor, recover its A.13 core, and independently admit the dated Work under A.15.1. Add F.6 afterward only when the temporal claim also needs precise assignment-bound attribution.

If the claim relies on a local system-role kind, System classification, or assignment, add each distinction separately. An assignment does not act and does not supply authority; cite its directly declared relation species and exact obtaining occurrence while still naming the holder System.

For a non-system input, name its actual direct relation to the temporal behavior, or keep it as an unresolved or source-side intervention claim. Keep authority, WorkPlan, capability, performed Work, and claimed effect separate.

#### C.27:3.3 - Rhythm, Coasting, and Reversibility

Observed cadence can remain Dyn1. A rhythm claim becomes Dyn2 only when effort pattern, coordination, recovery, stabilization, or another intervention-sensitive use changes the supported action.

For coasting, ask what continues after effort changes or stops, why it may continue, over which window, what use that reading supports, and what change reopens it. Possible bases include habit, automation, stored work, queue pressure, learned capability, commitment momentum, social norm, physical inertia, or unknown.

Keep coasting and debt distinct. Coasting describes continued movement or stability. Debt or hysteresis describes what remains and how costly reversal or recovery is. A claim may need both. Rework, service demand, quality loss, burnout, hidden queues, risk, or coordination cost can appear after acceleration. Reversibility may be unknown; that bounds use.

#### C.27:3.4 - Boundary-Crossing Header

An adequate compact account can finish the work. When the receiving use depends on another pattern's result, include its contribution and an exact reference where that identity is required. This optional header can organize separately referable results:

~~~text
Dyn2TemporalClaimProfileClaimContent

sourceTemporalClaimRef:
positiveTemporalAspectClaimRef:
dynOrder: Dyn2
boundaryCrossingUse:
supportedUse:
unsupportedUse?:
validityOrReopenCondition?:
activeNeighborResults:
  - exact result kind and reference supplied by its direct pattern
    contributionToThisUse:
~~~

When the profile is used to identify an adequacy episteme, its EntityOfConcern is the source episteme or addressed claim denoted by `sourceTemporalClaimRef`. The profile's references preserve the direct results it consumes; they are not substituted for those results.

Each activeNeighborResults entry names the result kind supplied by its direct pattern. Do not replace a C.16 measurement result, C.28 causal-use result, G.9 parity result, C.26.3 envelope-regulation claim, Work occurrence, evidence relation, or assurance claim with a generic C.27 field.

### C.27:4 - Archetypal Grounding

#### C.27:4.1 - Backlog Reduction Planning

Source claim: “Adding two reviewers for two sprints will double the backlog-reduction rate.”

For this case, CheckoutReviewSystem-1 is already independently identified under A.1. The source claim is one exact claim about that System and its backlog measure. The planned staffing change is a WorkPlan input; no performed Work or causal effect is asserted.
~~~text
sourceTemporalClaimRef:
  exact ClaimAddress to the backlog-reduction claim
positiveTemporalAspectClaimRef:
  exact C.27.TA claim that states the review System's backlog-reduction
  rate over sprints N and N+1
move:
  accelerate backlog reduction
claimedInterventionOrInput:
  planned addition of two reviewers under the WorkPlan
interventionWindow:
  sprints N and N+1
resistanceOrCost:
  queue coordination and domain ramp-up
reasonForReading:
  an assumed doubling of the reduction rate under the proposed staffing change
supportedUse:
  calculate the backlog if the assumed rate holds and judge whether that scenario would meet the target
unsupportedUse:
  causal proof, long-term capacity model, or benchmark superiority
reopenTrigger:
  work-mix shift, saturation, quality loss, or a measured rate after sprint N that does not match the planning estimate
~~~

Suppose the team needs at most 40 items left at the end of the second one-week sprint. It starts with 120 comparable items, has a baseline net reduction rate of 20 per week, and expects no new arrivals or reopened items. At 40 per week, exactly 40 would remain. This calculation settles whether the proposed rate would be enough. To select extra reviewers on the ground that they can achieve that rate, establish what they can complete and what the shared approval step can absorb. If every one of the 120 items still needs a new approval before it can leave, and the approver can pass only 20 per week, at most 40 can leave in the two weeks. Extra reviewers alone cannot bring the backlog down to 40. With 40 approved items waiting for final review, approving another 40 during the two weeks would supply all 80 for that review. To promise 80, check whether the remaining reviews can all finish by the deadline given the timing of the approvals. An approval at the end of the second week may come too late for the final review. Locate the starting backlog and the timed constraint before deciding where to add capacity.

If the measured first-sprint reduction is 20, there is progress, but the uniform 40-per-week estimate is not met in that sprint. Reassess ramp-up and the remaining estimate before relying on the second-sprint forecast; the first sprint alone does not determine the two-sprint outcome. No boundary-crossing profile is needed for this local use.

#### C.27:4.2 - Braking to Protect Viability

Source claim: “Slowing rollout for two weeks will keep CheckoutSystem-1 inside its usable envelope.”

The temporal claim states the reduced rollout cadence and two-week window. The C.26.3 account states the envelope and identifies CheckoutSystem-1 through its A.1 System identity. This example uses separate exact references because the temporal assessment consumes both claims.

~~~text
sourceTemporalClaimRef:
  exact ClaimAddress to the slow-rollout claim
positiveTemporalAspectClaimRef:
  exact C.27.TA claim that states CheckoutSystem-1's reduced rollout
  cadence during the two-week window
move:
  brake the rollout
claimedInterventionOrInput:
  proposed rollout-setting change
interventionWindow:
  two weeks
resistanceOrCost:
  slower feature availability and continuing service demand
reasonForReading:
  proposed cadence and the bounds from the C.26.3 envelope account
supportedUse:
  compare the two-week rollout scenario against the stated bounds
unsupportedUse:
  selection on the claim that slowing rollout will preserve viability
reopenTrigger:
  changed envelope bounds, disturbance, service demand, or rollout result
~~~

Knowing the bounds identifies what to check. To select the slower cadence on the ground that it will preserve viability, establish how it affects the constrained quantities over the two weeks, including effects that could defeat the proposal. A C.26.3 account that already supports that intervention consequence can supply the basis. Where the effect remains uncertain, the team can compare scenarios or consider a bounded trial under its own risk and authority conditions.

#### C.27:4.3 - Practice Rhythm

Source claim: “Daily twenty-minute drills stabilize the learner's task rhythm.”

The plan for LearnerSystem-1 prescribes one twenty-minute drill daily for four weeks. The instructor wants to know whether the learner starts comparable work sessions at more regular intervals. The drill schedule and the observed starts of those work sessions concern different activities. Choose the events whose spacing matters, an observation period and a measure of regularity suitable for the work. The same weekly count can describe evenly spaced starts or a cluster. Look for dated starts of comparable sessions and, if unaided initiation matters, what triggered them. A timetable can answer a separate question about the practice the instructor prescribed.

~~~text
sourceTemporalClaimRef:
  exact ClaimAddress to the stabilization claim
positiveTemporalAspectClaimRef:
  exact C.27.TA claim about the daily drill cadence prescribed for LearnerSystem-1
move:
  stabilize
claimedInterventionOrInput:
  scheduled daily drills
interventionWindow:
  four weeks
resistanceOrCost:
  fatigue, attention drift, task novelty, or habit formation
reasonForReading:
  the draft schedule for planned time, records of who practised, when, for how long and with what help, and dated starts of comparable work sessions for observed work rhythm
supportedUse:
  organize the proposed drills and compare regularity where session observations cover the comparison
unsupportedUse:
  attribution of a change in work rhythm to the drills from their schedule alone
reopenTrigger:
  retention falls, task family changes, or the rhythm proxy stops matching performance
~~~

Comparable records before and during the scheduled period can establish a change in the observed spacing even if every drill was cancelled. To assess the effect of doing the drills, establish which drills took place and for how long. Compare the observed rhythm with what the learner’s work schedule and other conditions support in the absence of those drills. A new duty roster could itself fix session starts. The draft schedule alone gives 560 minutes of proposed practice over 28 days. To repeat the practice, establish what the learner did, which cues or feedback an instructor or device supplied and whether that help will be available. If a reminder prompted each work session, the observations show the rhythm under that condition. To judge whether the learner starts sessions unaided, use evidence that distinguishes the learner’s own initiation from a prompted start.

#### C.27:4.4 - Compact Case Bank

| Case | What C.27 preserves | Direct next pattern or stop |
| --- | --- | --- |
| “Backlog is 120 items today.” | Dyn0 snapshot | stop; C.16 only when the measurement construction matters |
| “Backlog fell by 20 items per week.” | Dyn1 rate | return the supported rate when asked for it; use C.16 if the measurement needs examination |
| “Each review takes at most two days. Can the applicant expect a reply within two days?” | durations, their start and end events, and whether the reviews can overlap | Use C.27.TA:5.4. Two successive reviews can consume four days before any additional handover delay. For concurrent reviews, check when both can start and when their results can be used together. |
| “More tool calls will speed debugging.” | outcome rate, System actor only when Work is claimed, input, resistance, evaluation evidence, stop or replan, and unsupported reasoning-quality inference | C.24, A.15.1, F.6, evaluation, and evidence as applicable |
| “Method A improves faster than Method B.” | Dyn1 versus Dyn2 comparison, baseline and other windows, effort parity, hidden costs, and no causal or universal superiority | G.9 and C.16; C.28 only for causal use |
| Equal final scores | adaptation window, effort parity, rework, validity, and recovery may still differ | G.9 |
| “Velocity improved after becoming the target.” | measure, target pressure, actual Work change, gaming or selection, causal claim if any, and proxy divergence remain separate | C.16, E.13, C.28 when causal; C.26 only for residual QL |
| “Team throughput rose, so the organization became agile.” | source and target bearers, aggregation, bearer continuity, mix shift, and transfer boundary | aggregation and evidence patterns; C.18.1 when a scale variable is claimed |
| “Adoption continues after incentives stop.” | coasting basis, window, evidence or assumption, supported use, and reopen | planning, evidence, or assurance when current |
| “The old rollout policy improved recovery, so the new policy will too.” | behavior policy differs from proposed policy; overlap, uncertainty, and transfer risk are current | evaluation or control pattern |
| “The process sped up” across orders, invoices, shipments, and tickets | object bearers, event traces, interactions, queue effects, and aggregation cannot collapse into one scalar | object-centric process evidence and aggregation patterns |
| “The team's release rhythm became smoother after review moved earlier.” | exact team release-cycle bearer, release and review windows, event-log, queue or rework evidence, transfer delay or queue pressure, and local method use; no organization-agility or promise inference | C.27.TA, C.16 or evidence, and the direct method pattern |
| “The new playbook shortened incident recovery.” | detection-to-mitigation or mitigation-to-recovery interval, incident mix, dependency and coordination resistance, local use, no guarantee or causal proof | C.28, promise, service, and assurance only when their uses are current |
| “The shortlist arrived faster, so search improved.” | faster narrowing can reduce novelty, diversity, frontier coverage, or search health | C.17, C.18, and C.19 |
| “More data, reviewers, tokens, calls, or capacity doubles improvement.” | scale variable, scale window, probes, elasticity, and parity are missing | C.18.1 and G.9 |
| “Release velocity rose while service demand and recovery time worsened.” | acceleration, braking, recovery, hidden cost, and unsupported improvement claim remain visible | C.26.3, C.25, and direct harm, safety, or assurance patterns |
| “We can halve review time for this regulated release.” | temporal action and window do not establish safety, legality, quality, or release permission | direct legal, quality, safety, gate, and assurance patterns |
| “The process is agile.” | recover the local head before treating agility as a temporal claim | A.6.P first; C.27 only if braking, redirection, or rate change is current |
| “This chapter accelerates orientation.” | ordinary explanatory prose | no C.27 record unless used for a decision, comparison, promise, or intervention claim |
| Dashboard, probe, token, or active-sensing wording | ordinary measurement and use questions remain primary | C.16, planning, evidence, control; C.26 only for a residual QL cue |

### C.27:5 - Optional Boundary-Trigger Reference

Skip this section for ordinary local diagnosis and planning. It is a trigger-and-destination map. The examples in each row are representative rather than exhaustive.

| Trigger in the supported use | Distinction C.27 must not hide | Destination |
| --- | --- | --- |
| rate, measure, metric, score, proxy, or base-characteristic wording is not yet recoverable | do not guess the characteristic or measure from a familiar word | C.16.P |
| rate or rate-change measurement | base characteristic, coordinate construction when current, construction method, sampling window, comparability, noise or stability, and evidence legality | A.19 and the exact C.16 result |
| planned versus actual effort | WorkPlan, MethodDescription, resource envelope, performed U.Work or Gamma_work trace, effort window, and evidence remain separate | A.15.2, A.15.1, F.6, B.1.6, and resource patterns |
| temporal slices, phases, Work logs, or resource burn | composition and aggregation do not become acceleration or a transition law | B.1.4 and B.1.6 |
| actor, assignment, authority, or capability | actual System actor; separate local system-role kind, System classification, assignment occurrence, authority, capability, Work, and effect | A.2.1, A.15.1, F.6, and the direct relation patterns |
| resistance used beyond local diagnosis | qualitative judgement, measurement, model assumption, planning assumption, or unknown | exact evidence, C.16, model, planning, or assurance result |
| control or adaptive policy | horizon, feedback update, constraints, uncertainty, stop rule, and policy regime only when current | A.3.3, C.19, C.24, or evaluation pattern |
| policy transfer | behavior policy, proposed policy, overlap or transfer risk, uncertainty or bound, and unsafe exploration remain visible | evaluation or control pattern |
| sequential intervention regime | one impulse does not describe a sequence of decision rules | control, policy, or evaluation pattern |
| causal use | intervention, comparator or counterfactual, assignment or time zero, follow-up, outcome, estimand when current, assumptions, rival causes, identification and evidence design | exact C.28 causal-use result |
| dynamic benchmark | Dyn1 versus Dyn2, baseline, sampling, claim, validity, adaptation or effort windows, budget parity, comparator edition, and freshness | G.9 parity plan or report and C.16 |
| metric as target or public signal | measurement, incentive, changed Work, gaming or selection, causal effect, and proxy or utility distortion are different claims | C.16, E.13, C.28 when causal, assurance when current |
| multiple object traces | object bearers, events, interactions, queues, convergence or divergence, and aggregation | object-centric process evidence and aggregation patterns |
| cross-scale transfer | source bearer, target bearer, aggregation, bearer continuity, mix shift, and explicit transfer-use boundary | aggregation, evidence, and architecture patterns |
| changed scale variable | resource or capacity variable, scale window, probes, elasticity as rising, knee, flat, declining, or unknown, and parity; this differs from transferring a reading across bearers | C.18.1 and G.9 |
| time-scale choice changes use | spot, episode, sprint, life-cycle, learning-cycle, technoevolution, lifetime, or another temporal scale is named only when it changes bearer, evidence, use, or reopen | C.27.TA and the direct domain pattern |
| task-family adaptation | declared TaskFamily or TaskSignature, usable threshold, time and budget to threshold, prior exposure, transfer, retention, and downside | C.22.1 |
| search speed | narrowing speed differs from novelty, archive growth, illumination, frontier coverage, and search health | C.17, C.18, and C.19 |
| method composition or capability emergence | temporal adequacy does not define method composition, Work enactment, adaptive cycle, or capability emergence | B.1.5 and B.2.4 |
| design/operation comparison, evolution or language-state movement | temporal adequacy qualifies the time claims; it does not perform the comparison, coordinate adaptation, or define cue stabilization, reopening, operationalization or retirement | A.4 for System design/operation comparison; B.4, A.16 and B.4.1 for their separate adaptation and language-state questions |
| autonomy budget or freedom of action | tokens, guards, ledger, depletion, override, pause and resume remain their own claims | E.16 |
| viability regulation | the envelope claim and its exact bearer; cite a separate episteme or ClaimAddress when the receiving use consumes that identity | C.26.3 |
| selected organization as viability bearer | exact constituents, selected obtaining relations, applied constraints, and one selection-use frame; a list of role kinds and assignments is insufficient | A.22 and C.26.3 |
| promise, gate, or high-stakes action | temporal action and window do not establish promise, acceptance, harm, safety, legal, ethical, financial, quality, service, or assurance claims | A.2.3, A.2.8, A.2.9, A.6.C, F.12, and direct assurance or domain patterns |
| evidence path or freshness | path, slice, provenance, assurance, decay, and epistemic debt remain separate from the temporal claim | A.10, G.6, B.3, and B.3.4 |
| dashboard, telemetry, pack, or refresh | health-slot meaning, series and slice construction, publication pins, shipping, and refresh orchestration remain separate | C.21, G.12, G.10, G.11, and G.6 |
| flow, gate, or crossing | selected flow, gate check, decision log, PathSlice, constraint and gate fit, time pins, and crossing remain separate | E.18, A.20, and A.21 |
| unstable publication unit | repair the mixed publication subject before judging any remaining temporal claim | E.17.AUD and E.17.ID.CR |
| residual probe, frame, order, export, or coarsening cue | ordinary temporal, measurement, Work, benchmark, proxy, scale, adaptation, viability, promise, and evidence questions must already be carried | C.26 |
| formal representation or transformation | represented mathematical structure, bounded transformation, and dynamics model remain distinct from temporal-claim adequacy | C.29, A.3.4, and A.3.3 |
| dynamic quality family | quality-bundle content and endpoint identity remain in the quality claim | C.25 |
| selector or publication availability | selector result, source-backed face, publication occurrence, form, carrier, and audience availability remain separate | G.5, E.17, and E.24.PUB |
| coasting, debt, or hysteresis beyond local use | what continues differs from what remains; reversibility, residue, repayment, braking, and recovery need their direct planning, quality, safety, wellbeing, or assurance claims | direct planning and domain patterns |

#### C.27:5.1 - Pattern-Use Notes

- A local resistance value of unknown is allowed. It blocks stronger use without the direct evidence or assumption boundary required for that use.
- A historical trend does not supply a control horizon, update rule, constraints, or stability.
- Evidence from policy A does not carry policy B merely because both policies concern the same rate.
- Equal final scores do not erase unequal adaptation windows, effort, rework, validity, or recovery.
- Scalar throughput does not describe a whole multi-object work cycle when interactions and aggregation change the result.
- Metric improvement does not establish System improvement.
- A temporal metric does not become value merely by publication or target use.
- Measurement as action does not make QL relevant by itself.
- A causal, benchmark, promise, gate or assurance conclusion retains the direct grounds required for that use. Cite the neighboring result only when the temporal assessment relies on it.

### C.27:6 - Bias-Annotation

Lenses: **Onto**, **Prag**, **Epist**, **Arch**, **Gov**.

- **Onto:** source claim, described subject, temporal-aspect claim, adequacy claim, direct relation, publication occurrence, form, and carrier remain distinct.
- **Prag:** state and rate readings remain sufficient when they answer the question; Dyn2 adds only the explanation needed for its receiving use.
- **Epist:** evidence, measurement, model assumption, planning assumption, diagnostic judgement, and causal result are not interchangeable.
- **Arch:** C.27 keeps temporal-claim adequacy and cites the direct pattern for every other question.
- **Gov:** a local card does not widen into a budget, gate, benchmark, promise, assurance, or public claim without the direct result required for that use.

Plain speed, acceleration, effort, inertia, rhythm, agility, process, practice, service, and tool-call wording may help recognition. In a technical claim, recover the rate, temporal window, input or Work, resistance, exact bearer, and direct relation.

### C.27:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| C27-1 | The temporal distinction matters to the conclusion, explanation or action for which the claim will be used. |
| C27-2 | The source claim and its subject are recoverable. When its independent identity is consumed, cite the exact episteme or ClaimAddress. |
| C27-3 | A separately identified adequacy episteme concerns that source episteme or addressed claim; it does not substitute the described subject or reference value. |
| C27-4 | The positive temporal aspect retains its bearer, predicate, temporal reference and required extent or condition under C.27.TA. A separate exact reference is used only when needed. |
| C27-5 | Dyn0, Dyn1, and Dyn2 classify claims, not Systems or other world objects. |
| C27-6 | Ordinary prose or a record supplies the required explanation. A fuller profile adds only the direct-result references and contributions needed by its use. |
| C27-7 | The assessment recovers the claimed input, temporal effect, relevant time, resistance or cost, grounds and supported use. State a limitation or reopening condition when it changes what the recipient may conclude or do. |
| C27-8 | Performed Work names the actual System actor, whose A.13 core precedes independent A.15.1 Work admission. F.6 follows only when precise assignment-bound attribution is current. An assignment remains a separate obtaining relation and never acts. |
| C27-9 | A non-system input uses its actual direct relation or remains an unresolved or source-side intervention claim. |
| C27-10 | A viability use retains the C.26.3 envelope claim and the bearer's direct identity; an exact separate claim reference is added when the receiving use requires it. |
| C27-11 | Measurement, dynamics, Work, causality, benchmark, promise, value, quality, viability, scaling, adaptation, search, publication, assurance, and residual QL stay with their direct patterns. |
| C27-12 | A sufficient local use can finish without the optional trigger reference. A dependent use cites the needed neighboring result without copying its schema. |
| C27-13 | A sufficient ordinary, Dyn0 or Dyn1 reading can finish without Dyn2. Braking or coasting is not treated as failed acceleration. |
| C27-14 | Publication occurrence, form, carrier, and availability appear only when they change use and do not reidentify unchanged claim content. |

### C.27:8 - Common Anti-Patterns

| Failure | Repair |
| --- | --- |
| Rate becomes intervention knowledge | Separate the Dyn1 reading from the Dyn2 claim; supply the intervention-sensitive grounds or retain the narrower result. |
| Effort-free acceleration | Name the claimed input, window when different, resistance or cost, and reason for the reading. |
| Past slope becomes control law | Keep it diagnostic or cite the direct dynamics, control, or evaluation result. |
| Rate change after effort becomes causal proof | Keep causal use unsupported or cite the exact C.28 result. |
| Rhythm lacks a bearer or timing | State the bearer, recurrence and timing reference; add coupling and exact claim references when the receiving use depends on them. |
| Metric improvement becomes System improvement | Split measure, target, Work change, gaming or selection, causal claim, and proxy distortion. |
| Local speed becomes aggregate agility | Name both bearers, aggregation, continuity, mix shift, and transfer boundary. |
| Faster becomes better | Reopen value, harm, quality, promise, safety, legal, ethical, or assurance claims through their direct patterns. |
| Every temporal word gets a profile | Use practical-use relevance, not keyword matching. |
| Influence on the situation is treated as sufficient to identify an actor | Name the actual System actor or the non-system object's direct relation. |
| C.27 profile becomes promise or gate | Keep the unsupported use explicit and cite the direct promise, service, gate, or assurance result. |
| Coasting becomes free evidence of success | Name the basis and window as evidence, assumption, or unknown, then state reopen. |
| Reversibility is assumed | State reversible, costly, irreversible in the window, or unknown only when the use relies on it. |
| Probe or active-sensing wording activates QL | Complete ordinary-pattern non-use tests; use C.26 only for a residual cue. |

### C.27:9 - Consequences and Reopen Conditions

C.27 makes intervention-sensitive temporal claims inspectable. An adequate state or rate reading can remain sufficient; a stronger forecast needs its temporal and effect grounds.

Refresh follows the receiving use:

- include a reopening condition when later reliance depends on it;
- a transferred claim may need a validity interval, current evidence or another stated condition;
- G.11 carries refresh orchestration, and B.3.4 carries evidence decay and epistemic debt.

Reopen when, for example:

- a claim, sampling, intervention, baseline, follow-up, or validity window changes;
- a rhythm bearer, temporal reference, rhythm window, proxy, or coupling changes;
- effort, resource, actual System actor, assignment, authority, or availability changes;
- resistance changes because tooling, work mix, queue topology, constraints, or service demand changed;
- a measure becomes a target, gate, dashboard, incentive, or public comparison;
- cross-scale transfer is attempted;
- results reverse, overshoot, oscillate, stall, or become unstable;
- hidden queues, rework, burnout, quality loss, service demand, safety demand, or coordination debt appear;
- the use changes from local diagnosis or planning to benchmark, causal, assurance, promise-like, publication, gate, or formal-model use;
- a coasting, braking, recovery, or stabilization claim outlives its evidence or assumption.

### C.27:10 - Rationale

The source contribution is the shift from “what is the speed?” to “what effort or input, over which windows, changes rate, rhythm, direction, or stability against what resistance and cost?”

C.27 adopts:

- the state, rate, and intervention-sensitive rate-change distinction;
- effort profiles over time rather than one acceleration word;
- braking, redirection, coasting, recovery, stabilization, and rhythm as legitimate working questions;
- interval-sensitive practice transfer, including the error introduced by copying static poses or rate words without the timing and effort pattern.

C.27 uses physical vocabulary only for the temporal property or dependency claimed. Choose calculus, control modeling or another subject method when its operation is needed to answer that question.

### C.27:11 - SoTA-Echoing

The source set below is the June 2026 basis for C.27's claim-adequacy rules. Reopen the source use when newer work changes one of the named obligations.

| Source line | Lesson retained in C.27 | Boundary |
| --- | --- | --- |
| D2-SRC-1 — state, first-derivative, second-derivative, effort intervals, rhythm and practice | ask whether the text reads rate or claims effort changes rate; preserve practice and dance transfer | reject new physical Kernel kinds |
| D2-SRC-2 — learning-based and engineering MPC | horizon, constraints, uncertainty, feedback update, and stability matter only for control-style use | cite dynamics, control, evidence, and assurance results |
| D2-SRC-3 — safe RL, off-policy evaluation, conservative offline RL, and dynamic treatment regimes | behavior policy, proposed policy, overlap, unsafe exploration, nonstationarity, and repeated timing matter for policy transfer | do not transfer one observed slope to another policy |
| D2-SRC-4 — causal inference | intervention, comparator, timing, outcome, estimand, assumptions, rival causes, identification and evidence design distinguish causal use | C.28 carries the causal-use result |
| D2-SRC-5 — performative prediction and Goodhart variants | publication and targets can change behavior; measure, target, Work change, and proxy distortion differ | C.16 and E.13 carry their questions |
| D2-SRC-6 — object-centric process mining | scalar throughput can hide multiple object bearers, event traces, interactions, and aggregation | cite object-centric process evidence |
| D2-SRC-7 — active inference and active sensing | measurement can be action | ordinary measurement, planning, evidence, control, and causal patterns remain primary; QL is not automatic |
| D2-SRC-8 — rhythm, synchronization, groove, and entrainment | bearer, temporal reference, window, evidence, and supported use are primary; coupling is conditional | C.27.TA carries the positive temporal-aspect claim |
| CT-TIME-SRC — constructor theory of time | task or transformation, duration and clock relations, and dynamics remain distinct | A.3.4 carries transformation, C.27.TA the positive aspect, A.3.3 dynamics |

Source references:

- D2-SRC-1: [Statics and the dynamics of the first and second derivatives (in Russian)](https://ailev.livejournal.com/1648977.html).
- D2-SRC-2: [Learning-Based Model Predictive Control: Toward Safe Learning in Control](https://www.annualreviews.org/eprint/2STMCYXGPHBRMTDP9W2D/full/10.1146/annurev-control-090419-075625), [Review on model predictive control: an engineering perspective](https://link.springer.com/article/10.1007/s00170-021-07682-3), and [Goal-oriented safe active learning for predictive control using Bayesian recurrent neural networks](https://arxiv.org/abs/2604.12542).
- D2-SRC-3: [A Survey of Constraint Formulations in Safe Reinforcement Learning](https://www.ijcai.org/proceedings/2024/0913.pdf), [A Review of Off-Policy Evaluation in Reinforcement Learning](https://arxiv.org/pdf/2212.06355), [Conservative Q-Learning for Offline Reinforcement Learning](https://proceedings.neurips.cc/paper/2020/hash/0d2b2061826a5df3221116a5085a6052-Abstract.html), [Methods in dynamic treatment regimens using observational healthcare data](https://www.sciencedirect.com/science/article/pii/S0169260725000756), and [Safe Continual Reinforcement Learning Methods for Nonstationary Environments: Toward a Survey](https://arxiv.org/abs/2601.05152).
- D2-SRC-4: [Causal Inference: What If](https://miguelhernan.org/whatifbook) and [Causal Inference About the Effects of Interventions From Observational Studies in Medical Journals](https://jamanetwork.com/journals/jama/fullarticle/2818746).
- D2-SRC-5: [Performative Prediction](https://proceedings.mlr.press/v119/perdomo20a.html), [Performative Prediction: Past and Future](https://arxiv.org/pdf/2310.16608), and [Categorizing Variants of Goodhart's Law](https://arxiv.org/abs/1803.04585).
- D2-SRC-6: [OCEL 2.0](https://www.ocel-standard.org/) and [Object-Centric Event Logs: Specifications, Comparative Analysis and Refinement](https://arxiv.org/html/2405.12709v1).
- D2-SRC-7: [Active Inference: A Process Theory](https://activeinference.github.io/papers/process_theory.pdf) and [Embodied decisions as active inference](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1013180).
- D2-SRC-8: [Neural entrainment underpins sensorimotor synchronization to dynamic rhythmic stimuli](https://www.sciencedirect.com/science/article/pii/S1053811923003774), [A review of psychological and neuroscientific research on musical groove](https://www.sciencedirect.com/science/article/pii/S0149763423004918), and [Finding the rhythm](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011478).
- CT-TIME-SRC: David Deutsch and Chiara Marletto, [Constructor theory of time](https://arxiv.org/abs/2505.08692v3).

### C.27:12 - Relations

| Direct pattern | C.27 consumes or states | That pattern keeps |
| --- | --- | --- |
| C.27.TA | the positive temporal aspect, with an exact episteme or ClaimAddress when required | bearer, predicate, temporal reference, applicable extent or condition, coupling, currentness |
| C.2.1 and A.7 | source and adequacy-claim identities when consumed | episteme identity, EntityOfConcern, ClaimGraph, description and described-object separation |
| C.16 | exact measurement result when relied on | characteristic, scale, unit, construction, sampling, comparability, evidence |
| A.3.3 and A.3.4 | boundary that a temporal claim needs dynamics or concerns a transformation | transition law, model, simulation, prediction, control, transformed object and relation |
| A.15.2, A.15.1, F.6, and A.2.1 | planned input, actual System actor, assignment when relied on, and performed Work reference | plan, Work identity, actor, assignment, authority and attribution |
| C.28 | exact causal-use result when temporal wording is used causally | intervention, comparator, timing, outcome, estimand, assumptions, rival causes, identification and evidence design |
| G.9 | dynamic comparison question | parity plan and report, baseline, freshness, comparator, budget and evidence pins |
| C.18.1, C.22.1, C.17, C.18, and C.19 | temporal question in scaling, adaptation, creativity, open search, or pool policy | scale, task-family, novelty, archive, frontier and search-health claims |
| C.26.3 | the envelope-regulation claim used by braking, recovery, cadence or stabilization; exact separate reference when required | bearer, protected claim, envelope, disturbance, probes, interventions, cost and failure mode |
| E.13, promise, service, value, quality, harm, and assurance patterns | temporal action and bounded supported or unsupported use | value, proxy, promise, acceptance, quality, harm, safety, legal, ethical and assurance claims |
| A.10, G.6, B.3, B.3.4, G.10, G.11, and G.12 | the temporal reading that relies on evidence or currentness | evidence paths, provenance, assurance, decay, shipping, refresh, series and publication pins |
| E.17 and E.24.PUB | only the publication distinction that changes use | source-backed face, publication occurrence, form, carrier, audience and availability |
| C.26 | only that a residual QL cue remains after ordinary patterns | probe, frame, order, export and coarsening discipline |

Recover the temporal claim and its grounds, return the smallest adequate assessment, and use a direct neighboring result only for a remaining question. Stop when that answers the receiving use.

### C.27:End
