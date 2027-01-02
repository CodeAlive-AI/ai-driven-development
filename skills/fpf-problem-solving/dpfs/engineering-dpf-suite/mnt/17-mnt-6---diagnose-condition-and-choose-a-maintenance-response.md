## MNT.6 - Diagnose Condition and Choose a Maintenance Response

> **Type:** Method
> **Status:** Stable

### MNT.6:1 - Problem frame

Use this pattern when current condition raises a maintenance choice: repair, replace, adjust, inspect, defer, restrict use or stop. The first suspected cause has attracted a repair proposal, but the practitioner needs to know whether it is the supported and feasible response.

Return the diagnosis needed for that choice and a recommendation or selected maintenance response with its limits. A recommendation is a finished result when it adequately answers the request. Selecting an intervention does not establish its permission, perform it or demonstrate restored functioning.

### MNT.6:2 - Problem

Diagnosis can become either premature certainty or an endless search. A plausible cause triggers the first familiar repair; alternatively, advice is withheld until every possible root cause is eliminated. Both lose the practical question: which remaining uncertainty changes what should be done now?

A technically effective repair can also be worse than another response when access, support, service loss or intervention-induced faults are considered.

### MNT.6:3 - Forces

Waiting may allow deterioration or loss of service; acting early may waste useful life and create new faults. More diagnosis can narrow the choice but delay a necessary response. A reversible restriction can preserve useful operation while reducing demand, but only within its supported and permitted envelope. Compare these consequences without treating urgency as evidence of either cause or authority.

### MNT.6:4 - Solution

Identify the choice at hand and the time horizon set for it or, if still open, how far ahead the consequences matter. If the duty is unclear, trace which service could fail, where, when and for whom (MNT.1 §4). Establish the function at issue, the equipment’s present state and what is known about the failure. Use adequate evidence already available before asking for more. Separate the diagnosis supported now from the stronger causal account that may remain unresolved.

