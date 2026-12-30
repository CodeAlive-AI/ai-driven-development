## MNT.4 - Monitor and Interpret System Condition for Maintenance

> **Type:** Method
> **Status:** Stable

### MNT.4:1 - Problem frame

Use this pattern when a measurement, inspection or prediction needs interpretation for a maintenance question. A dashboard turns red, but the planner needs to know what changed, how much confidence to place in the signal and whether it changes a decision.

Return a qualified account of current condition, and of future condition only when a forecast is needed and supported. An existing adequate account can complete the request. Selecting the intervention belongs in [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md); procuring or redesigning the monitoring arrangement is a different question unless its deficiency prevents the present answer.

### MNT.4:2 - Problem

A value without its measurand and operating conditions can be misleading. Measurements at different loads or locations may not be comparable. Missing samples can disappear into an apparently smooth trend. A remaining-life estimate can conceal assumptions about future duty that operation will not satisfy.

Even a well-performing predictor can be a poor maintenance arrangement if nobody can interpret the alarm or obtain a feasible response before the relevant deterioration.

### MNT.4:3 - Forces

Sensitive alarms reveal earlier changes but can increase false positives and disruptive investigations. Averaging can reduce random variation and obscure short events. A shared drift can persist. More sampling can improve discrimination but burden storage, interpretation and access. The choice depends on the failure mechanism, time available for action and consequences of both missed and unnecessary responses.

### MNT.4:4 - Solution

Name the condition question first. Identify the functioning or failure concern and what a different answer would change. A request to interpret today's alarm can often be answered from existing observations; it does not automatically justify a new monitoring programme.

Trace the displayed quantity back through any aggregation or substitution to the samples and the instrument or inspection that supplied them. Check the instrument history and the operating record for that interval. State what is measured, the unit and relevant measurement location, method, sampling window and operating state. Establish instrument and inspection limitations that can change interpretation. A vibration trend under changing speed needs a comparison appropriate to that change; the same displayed number does not establish comparable condition.

Find the relevant reference: an applicable baseline, a specialist interpretation, a known operating relation or a justified threshold. Distinguish an action threshold from an instrument's display range or a convenient colour band. Preserve the basis for the threshold and the action it is intended to support. Numerical limits for a real machine come from the applicable equipment and use evidence, not this framework's examples.

Reconcile conflicting channels by their subject and conditions before averaging them. A local temperature rise and a vibration change can concern different mechanisms. A sensor replacement can explain a discontinuity. Missing data can mean a lost measurement, a stopped machine or an unobserved interval; choose only the interpretation that the available evidence supports.

Could the equipment in its earlier state still give this reading? Use the applicable relation to express both readings under comparable operating conditions, carrying its limits and uncertainty through the conversion. Allow the instrument, duty and ordinary variation to change together as far as the evidence permits. If the earlier condition could still give the observation and you need to establish whether the condition changed, compare the readings predicted for the earlier state and for plausible changed states across available measurement points and permitted operating conditions. Seek a comparison in which their possible readings separate after allowing for uncertainty. If they overlap, identify what each result could still exclude. Excluding the old condition alone leaves the cause open.

For a claim about the equipment or service, identify what connects the measured point to the required function. Consider configurations in which the instrument would give the same indication with different delivery to the receiver. Follow the branch, valve state or operating mode that distinguishes those configurations if it affects the answer or its grounds. A measurement at the point of delivery, or a supported bound valid in every relevant configuration, can already decide a threshold question. A mean over an interval can answer a mean limit while leaving a short excursion unresolved.

Return three claims separately where needed: what was observed, what condition is inferred and what is forecast. For a forecast, state horizon, future-duty assumptions and uncertainty relevant to the decision. If those assumptions do not cover the planned duty, limit the forecast's use instead of presenting its central estimate as a deadline.

Use the operating rules, agreements and monitoring assignment to identify what the observations must establish, on what equipment, in which states and over what periods. Provide the prescribed coverage, including any specified timing. Check what that monitoring can actually detect and identify any gaps in the evidence for the finding. For optional monitoring, take a comparison that could change the finding, its grounds or the response. Work back from when the result is needed, allowing for interpretation and any intervention (MNT.2 §4.1). Compare what can be established or done in time, including the work that a new reading would displace. A technically improved predictor needs a maintenance-use gain to justify deployment. Conversely, a simple repeat measurement can be valuable when it cheaply distinguishes a changed instrument from a real deterioration.

Complete the condition account with its supported interpretation, material limits and response or return point. If the interpretation is adequate for the receiving question, stop. A condition account can recommend returning to diagnosis without prescribing a particular repair. For consequential assurance, examine the measurement's applicability and the reasoning that connects it to the claim, using [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) and [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) at the required scope.

### MNT.4:5 - Archetypal Grounding

For PS17 in configuration C41, the constructed question is whether today's vibration increase is a comparable condition change or merely a changed observation. The existing setup measures radial vibration velocity at the same marked bearing-housing point, with the same mounted sensor, frequency band and 60-second RMS window. The three observations below share the specified 1,450 r/min operating point, flow and temperature range. The supplied measurement account finds no sensor or mounting change. Its comparison bounds include the relevant measurement limitations; the healthy reference also includes the observed variation under those operating conditions. These are teaching premises, not equipment limits or statistical confidence intervals.

