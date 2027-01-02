## MNT.15 - Reconcile Simultaneous Maintenance, Operation, and Support Work

> **Type:** Method
> **Status:** Stable

### MNT.15:1 - Problem frame

Use this pattern to establish whether maintenance, operating and support work can be performed together or to resolve a known conflict. Two jobs fit their own windows but need the same qualified specialist; an operating fallback depends on equipment that another job intends to isolate.

Recover the shared demands and determine whether the proposed arrangement can meet them together. A supported assessment can settle that question. For a proposed change, give a feasible arrangement, grounds excluding the permitted arrangements, or the condition that still determines feasibility. When commissioned to put a change into effect, establish the responsible parties’ commitments and update the assignments they will use. A simple resource or dependency bound can be enough. Use [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md) or [FPF C.32.MWA.PP](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md) only when the question requires a broader practice-architecture comparison across different structures.

### MNT.15:2 - Problem

Separate plans can each be valid while their combination is impossible. A Method's steps, actual Work overlaps, System dependencies, provider allocation and authority are different relations. Their descriptions may be drawn as aligned boxes even when the practice does not align that way.

Solving one local conflict can move the burden to operation, an unqualified provider, an exhausted specialist or an unavailable fallback.

### MNT.15:3 - Forces

Shared resources improve utilization while making simultaneous commitments fragile. Combining outages can reduce disruption but increase interference and recovery consequences. Extra capacity can resolve a timing conflict only if it is capable, available and permitted. The arrangement must preserve the relevant service and protection conditions as a whole.

### MNT.15:4 - Solution

Name the combined commitment and identify the dependencies that could determine whether it can be met. Use the actual or proposed work and operating horizon. A prospective schedule is not evidence that the work occurred.

Trace each job to the personnel, services and equipment it needs, when it needs them and who controls their use. From each shared resource follow the other jobs, services and protections that depend on it. Try the proposed allocation or isolation and see what each would still have available. Keep the connections needed to explain the conflict. The way descriptions are nested cannot establish work order or resource independence.

For each job, including one still under consideration, trace the result its recipient needs to the contributions, operating conditions and handovers needed to supply it alongside the others. Check separately what work and results have already been promised. Check calls on the same equipment even when the crews are separate.