Recover which decision the recipient has left open. To assess a specified response, judge it against the required use. If the practitioner must recommend or select among responses, form the alternatives that can answer this case. Include retaining the present arrangement, deferring with stated conditions, restricting operation, targeted inspection and stopping when they are plausible responses. If the scope of repair or replacement is open, [MNT.1 §4](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md#mnt14---solution) helps identify which parts or assemblies can be restored or exchanged. These options can differ in the support they require, downtime and risk of recurrence. A candidate without the means or authority to carry it out can remain a recommendation, but it is not a feasible immediate act.

Compare the alternatives at the same required use. Explain what failure or condition each addresses, the consequence of delay, the expected intervention effect and its material uncertainty. Include disturbance, introduced defects, access, support, service loss and later restoration. Show separately any breach of an operating limit or commitment and any loss that those affected cannot accept, even when average cost favours the alternative.

Could another explanation of the fault change the choice? If all plausible mechanisms justify the same bounded response, give that response with its supported explanation. If the response would fail under some mechanisms or the comparison would favour a different response, find out which observation or response to a change could settle that choice in time (MNT.3:4.1). Use a sufficient result already available, or identify the evidence or interpretation a qualified provider must obtain.

**What if waiting for the diagnosis would take too long?** Work back from the time service is needed. Compare the prerequisites of the remaining responses. Look for work they can share and for separate preparation that keeps a fallback available. Check whether the investigation and preparation can proceed together with the same people, access and equipment. Find when the choice will first commit a resource, change the equipment or close off another response. If the report has yet to arrive then, what could the person in charge still do? A plan that depends on a report can include a time to stop waiting and a response justified on the evidence then available. Include the burden of preparing that response and anything the preparation could prevent you from learning.

**How late can we decide to stop waiting?** At a proposed time with no useful report, start from the work already done. Who can end the investigation? When can the same people and equipment actually turn to the alternative? Follow that response through preparation, intervention, verification and permission to resume. Include outstanding effects of the interrupted work and the service due while it stops. Cover all circumstances that can still look alike to the person deciding. Also check the reports that could arrive **before** that time. Which course could the recipient then follow with the preparation already in place? At the decision time itself, establish whether the report or the instruction to stop takes precedence. A late result can guide a later decision without making it possible to wait for this one.

For a fixed sequence of non-overlapping steps with known durations and continuous availability, subtract the remaining durations from the service deadline. Include the time from the decision to actual release of any resource needed next. Starting by the resulting time suffices if the response is authorised and effective throughout and the boundary is allowed. Starting later misses the deadline for that sequence. If durations are only upper bounds, the subtraction gives a sufficient margin. Before ruling out a later decision, establish a possible course for that decision that would miss the deadline. Finishing exactly at an excluded boundary already misses it.

If preparation can overlap the investigation, charge only what still has to elapse. Where stopping changes the subsequent work, compare it with finishing the step. For each option, use the release time and remaining work of **that same option**. With restricted access, work back through the available windows ([MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md#mnt74---solution)). A feasible time need not be the last one, and an open window may have no last instant. On a finite timetable try later decisions first. A limit for one plan leaves other preparations and fallback arrangements to compare ([§5](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt65---archetypal-grounding)).

Which options would waiting keep open? Reconsider the timing if a change would erase evidence needed for an investigation ([MNT.3 §4.1](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md#mnt341---how-far-should-the-diagnosis-go)).

Use [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) where support and operation can change feasibility. If evidence of applicability is still due, distinguish [a recommendation for a future opportunity](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt65---archetypal-grounding) from permission to act now. If no feasible alternative preserves the required use, show what rules out the alternatives. For a service shortfall, identify when and whom it could affect under each response as far as the evidence permits. A shared limit can exclude serving everyone before you know who would go without (MNT.15 §4). Take the conflict to those who can change the relevant arrangements or design.

In terms the recipient uses, say what to do or recommend for the unit and configuration, under which conditions, what warrants the response under the requested criterion and what would reopen the choice. If no single response works in every remaining situation, group cases by what the person or service entrusted with choosing can tell before commitment. Seek one feasible response for each whole group, including cases with no report. Full diagnosis can still be unnecessary (MNT.3 §4.1). A standing authorization may let the executing service apply the agreed rule directly. Check that the chosen response reaches a performer with the necessary means and authority in time to carry it out. Report any uncertainty or condition the recipient needs to judge or carry out the response, along with any findings due separately. If the request is for advice and the answer is adequate, stop.

For performance of a selected intervention, carry the selected scope to [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) and MNT.9. When an operative requirement is disputed, appraise its merits separately: the protected party, relevant harm, baseline and marginal protection, whole burden and displaced harm matter. Preserve present force while the authorized holder considers an amendment. A maintenance recommendation does not amend that requirement.

### MNT.6:5 - Archetypal Grounding

For PS17 in configuration C41, the constructed decision is how to meet the required normal duty after the next planned outage, not how to guarantee an indefinite bearing life. [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) supplies the abnormal, increasing condition account; vibration magnitude alone does not choose replacement. The case additionally supplies an existing machine-specific inspection and diagnostic account identifying a localized defect in the installed bearing's rolling contact. Its relevant mounting and lubrication findings support replacement under the unchanged design basis rather than correction of an ongoing mounting or lubrication defect. These are diagnostic premises for this teaching case, not conclusions obtainable from the three vibration values alone.

The operating assessment permits this unit to run at lower duty for the two days until the planned outage. It can meet the full present district heating demand under those conditions. During the outage the separate allowance in XRI-09 covers up to four hours of reduced capacity with the specified fallback. At the end of that window normal demand returns and exceeds what the temporary lower duty can supply. If the outage moves, check whether the operating assessment and the expected demand still allow the lower duty until shutdown. The time to bearing failure remains uncertain. The arrangement depends on staying within the stated condition and protection limits. Reconsider operation immediately if any of those limits can no longer be met.

| Live response | Effect and consequence under the supplied case conditions | Place in the answer |
| --- | --- | --- |
| Continue unrestricted use without intervention | Leaves the diagnosed defect in place, while the available condition assessment does not support unrestricted normal-duty use over the receiving period. | Does not provide a supported answer to the required use. |
| Use the permitted temporary restriction | Reduces the present demand on the affected unit and meets current service needs within its supported conditions; it neither removes the defect nor supplies the later normal duty. | A usable bridge to the outage, not a substitute for restoration. |
| Replace the applicable bearing at the planned outage | Removes the identified local defective component. With 90 minutes of preparation completed before shutdown, the plan in [MNT.7 §5](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md#mnt75---archetypal-grounding) needs 225 minutes against a 240-minute limit. This includes testing, hand-back, return to the required capacity and 30 minutes for contingency. Replacement introduces intervention risk and still needs applicable parts, protected work and functioning verification. | The supported restoration recommendation, conditional on those operative requirements. |
| Stop immediately | Avoids further running of the affected unit but causes service loss that the permitted bridge avoids under the present facts. | Not the preferred present response; return to the operating/protection decision if the bridge loses its supported conditions. |

The temporary restriction covers the two days before the outage. Replacement addresses the identified defect and can fit the window before normal demand returns. The vibration trend alone would not identify that remedy. The available window alone would not establish the need for it. The planner recommends using the temporary duty until the outage and replacing the bearing then. The replacement recommendation depends on receiving the required specialist confirmation for R607 in time and meeting the other conditions of the work. This completes the advice while confirmation is still outstanding. If the team cannot use the part or the window, reconsider how to provide the service. The operating assessment gives no basis for extending the temporary restriction.

The diagnosis supports removing the present defect. Its cause remains open. Even if a comparison were to show that this bearing deteriorated unusually early, that finding alone would establish neither the cause nor whether replacement would prevent recurrence. Narrow the recommendation to the restoration the evidence supports. Verify the resulting functioning under [MNT.10](21-mnt-10---verify-restored-functioning-after-maintenance.md) and establish who may resume use under [MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md).

Suppose an existing inspection instead shows that a shared mounting defect would make another bearing replacement ineffective. That evidence changes the alternatives and reopens the choice. The team returns the mounting or engineering question instead of repeating the same repair.

In the shared-specialist case, a less urgent job can be deferred only if its failure consequence and operating conditions support that choice. The arithmetic showing that both jobs cannot fit identifies the conflict; it does not decide which consequence to accept.

**When must the technician stop waiting?** A workshop can restore service by switching to a reserve unit. The switch takes ten minutes. A technician can instead correct the fault in three minutes if a remote inspection identifies it. Service must be back by 14:00 inclusive. Both responses are authorized and reliable in their stated uses, and their times include the checks and handover. The inspection can report the fault or remain silent. Suppose the technician can act on a finding at once.

With the reserve ready and the switch available immediately, the workshop can wait until 13:50. A finding then still leaves time for the correction. Without one, start the switch. The fact that a correction could start as late as 13:57 gives no reason to expect a finding by then.

Suppose the same technician now needs five uninterrupted minutes to prepare the reserve and cannot do that during the inspection. To count on the reserve the technician has to be free by 13:45. If stopping the inspection takes two more minutes before preparation can begin, issue the stop by 13:43 in the absence of a finding. If a separate crew can finish preparation during the inspection, the technician still needs those two minutes to leave it before switching. That moves the decision to 13:48, provided the crew can finish by 13:50. In each arrangement a finding available at the decision time can still be used then. Return to [§4](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt64---solution) when the response time, access or authority changes.

### MNT.6:6 - Bias-Annotation

The available spare, a recent training course or a vendor's diagnostic label can make one intervention disproportionately salient. Compare a plausible no-change or less intrusive alternative when it can satisfy the same use. Include the burden borne by operation and maintenance staff, not just the repair budget.

### MNT.6:7 - Conformance Checklist

Does the diagnosis support the decision at hand? Does the judgement address the proposed option, the choice among alternatives or the whole set the recipient asked about? When alternatives must be compared, do they answer the same use over the same horizon? Are response feasibility, service effects and material uncertainty visible? Distinguish what was recommended from what an authorized party actually selected and what still awaits a decision (§4).

An adequate recommendation closes the advice request. What could an optional inquiry add to the decision or its grounds, and at what cost? Keep any required investigation and the conditions for carrying out the intervention.

### MNT.6:8 - Common Anti-Patterns and How to Avoid Them

“Fault detected, replace component” skips the question of whether the replacement addresses the failure. Compare its expected effect with the supported mechanism. “Root cause not proven, no advice possible” withholds a smaller answer even when all remaining causes support it.

A conditional recommendation is then treated as permission. Carry the condition into the receiving work decision rather than dropping it when the work order is opened.

### MNT.6:9 - Consequences

The recipient obtains a timely, qualified choice and knows what is still needed for a different or stronger use. Some investigations stop; some interventions are deferred or redirected. Residual uncertainty remains explicit without becoming a blanket reason to delay every maintenance result.

### MNT.6:10 - Architectural Rationale

Diagnosis and present intervention choice belong together because the required diagnostic resolution depends on the alternatives. Policy remains separate because a reusable task rule can be sound while this case requires an exception. Permission and functioning evidence remain separate because they answer different questions about the selected act.

### MNT.6:11 - SoTA-Echoing

The practice question is how condition knowledge becomes an actionable maintenance answer. This pattern adapts the prediction-to-action gap identified in the 2025 prescriptive-maintenance synthesis into explicit diagnosis, alternative comparison and feasibility returns. Against automatic repair from a prediction, the Solution adds the action-changing uncertainty test and a sufficient-recommendation stop. The abstract identifies that gap. Claims about a deployed autonomous algorithm or a rule for choosing a particular repair need other evidence. [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) supplies the general conditional-inquiry reasoning. Reopen when a new mechanism, feasible alternative or consequence changes the answer. See [the author-deposited source](https://orbilu.uni.lu/handle/10993/65591).

### MNT.6:12 - Relations

[MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md), [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) and [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) supply the bounded question, failure account and condition. [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) qualify feasible performance. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) governs actual intervention permission; [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md)–[MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) supply performance, functioning and hand-back results when selected. [FPF C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) supports comparison and [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) supports advice and evidence-demand appraisal.

### MNT.6:End