| Observation at 1,450 r/min | RMS velocity, mm/s | Supplied comparison bounds, mm/s |
| --- | --- | --- |
| Applicable healthy reference | 1.0 | 0.8–1.2 |
| Earlier comparable observation | 2.4 | 2.3–2.5 |
| Today's observation | 3.0 | 2.9–3.1 |

Today's lower comparison bound, 2.9, exceeds both the healthy upper bound, 1.2, and the earlier upper bound, 2.5. Under this supplied basis, ordinary healthy variation or the stated measurement limitations do not explain the change. The qualified condition conclusion is an abnormal and increasing vibration at this bearing location under the compared duty. That is not, by itself, a unique diagnosis of bearing damage or a remaining-life estimate. [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) combines it with the existing diagnostic evidence and consequences to select a response.

Now change only the speed to 1,750 r/min within a second operating point already covered by the case's specialist comparison map. That map says to divide this point's indicated velocity and comparison bounds by 2 to compare them with the 1,450 r/min reference. The new reading is 6.0 mm/s, with supplied bounds 5.8–6.2. Conversion gives 3.0 and 2.9–3.1: the raw doubling does not establish further deterioration, while the abnormal condition relative to the healthy reference remains. The map is a supplied relation for these two points, not a general speed law or permission to operate at the second speed. Without an applicable relation, keep 6.0 as an observation at the new speed. If the required finding or response depends on that comparison, seek an applicable conversion or a directly comparable observation. Seek specialist interpretation when it is needed.

In a different branch, the dashboard predicts “30 days remaining” using an assumed steady duty. Operation proposes a materially heavier cycle next week. The forecast cannot settle that use without an applicable relation. The team can still report today's observed condition and the forecast limitation; it need not invent a new life model to give that smaller answer.

At programme scale, a proposed online monitor is compared with the existing periodic inspection by what response each alarm permits. A higher prediction score alone does not answer whether service loss, unnecessary interventions or total effort will improve.

### MNT.4:6 - Bias-Annotation

Visible channels draw attention away from unmeasured mechanisms and missing intervals. A precise numerical forecast can appear more authoritative than an experienced but qualified interpretation. Preserve what each source can support, including relevant counter-observations.

### MNT.4:7 - Conformance Checklist

Is the condition question clear? Are measurand, operating context and comparison basis adequate for the inference? Are observations, inferred condition and forecasts distinguishable? Are missing data, uncertainty and future-duty assumptions retained where they change use? Does the observation or a supported relation cover the location, time and use the recipient is judging? If a new reading was commissioned, can its performance be established? When the order is only for an answer, a sufficient existing observation can finish it.

For discretionary monitoring, weigh what the observations can resolve against the full burden. Provide separately required coverage.

### MNT.4:8 - Common Anti-Patterns and How to Avoid Them

A dashboard colour is treated as a diagnosis. Recover the observed quantity, reference and supported inference. A remaining-life estimate becomes a guaranteed repair deadline. Recover its future-use assumptions and uncertainty before using it for scheduling.

An alarm programme is judged only by prediction accuracy. For a proposed expansion, compare the supported consequences under each arrangement, including response delay and unnecessary interventions. To report the effect an expansion actually had, use evidence from its introduction and a suitable comparison.

### MNT.4:9 - Consequences

The recipient can use the interpreted condition to answer the maintenance question. Existing evidence can close a question quickly. Some stronger forecasts remain unavailable, and the cost of that limit becomes visible without invalidating the observations that are already useful.

### MNT.4:10 - Architectural Rationale

Monitoring and interpretation are kept together because the maintenance value lies in the interpreted condition, not collection alone. Intervention selection remains separate so that the same condition account can support different policies, operating restrictions or maintenance choices.

Select a new monitoring arrangement by its contribution to the intended maintenance use. Apply that test to any increase in data volume or autonomy.

### MNT.4:11 - SoTA-Echoing

For the question “Does this monitoring arrangement improve the maintenance decision?”, this pattern adapts the consequence-oriented evaluation line in Dadfarnia, Sharp and Herrmann's 2025 review. Against prediction-score-only comparison, the Method uses the alarm-to-action and full-burden reasoning in the Solution and programme example. This accepts the effort of connecting signals to actual maintenance outcomes while allowing an adequate existing interpretation to finish. The review reports results from heterogeneous settings. They establish neither a gain for every maintenance use nor a requirement to run a new study for each one. Reopen when the failure, operating duty, observation process or feasible response changes. See [NIST's publication and source return](https://www.nist.gov/publications/comprehensive-evaluations-condition-monitoring-based-technologies-industrial).

### MNT.4:12 - Relations

[MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) supplies required functioning, [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) distinguishes failure and causal claims, and [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) consumes condition for the current intervention choice. [MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md) can use it to reopen policy. [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) establish whether an indicated response is feasible. [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) and [MNT.14](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md) compare the worth of monitoring at programme and Method scale. [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md), [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) govern measurement, evidence and conditional evidence demands.

### MNT.4:End