**Which parts can the jobs share?** For an inspection, visit or test that might serve several jobs, identify the work each order requires. For a shared test, work back from each requested finding or decision to the observations needed to support it. Check that the proposed run can supply those observations together, on the right equipment, under the operating conditions and at the time each use calls for. For a return to service, use [MNT.10](21-mnt-10---verify-restored-functioning-after-maintenance.md) to check that coverage. Check the acceptance rules for both the individual jobs and their combination. Which operations can the teams share, and which must they perform separately? An independent assessment of existing readings can leave measurement time unchanged. A second run consumes time even if it confirms the first result. Can the [runs still share preparation](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md#mnt155---archetypal-grounding)? For the distinction between evidence and work performed, see FPF C.2.6:4.1.1.

When a specialist is shared, count that specialist's occupied time once for a shared performance and separately for distinct performances. If sharing is uncertain, compare schedules with and without the proposed sharing. Resolve the uncertainty before promising a date that depends on sharing. Include travel, handovers and waiting where they constrain the schedule. Distinguish elapsed time from person-hours, nominal capacity from available qualified capacity and sequential dependence from possible overlap. Include common-mode dependencies that could invalidate a fallback or protection assumption.

Compare the whole combination. For a criterion that applies to each job independently, check that every job in scope meets it. For a common specialist, standby unit or isolation boundary, establish that the permitted uses can occur together. One workable schedule establishes feasibility under its stated conditions. For a service promise covering a range of arrivals, test the response against what was promised (MNT.14 §4). Check any individual guarantees as well as any required proportion or risk limit. For a promised fraction by a deadline, use the agreed population and count the distinct calls served in time under the same allocation rule. Different calls may miss the deadline under different arrivals. Use frequency or probability evidence when the promise is about that measure. Use the information and authority available when the response is chosen. Locate the overload, interference or unsupported transition and determine which alternatives change it: defer a supported job, select another window, obtain another qualified provider, change permitted operating rate or revise the intervention arrangement.

Establish who holds each allocation or reservation decision and what information is available when it is made. For a conditional allocation, keep one assignment across all cases the coordinator cannot yet distinguish. Which preparations must be common even if the final assignments can differ? For independent reservations, cover every combination of permitted bookings that can arise together under the same circumstances (MNT.14 §4). What can each party know before committing? Can an agreed restriction prevent a clash in time ([SYSE.55 §5.1](../syse/41-syse-55---plan-a-change-to-a-system-in-service.md#syse5551---which-team-gets-the-last-shift))? When one bound excludes the proposed combination, return that answer to a request about this plan. A finding that no plan can meet the order needs grounds covering the other arrangements the order permits.

Evaluate what each apparent repair moves elsewhere. Check access, familiarization and support for an added provider, the failure consequences of deferral and the fatigue and protection conditions of extended work. What recovery option would a shared outage remove?

**Must the transition itself change?** If the reserve can be called back during the work, trace each possible call through to the required service. Work back from when service must be restored in that case. Subtract the time the team would need once it can both act on the instruction and use the released reserve. Check that both conditions hold together by the resulting time, or strictly before it if required, and stay in force for as long as the response needs them. Use [SYSE.55 §4.5](../syse/41-syse-55---plan-a-change-to-a-system-in-service.md#syse5545---which-checks-can-we-put-off-together) to compare release procedures and [§4.3](../syse/41-syse-55---plan-a-change-to-a-system-in-service.md#syse5543---can-we-get-there-from-here) to find a transition that both restores service when required and meets the outstanding obligations for the change.

If the conflict requires a different organization of the practice, use [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md) or [FPF C.32.MWA.PP](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md) to compare the relevant Method, Work, System, provider and description structures. Preserve their actual relations rather than making one universal layer stack. If the simple bound already answers the question, stop there.

Return a supported arrangement, show which proposed jobs or commitments cannot be met together within the choices examined, or identify what still needs to be established and how it could change that finding. To establish release from an existing obligation, check the terms governing it. If the order asks only whether a given plan fits, that judgement can finish it. Establish who can authorize a change when that authority affects an available choice or the recommendation to put it into effect. To report a completed change, establish which assignments or operating conditions have taken effect. Reopen when a shared resource, interruption or protection condition changes, or when the service needed, promised or permitted changes.

### MNT.15:5 - Archetypal Grounding

APP-MNT-03 uses a constructed packaging-plant arrangement. Two jobs each require four hours of one qualified specialist inside a six-hour access window. All four hours on each job are separate work on that job. Their eight-hour combined specialist demand exceeds the six available hours. Each job fits separately; the combination does not.

Preparation can overlap continuing production where access and resources permit. Reordering the eight distinct hours still leaves two outside the window. Consider a different order in which each job requires the same two-hour inspection and two hours of separate work. Both recipients accept the one inspection before their separate work and both need their results by the end of the window. The specialist can inspect for two hours and then spend two hours on each job. This six-hour schedule serves both under those conditions.

For an example of **partial sharing**, change the second order. The two hours of inspection consist of one hour of preparation and one hour of measurement. The recipients now call for two separate measurement runs, one for each job. Both accept the same preparation, which remains valid for both runs. The same specialist does all the work. One hour of preparation, two hours of measurement and four hours of other work take seven hours. A six-hour window is too short. If both deadlines and access extend to hour seven, the specialist can prepare once, make the two runs and then do the two hours of other work for each job.

**For other jobs**, [find the operations](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md#mnt154---solution) one performance can actually cover before adding the time for each provider. If a change affects only one use of an earlier test, check which conclusions still hold and which operations are due again. Recalculate the schedule with those operations.

The team compares deferring the lower-consequence job, obtaining another suitable window, using a qualified additional provider or changing the supported operating arrangement. [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) supplies the consequence of deferral; [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) establishes any added provider's readiness. The selected alternative changes a real constraint rather than the appearance of the schedule.

If an unplanned extension would leave the specialist unable to perform the later protected task adequately, the allocation or timing changes.

For a broader conflict, suppose both jobs rely on the same standby equipment while each plan treats it as independent fallback. The decision now needs the System and operating-dependency structures as well as time. That is a reason to expand the comparison, not to derive an architecture from the schedule's page layout.

The common standby can also affect an action inside a job while the job is under way. Suppose taking a diagnostic reading requires temporarily taking the standby out of service, while that reading is part of locating a fault during service restoration. The broader operating commitment requires the standby to remain available. The diagnostic action is therefore constrained through the restoration and service arrangement. Recover the connection with FPF B.1.5.EW, then compare an applicable alternative diagnostic Method, another supported window or a changed service arrangement. Instrument handling and diagnostic interpretation must both be available; the example supplies no equipment-specific procedure or permission. If the operator can accept a delay in recalling the standby, compare the [two release procedures in SYSE.55 §5](../syse/41-syse-55---plan-a-change-to-a-system-in-service.md#syse555---archetypal-grounding) before relying on the earlier release.

### MNT.15:6 - Bias-Annotation

Local planners see their own job's benefits and can assume a shared resource is available because it appears in their plan. Cross-team costs are often assigned to “coordination” without anyone receiving the unresolved demand. Name the consuming work and affected operation.

### MNT.15:7 - Conformance Checklist

For a positive commitment, can all required contributions hold together under the allowed choices? For a negative answer, does the conflict exclude the one plan, a guarantee over its promised use, or every arrangement the order allows? Are quantities, resource availability and dependencies compatible? Does the selected arrangement resolve the relevant conflict under the constraints that still apply, or is the existing arrangement already sufficient? Are moved burden, failure consequences and protection conditions retained? If the answer relies on a change, can the relevant decision holders put it into effect?

A supported simple bound can complete the question. A comprehensive architecture model is needed only when its additional relations change the answer.

### MNT.15:8 - Common Anti-Patterns and How to Avoid Them

Both jobs are approved, so the programme is assumed feasible. Check the whole shared demand. A second team is added on paper while both depend on the same specialist or tool. Check whether the teams can draw on independently available resources.

A schedule conflict becomes a universal reorganization project. Trace when each job needs access, support or continued service and which demands interfere. One unavoidable clash can rule out a schedule. Before promising both jobs, check that the team can meet the terms of both together (§4). Count shared work once only where one performance can serve both recipients and the terms allow it.

### MNT.15:9 - Consequences

The combined arrangement can be judged on actual capacity, service and protection rather than local plan validity. Some commitments are deferred or renegotiated. Broader architectural work remains available when a narrow repair would merely move the conflict.

### MNT.15:10 - Architectural Rationale

[MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) coordinates an intervention with continuing operation; this Method tests the shared conditions that govern whether several commitments can be met together. It reuses general cross-structure synthesis when explaining the conflict requires more than the shared timing or resource bound.

For each shared resource, establish how much of its capacity the jobs must use in the same window. Count work once where one performance can meet several orders (§4). If the unavoidable demand exceeds the available capacity, no rearrangement within that window can fit the work. Use a more elaborate scheduling method when the bound leaves a choice open and resolving it warrants the effort.

### MNT.15:11 - SoTA-Echoing

The question is why individually feasible maintenance plans fail together. This pattern adapts [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md)'s conflict-and-moved-burden comparison to maintenance resources, fallback and protected work. Against copying a work-breakdown diagram as the practice architecture, the Method adds actual-relation recovery and the whole-demand test. It accepts a bounded cross-team comparison to expose a shared constraint while retaining the simple-arithmetic stop. Preparation-aware scheduling research supplies an optional overlap alternative, not proof of independent resources or live effectiveness. Reopen when a new shared dependency or changed operating commitment alters the combination.

### MNT.15:12 - Relations

[MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) supplies ready resources, [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) the consequences of alternative interventions and deferral, and [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) the individual operating arrangement. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) preserves protection across shared work. [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md) and [FPF C.32.MWA.PP](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md) support a needed cross-structure architecture comparison. OPS contributes the qualified service and work-management results that the selected coordination consumes.

### MNT.15:End
