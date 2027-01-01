## C.27.TA - Temporal Aspect: Time Windows, Rhythm, Cadence, and Currentness

> **Type:** Definitional pattern
> **Status:** Stable
> **Normativity:** Normative except where a section is explicitly informative

### C.27.TA:0 - Use This When

**What is timed, against what reference and over what extent?** Use this pattern to state a temporal property of a system, claim, episteme, work plan, occurrence, source, benchmark, selected structure, method description, publication or another object. Choose a clock, event order, cycle or local reference that lets the recipient tell whether the rule holds. An order can matter even when dates are unknown.

**Primary EntityOfConcern.** The `EntityOfConcern` is the independently identified bearer or claim being qualified. A temporal label such as *cadence*, *freshness*, or *recovery timing* is a predicate or qualifier in the ClaimGraph; it is not a second entity.

**C.2.1 and publication boundary.** A materialized temporal-aspect statement is ClaimGraph content in one `C.2.1` episteme whose effective ReferenceScheme makes the temporal terms interpretable. Changing that claim content identifies another episteme. A changed layout, publication occurrence, form, or carrier can leave the episteme unchanged; those publication objects remain separate under `E.24.PUB` when availability matters.

When the claim depends on another direct relation, cite that relation's declaration or independently established occurrence. A PatternID remains an ordinary rule citation and is never a relation reference.

**First useful move.** Identify the bearer or claim, state its temporal property, and supply the reference and extent needed to interpret it. An observed cadence needs the period observed; a general ordering rule can instead name the event types and their relative order.

**First result.** Another participant can tell which occurrences count and which timing would satisfy the claim. For instance, “CheckoutSystem-1 released at least once in each reporting week of R14.” This gives a colleague a criterion to apply. To report that it was met, check the release events against those weeks as in section 5.1.

Use the full statement only for references or qualifications on which the conclusion depends (§4.2). For the methods that use it see §4.3. For a fact that might arrive too late to guide action, use [C.27.RTA](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence). Stop at ordinary wording when the timing makes no practical difference.

### C.27.TA:1 - Problem Frame

“The crew will check weekly” gives the intended cadence. “Weekly checks suffice to detect loss of alignment” also depends on what could happen between checks. Which recurrence rule (§4.4)? One check in each calendar week permits a gap of thirteen days (§5.1). An eight-day loss can go unseen. Compare the longest gap with how long the event remains visible (C.44 §4.5). To infer alignment throughout from spot readings, use C.27 §3.5.

### C.27.TA:2 - Problem

A cadence can lack a bearer, a freshness claim a reference date and a recovery estimate a starting event. Effort, inertia and residue can refer to different objects. A deadline for a transformation can leave open how to achieve it.

### C.27.TA:3 - Forces

The same word can call for a simple calendar reference in one task and a measured duration in another. A local note can suffice today while a later use needs the conditions for renewal. State the timing before deciding what else to model.

### C.27.TA:4 - Solution

#### C.27.TA:4.1 - Definition

A temporal-aspect claim says that an object or claim has a time-bearing or order-bearing property. Recover its temporal reference and extent. For relative order, say which events correspond. For a rule specify which occurrences count. For a history match the actual occurrences. For duration, identify the events that start and end the interval and the basis for comparing their times. For recurrence, specify what recurs, the rule and when it applies. A calendar window is needed only if it affects the claim ([§5.4](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta54---work-rhythm)). Use C.27 for a separate adequacy judgement when its answer could change the receiving use.

Typical predicates and qualifiers include `timeWindow`, `duration`, `latency`, `freshness`, `currentness`, `validityWindow`, `cadence`, `rhythm`, `synchronization`, `trajectory`, `recoveryTiming`, `stabilizationTiming`, `effortOverTime`, `inertiaOrResidue` and `refreshOrReopenCondition`.



#### C.27.TA:4.2 - Temporal Aspect Statement

Use this fuller statement when the receiving use needs the corresponding references or distinctions:

