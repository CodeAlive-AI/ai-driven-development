# Maintenance Engineering and Management Principles Framework

**DocID:** `MNT` within **FPF Library**.

Anatoly Levenchuk · Release: 22 November 2026

Original framework content © 2026 Anatoly Levenchuk, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party sources retain their own terms.


# Table of Contents

Search for the maintenance difficulty or result you need. Dependencies identify useful result relations, not a mandatory sequence.

## Public units

| Unit | Reader use |
| :--- | :--- |
| [Maintenance Engineering and Management Principles Framework Readme](_index.md#maintenance-engineering-and-management-principles-framework-readme) | Follow condition-to-result work, fleet learning and shared-work reconciliation. |
| [Citation](_index.md#citation) | Cite the framework or one continuing pattern contribution. |
| [Maintenance Engineering and Management Principles Framework Architectural Reference](_index.md#maintenance-engineering-and-management-principles-framework-architectural-reference) | Understand the language, its result relations, alternatives and limits. |
| [MNT.Reference:1](01-mnt-reference-1---the-working-problem-and-practical-gain.md) | The working problem and practical gain |
| [MNT.Reference:2](02-mnt-reference-2---organizing-the-methods-around-different-re.md) | Organizing the Methods around different results |
| [MNT.Reference:3](03-mnt-reference-3---what-the-principal-objects-mean-in-practic.md) | What the principal objects mean in practice |
| [MNT.Reference:4](04-mnt-reference-4---competing-values-and-the-whole-use-constra.md) | Competing values and the whole-use constraints |
| [MNT.Reference:5](05-mnt-reference-5---architectural-rationale.md) | Architectural Rationale |
| [MNT.Reference:6](06-mnt-reference-6---applying-and-checking-the-whole-language.md) | Applying and checking the whole language |
| [MNT.Reference:7](07-mnt-reference-7---assumptions-costs-and-limits.md) | Assumptions, costs and limits |
| [MNT.Reference:8](08-mnt-reference-8---shared-source-synthesis-and-useful-neighbo.md) | Shared source synthesis and useful neighbours |
| [MNT.Reference:9](09-mnt-reference-9---returns-to-engineering-and-operating-pract.md) | Returns to engineering and operating practice |
| [MNT.Sources:1](32-mnt-sources-1---source-roles-and-scope-of-reliance.md) | Source roles and scope of reliance |
| [MNT.Application - Cross-Pattern Applications](_index.md#cross-pattern-applications) | Follow PS17, the fleet comparison and shared-resource coordination. |
| [Maintenance Engineering and Management Principles Framework Sources and Edition Notes](_index.md#maintenance-engineering-and-management-principles-framework-sources-and-edition-notes) | Recover source contributions and their applicable limits. |
| [MNT.Reference:10 - Framework boundary and revision](10-mnt-reference-10---framework-boundary-and-revision.md) | Understand scope, pattern continuity and action-changing refresh. |

**Part A - Maintained Use, Policy, Failure, and Condition**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [MNT.1 - Identify the Maintained System, Use, and Permission Boundary](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) | Stable | *Keywords:* equipment identity, required function, standby, configuration, unit of replacement, control. *Query:* "Which System and use does this maintenance question concern?" Bound the question and its operating and permission conditions. | [FPF A.1.SCR](../../../sections/05-part-a---kernel-architecture-cluster/05-a-1-scr---finding-the-acting-or-changed-system.md), [FPF A.2.8.PER](../../../sections/05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md); [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) |
| 2 | [MNT.2 - Select and Reopen the Maintenance Policy](13-mnt-2---select-and-reopen-the-maintenance-policy.md) | Stable | *Keywords:* maintenance policy, corrective, preventive, condition-based, failure-finding. *Query:* "Which task should be retained or changed for this failure?" Which failures could each task prevent or reveal? Could the crew intervene in time or restore the service after failure? Compare the service and effort under each policy. | [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md), [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md), [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md); [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) |
| 3 | [MNT.3 - Establish Degradation and Failure Evidence for Maintenance](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) | Stable | *Keywords:* failure evidence, mechanism, cause, exposure, censoring. *Query:* "What does the failure history support?" What must we learn before the repair, and what can the investigator tell from the work itself (§4.1)? Distinguish observations, faults and consequences. | [MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md), [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md), [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md); [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md), [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) |
| 4 | [MNT.4 - Monitor and Interpret System Condition for Maintenance](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) | Stable | *Keywords:* condition monitoring, alarm, baseline, forecast, remaining life. *Query:* "What does this signal mean under the operating conditions of this case?" Trace the reading to its samples and operating conditions. Which comparison fits that duty? What does it tell you about the equipment and what remains uncertain? | [MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md), [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md); [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) |

**Part B - Readiness, Intervention Choice, Coordination, and Protection**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 5 | [MNT.5 - Prepare Maintenance Service Capability, Spares, Tools, and Authority](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) | Stable | *Keywords:* spare applicability, tools, competence, readiness, lead time. *Query:* "Can the selected maintenance task obtain usable support in time?" Establish whether support is ready for the task and what is still missing. | [MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md), [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md); [SYSE.12](../syse/35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md); [FPF A.2.2](../../../sections/05-part-a---kernel-architecture-cluster/10-a-2-2---system-capability-conditions-measures-and-fit.md) |
| 6 | [MNT.6 - Diagnose Condition and Choose a Maintenance Response](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) | Stable | *Keywords:* diagnosis, repair, replace, defer, restriction, recommendation. *Query:* "What maintenance response is supported now?" Compare plausible maintenance responses and finish sufficient advice without compulsory physical work. | [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md), [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md), [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md), [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md); [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) |
| 7 | [MNT.7 - Coordinate Maintenance Intervention and Continuing Operation](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) | Stable | *Keywords:* outage, service capacity, preparation, testing, restoration, contingency. *Query:* "Does the whole intervention fit the operating commitment?" Compare the full elapsed time, including preparation and any restoration, with the time available. Check service through each change of configuration and the duration of any reduction. | [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md), [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md); [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md) |
| 8 | [MNT.8 - Isolate, Make Safe, and Authorize the Maintenance Intervention](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) | Stable | *Keywords:* isolation, energy, protection, intervention permission, scope. *Query:* "What supports beginning this protected intervention?" Establish that the protections required for this intervention are in place and that the authority covers the work, or return the unmet condition. | [MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md), [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md), [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md); [FPF A.2.8.PER](../../../sections/05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md) |

**Part C - Performed Intervention, Functioning, and Return to Use**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 9 | [MNT.9 - Perform and Record the Maintenance Intervention](20-mnt-9---perform-and-record-the-maintenance-intervention.md) | Stable | *Keywords:* performed maintenance, deviation, interruption, shift handover, assembly errors, actual parts, work record. *Query:* "What work did the team perform? In what state did it leave the equipment?" Use sufficient evidence for either question. When commissioned to do the work, perform and record it under the applicable conditions. | [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md), [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md); [FPF A.13](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/12-a-13---the-agential-role-agency-spectrum.md), [FPF A.15.1](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/16-a-15-1---u-work-dated-performed-work-occurrence.md) |
| 10 | [MNT.10 - Verify Restored Functioning after Maintenance](21-mnt-10---verify-restored-functioning-after-maintenance.md) | Stable | *Keywords:* restored function, representative load, verification, test limits. *Query:* "What required functioning does the evidence support?" What fault could the work leave or introduce? What does the evidence establish for the resulting configuration under the loads and combinations of functions required in use? | [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md); [FPF B.3](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/17-b-3---is-this-claim-supported-for-this-use-trust-and-assuran.md), [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md), [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) |
| 11 | [MNT.11 - Hand Back and Authorize Resumed Use after Maintenance, with Certification Where Required](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) | Stable | *Keywords:* hand-back, release, certification, control, resumed use. *Query:* "Who can resume which use of the returned System?" Check the returned state and functioning. Establish who has control and who may resume operation. | [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md), [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md), [MNT.10](21-mnt-10---verify-restored-functioning-after-maintenance.md); [FPF A.2.8.PER](../../../sections/05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md) |

**Part D - Information, Programme, Methods, Simultaneous Work, and Culture**

| § | ID & Title | Status | Keywords & Search Queries | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| 12 | [MNT.12 - Maintain Maintenance Information and Configuration Continuity](23-mnt-12---maintain-maintenance-information-and-configuration.md) | Stable | *Keywords:* maintenance history, serial unit, configuration, effectivity, event coding, operating hours, exposure. *Query:* "Which history and description apply to this installed state?" Trace the relevant events to the unit in place at the time. Correct the records where required. | [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md); [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md), [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md) |
| 13 | [MNT.13 - Coordinate the Maintenance Programme and Fleet Learning](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) | Stable | *Keywords:* fleet, programme, failure rate, exposure, support, improvement. *Query:* "What programme decision does comparable fleet evidence support?" Which machines, users and times does the evidence cover? Would counting failures, affected machines or service interruptions answer the question? Check duty, time in use and reporting before attributing a difference to the policy. | [MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md), [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md), [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md); [FPF E.23](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/65-e-23---quality-improvement-loop-method.md) |
| 14 | [MNT.14 - Compare Maintenance Methods for Retention or Change](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md) | Stable | *Keywords:* Method comparison, predictive maintenance, practical worth, variant, refresh. *Query:* "Should this way of obtaining maintenance results be retained or replaced?" Follow the failure through detection, response and recovery. For the same service and period, compare keeping the practice with changing the task or its support. What work, cost and risk would each add or displace? What could a trial still settle? | [MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md), [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md); [FPF C.11.MV](../../../sections/09-part-c---kernel-extension-specifications/25-c-11-mv---compare-the-worth-of-a-method-option.md), [FPF A.3.1.MV](../../../sections/05-part-a---kernel-architecture-cluster/28-a-3-1-mv---construct-and-maintain-a-method-variant.md) |
| 15 | [MNT.15 - Reconcile Simultaneous Maintenance, Operation, and Support Work](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) | Stable | *Keywords:* simultaneous work, shared specialist, overload, fallback, coordination. *Query:* "Can these jobs and their shared support be provided together?" When can one operation serve several jobs? Trace the competing demands on crews and equipment. What other work would have to move, and could it still be done in time? If someone calls for the reserve during the work, can they get the service in time? | [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md), [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md), [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md); [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md); [FPF C.32.MWA.PP](../../../sections/09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md) |
| 16 | [MNT.16 - Deliberately Continue and Change Maintenance Culture](27-mnt-16---deliberately-continue-and-change-maintenance-cultur.md) | Stable | *Keywords:* maintenance culture, transmission, enactment, recognition, retention. *Query:* "Is the practice being continued or changed?" Separate availability, actual use and effects, and select a supported continuation when a decision is needed. | [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md), [MNT.14](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md); [FPF C.36](../../../sections/09-part-c---kernel-extension-specifications/98-c-36---cultural-evolution-and-cultural-evolution-engineering.md) |

## Links from earlier editions

### “MNT-SHARED-WORK — Reconcile individually feasible jobs that cannot be performed together”

[MNT-SHARED-WORK — Can individually feasible jobs be performed together?](_index.md#mnt-shared-work--can-individually-feasible-jobs-be-performed-together).

# Maintenance Engineering and Management Principles Framework Readme

## Practical entries

Maintenance methods connect a condition or failure account with the result someone needs, such as advice, a selected intervention, functioning evidence, return to use or a programme decision. Which result is needed depends on the work that will use it. A suitable spare supports readiness. Readiness and an operating allowance support a feasible intervention. Use evidence of the work and the state it left to identify the configuration for verification. Functioning evidence supports the receiving operating decision.

Start with the maintenance request or the change you noticed. Trace the service affected to its users and the duty they rely on. Use the request or standing instructions to establish what you must find out or provide, and which choices you may make. Where interpretations differ, work out what each would call for. Clarify any consequential difference with the responsible party. To design an investigation or policy, trace the affected duty to what could interrupt it. Before reading the cases below, try changing the suspected cause or the means of detecting it. Which finding or response would change (MNT.3 §§4–4.1)? If a procedure already supplies those choices, decide what its use can establish for this request. The [Architectural Reference](06-mnt-reference-6---applying-and-checking-the-whole-language.md) develops this choice from the receiver’s task. Compare your result with the original request when you return from a method or worked case.

These examples show the methods at work. Enter where the question starts, using adequate existing results. The [Table of Contents](_index.md#table-of-contents) provides direct pattern access, and the [Architectural Reference](_index.md#maintenance-engineering-and-management-principles-framework-architectural-reference) explains the shared conditions and boundaries. You can ask an assisting agent to explain a pattern or comment on your case in the language of your work, without framework jargon.

The cases are constructed. Their equipment, operating, protection and measurement premises illustrate the reasoning; they do not supply a procedure, time standard or limit for actual equipment. Actual work uses competent practitioners and the applicable professional and operating sources.

### MNT-CARD-01 — From a condition concern to the result actually needed

- **Situation:** The equipment’s condition may warrant an intervention. The crew still needs support, users may need continuing service and a return to operation can require separate clearance.
- **Question:** What can be answered now, and what further results does selected physical work need?
- **First useful result or blocker:** Sufficient advice, a feasible selected arrangement, or the unmet condition limiting the next act.
- **Start with:** [MNT.1 - Identify the Maintained System, Use, and Permission Boundary](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) if the unit, required use, authority or requested result is unclear. To choose a response, enter [MNT.6 - Diagnose Condition and Choose a Maintenance Response](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) with adequate evidence of condition and failure.
- **Stop or return:** Try the combinations of conditions still possible. Could one change the advice or leave its required grounds unsupported? If so, resolve what matters or state the conditions under which the recommendation holds. Otherwise the advice can be complete. Proceed with preparation only where its own prerequisites hold. Start the selected intervention only once you have established readiness, protection and permission for that work and checked that the plan still meets the operating limits and any commitments to maintain or restore service (MNT.5, MNT.7–8). Reopen any conclusion whose grounds change.

1. **Establish the condition and failure evidence for the choice.** In [PS17](28-mnt-application-1---app-mnt-01-ps17-advice-selected-interven.md), the question concerns PumpTrain-PS17-B, configuration C41. Use [MNT.4 - Monitor and Interpret System Condition for Maintenance](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) to interpret the abnormal, increasing vibration at the bearing location under comparable duty. With [MNT.3 - Establish Degradation and Failure Evidence for Maintenance](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md), use the separate inspection and diagnostic findings for that machine: the rolling contact has a localized defect, while the mounting and lubrication findings support replacement under the unchanged design basis.
2. **Finish the recommendation.** The operating assessment permits lower duty for the two days before the planned outage while the condition and protection limits hold. This meets present demand. A separate allowance covers reduced capacity during the outage. Normal demand returns at the end of that window and exceeds what the temporary arrangement can supply. The two days tell the planner how long that arrangement can serve, not when the bearing will fail. Use [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) to compare the alternatives for the identified defect. Recommend replacement at the planned outage subject to the work conditions. The [MNT.5 - Prepare Maintenance Service Capability, Spares, Tools, and Authority](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) check finds R607 in stock. For PS17 the team still needs the specialist’s confirmation, in the required form, that R607 is suitable for C41. The advice is complete. The team may prepare instructions and tools and reserve the provider while it waits, but cannot begin the replacement.
3. **Check service and time together.** Suppose the team receives that confirmation in time for the outage and the replacement is selected. Apply [MNT.7 - Coordinate Maintenance Intervention and Continuing Operation](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) with the separate four-hour operating allowance for reduced capacity. Check that the fallback assumed in that allowance remains available through isolation, testing and return to service. In this case it does. The team completes 90 minutes of preparation before the outage. Allow 30 minutes for shutdown and isolation, 95 for intervention and 45 for controlled testing, including the 30-minute run. The last 25 minutes of work cover restoration, hand-back, authorization and return to the required capacity. With 30 minutes for contingency the plan uses 225 of the 240 minutes. If another 20 minutes of sequential work are needed beyond all included allowances, the total rises to 245. In that case revise the arrangement, keeping the time needed for testing and return to service.
4. **Perform the selected work.** In the 225-minute plan, use [MNT.8 - Isolate, Make Safe, and Authorize the Maintenance Intervention](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) to establish the protection and permission required for the intervention. An uncontrolled shared energy path prevents the affected work from starting. If protection changes, recheck the time and fallback on which the plan depends. With protection and permission in place and the plan still feasible, use [MNT.9 - Perform and Record the Maintenance Intervention](20-mnt-9---perform-and-record-the-maintenance-intervention.md) to perform and record the replacement of bearing R551 with compatible R607. If interrupted, check the actual state, protection and authority against the requirements of the next step before continuing. In the completed branch the resulting configuration is C42. Use [MNT.12 - Maintain Maintenance Information and Configuration Continuity](23-mnt-12---maintain-maintenance-information-and-configuration.md) to connect the C41 condition history to those events and the C42 test.
5. **Check functioning, control and permission to resume use.** Use [MNT.10 - Verify Restored Functioning after Maintenance](21-mnt-10---verify-restored-functioning-after-maintenance.md) to compare the representative run on C42 with the acceptance criteria for the immediate duty. If flow falls short, keep the work record and return to diagnosis or engineering. If the evidence supports the duty, use [MNT.11 - Hand Back and Authorize Resumed Use after Maintenance, with Certification Where Required](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) to check the returned state, obtain any required certification and follow the agreed order of hand-back and release. At PS17 the receiving operator takes control by acknowledging the hand-back. The designated controller then authorizes that operator to resume the immediate duty. If the controller is unavailable, the operator retains control and the test result stands, but the duty must wait. While capacity remains reduced, the wait counts against the four hours. Recheck the time left to restore service. Where a standing rule permits use directly, check that it covers the operator and the duty and that all its conditions hold. Identify who has control and state the duty and period covered by the evidence and by any permission in force.

A lost standby train reopens the earlier operating allowance; a finding that a shared mounting defect would defeat replacement reopens [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md)'s choice. Those changes affect different results. The unchanged evidence remains available, and an unresolved recurrence question need not turn a completed local answer into a new investigation.

### MNT-FLEET — Learn from maintenance history

- **Situation:** One pump group has fewer recorded failures, a proposed monitoring service promises improvement, and an upcoming task already lacks an applicable spare.
- **Question:** Which programme, task or support change does the available evidence warrant?
- **First useful result or blocker:** A comparable fleet account and supported retain or change decision, or the event, exposure or applicability discrepancy that prevents the relevant conclusion.
- **Start with:** [MNT.13 - Coordinate the Maintenance Programme and Fleet Learning](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md), using [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) and [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md) only where the failure or history basis needs work.
- **Stop or return:** Retain an adequate current policy or fix a known support deficiency on its existing basis. Optional inquiry is selected only for a worthwhile attainable answer.

1. **Compare like measures.** In the [48-pump case](29-mnt-application-2---app-mnt-02-a-fleet-comparison-that-rever.md) counts and failure rates order the groups differently. [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) defines the event and denominator. [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md) links each event and exposure interval to the right component.
2. **Propagate a corrected history.** For each possible classification, pair the failure counts with the corresponding exposures. Where exposures are positive, compare the rates under that same classification (MNT.3 §§4.2, 5). A rate ordering can stand while the exact rates and the effect of policy remain open.
3. **Separate policy and support decisions.** Use [MNT.2 - Select and Reopen the Maintenance Policy](13-mnt-2---select-and-reopen-the-maintenance-policy.md) to check whether the existing failure and response basis still warrants retention. Use [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) to act on a known shortage and [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) to establish readiness for the upcoming task. Redesign of recurring support need not wait for a causal fleet study.
4. **What could an earlier warning change?** Work back from when the response must take effect. When can the warning reach someone able to act? Allow time for interpretation, any approvals, support and the work itself. If a booking is needed, when does it take effect under the provider’s terms? Could the response prevent the loss or shorten recovery? Check whether earlier preparation or a permitted change of duty could help. Include the costs of false warnings and missed failures. Reassess the choice when support changes or before extending it to another equipment family ([MNT.14 - Compare Maintenance Methods for Retention or Change](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md)).

Tie the policy to the function. An obvious low-consequence failure can warrant deliberate run-to-failure. For a hidden protective failure establish how to detect it and how long the equipment may lack protection before restoration or substitution.

### MNT-SHARED-WORK — Can individually feasible jobs be performed together?

- **Situation:** Two maintenance jobs fit their own windows but demand the same specialist or fallback.
- **Question:** Which combined commitment can be met, and what does changing it do to service and failure consequences?
- **First useful result or blocker:** A judgement on whether the jobs fit together as proposed. If a change is needed, give a workable arrangement, the constraint excluding the options examined or the fact still needed to decide.
- **Start with:** [MNT.15 - Reconcile Simultaneous Maintenance, Operation, and Support Work](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md), using the existing job, readiness and operating accounts.
- **Stop or return:** If unavoidable demand exceeds the available specialist time or standby capacity in the same interval, that rules out the combination. Otherwise check whether the jobs actually fit together (MNT.15 §4). Selecting a repair needs the relevant consequence, capability and authority results.

1. **Compare the whole shared demand.** Check which performances can serve both jobs under their terms and operating conditions. Count the shared specialist’s time once for a joint performance and separately for work that must be repeated. In the [packaging-plant case](30-mnt-application-3---app-mnt-03-individually-feasible-jobs-an.md), the two jobs require separate four-hour performances by the same qualified specialist inside one six-hour access window. Those eight distinct hours exceed the six available. Preparation overlapping production leaves the shared eight-hour specialist demand unchanged.
2. **Use the separate methods to distinguish feasible alternatives.** [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) supplies the failure consequence of deferring a job; [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) determines whether an additional provider is capable, available and permitted to act; [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) checks another window or changed operating arrangement against continuing service. [MNT.15](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) consumes those results to return a supported combined arrangement or an unmet commitment.
3. **Reopen the combination when a shared premise changes.** If both jobs rely on the same standby equipment, each plan's separate fallback claim no longer settles their joint use. Extend the comparison to the operating dependencies of both jobs and relevant [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) protection conditions. If a longer shift would impair the specialist's later protected work, change allocation, relief or timing.

## How to read and apply the framework

Use a pattern's Problem frame and Solution for the first working move. Its worked case shows the result and a consequential branch. Its checklist, source comparison and relations provide the further assurance and context needed for a more consequential use.

## Citation

Cite: Anatoly Levenchuk, *Maintenance Engineering and Management Principles Framework*, version shown above. For a particular contribution, add its PatternID and title. The framework was developed with AI-assisted authoring and review. The original text is reusable under the license above; cited third-party works are not relicensed by this publication.

---

## Files of this publication

Generated by the skill's splitter: one file per section, in reading order.


### Maintenance Engineering and Management Principles Framework Architectural Reference

- [MNT.Reference:1 - The working problem and practical gain](01-mnt-reference-1---the-working-problem-and-practical-gain.md) (16 lines)
- [MNT.Reference:2 - Organizing the Methods around different results](02-mnt-reference-2---organizing-the-methods-around-different-re.md) (19 lines)
- [MNT.Reference:3 - What the principal objects mean in practice](03-mnt-reference-3---what-the-principal-objects-mean-in-practic.md) (10 lines)
- [MNT.Reference:4 - Competing values and the whole-use constraints](04-mnt-reference-4---competing-values-and-the-whole-use-constra.md) (8 lines)
- [MNT.Reference:5 - Architectural Rationale](05-mnt-reference-5---architectural-rationale.md) (14 lines)
- [MNT.Reference:6 - Applying and checking the whole language](06-mnt-reference-6---applying-and-checking-the-whole-language.md) (12 lines)
- [MNT.Reference:7 - Assumptions, costs and limits](07-mnt-reference-7---assumptions-costs-and-limits.md) (8 lines)
- [MNT.Reference:8 - Shared source synthesis and useful neighbours](08-mnt-reference-8---shared-source-synthesis-and-useful-neighbo.md) (10 lines)
- [MNT.Reference:9 - Returns to engineering and operating practice](09-mnt-reference-9---returns-to-engineering-and-operating-pract.md) (10 lines)
- [MNT.Reference:10 - Framework boundary and revision](10-mnt-reference-10---framework-boundary-and-revision.md) (14 lines)
- [MNT.Reference:End](11-mnt-reference-end.md) (3 lines)

### Part A - Maintained Use, Policy, Failure, and Condition

- [MNT.1 - Identify the Maintained System, Use, and Permission Boundary](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) (99 lines)
- [MNT.2 - Select and Reopen the Maintenance Policy](13-mnt-2---select-and-reopen-the-maintenance-policy.md) (171 lines)
- [MNT.3 - Establish Degradation and Failure Evidence for Maintenance](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) (126 lines)
- [MNT.4 - Monitor and Interpret System Condition for Maintenance](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) (95 lines)

### Part B - Readiness, Intervention Choice, Coordination, and Protection

- [MNT.5 - Prepare Maintenance Service Capability, Spares, Tools, and Authority](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) (83 lines)
- [MNT.6 - Diagnose Condition and Choose a Maintenance Response](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) (108 lines)
- [MNT.7 - Coordinate Maintenance Intervention and Continuing Operation](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) (108 lines)
- [MNT.8 - Isolate, Make Safe, and Authorize the Maintenance Intervention](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) (85 lines)

### Part C - Performed Intervention, Functioning, and Return to Use

- [MNT.9 - Perform and Record the Maintenance Intervention](20-mnt-9---perform-and-record-the-maintenance-intervention.md) (99 lines)
- [MNT.10 - Verify Restored Functioning after Maintenance](21-mnt-10---verify-restored-functioning-after-maintenance.md) (91 lines)
- [MNT.11 - Hand Back and Authorize Resumed Use after Maintenance, with Certification Where Required](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) (91 lines)

### Part D - Information, Programme, Methods, Simultaneous Work, and Culture

- [MNT.12 - Maintain Maintenance Information and Configuration Continuity](23-mnt-12---maintain-maintenance-information-and-configuration.md) (143 lines)
- [MNT.13 - Coordinate the Maintenance Programme and Fleet Learning](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) (89 lines)
- [MNT.14 - Compare Maintenance Methods for Retention or Change](25-mnt-14---compare-maintenance-methods-for-retention-or-change.md) (115 lines)
- [MNT.15 - Reconcile Simultaneous Maintenance, Operation, and Support Work](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) (99 lines)
- [MNT.16 - Deliberately Continue and Change Maintenance Culture](27-mnt-16---deliberately-continue-and-change-maintenance-cultur.md) (85 lines)

### Cross-Pattern Applications

- [MNT.Application:1 - APP-MNT-01 — PS17: advice, selected intervention and return to use](28-mnt-application-1---app-mnt-01-ps17-advice-selected-interven.md) (20 lines)
- [MNT.Application:2 - APP-MNT-02 — A fleet comparison that reverses when exposure is counted](29-mnt-application-2---app-mnt-02-a-fleet-comparison-that-rever.md) (18 lines)
- [MNT.Application:3 - APP-MNT-03 — Individually feasible jobs and one shared specialist](30-mnt-application-3---app-mnt-03-individually-feasible-jobs-an.md) (10 lines)
- [MNT.Application:End](31-mnt-application-end.md) (3 lines)

### Maintenance Engineering and Management Principles Framework Sources and Edition Notes

- [MNT.Sources:1 - Source roles and scope of reliance](32-mnt-sources-1---source-roles-and-scope-of-reliance.md) (27 lines)
- [MNT.Sources:End](33-mnt-sources-end.md) (1 lines)
