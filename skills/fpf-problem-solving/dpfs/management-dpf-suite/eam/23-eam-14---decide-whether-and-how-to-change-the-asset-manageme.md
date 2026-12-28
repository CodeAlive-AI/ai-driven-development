## EAM.14 - Decide Whether and How to Change the Asset-Management System

> **Type:** Method
> **Status:** Stable

### EAM.14:1 - Problem frame

Use this pattern when the way asset management is organized prevents, or will foreseeably prevent, a result that the recipients need. A configuration record may be joined to the wrong asset, a needed capability may be unavailable or the only authorized role may have been withdrawn before the first decision falls due.

Start with the decision at risk and trace the responsibilities, information, tools and authorities needed for it. Evidence of repeated failures can reveal the difficulty. A governing rule or a known resource limit may already establish that a proposed arrangement cannot work. Return a supported decision to retain or change it.

### EAM.14:2 - Problem

An organization can possess policies, software and a complete asset register while its practitioners still cannot make a timely supported choice. A management-system document describes requirements or an arrangement. To establish whether that arrangement works, check whether the responsible participants can perform the work, obtain the information and exercise the required authority.

### EAM.14:3 - Forces

A shared arrangement can reduce duplication while creating a bottleneck or common failure. Standardization helps reuse but can obscure local service and asset differences. Changing tools or responsibilities consumes migration, learning and continuing support work whose burden can exceed the improvement.

### EAM.14:4 - Solution

Name the required asset-management result, its recipient and the conditions that matter to that decision. For a failure that occurred, establish what was observed and distinguish its suspected cause. For a proposed or newly changed arrangement, use its actual powers, resources and interfaces to determine what it could deliver.

Recover the arrangement needed for that result: the participants and other systems involved, responsibilities, information, tools, capabilities and decision interfaces. Follow the relations that could explain or avert the failure, including those needed to make a proposed repair work. The asset System being managed and the organization performing asset management are different subjects.

Compare plausible alternatives for the arrangement. These might include retaining the current arrangement, repairing one information correspondence, changing a responsibility, providing a capability, altering a decision interface or replacing a tool. Explain what each alternative would mean for the needed result and what it moves elsewhere.

Include the whole burden: design, access, migration, training, disruption, operation and maintenance of the changed arrangement. Preserve applicable authority and obligations. Identify who can authorize the proposed change or trial and on what terms. Obtain that decision when approval or implementation is part of the assignment.

Recommend retention or a change whose expected result meets the stated need and whose supported gain warrants its whole burden. Compare adequate alternatives under the relevant priorities, retaining unresolved trade-offs for whoever has authority to decide them. If the cause is uncertain and can alter the choice, obtain the worthwhile discriminating evidence. A conditional recommendation or authorized bounded attempt can be the useful result. If an obvious correctable mismatch already explains the difficulty, give the decision on that repair.

Choose the realizing practice by what must change. An information correspondence can be corrected through EAM.3. Use [OPS.11](../ops/43-ops-11---coordinate-interacting-operating-structures.md) to compare already assigned work with available resources and adjust case allocation, release or coordination within existing responsibilities and authority. This includes giving another case to an already qualified and authorized performer. OPS.11.1 helps identify the activities, shared resources and completion conditions when that operating model is unclear.

Use [OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) for a change to organizational responsibilities or decision rights, or to establish agreed responsibilities that participants cannot yet exercise. Supply the selected arrangement or authorized bounded attempt, receiving result, participants, representative work, service conditions and recovery needs. When a trial or implementation is entrusted to you, arrange for the responsible participants to carry a request through to the receiving result and handle the relevant exception. Establish who can supply missing access, support or authority. Use evidence of those participants’ subsequent work when continued capability is at issue.

Bring back the capability that the evidence supports, with its participants, work conditions, retained support and limits, or the missing condition and next repair. Use that result to judge whether the changed arrangement can supply the asset decision on time. When correcting the mismatch under [EAM.3](12-eam-3---establish-the-asset-information-and-configuration-ba.md) answers the recipient's information question, the practitioner can provide that answer and finish the inquiry. Selection, implementation and observed effect remain different facts; preserve the fallback needed by current decisions.

Return the retained or changed arrangement and the condition that would reopen it. Use [EAM.15](24-eam-15---decide-whether-and-how-to-change-engineering-asset.md) for a reusable Method change and [EAM.16](25-eam-16---deliberately-continue-and-change-engineering-asset.md) for a cultural-process question.

### EAM.14:5 - Archetypal Grounding

In a constructed appraisal office, four cases a week each lose 1.5 practitioner-hours because cost and condition records use inconsistent station identifiers. The observed burden is six hours a week. A proposed maintained correspondence and one responsibility for returning mismatches requires twelve hours to establish, including training, then half an hour a week to maintain.

Over ten comparable weeks, continued rework would consume sixty hours if the observed rate persists. The bounded repair would consume 12 + 10 × 0.5 = seventeen hours if it removes that mismatch. A proposed new application requires eighty hours to establish and two hours a week to support: one hundred hours on the same horizon. These are explicit teaching assumptions, and consequential error risk must be compared separately from time.

If the remaining error risk is acceptable, the time comparison favours the bounded repair. Check whether matching actually improves. The projected forty-three-hour difference is not a claim of realized savings. If records reveal that the mismatch was only a symptom of an unresolved configuration, [EAM.3](12-eam-3---establish-the-asset-information-and-configuration-ba.md)'s information question remains necessary.

