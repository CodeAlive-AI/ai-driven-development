## MNT.5 - Prepare Maintenance Service Capability, Spares, Tools, and Authority

> **Type:** Method
> **Status:** Stable

### MNT.5:1 - Problem frame

Use this pattern when a maintenance policy or intervention depends on support that may not be ready at the required time. The spare is in stock, but its applicability is unresolved; the tool is available, but no competent provider can use it in the outage.

Establish the support that makes the selected maintenance task feasible, or state which support is missing or unconfirmed. This is maintenance readiness for a stated task and use. Designing a changed workshop, service platform or supply arrangement uses [SYSE.12](../syse/35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md) where needed. A recommendation can be complete while readiness for its performance remains incomplete.

### MNT.5:2 - Problem

An available resource can be unsuitable for the task. Stock presence does not establish part compatibility, an organization chart does not establish available competence and a tool listing does not establish a usable measurement capability. A nominally quick repair can therefore have a long or uncertain response time.

Check the support the selected work needs. Request a missing record when the answer depends on what that record would establish.

### MNT.5:3 - Forces

More reserve support reduces some response delays but consumes storage, money and maintenance effort. Shared specialists and repairable pools can improve use of resources while creating contention. Long-term support must address obsolescence and shelf condition; an urgent task needs the smallest adequate answer now. Readiness decisions also affect the people expected to extend a shift or absorb unexpected work.

### MNT.5:4 - Solution

Derive support from the task content and its uncertainty. Use the applicable procedure to trace the work and the checks of its result. At each step, including the branches a new finding can open, identify what the performer needs before starting and what they release afterwards. Compare that with what the site already supplies, including access. A bearing replacement and a fault diagnosis may use different competence, tools and information even when they concern the same unit.

Check readiness at the point of use. For spares, establish applicability to the installed configuration and the condition needed for installation. Use the equipment and part specifications and the storage history to check material compatibility, preservation and shelf life where relevant. Check the procedure and the terms of the job for any confirmation a specialist must supply and when it must reach the crew. A certificate is useful when it supplies a required claim; collecting an unrelated certificate does not repair a compatibility gap.

Establish which tools and information each performer needs to carry out the task and what the verifier needs to judge it. The same party may do both where the terms permit. This may require the applicable instruction, fit-for-purpose measurement capability, access to configuration information and suitable workspace. A calibration label alone does not settle whether the instrument's range and uncertainty suit the measurement.

For providers, establish relevant competence, availability, access and action-specific authority. Include working conditions and likely task duration when these affect capability. If unexpected work would require relief, obtain a viable relief arrangement or preserve the resulting limit.

Compare the time needed to obtain support with the time the maintenance task allows. Even for one job, if a booking must precede diagnosis, try a booking that allows the work to continue under every finding still possible at booking time. Include any permitted changes of booking and the time needed to make them. Distinguish what can be prepared during continuing operation from what requires shutdown or protected access. Include supplier uncertainty, transit, acceptance and replenishment where they change response feasibility. For a repairable pool, consider units already removed for repair and common demands on the same stock; nominal pool size is not available reserve.

For a continuing service, work from the calls it undertakes to answer. Use the terms of service to try the allowed call patterns, including closely spaced calls. Include commitments still drawing on the same reserve. At each allocation, group the histories the allocator cannot yet distinguish. Try one reservation for the whole group and follow the calls, releases and remaining deadlines under each possible continuation (MNT.15 §4). If the second job must wait for the item to return to stores, a return after its deadline excludes that reuse even when the work periods never overlap. Where a direct transfer is authorized, use the time at which the next crew could actually receive and use the item. Conversely, one inspection result can serve two requests when both accept it for their distinct uses. Separate performances promised to two receivers must both be feasible. A bound on the total demand may suffice for a shortage decision before individual jobs are assigned.

Address the gap at the step that needs support. If several arrangements would suffice, compare their demands on the resources and time that matter here. The crew may need to use an existing spare, reserve a qualified specialist, resolve one applicability question or propose another window or response to the holder of that decision. A lost resource can defeat a plan while the original service remains due under its terms. If the support arrangement itself is inadequate across recurring tasks, return that enabling-arrangement development question to [SYSE.12](../syse/35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md) and the programme decision to MNT.13.

