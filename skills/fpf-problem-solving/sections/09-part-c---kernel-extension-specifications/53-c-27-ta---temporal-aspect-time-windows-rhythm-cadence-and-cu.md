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

**First result.** A practitioner can state the timing claim: “CheckoutSystem-1 released at least once in each reporting week of R14.” This gives a colleague a criterion to apply. To report that it was met, check the release events against those weeks as in section 5.1.

Use the full statement only for references or qualifications on which the conclusion depends (§4.2). For the methods that use it see §4.3. For a fact that might arrive too late to guide action, use [C.27.RTA](54-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence). Stop at ordinary wording when the timing makes no practical difference.

### C.27.TA:1 - Problem Frame

“The crew will check weekly” gives the intended cadence. “Weekly checks suffice to detect loss of alignment” also depends on what could happen between checks. Which recurrence rule (§4.4)? One check in each calendar week permits a gap of thirteen days (§5.1). An eight-day loss can go unseen. Compare the longest gap with how long the event remains visible (C.44 §4.5). To infer alignment throughout from spot readings, use C.27 §3.5.

### C.27.TA:2 - Problem

A cadence can lack a bearer, a freshness claim a reference date and a recovery estimate a starting event. Effort, inertia and residue can refer to different objects. A deadline for a transformation can leave open how to achieve it.

### C.27.TA:3 - Forces

The same word can call for a simple calendar reference in one task and a measured duration in another. A local note can suffice today while a later use needs the conditions for renewal. State the timing before deciding what else to model.

### C.27.TA:4 - Solution

#### C.27.TA:4.1 - Definition

A temporal-aspect claim says that an object or claim has a time-bearing or order-bearing property. Its temporal reference and extent must make that property interpretable: these may be a dated interval, a duration from an event, or a relation among recurring event types. For example, "each approval follows its corresponding review" specifies relative order without selecting a calendar window. A separate adequacy judgement under `C.27` is needed only when its answer could change the receiving use.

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

Add the remaining fields only when their values change the claim or receiving action. PatternID citations identify applicable rules. A claim about another direct relation needs that relation's declaration; an assertion of an obtaining occurrence also needs its actual participants and conditions. Scheme, scope, Structure, source and use references retain the identity and conditions defined by their respective patterns.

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

A rhythm or cadence claim needs its bearer, recurrence or ordering property and timing reference. An empirical assertion such as a weekly cadence observed during R14 also needs that observation window. A planned rule such as "run a review every Friday while this plan applies" can state its recurrence and applicability directly. Add phase, synchronization, entrainment or other cross-bearer relations when the claim depends on them.

Choose the timing rule by what the recipient needs. An average number of occurrences per week, at least one occurrence in each calendar week, and a maximum seven-day gap answer different questions. For weekly coverage, place dated events in their reporting weeks. For a gap limit, check successive events, including gaps across either end of the period if the agreement covers them. When a missing record is meant to establish a missed occurrence, check which events the recording procedure covers. A plan supplies the intended timing and can be used to schedule work.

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

A plain "release cadence" or "workshop rhythm" may remain ordinary prose. It needs C.27.TA when cadence or rhythm changes transformation, work planning, benchmark, source, assurance, coordination, or claim-use decisions.

#### C.27.TA:4.5 - Currentness, Freshness, And Validity Window

**Which report is freshest?** A delay can reverse the order. Suppose an observation made at noon arrives at 12:08. One made at 12:03 arrived at 12:05. At 12:09 the latest arrival concerns the older observation. If updates were generated at observation, the freshest received update is six minutes old.

**Which report still supports the decision?** Fix what it must establish and until when. In [C.27 §3.5](52-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings), suppose the noon reading leaves twelve minutes of cover. The later, less precise reading leaves seven minutes from 12:03. At 12:09 the older one still covers three minutes ahead. The newer one covers only one. To act on either, check when it became usable by the person or device choosing and how long the action takes (C.27.RTA §4.4.1).

Return to the intended use. A registry entry confirmed on 3 June may need a validity rule or a fresh check for 4 June. Name a source, edition, validity period, condition for review or refresh when the conclusion depends on it. Establish provenance, benchmark parity or actual updating separately.

#### C.27.TA:4.6 - Recovery, Stabilization, Inertia, And Effort Over Time

For recovery, stabilization, inertia or effort over time, identify the bearer and property, then recover the relevant starting event, timing reference and duration or observation interval. State the extent supported. Use C.27 when an unresolved question about the claim's adequacy changes the receiving action; a sufficient temporal-aspect claim can finish here.

Add the disturbance or starting condition, measured reading, effort, resistance, residue, inertia relation, rule citation, or direct-relation reference when the receiving use needs that distinction.

### C.27.TA:5 - Archetypal Grounding

#### C.27.TA:5.1 - Release Cadence

Suppose R14 comprises four full reporting weeks, Monday through Sunday. Operations needs at least one release in each week. Four dated release events, one in each week, establish that requirement for R14. A total of four alone establishes an average of one per week and leaves their distribution open. A week with no releases defeats the weekly requirement. A blank in a log establishes that absence when the log covers every release in the week.