```text
TemporalAspectStatementClaimContent:
  entityOfConcernRef:
  aspectPredicate:
  temporalReference:
  windowOrInterval?:
  entityRulePatternCitation?:
  effectiveReferenceSchemeRef?:
  claimOrWorkScopeRef?:
  selectedStructureRef?:
  sourceOrUseBoundaryRef?:
  localUseCondition?:
  measuredReadingRef?:
  directRelationDeclarationRef?:
  obtainingRelationOccurrenceRef?:
  receivingUseRulePatternCitation?:
  validityOrCurrentnessCondition?:
  refreshOrReopenCondition?:
  blockedLocalOverread?:
```

When the statement is materialized, its claim content belongs to a `C.2.1` episteme. `entityOfConcernRef` resolves the bearer or claim being qualified; `aspectPredicate` states the property; `temporalReference` supplies the clock, event order or other timing basis. Include `windowOrInterval` when the claim is restricted to that extent or its interpretation requires one. Preserve any interval already asserted by the claim.

Add the remaining fields only when their values matter to the claim, its grounds or its use. PatternID citations identify applicable rules. A claim about another direct relation needs that relation's declaration; an assertion of an obtaining occurrence also needs its actual participants and conditions. Scheme, scope, Structure, source and use references retain the identity and conditions defined by their respective patterns.

#### C.27.TA:4.3 - Direct Use and Rule Citation

| Temporal use | Direct pattern or rule citation |
| --- | --- |
| positive temporal-aspect claim about an object or claim | `C.27.TA` |
| adequacy or supported use of an authored temporal claim | `C.27` |
| bounded transformation under conditions with temporal reference | `A.3.4` plus `C.27.TA` |
| state-space or transition-law model | `A.3.3` |
| planned work timing | `A.15.2` |
| dated work occurrence or trace | `A.15.1` for the occurrence; `A.10` for evidence and provenance when a claim relies on the trace |
| measurement construction for rate, duration, latency, or freshness | `C.16` and related characterization patterns |
| causal-use timing, intervention window, comparator, or follow-up interval | `C.28` |
| benchmark freshness, baseline window, comparator edition, or parity window | `G.9` |
| source currentness, evidence decay, provenance, or assurance refresh | evidence, source, provenance, assurance, and refresh patterns |



#### C.27.TA:4.4 - Rhythm, Cadence, And Synchronization

A rhythm or cadence claim needs its bearer, recurrence or ordering property and timing reference. For an observed cadence give the observation window. For an intended one give the plan’s recurrence rule and period of applicability. Add phase, synchronization, entrainment or other cross-bearer relations when the claim depends on them ([§5.1](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta51---release-cadence)).

Choose the timing rule by what the recipient needs. An average rate can leave all the events clustered. For coverage of each calendar period, assign dated events to their periods. With successive periods of equal duration and events allowed anywhere in them, the gap can approach twice that duration. Put the first event as early as possible in one period and the next as late as possible in the following period. For a maximum gap, check elapsed time between successive events, including across the boundaries the agreement covers. Additional events can only shorten those gaps. A series of recorded events can therefore establish coverage despite omissions. To infer a violation from a blank, establish that the record would have shown any qualifying event in that interval.

For synchronization, pair the events that belong together and state which times of one allow the other. Equal rates allow different offsets. For a promise from request to receipt, follow the same request through its waits, transfers and processing. Add delays along a sequence. When the parallel results are all required, each remains usable and nothing else is missing, the last arrival determines readiness. Include resource conflicts and count a common delay only once along each path. Separate upper bounds may secure the deadline even if they cannot all occur together. One permitted late outcome refutes a guarantee for that plan. To rule out even a possible timely completion, exclude a timely finish on every feasible course (C.43 §4.5). Compare [two ways of timing the same work](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta54---work-rhythm).