Return the task-specific readiness result with the condition that can invalidate it. A part reserved for this job can be reassigned; a provider can become unavailable; an installed configuration can change. Reopen only the affected readiness claim. A support deficiency limits the proposed work but need not prevent a useful diagnosis or recommendation.

### MNT.5:5 - Archetypal Grounding

In APP-MNT-01 the team has bearing R607 in stock. Before relying on it for the planned PS17 outage, the team must receive the specialist’s confirmation, in the form required for this job, that R607 is suitable to replace R551 in configuration C41. Until then, the team cannot begin that replacement. The planner can already give a recommendation conditional on this confirmation.

The team uses the available time to prepare the applicable instruction, reserve the qualified provider and check the required tools without entering the protected work area. The confirmation settles the part question. The team still needs to establish isolation and permission under [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md).

If confirmation arrives too late to finish preparation before shutdown, the team may lose this opportunity even though the part is suitable. Use [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) to assess another window or return to the choice of response. Entering the outage first and hoping confirmation will arrive would turn a support uncertainty into service exposure.

For a fleet of obsolete components, a different result may be necessary: a repairable pool with a credible turnaround arrangement or an engineering-approved replacement design. Purchasing more unusable legacy stock does not establish readiness.

### MNT.5:6 - Bias-Annotation

Inventory systems make material shortages visible while hiding interpretation work, contractor access and specialist fatigue. Include those support demands when they change the task. A procurement saving can move cost to downtime or the people expected to compensate for an unsuitable resource.

### MNT.5:7 - Conformance Checklist

Can the selected task be performed and judged with the part, provider, tool, information and access available for it? Are material compatibility and permission conditions supported? Do obtaining and relief arrangements fit the needed time? For one job, is support available when each step needs it? For a service promise, can the allocation cover the permitted combinations, timing and information available to the allocator? A design for provisioning and an actual reservation each require grounds for their respective claims.

Existing support can establish readiness for the selected task or reveal its deficiency, without building a new service platform or compiling the entire stock catalogue. An advice request can close while a deficiency still prevents the intervention.

### MNT.5:8 - Common Anti-Patterns and How to Avoid Them

“Two in stock” is taken as proof that two replacements can proceed. Check applicable condition, reservations and shared resources. A named service provider is treated as available capability when its competent person is committed elsewhere. Recover the actual obtaining arrangement and timing.

A complete support checklist is imposed on a simple recommendation. Limit readiness work to what the present result consumes, and identify separately the support, protections and permissions the crew will need for any later intervention and when they must be in place (MNT.7–9).

### MNT.5:9 - Consequences

The plan uses support that can contribute to maintenance. Some apparent quick fixes become infeasible; some preparation can proceed without consuming the outage. The added work is checking readiness and replenishment where planning previously relied on nominal resource counts.

### MNT.5:10 - Architectural Rationale

Readiness belongs between maintenance intent and feasible performance because selecting a technically sensible task does not obtain its means. Keeping the Method domain-specific preserves compatibility, repairable-stock and maintenance-access reasoning while reusing the general enabling-arrangement contribution from SYSE.12.

### MNT.5:11 - SoTA-Echoing

The question is how to turn nominal resources into a feasible maintenance response. This pattern adapts the human/material-support emphasis in GFMAM's 2021 framework, §6.5, into task-specific readiness reasoning. Against stock-count-only planning, the Method adds applicability, provider availability and obtaining lead time. It accepts some reservation and reconciliation effort to expose a real support limit before an outage begins. GFMAM identifies categories of maintenance support. Which records to obtain depends on what the task needs them to establish. Reopen when task content, support lead time or available capability changes. See [GFMAM's maintenance framework](https://www.gfmam.org/sites/default/files/2021-02/GFMAM%20Maintenance%20Framework%20-%202nd%20Edition%20Final.pdf).

### MNT.5:12 - Relations

[MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md) and [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md) identify task needs; [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) and [MNT.15](26-mnt-15---reconcile-simultaneous-maintenance-operation-and-su.md) consume readiness in coordination. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) establishes permission for the actual protected work. [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md) supplies configuration and history where applicability depends on them. [SYSE.12](../syse/35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md) supplies enabling-arrangement development, and [FPF A.2.2](../../../sections/05-part-a---kernel-architecture-cluster/10-a-2-2---system-capability-conditions-measures-and-fit.md) supports capability-envelope claims.

### MNT.5:End