A support agreement might instead limit the elapsed time between releases to seven days. Consecutive releases on Monday of one week and Sunday of the next meet the one-per-week requirement for those two weeks while leaving thirteen days between releases at the same hour. Two log entries thirteen days apart leave room for intervening releases. To report a breach, establish an interval longer than seven days with no release. A series of confirmed releases spaced at most seven days apart can show coverage even if additional releases went unrecorded. Include releases on either side of R14 when the agreement covers gaps crossing those boundaries.

#### C.27.TA:5.2 - Source Freshness

A benchmark comparison uses a model report from April and a competitor report from June.

Identify what each report needs to be current about for the comparison, the relevant date or edition, and any period over which validity is claimed. April versus June publication dates alone establish neither staleness nor comparability. If no currentness basis is available, retain only the supported dated-report claim. `G.9` and the applicable source, evidence and benchmark patterns govern the separate parity, provenance and reliance questions.

#### C.27.TA:5.3 - Architecture Recovery Timing

For an architectural change, distinguish the time allowed for recovery from the evidence that recovery occurred. In a pump station each maintenance team can meet its own service target by taking its pump offline on demand. Overlapping outages can leave the station short of capacity. The operations service expects a new rule for authorizing outages to reduce hours below required capacity during overlapping outages in R15 compared with the last full cycle under the old rule.

Identify the arrangement in the station independently of its description (A.22, C.30). Compare cycles of equal duration and comparable demand and maintenance load. When could the new rule first change an outage decision? Outages committed earlier can still affect the total. Apply §4.2. A.3.4 concerns the change itself. The following example keeps the questions separate.

```text
TemporalAspectStatementClaimContent:
  entityOfConcernRef: the arrangement for authorizing pump outages in the station operations service.
  entityRulePatternCitation: A.22 plus the applicable C.30 architecture-structure pattern.
  sourceOrUseBoundaryRef?: the C.30 architecture claim supplying this expected recovery-timing assertion.
  claimOrWorkScopeRef?: A.2.6 claim scope for the pump-station operations service in the two comparison cycles.
  aspectPredicate: recoveryTiming. Fewer hours below required capacity during overlapping outages in R15 than in the last full cycle under the old rule.
  temporalReference: release train cycle.
  windowOrInterval: all of R15 and the last full cycle under the old rule. Record separately when the new rule first applied to outage decisions.
  measuredReadingRef?: hours below required capacity during overlapping outages in each cycle, including the last full cycle under the old rule, if measured under C.16.
  directRelationDeclarationRef?: A.3.4 transformation declaration, if that relation is current.
  obtainingRelationOccurrenceRef?: omitted here; the expected reduction is not an obtaining transformation occurrence.
  receivingUseRulePatternCitation: A.3.4 for bounded transformation, C.30 for selected architecture structure, and the evidence/result pattern for an observed effect.
  validityOrCurrentnessCondition?: valid only while the same selected structure, release train, and conflict indicator remain in force.
  refreshOrReopenCondition?: reopen if the conflict indicator worsens, the release train changes, or the selected structure changes before R15 close.
  blockedLocalOverread: to assess the effect, compare actual shortfalls under comparable demand and identify which outages the rule changed.
```

#### C.27.TA:5.4 - Work Rhythm

A review service promises a final answer within two elapsed days of submission. Two reviewers work in sequence. To state the service's timing claim, follow the same submission from receipt through the handoff to the final answer. Even if each reviewer answers within two days of receiving it, the final answer can arrive four days after submission. Suppose the first stage starts at submission, each stage takes at most one elapsed day, and the transfers to the second reviewer and to the final recipient are immediate. The two one-day bounds then cover the entire promised interval. Waiting before the first stage or after the second has to fit that same interval. For a completed review, the agreed submission and delivery times can give the duration directly.

A turnaround commitment allows irregular arrivals and deliveries. If the question concerns the rhythm of the work, identify the events meant to recur and the relation their timing must preserve. For example, a second review scheduled before the next publication depends on the phase of the first handoff within each publication cycle. Check that relation over the cycles covered by the claim.

If the agreement instead gives each reviewer two days from receipt, assess the two obligations on their respective intervals. If the task is to establish synchronization, recover the relation the work requires between the events. An account of how the participants bring about that timing also needs grounds for the coordinating mechanism.

### C.27.TA:6 - Bias-Annotation

**Onto, Prag, Epist, Arch, Gov.** A rhythm can lose its bearer or reference in retelling. A date can be mistaken for permission or evidence. An interval can be mistaken for a measurement, transformation or law of change. Recover the missing relation before drawing the stronger conclusion.

### C.27.TA:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-C27TA-1` | The result identifies the bearer or claim, temporal property, and reference and extent needed to interpret it. A window is required when the asserted claim depends on that window. A materialized result has claim content in a `C.2.1` episteme. |
| `CC-C27TA-1a` | No generic context value is required. Measurement, effective scheme or scope, selected Structure, source or use boundary, local-use condition, currentness, reopen, coupling, direct relation, PatternID citation, and blocked overread appear only when changing that value could change the claim or receiving action. |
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