In a larger constructed variant, a new arrangement changes the roles' ongoing responsibilities: the cost analyst is to request a joint appraisal, the condition engineer is to resolve the unit correspondence with the source, and the committee secretary is to return an incomplete contribution to the responsible participant. All three use the maintained unit correspondence when preparing and receiving the appraisal. These contribution and return responsibilities must become workable. Once the authorized arrangement or trial decision is supplied, [OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) can exercise an appraisal from its request through comparison to a usable committee packet, including an unknown-unit case. If the condition engineer lacks effective access, the useful first result is that missing access and the responsible provider's required action. After it is supplied, representative later appraisals can establish what the new arrangement actually supports. The result states the observed conditions and remaining limits; purchasing the shared tool does not establish that capability.

A different office may already have adequate responsibilities but have four engineer-hours available for twelve assigned condition checks, each requiring a separate half-hour of the engineer’s time. The four-hour total can support at most eight checks. Suppose one qualified engineer can use those four hours in time, the material is ready and eight checks fit the available windows. The practitioner uses [OPS.11](../ops/43-ops-11---coordinate-interacting-operating-structures.md) to compare which checks to release now and when to do the four still to be done, carrying the effects on the asset decisions. OPS.11.1 relates the checking step to the analyst's and secretary's work before anyone promises completed appraisals. When these choices lie within existing responsibilities and authority, this is operating coordination; a changed allocation does not itself require redesigning the contribution relationships.

### EAM.14:6 - Bias-Annotation

Software providers and organizational sponsors can make their solution define the problem. Include work shifted to frontline practitioners and service users. A structurally neat responsibility chart is not evidence of usable capability or information access.

### EAM.14:7 - Conformance Checklist

Can the recipient identify the decision at risk or the result that failed, and what supports that conclusion? Does the change address the responsible arrangement? Are implementation authority, whole burden and the intended outcome explicit?

### EAM.14:8 - Common Anti-Patterns and How to Avoid Them

Purchasing an application and declaring the management system realized skips the work and relationships needed to use it. Establish the actual capability and interfaces.

Changing the organization to fix one record mismatch can impose needless burden. Compare the bounded correction with the larger alternatives.

### EAM.14:9 - Consequences

Practitioners can obtain a more usable arrangement or retain an adequate one. The change can have migration and continuing costs, and its effects need observation at the intended result.

### EAM.14:10 - Architectural Rationale

The pattern's subject is the arrangement that performs asset management. Keeping it separate from the managed assets, reusable Methods and cultural processes makes the proposed intervention and its evidence testable. The realizing practice follows the needed change: OPS supports operating coordination within existing responsibilities, while [OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) supports changing organizational responsibilities or decision rights and making agreed responsibilities workable. [EAM.14](23-eam-14---decide-whether-and-how-to-change-the-asset-manageme.md) uses the resulting capability and its limits to reconsider the asset-management arrangement.

### EAM.14:11 - SoTA-Echoing

For a recurring failure to produce a usable asset decision, identify the failed contribution, compare a bounded correction with retention and larger arrangement changes, and include their continuing burden. For operational adjustment within existing responsibilities, use the coordination in [OPS.11](../ops/43-ops-11---coordinate-interacting-operating-structures.md) and the OPS.11.1 operating model. When the difficulty requires organizational realization, adapt the complete contribution and exception test in [OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) (§§4.1–4.6) to the asset-appraisal work.

When the source of repeated failures is unclear, follow the affected decisions across teams. A broader assessment can reveal a missing responsibility or shared information problem beyond the first appraisal. If an agreement requires an asset-management maturity assessment, apply the named scheme to the organization and activities it covers and report its result on those terms. For the known identifier mismatch, test whether the corrected records now match in the appraisal flow. That answers the service question even if the organization's assessed class stays the same. GFMAM describes the scope of its assessment and the tailoring of its guidance. [GFMAM, *The Asset Management Landscape*, third edition (2024), pp. 9–10](https://gfmam.org/sites/default/files/2024-06/GFMAM_AM_Landscape_v3.0_English_2024.pdf#page=9)

[OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) supplies the realization operations and their result limits; the constructed office comparison estimates the work under its stated assumptions. If the recipient needs to know whether matching has improved, examine subsequent appraisals. The GFMAM assessment is retained for the wider question. Reopen this choice if failures extend beyond the selected flow, the correction leaves the problem unexplained, or a wider assessment reveals a common cause that changes the proposed arrangement.

### EAM.14:12 - Relations

[EAM.13](22-eam-13---track-realized-outcomes-and-reconsider-asset-plans.md) can reveal the recurring problem and [EAM.3](12-eam-3---establish-the-asset-information-and-configuration-ba.md) the information mismatch. [EAM.15](24-eam-15---decide-whether-and-how-to-change-engineering-asset.md) addresses reusable ways of doing the work; [EAM.16](25-eam-16---deliberately-continue-and-change-engineering-asset.md) addresses transmission and continued practice. [FPF A.22](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/51-a-22---structure-and-structural-views.md) supports selected structures and [FPF C.32.MWA](../../../sections/09-part-c---kernel-extension-specifications/87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md) the needed synthesis across unlike practice structures. [OPS.11](../ops/43-ops-11---coordinate-interacting-operating-structures.md) and OPS.11.1 support workload and flow adjustments within existing responsibilities. [OCE.9](../oce/31-oce-9---realize-a-bounded-organization-capability-increment.md) supplies a qualified realization or missing-condition result when organizational responsibilities or decision rights must change, or agreed responsibilities must become workable.

### EAM.14:End