**Was it available before the choice?** Identify the event that made the result usable by this participant. A chain of established dependencies can tell you the order without dates. Connect each sending to the receipt of that very message. Follow the order within each process and the transfers between them. Would a link still hold if the recipient used an earlier copy? Try the other [possible matches](../06-cluster-a-iv-a---signature-stack-boundary-discipline/12-a-6-rel---relation-obtaining-and-individuation-distinguish-o.md#a6rel421---do-the-reports-establish-enough-distinct-occurrences). For what the order alone settles, see [B.1.4 §2.1](../08-part-b---trans-disciplinary-reasoning-cluster/05-b-1-4---specify-order-sensitive-or-temporal-aggregation.md#b1421---two-aggregation-modes).

**Must the clocks agree?** With calibrated rates in one time unit and an unknown fixed origin per clock, add each reading to its clock’s origin to obtain the event time. The origin cancels in a difference on the same clock. Take events A and B with exact readings a and b on different clocks. Subtract the two event times. The delay from A to B is `b − a` plus the second origin minus the first. Subtract `b − a` from both limits on the delay to bound that difference of origins. For a single event observed by both clocks, set the delay to zero. With rounded readings, bound each event time relative to its origin by the interval the reading represents. Give a clock a new origin after a reset.

When do the records establish timely readiness? Include the possibility that the result never became usable if the evidence allows it. For each possible matching in which both events occurred, use the choice as time zero. For finitely many closed rational bounds on time differences, [check that the times fit and find what bounds readiness](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4445---establish-what-controls-the-timing). Discard inconsistent matchings. If B occurs at least three minutes after A, then A must be at least three minutes before B. Write that bound as `A ≤ B − 3`. Follow upper bounds from the choice. If B must occur no later than five minutes after A, add five minutes to any upper bound for A to bound B. If any path reaches readiness, take the tightest upper bound over all such paths. Under these bounds alone it is attainable. If no such path exists, the bounds alone allow arbitrarily late readiness. A negative upper bound proves strict precedence. Zero suffices if simultaneous readiness counts. If the bounds leave out other constraints, check those too before claiming a late arrival is possible. Require at least one account consistent with all the evidence. Rely on timely readiness only if every such account puts it in time.

Optional reference-bearing form:

```text
RhythmAspectClaimContent:
  entityOfConcernRef:
  aspectPredicate: rhythm | cadence | synchronization
  timingReference:
  rhythmWindowRef?:
  intervalStructure?:
  rulePatternCitation?:
  directCouplingRelationDeclarationRef?:
  obtainingCouplingOccurrenceRef?:
  validityWindowRef?:
```

The optional fields appear only when the receiving use relies on them. A PatternID citation identifies the rule used to judge a claim; it is not the coupling relation.

Use this account when cadence or rhythm affects transformation, work planning, comparison, source selection, assurance, coordination or reliance on a claim. When the recipient already has the timing information needed, use it directly.

#### C.27.TA:4.5 - Currentness, Freshness, And Validity Window

**Which report is freshest?** Among comparable updates already received, find the latest generation time. The time elapsed since then is the age of the freshest received update. A late delivery of an older update cannot reduce this age. When a report draws on an earlier observation, date that observation separately. Its age matters for what could have changed since.

**Which report still supports the decision?** Fix what it must establish and until when. Start from the time its information describes. Allow for uncertainty there and for the changes possible up to the required effect. Find the times through which those grounds still hold ([C.27 §3.5](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings)). Intersect the supported times for acting with the times the chooser can actually use the report, allowing for the delay to the effect ([C.27.RTA §4.4.1](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report)). An older, more precise reading can give longer cover ([§5.2](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta52---source-freshness)). A forecast can already guide planning. Reconsider it when the proposal it describes changes (C.43 §4.1.1).

**Can several reports keep one decision open?** If a result can expire or be withdrawn, locate the choice between the start and end of usable access. Both comparisons must hold in the same history. A different report in each history can suffice when the recipient automatically gets a usable result and can act on it. If the recipient has to choose a source first, which one can they rely on given what they know then? If they must judge which reports to trust, [restore what they can tell apart](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence).

**Could all the reports fail the same choice?** Consider finitely many reports that could each justify the action on their own. Each becomes usable once and stays usable through an expiry time. Take the choice as time zero. A report can fail by starting too late or by expiring too early. Try one reason per report. Could all those reasons hold together? If so the set gives no guarantee. If every assignment is impossible, at least one report covers the choice in every history.

There is a shorter test for a fixed assignment of reasons when the possible schedules are closed under taking the earlier time of each event in two schedules and also under taking the later time of each event. This holds when compatible bounds of the form `B ≤ A + d` describe the schedules exactly. For the later times, use the schedule that supplied the later B. Its A can only move later. For the earlier times use the schedule that supplied the earlier A. Its B can only move earlier ([C.44 §4.5](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c4445---establish-what-controls-the-timing)).

1. Establish that a schedule exists. Check that each assigned failure is possible. Then pair each late start with each early expiry. For every pair, is there one schedule in which both failures occur?
2. If any test fails, reject this assignment. If all pass, take one late start. Combine its paired schedules by taking the earlier time of each event. That start stays late in every one, so even its earliest time is late. Every assigned early expiry now occurs.
3. Do the same for each late start. Combine these resulting schedules by taking the later time of each event. Every assigned start is now late and all the early expiries remain early. If the failures are all of one kind, combine their individual schedules directly, taking later times for late starts or earlier times for early expiries.

This proves sufficiency of the pair tests for these reasons under the stated closure conditions. Rejection of one assignment leaves the others to check. Use the actual endpoint rule for each comparison. With several modes, repeat within each mode covering the possible histories. With dependence outside these conditions, a different matching of messages or a missing report, test joint failure on the allowed histories ([§5.2](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta52---source-freshness)).

A rule may independently require a particular edition, a current authorization or a fresh check. Establish provenance, benchmark parity or actual updating separately.

#### C.27.TA:4.6 - Recovery, Stabilization, Inertia, And Effort Over Time

To establish recovery in use, identify the work a disruption would interrupt and what service would let it resume. For recovery under a service agreement, use its criterion. State which condition you are timing. Distinguish return to service from sustained service. For a required stay of duration `h`, find the times from which the condition holds throughout the next `h`. Keep the earliest such time if there is one. If the interval of eligible starts excludes its lower endpoint, give the bound and say whether any proposed start works. A later loss within the required stay rules out a start. With a record ending too soon, return may have occurred while persistence remains open (C.27 §3.5). For total disruption, measure the union of the intervals when the service failed its condition. Establish these intervals from what the parts could supply together. Overlapping local losses can cause a single interruption or leave enough service throughout ([§5.3](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta53---architecture-recovery-timing)).

For effort or inertia, identify when the input could first change the work. Which commitments made earlier still govern what follows? Keep them in the account of actual performance. To assess the effect of changing a rule, compare the courses it could still alter (C.27 §3.3, C.28).

### C.27.TA:5 - Archetypal Grounding

#### C.27.TA:5.1 - Release Cadence

“Run a review every Friday while this plan applies” states the intended workshop rhythm. To establish what actually happened, find the relevant dates and occurrences. Apply [§4.4](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta44---rhythm-cadence-and-synchronization) to a release cadence.

Suppose R14 comprises four full reporting weeks, Monday through Sunday. Operations needs at least one release in each week. Four dated release events, one in each week, show that Operations got that cadence in R14. A total of four alone establishes an average of one per week and leaves their distribution open. A week with no releases defeats the weekly requirement. A blank in a log establishes that absence when the log covers every release in the week.

A support agreement might instead limit the elapsed time between releases to seven days. Consecutive releases on Monday of one week and Sunday of the next meet the one-per-week requirement for those two weeks while leaving thirteen days between releases at the same hour. Two log entries thirteen days apart leave room for intervening releases. To report a breach, establish an interval longer than seven days with no release. A series of confirmed releases spaced at most seven days apart can show coverage even if additional releases went unrecorded. Include releases on either side of R14 when the agreement covers gaps crossing those boundaries.

#### C.27.TA:5.2 - Source Freshness

A benchmark comparison uses a model report from April and a competitor report from June.

Identify what each report needs to be current about for the comparison, the relevant date or edition, and any period over which validity is claimed. April versus June publication dates alone establish neither staleness nor comparability. If no currentness basis is available, retain only the supported dated-report claim. `G.9` and the applicable source, evidence and benchmark patterns govern the separate parity, provenance and reliance questions.

**Which update matters now?** An observation made and reported at noon arrives at 12:08. One made and reported at 12:03 arrives at 12:05. At 12:09 the report received a minute ago describes a nine-minute-old observation. The observation in the earlier arrival is six minutes old. If the first observation supports the limit for twelve minutes from noon and the second for seven minutes from 12:03, the older one covers three minutes ahead and the newer only one.

**Can we rely on the two updates together?** In a separate arrangement a dispatcher must decide at 12:10. One report is usable from 12:08 through 12:10, the next from 12:10 through 12:12, except that both windows can shift together by up to one minute either way. Both endpoints count. The service automatically supplies a valid report whenever either works. No fixed report suffices. With a late shift the dispatcher needs the first, with an early shift the second. Can the first expire too early and the second start too late? That would require the same shift to be both early and late. The two reports together suffice. If the first window could shift earlier while the second shifts later, that guarantee would be lost. With either arrangement return to [§4.5](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta45---currentness-freshness-and-validity-window) if the dispatcher must name the source before learning the shift.

#### C.27.TA:5.3 - Architecture Recovery Timing

For an architectural change, distinguish the time allowed for recovery from the evidence that recovery occurred. In a pump station each maintenance team can meet its own service target by taking its pump offline on demand. Overlapping outages can leave the station short of capacity. The operations service expects a new rule for authorizing outages to reduce hours below required capacity during overlapping outages in R15 compared with the last full cycle under the old rule.

Identify the arrangement in the station independently of its description (A.22, C.30). Compare cycles of equal duration and comparable demand and maintenance load. For the forecast, take the requests for maintenance and work out which outages the new rule could allow together. Include existing commitments. Put the resulting outages on a common time axis. To establish the actual duration of shortfalls, use the recorded or otherwise established outages. During overlaps, compare what the remaining pumps could deliver together with the required capacity. Count each period of shortfall once (§4.6). When could the new rule first change an outage decision? Outages committed earlier can still affect the total. Apply §4.2. A.3.4 concerns the change itself. The following example keeps the questions separate.

```text
TemporalAspectStatementClaimContent:
  entityOfConcernRef: the arrangement for authorizing pump outages in the station operations service.
  entityRulePatternCitation: A.22 plus the applicable C.30 architecture-structure pattern.
  sourceOrUseBoundaryRef?: the C.30 architecture claim supplying this expected recovery-timing assertion.
  claimOrWorkScopeRef?: A.2.6 claim scope for the pump-station operations service in the two comparison cycles.
  aspectPredicate: recoveryTiming. Total time below capacity during overlaps. Fewer hours below required capacity during overlapping outages in R15 than in the last full cycle under the old rule.
  temporalReference: the station’s maintenance cycles, timed from the start of each cycle.
  windowOrInterval: all of R15 and the last full cycle under the old rule. Record separately when the new rule first applied to outage decisions.
  measuredReadingRef?: hours below required capacity during overlapping outages in each cycle, including the last full cycle under the old rule, if measured under C.16.
  directRelationDeclarationRef?: A.3.4 transformation declaration, if that relation is current.
  obtainingRelationOccurrenceRef?: omitted here; the expected reduction is not an obtaining transformation occurrence.
  receivingUseRulePatternCitation: A.3.4 for bounded transformation, C.30 for selected architecture structure, and the evidence/result pattern for an observed effect.
  validityOrCurrentnessCondition?: forecast for the specified authorisation arrangement, demand, available capacity and maintenance load.
  refreshOrReopenCondition?: reassess the forecast if those conditions, the outage commitments or the applicable rule change before R15 closes.
  blockedLocalOverread: compare shortfalls under comparable demand. To attribute a difference to the rule, establish which decisions it could affect and what would have happened under the alternative (C.28).
```

#### C.27.TA:5.4 - Work Rhythm

“Each approval follows its corresponding review” states relative order even without a calendar date ([§4.1](54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta41---definition)). A deadline adds a different constraint.

A review service promises a final answer within two elapsed days of submission. Two reviewers work in sequence. To state the service's timing claim, follow the same request from submission through receipt, handoff and delivery of the final answer. Even if each reviewer answers within two days of receiving it, the final answer can arrive four days after submission. Suppose the first reviewer receives the request at submission, each reviewer finishes within one elapsed day of receiving it, and the transfers to the second reviewer and to the final recipient are immediate. The two one-day bounds then cover the entire promised interval. Waiting before the first stage or after the second has to fit that same interval. For a completed review, the times established for actual submission and delivery can give the duration directly.

A turnaround commitment allows irregular arrivals and deliveries. If the question concerns the rhythm of the work, identify the events meant to recur and the relation their timing must preserve. For example, a second review scheduled before the next publication depends on the phase of the first handoff within each publication cycle. Check that relation over the cycles covered by the claim.

If the agreement instead gives each reviewer two days from receipt, assess the two obligations on their respective intervals. If the task is to establish synchronization, recover the relation the work requires between the events. An account of how the participants bring about that timing also needs grounds for the coordinating mechanism.

### C.27.TA:6 - Bias-Annotation

**Onto, Prag, Epist, Arch, Gov.** A rhythm can lose its bearer or reference in retelling. A date can be mistaken for permission or evidence. An interval can be mistaken for a measurement, transformation or law of change. Recover the missing relation before drawing the stronger conclusion.

### C.27.TA:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-C27TA-1` | The result identifies the bearer or claim, temporal property, and reference and extent needed to interpret it. A window is required when the asserted claim depends on that window. A materialized result has claim content in a `C.2.1` episteme. |
| `CC-C27TA-1a` | No generic context value is required. Measurement, effective scheme or scope, selected Structure, source or use boundary, local-use condition, currentness, reopen, coupling, direct relation, PatternID citation, and blocked overread appear only when that value matters to the claim, its grounds or its use. |
| `CC-C27TA-2` | The aspect label is a predicate or qualifier in claim content, not an identified temporal-aspect object, and the statement distinguishes the positive claim from C.27 adequacy. |
| `CC-C27TA-3` | When present, PatternID citations are ordinary rule locators. Any direct relation uses a separate declaration reference and cites an obtaining occurrence only after its own predicate passes. |
| `CC-C27TA-4` | Rhythm or cadence claims identify recurrence or order and its timing basis. Observational claims retain their observation window; general or planned rules retain their applicability. Cross-bearer fields are needed when the receiving use depends on that relation. |
| `CC-C27TA-5` | Currentness or freshness claims add a source-use boundary, currentness, refresh, or reopen condition only when it changes the receiving use. |
| `CC-C27TA-6` | Recovery, stabilization, inertia and effort-over-time claims retain the starting event, timing reference and extent required by their meaning. Further disturbance, measurement, effort, relation and rule fields are conditional on the receiving use. |
| `CC-C27TA-7` | The claim does not infer evidence, permission, value, gate passage, work completion, causal use, or a relation occurrence from a temporal predicate. |
| `CC-C27TA-8` | Measurement construction, dynamics laws, transformations, work, benchmark parity, and source or evidence use stay with their direct patterns; publication occurrence, form, and carrier do not reidentify unchanged claim content. |

### C.27.TA:8 - Common Anti-Patterns

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Cadence without bearer | "Weekly cadence" appears without saying what has the cadence. | Identify the bearer, recurrence and timing reference, with the observation period or applicability needed by the claim. |
| Unqualified currentness | A source is called current without saying as of when or for which use. | Identify the source, relevant reference time or edition and currentness basis; specify a validity period only if one is claimed. |
| Recovery without an adequate temporal claim | "Recovery improved" omits the bearer, starting event or relevant duration. | State those values and the comparison that supports improvement; add measurement or other relation details as needed. |
| Rhythm as value | A rhythm is treated as good by default. | Use the direct value, assurance, quality, or proxy pattern for those separate claims. |
| Timing as transformation | A time window is treated as if it specified the change. | Use `A.3.4` for the transformation relation and C.27.TA for the temporal aspect. |

### C.27.TA:9 - SoTA-Echoing

| Source family | Contribution to C.27.TA | FPF decision |
| --- | --- | --- |
| [Yates et al., *Age of Information*](https://arxiv.org/abs/2007.08564) and [Liška et al., *Report Actionability Lifetime*](https://doi.org/10.3390/computation14120331) | The age of the freshest update uses its generation time. How long a report helps depends on uncertainty, change and the decision. | Keep both questions in §4.5. For a guarantee derive the time from supported bounds. A distribution of lifetimes answers a different question. |
| [Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, pp. 558–559](https://lamport.azurewebsites.net/pubs/time-clocks.pdf#page=2) and [Dechter, Meiri and Pearl, *Temporal Constraint Networks*, §3](https://cse.unl.edu/~choueiry/Documents/DechterMeiri-AIJ.pdf#page=9) | Process order and message transfers establish precedence. Bounds on time differences can establish how late an event could have occurred. | In §4.4 establish the event matches first. Carry the same clock origin through every reading it governs. Neither kind of order by itself establishes use. |
| Control and model-predictive practice | Horizons, constraints, update intervals, and feedback timing are distinct from the controlled object and the control law. | Express temporal aspects as predicates or qualifiers in claim content; use `A.3.3`, evidence, and control-related patterns for models and control claims. |
| David Deutsch and Chiara Marletto, "Constructor theory of time" (`arXiv:2505.08692v3`). | A task or transformation specification need not itself specify duration or the internal course of performance; duration and dynamics can be recovered through timer and clock relations among attributes. Reopen this row if a later version changes the task/duration/timer/clock separation used here. | Require C.27.TA temporal aspects to name bearer and temporal reference. Use `A.3.4` for the transformation, `A.3.3` for dynamics episteme, and C.27 for an unresolved temporal-adequacy question that changes the receiving use. |
| Dynamic treatment regimes and policy evaluation | Intervention timing, follow-up interval, policy window, and outcome window must be separated before causal or policy claims are made. | Use C.27.TA for temporal windows; use `C.28` and evidence patterns for causal-use and policy claims. |
| Object-centric process and event-log practice | A scalar throughput or latency can hide multiple bearers, event types, and interaction windows. | Name the EntityOfConcern, temporal predicate, and temporal reference before using a rate, cadence, or trajectory across objects. |
| Rhythm and synchronization research | Recurrence, phase relations and coupling distinguish temporal properties; empirical claims also depend on the observation interval. | State the bearer, timing reference and extent appropriate to the claim. Resolve an adequacy or other subject question through C.27 or its direct pattern when that question remains open. |

### C.27.TA:10 - Consequences

Once the interval is clear, the parties can agree on the timing and still disagree on whether it was met or can be repeated. §4.3 locates the further results they may need.

### C.27.TA:11 - Relations

- **Builds on:** `E.24`, `A.6.5`, `A.7`, `C.2.1`.
- **Coordinates with:** `C.27`, `A.3.4`, `A.3.3`, `A.15.2`, `A.15.1`, `C.16`, `C.28`, `G.9`, evidence, source, assurance, refresh, and publication patterns.
- **C.27 consumer boundary:** `C.27` assesses the temporal claim for its receiving use while preserving its bearer, predicate, timing, coupling and currentness conditions. Use an episteme or `C.2.1 ClaimAddress` when the receiving relation depends on that identity; an ordinary adequate explanation does not require a separate temporal-aspect record.
- **Used by:** patterns that need a positive temporal-aspect claim without making a temporal-claim adequacy judgement.

### C.27.TA:End
