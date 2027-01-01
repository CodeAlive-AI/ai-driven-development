## SYSE.3 - Plan the Next System-Realization Action (Recursive Realization Network)

> **Status:** Stable

### SYSE.3:0 - Use This When

**Can we make or change this system? What can we do now to find out?** You may have a design, an operation that needs a result nobody can yet supply, or a new way of making something. Find where the capabilities of the builders could change the design, or a design choice could change what the builders need.

Use an existing plan if it already settles what to do. For a gap, identify what depends on what, and choose an action that can settle or avoid it. To decide how to organise the product, use [C.32.P2S](../../../sections/09-part-c---kernel-extension-specifications/81-c-32-p2s---problem-to-structure-architecturing-unfolding.md#c32p2s4---solution). For a decision about a particular production process or its readiness, use [§4.6](33-syse-3---plan-the-next-system-realization-action.md#syse346---obtain-specialist-results-without-absorbing-their-methods).

#### SYSE.3:0.1 - Terms and Distinctions

| Cue | Meaning used here |
| --- | --- |
| realization | Actual or intended Work and transformations by which an engineered System or configuration can be produced or changed. |
| realization-network description | A project episteme describing proposed transformations, participating Systems, result dependencies and gaps. It is distinct from the world-side network whose recognition conditions appear in :4.4. |
| build the builder | Engineer a system whose operation will enable the work on another system. |

### SYSE.3:1 - Problem frame

The design shows how the parts will fit in place. Can the builders get them there? What must still be accessible while they do so? The way to answer may involve changing the product, the equipment or how both are used.

The same question arises for a test, an installation or a change in service. [Section 5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk) shows how to decide what to try before committing to fabrication.

### SYSE.3:2 - Problem

A product breakdown can omit what it takes to make the parts work together. A schedule can include the work without establishing that the result of one operation will suit the next. Even a successful trial can depend on support the builders will lack.

Which result must reach which operation, in what state and when? What can the proposed means of production actually deliver? Where they fail to meet, what would we have to learn, provide or redesign?

### SYSE.3:3 - Forces

| Force | Tension |
| --- | --- |
| Architecture intent and physical feasibility | Selected structures guide realization, while their candidate or decided status does not make them actual. |
| Backward dependency and forward Work | Reasoning backward reveals missing support, while actual Work and change proceed through their own facts and may follow another order. |
| Useful recursion and endless decomposition | A missing transformer capability can open another realization branch, while a bounded next-action question may need only the first unsupported branch. |
| Readable provisional description and typed relations | A provisional realization-network description makes dependencies visible, while an actual `E.18.NET` selection requires independently identified members, obtaining relations, and endpoint bindings. |
| Shared platforms and local conditions | A platform can enable several branches, while its name does not establish availability, fit, capability, or one universal pipeline. |
| Project focus and specialist depth | The engineer keeps the whole realization question in view. Where it depends on a specialist contribution, establish which method answers it and who is entrusted with the decision. |
| Plan stability and revision from feasibility evidence | A WorkPlan coordinates the next action, while new evidence can revise the branch, architecture candidate, system concept, or project focus. |

### SYSE.3:4 - Solution

**What must become possible at the next operation? What can we make possible with the means at hand?** Use the [long mantra](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm43---derive-the-long-mantra-from-the-intended-use) in either direction. With [P2W](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e1814---solution) check which part of the accepted problem the proposed use of the capability would solve.

- From a [test of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together), find the state in which a contribution must reach the next operation. What could produce it? A trial of the means of production may suggest the first design worth pursuing.
- From a new capability, take what the builder can now deliver and follow it into the receiving operation. If none is known yet, look for work that waits for, recreates or goes without that result (SYSE.2 §4.3). [Which previously unattainable option does this open](../../../sections/09-part-c---kernel-extension-specifications/138-c-40-np---continue-from-a-result-to-new-attainable-problems.md#c40np42---construct-the-next-worthwhile-attainable-problem)? Keep the trial conditions in view. Once the builder is in use, [return its demonstrated limits to the operating decision](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions).
- With a design in hand, use §4.1. In all three cases bring what the next operation needs and what its predecessors can deliver together in [§4.2](33-syse-3---plan-the-next-system-realization-action.md#syse342---describe-one-realization-branch).

#### SYSE.3:4.1 - Start from the proposed or selected architecture

Which aspect of the design could prove hard to realise? Recover the [structural choice](../../../sections/09-part-c---kernel-extension-specifications/79-c-32---architecture-candidate-synthesis.md#c324---solution) and the effect it should preserve. Which parts and configurations must work together? What must be true while they are brought together? A condition on the completed system can leave that question open. [Section 5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk) shows what this changes before fabrication.

Keep a proposal open while investigating it. For a decision already taken, retain the constraints and the grounds for reconsidering it. Where a function still lacks anything that could perform it, take what the builders can supply back to [the search for a design](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse54---solution).

#### SYSE.3:4.2 - Describe one realization branch

Work back one operation. What can the builder start with? What can it change, make or assemble, by which method? For something new, identify when it will first exist and what will count as complete. Until then the work acts on things already there.

Name the contribution in the terms of the work. [What can the proposed performer actually do](../../../sections/05-part-a---kernel-architecture-cluster/10-a-2-2---system-capability-conditions-measures-and-fit.md#a223---positive-solution) with the available means, access and time? Separate its contribution from what another party would have to provide or authorise ([§5.2](33-syse-3---plan-the-next-system-realization-action.md#syse352---manufacturers-erp-enabled-planning-change)). [What has the supplier undertaken, and for whom?](29-syse-8---develop-an-integrated-offering-and-provider-concept.md#syse841---perform-the-move) Establish that its terms cover this configuration and occasion.

**Will the next operation be able to use the result?** Trace the state the first operation leaves, including what it consumes, blocks or makes inaccessible. Follow that state through transfer and waiting. One attainable match establishes a possibility. For a guarantee, what will the builder know when action is due? For each state of knowledge at that time, including no reply by then, [find one response that works in all cases still open](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together). Test what the receiver can do with the result. Could one report hide a [difference the next decision needs](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support)? If the handover fails, narrow the variation at its source, change the receiving operation or reconsider the design ([§5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk)).

**Can we repeat it?** Trace the occasions requiring this result under the intended load. For each occasion check whether a usable result arrived in time and what intervention it took. Include occasions with no attempt or an abandoned attempt. For a rate, count occasions served in time out of all those covered. For a known nonzero total, count unresolved occasions first as late or unserved and then as timely to bound the rate. For missing entries see SYSE.36 §4.6. Check whether the same help would be available with competing work (§4.6). For a forecast, which loads, starting conditions and help could occur together in production? Check what the builder could still serve and how much it could replenish before the next demand. For a predicted rate, justify carrying the result for each kind of occasion over to the proposed workload, including the mix of jobs ([SYSE.11 §4.1.1](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression)).

**Which combinations work?** For each product variant, which operations would it add, replace or remove? Keep the feasible orders with the means each would need. Choosing an operation from one alternative and equipment from another may leave no way to perform it. Work the other way from the available equipment to the designs it could support.

**Can we get there and leave the result usable?** Trace the whole transition. For a physical move include bringing the means into position, keeping the necessary support and withdrawing them. Can each operation finish with what the next one needs, while other work continues ([§5.3](33-syse-3---plan-the-next-system-realization-action.md#syse353---occupied-building-retrofit))? What must [remain in service](41-syse-55---plan-a-change-to-a-system-in-service.md#syse554---solution) while the change is made? Include any required recovery from a failed attempt. Test the doubtful transition. If it fails, try a different order while the design remains open to it.

#### SYSE.3:4.3 - Find the first unsupported answer

Where do the two accounts first fail to meet? Distinguish a missing fact from an unavailable means and from evidence that rules the way out. Check shared conditions too. Can the same builders, equipment and inputs serve the branches together at the times each needs them? Could the same result depend on help that will no longer be available? The first obstacle you encounter need not be the best one to investigate first.

**Which question is worth settling first?** Start with the decision that has to be made and the time left to act. Keep work already owed in the plan. Exclude sequences that would lose essential access or break a commitment. If either of two checks can come first, compare the two orders before commissioning either. What would you still have to do after a favourable answer, an objection or an inconclusive result? One answer may eliminate a check, narrow it to a single configuration or reveal a need to obtain other means. Compare the time, effort and opportunities left in each case. Include the cost of the first check itself (`C.11.DUA:4.2`). Count preparation still owed, including when it would become too late to start it. If the order makes little difference, take a feasible starting point. If doing things separately would lose a necessary opportunity, plan the actions together and establish that all can start in time.

To choose between seeking evidence and changing the means of production, try the favourable answer first ([§4.6](33-syse-3---plan-the-next-system-realization-action.md#syse346---obtain-specialist-results-without-absorbing-their-methods)). Would it let us act? For an example where the first answer narrows the next check see [§5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk).

#### SYSE.3:4.4 - How far back should we trace the means of production?

**[Build the builder](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm411---develop-a-creator-from-the-use-its-products-must-support).** Could a change to the product or the work remove the obstacle? Could another creator do the work? If the creator must change, [express its new behaviour in acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Use the inputs, support and simultaneous demands it will face. Include the choices it will have to make. If it must devise the test, leave that choice to it ([§5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk)). Trace each choice back to the information and means available at that step. To check whether a distinction is needed, take all the tasks that still look alike to the builder. Which first operation could it perform on each, and could one choice leave it able to finish whichever task it faces using only what it can learn in time (§4.2)? If a task lacks any workable first step, look for the missing means. If each admits a way but none covers the group, find a difference the builder could learn in time. Change the handover, the means of making the choice or the product design. Use existing evidence of actual performance where it applies. [Try the creator in operation](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) when a trial is due or could resolve a material doubt at worthwhile cost. Follow the result into the next operation: which designs can we now make and use ([SYSE.2 §5.2](23-syse-2---develop-linked-use-and-system-concepts.md#syse252---manufacturers-erp-enabled-planning-change))?

**Can the builders start together?** Follow the chain of work needed to supply the missing means of production only as far as the next action, its justification or a required check may depend on it. For each builder, [locate the first operation that needs an output from another](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20413---construct-alternatives-by-changing-the-obstructing-relation). Can a result from an earlier run still serve? Could they exchange usable intermediate results? If each must wait for another in the group to finish before it can start, none can go first.

Try designing a joint operation. What can the builders do from the initial state with the equipment and inputs already available? When each operation will deliver its stated outputs as soon as it is performed with the required inputs and every result remains usable, mark what is available at the start. Add the outputs of any operation whose inputs are all marked. Repeat until the job can be completed or nothing more can be marked. Keep the operation that first supplied each new result. It can use the earlier ones. A missing result cannot first appear later by these rules, since the operation producing it would have had all its inputs marked. This argument requires finite, complete lists of operations and results, fixed conditions and no competing demands or deadlines. For consumable or expiring inputs, follow the actual possible states instead ([SYSE.5 §4.1.1](26-syse-5---develop-an-engineered-system-s-functional-organizat.md#syse5411---construct-the-joint-functioning)). At each exchange, check that the state they can produce together lets the work continue (§4.2). Test the start without supplying any result the builders must first produce themselves. If they still need an initial contribution, try a simpler tool, an earlier version or an outside source. Follow the first usable output to the next operation. For continuing production, what has to stay available? Could the builders repeat the work without the help provided only for the first run?

For several branches, describe the proposed connections. What one operation makes or changes, when it becomes available and how another operation uses it matter more than a generic arrow between two builders. Mark any connection still to be established. For a claim about an actual network [trace the participating flows and their direct links](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/60-e-18-net---network-of-transformation-flow-structures.md#e18net45---preserve-the-direct-cross-flow-relations). The order of work needs its own grounds.

#### SYSE.3:4.5 - Plan the next Work separately

Use the current [WorkPlan](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/17-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a1524---solution---uworkplan-as-an-account-of-intended-work-over-a-planning-horizon) where it suffices. For the next action specify the object, available time, intended work, method, performer or conditions for selecting one and the conditions under which that performer could obtain a useful result. A team that can investigate feasibility and the system that would eventually do the work can differ ([§5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk)). What will this action show, and what will each plausible result allow us to do?

Before starting, establish the capability, access, resources and authority actually needed. If the plan calls for means you cannot obtain yet, plan how to get them in time or identify what prevents a start. Keep an intended assignment distinct from [one in force](../../../sections/05-part-a---kernel-architecture-cluster/09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a214---solution). On return, establish [what work took place](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/16-a-15-1---u-work-dated-performed-work-occurrence.md#a1514---solution--admit-dated-work-occurrences-under-uwork) and what it achieved. [Changing something that exists](../../../sections/05-part-a---kernel-architecture-cluster/36-a-3-4---u-transformation-actual-bounded-change-under-conditi.md#a344---solution) and [bringing a new system into existence](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/28-a-15-prod---production-work-entity-identity-inception-and-pr.md#a15prod4---solution) call for different evidence.

#### SYSE.3:4.6 - Obtain specialist results without absorbing their Methods

What would still stand in the way if the specialist confirmed feasibility today? Follow the planned operation from the point where the team tries to start it. Check what has to be present, who can use it and who can authorize the work. Compare these needs under §4.3 before choosing what to arrange first.

If a judgement could settle the question, use an applicable one or use `SYSE.9` to decide what to request. If the means exist but access needs arranging, identify who can grant access and when. If the means have yet to be made or qualified, use :4.4 to decide whether to develop that branch now. Use `SYSE.12` where readiness depends on shared facilities or support. Several of these tasks can be needed together. The appropriate specialist practice supplies the detailed Method.

| Current gap | Result needed here | Practice that keeps the detailed Method |
| --- | --- | --- |
| A shared tool or platform lacks a capability | Can the team extend it within its rights or must the provider change it? Which version could support the work in time? | [Platform engineering](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse124---solution) or the applicable specialist practice |
| A transformer organization lacks a suitable structure, assignment, authority, or coordination relation | a named organizational or authority result and its conditions | Organization Engineering, Systems Management, Governance, or the applicable authority practice. For interdependent product and organization design choices, see [OCE.7 §4.0](../../management-dpf-suite/oce/29-oce-7---coordinate-product-or-service-and-organization-archi.md#oce740---one-first-paired-decision). |
| Projects compete for means or affect one another’s cost or benefit | Can the projects use the available capacity in time? Even with ample capacity, does undertaking one change the cost or benefit of another? | [OPS.10.2](../../management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10243---place-the-work-and-distinguish-the-resulting-conclusions) for a schedule; [OPS.10.1](../../management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10143---build-the-finite-or-changing-regime-account) for the effect of recurring and simultaneous calls; project portfolio management for the choice of projects |
| A configuration or integration relation is unresolved | the configuration identification, compatibility, change, integration, or release result needed by the branch | configuration or integration practice for that domain |
| A capability or use claim needs a challenge | the claim-bound evidence and reliance result | `SYSE.4` and the applicable assurance or specialist practice |

Before committing, check what the chosen arrangement leaves for each party. If making it, establish the production capability and means. If buying, who tested what, what will arrive, and what will the recipient still need for tests, operation and support? For reuse, will the earlier evidence hold in the new conditions? Combine these checks when the work combines the options ([SYSE.24](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md)).

#### SYSE.3:4.7 - What can start now, what prevents a start and which choices could change?

Use the current description of the dependencies and the plan. Where is support missing? What can we do about it now? Which choice would the result change? Identify an attainable action or set of coordinated actions and why to start there, or state what prevents one. Stop optional work on that branch when a better answer could no longer change the choice or its grounds. Keep any required check in the plan. Before committing to production, establish the remaining grounds for readiness ([§11.1](33-syse-3---plan-the-next-system-realization-action.md#syse3111---choose-the-next-action-with-an-implementation-preparation-alternative)).

When the result comes back, check what the means can now supply. If a different method, order or creator would give the needed result, the product design may stand. If **no admissible way remains**, reopen the choice that imposed the obstacle. Failing to find one in a partial search leaves feasibility open. A successful trial can reopen a choice too: which constraint no longer rules a design out? Carry the result to every decision that relied on that constraint.

Return to [the concept of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) when what must be achieved is in doubt. Revisit [the project focus](20-syse-1---choose-and-reopen-the-project-system-of-interest.md#syse14---solution) when its own grounds change. A change to the builder can leave both intact.

### SYSE.3:5 - Archetypal Grounding

These examples illustrate how to choose a first action by finding what could prevent a design from being realized. In the first, the team has to establish whether two means of production can work together. In the second, the ability to change a technical interface and authority to change the meaning of its data may lie with different parties. In the third, the realization work has to preserve another use of the same system.

#### SYSE.3:5.1 - Pumping station under flood risk

The discharge assembly of `FloodPumpStation-7` must change to move water under the selected flood load without unacceptable downstream harm. The proposed design calls for mating faces to line up after welding the manifold. Can the supplier make it? Its agreement to provide access to the welding cell gives the engineers a way to investigate.

A fixture can hold the blank to the specified geometry, but its clamps can obstruct the weld. Trace the tool to each joint with the clamps in place. Can the cell complete the welds in a feasible order? Can the crew then remove the fixture and will the faces still line up? Separate demonstrations of holding and welding do not settle the question ([§4.2](33-syse-3---plan-the-next-system-realization-action.md#syse342---describe-one-realization-branch)).

The design team asks the fabrication engineers to compare fixtures for the proposed discharge interface before the choice is fixed. The engineers need the material and tolerance data, fixture geometry, current cell layout and permission to inspect it. If a layout is missing, can they obtain it in time or establish the answer without it? For the required fit, the faces must line up after the fixture is removed. Alignment under restraint leaves movement on release open. If the decision also depends on whether the engineers identify this check themselves, look for comparable work done without that hint. If still in doubt and it matters enough, give them the joint design and the fit needed at assembly and see which checks they propose. Measuring on instruction would show only how they carry out that check. Neither performance by itself establishes that the cell can weld this manifold ([§4.5](33-syse-3---plan-the-next-system-realization-action.md#syse345---plan-the-next-work-separately)).

A welding engineer may be able to establish reach from the proposed fixture geometry and the supplier’s cell data before ordering a fixture. To settle alignment, obtain evidence of the geometry after release. Does the assembly still meet tolerance? If the team needs to try the operation with an actual fixture, could it borrow a suitable one in time? If it must develop one, identify the toolmaker and the capabilities needed to supply it. If toolmaking must start now to leave time for the trial, plan it now ([§4.4](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production)). The fixture serves production and stays outside the pump assembly.

A failed trial can rule out one fixture. Look for another way to make the same assembly. Reopen the affected `C.32` comparison if no admissible way remains. Reassess the station concept under `SYSE.2` only if its use or concept claim must change.

**[Which check first?](33-syse-3---plan-the-next-system-realization-action.md#syse343---find-the-first-unsupported-answer)** The team wants the quickest reliable way to find out whether one proposed fixture allows access to every joint in the installed cell. The engineers have the drawings and access to the installation record. There are two possible layouts. One engineer does the checks in sequence. Reading the installation record takes fifteen minutes and identifies the layout. Assessing reach from a drawing takes two hours per layout. Assume each assessment settles the question for that layout.

If the drawings give the same answer, checking both would save the record lookup. That takes four hours. If they disagree, the engineer still has to look up the layout. Checking the record first leaves only one drawing to assess and takes two hours and fifteen minutes in total. Starting with one drawing and then looking up the layout can take just as little time if the engineer guessed right, but needs another two hours if the other layout is installed. Of these three plans, only looking up the layout first assures an answer within three hours. The advantage comes from narrowing a check the team will still have to make.

#### SYSE.3:5.2 - Manufacturer's ERP-enabled planning change

The planners in [SYSE.2 §5.2](23-syse-2---develop-linked-use-and-system-concepts.md#syse252---manufacturers-erp-enabled-planning-change) need to know whether the manufacturer can promise six units. Now suppose the warehouse reports cases. Can the integration engineers supply the answer by the time of reservation?

To convert the case count to an exact unit count, the engineers need to establish how many units those cases contain. The migration service can run a selected conversion. Having access to it gives the engineers no authority to redefine a case.

Suppose the warehouse can issue individual units. One case remains free with either six or eight units. Either covers six. If the order is for seven, the same record now leaves the stock decision open. Look for a packing record tied to this case. If that record cannot arrive in time, can the warehouse count the units before reservation? Otherwise take the uncertainty back to [whoever can change the offer](23-syse-2---develop-linked-use-and-system-concepts.md#syse244---compare-changes-on-either-side-of-the-boundary). Even for six, a yes about stock will not give the balance for the next order. Test the reservation and what it leaves available together ([§4.2](33-syse-3---plan-the-next-system-realization-action.md#syse342---describe-one-realization-branch)).

If those authorised to set the warehouse recording rules agree to include pack sizes from now on, that leaves the contents of previously packed cases open. Reconsider the interface if no available source can support the needed decisions. Return to the concept of use only if what the service should do comes into question.

#### SYSE.3:5.3 - Occupied building retrofit

Consider moving the control cabinet in [the occupied building](23-syse-2---develop-linked-use-and-system-concepts.md#syse253---occupied-building-heat-pump-control). Suppose the occupants must retain an exit and the heating must stay within the agreed limits throughout the move. The building operator grants an access window. Can the installation crew use it?

Have the site engineer trace the crew’s access with the lifting equipment in position. If the lift blocks the only exit, an empty corridor at either end of the job proves little. Can the crew bring in the equipment another way or move the cabinet in sections? Can they support the load and isolate the work area along that route? Check that the heating technician can reach the controls through the change. Try the temporary controls before disconnecting the old ones. Allow time and access to restore control if the change fails.

If no arrangement preserves both uses, compare cabinet positions again. Changing the conditions of occupancy is a different proposal. Establish who can make that decision and what would still have to be protected ([§4.6](33-syse-3---plan-the-next-system-realization-action.md#syse346---obtain-specialist-results-without-absorbing-their-methods)).

### SYSE.3:6 - Biases to Watch

These biases recur in realization planning. **Diagram-made feasibility** treats a product tree, schedule, or toolchain
description as proof that capable transformers and relations obtain; return to the first unsupported branch.
**Endless builder recursion** expands every dependency before choosing useful Work; recurse only when the added
branch could affect what the team can do next, its grounds for proceeding or a check it owes (§4.7).

### SYSE.3:7 - Conformance Checklist

| ID | What to check |
| --- | --- |
| `CC-SYSE3-1` | Name the use, what the receiving operation needs and what could supply it. Where a design is available identify the relevant structures, linked choices and constraints. Check what must hold throughout the transition and afterwards. |
| `CC-SYSE3-2` | If a function needed for that use has no candidate bearer, use the proposed contribution or newly available means to open or revisit the architecture question under `A.6.F` and `C.32`. |
| `CC-SYSE3-3` | Use a sufficient existing plan. For a gap, identify the branch or shared condition, the means or transformer needed, the next feasible WorkPlan item or obstacle to it and the earlier answer that could change. If several checks could come first, explain what work and time would remain after each and why the proposed order serves this decision. |
| `CC-SYSE3-4` | For an actual change, use `A.3.4` to establish what changed in the continuing system. For a new System, establish when it first exists and what production has achieved before attributing any subsequent change to that System. |
| `CC-SYSE3-5` | Keep a proposed transformer and its role in the plan. For a claim of actual assignment use `A.2.1`. For a claim of capability use `A.2.2`. Establish each on its own grounds. |
| `CC-SYSE3-6` | Keep the realization description and `A.15.2` WorkPlan distinct. Establish performed Work, actual change, production and the actual network from evidence of each. |
| `CC-SYSE3-7` | Pursue the realization of a transformer System, capability, Method, tool, resource or platform contribution here as far as the next action, its justification or a required check depends on it. |
| `CC-SYSE3-8` | Keep proposed dependencies distinct from an actual transformation flow or network. For the latter check the members, relations, constraints, endpoint bindings and use under `E.18` and `E.18.NET`. |
| `CC-SYSE3-9` | For platform, organization, operations, portfolio, configuration, integration, authority and assurance questions, identify the specialist result and Method. What can that result settle and what still needs to be arranged? |
| `CC-SYSE3-10` | If one branch fails, check the remaining ways to realize the design. If a new capability removes a constraint, reconsider the designs it ruled out. In either direction, reopen only the architecture, concept, use or project-focus claims whose grounds have changed. |
| `CC-SYSE3-11` | Keep `DesignRunTag` and flow valuation local to their leaf bindings. Establish any wider order of work independently. |

### SYSE.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Working symptom | Repair |
| --- | --- | --- |
| Architecture realizes itself | A selected module or interface is treated as evidence that it can be produced, changed, integrated, or qualified. | Name one realization branch, transformer System, enabling condition, and the earlier claim to reopen if feasibility fails. |
| WBS as realization network | Work packages or schedule rows stand in for changed referents, transformer Systems, capabilities, and relations. | Keep the WorkPlan as intended Work and describe the realization dependency separately. |
| Transformation before existence | A future pump assembly, software deployment, or building configuration is said to change before it exists. | Name changes to pre-existing referents and use `A.15.PROD` for later identity inception and completion. |
| Creator hierarchy | Fixed developer, builder, producer, and operator levels replace case-specific transformer roles and recursive dependencies. | Trace a missing means of production further when the next action, its grounds or a required check depend on it (§§4.3–4.4). Admit each System and assignment separately. |
| Universal platform pipeline | One toolchain or internal platform is prescribed for every engineered System. | Treat the named platform System and its capability, interface, availability, and change contribution as one possible branch. |
| Diagram-made network | Arrows labelled *builds*, *uses*, or *depends on* are treated as an actual `E.18.NET` structure. | Trace a supplied result into the operation that uses it (§4.4). Compare what each participant produced or received, where and when. Keep the network provisional until the participating flows, links, ends, constraints and use are established (`E.18.NET`). |
| Specialist absorption | Systems Engineering silently chooses organization structure, resource priority, configuration policy, safety argument, or platform Method. | Obtain the specialist result the branch needs. Establish who is authorized to decide for this project and the grounds that decision requires. |
| Restart every earlier decision | Any failed fixture, interface, or supplier result reopens project focus and all earlier decisions. | Reopen only the branch or architecture claims that the result changes; reopen a wider decision only when that answer also fails. |

### SYSE.3:9 - Consequences

One investigation can settle the next choice while much of the realisation remains open. That saves work on discarded designs when preparation can wait. The team still has to establish that the chosen combination can operate under the conditions of production.

### SYSE.3:10 - Rationale

A product can work in its final position yet be impossible to install. A builder may supply every part on its own but be unable to supply the combination needed in time. Following the transition in both directions exposes the missing operation and shows which choices really depend on it.

### SYSE.3:11 - SoTA-Echoing

**Which combinations should we try?** Separate lists of product variants, operations and equipment leave their compatibility open. In §§4.1–4.4 adopt [Eichenwald et al.’s comparison of needed and available capabilities](https://doi.org/10.1016/j.procir.2024.03.018). Adapt [Ghanjaoui et al.’s aircraft assembly planning](https://doi.org/10.1007/s13272-024-00773-3) and [Meixner et al.’s exploration of alternative sequences](https://doi.org/10.1016/j.jss.2024.112007): follow a change in design through the operations, orders and resources it admits, and try the reverse from the resources. A model can narrow the search. Try the doubtful transition under the conditions the model leaves open.

**What can a production trial establish?** [BMW’s collision checks](https://newsroom.bmwgroup.com/global/bmw-group-scales-virtual-factory/) combine design data with scans of the line to check clearance throughout the movement. [Figure’s account of loading a welding fixture at BMW](https://www.figure.ai/news/production-at-bmw) distinguishes placement success, time and manual intervention. Adopt that distinction in §§4.2–4.4: could the operation be repeated with the help available in production? A clear path alone cannot settle that question. The reported targets are not results.

**Which dependence matters?** Adapt the distinction between [competition for resources](https://doi.org/10.1016/j.ejor.2022.09.033) and [changes to cost or benefit from doing work together](https://doi.org/10.1016/j.plas.2023.100115). In §4.6 request the schedule or portfolio judgement that turns on it. For evidence about shared means see [SYSE.12 §11](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse1211---sota-and-source-use); for opportunities and limits of frequent trials see [SYSE.11 §11](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse1111---sota-and-source-use) and [SYSE.14 §11](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse1411---sota-and-source-use).

#### SYSE.3:11.1 - Choose the next action with an implementation-preparation alternative

**Are we deciding what to try or committing to production?** The [NASA Systems Engineering Handbook, §§5.1.1.2.1–2](https://www.nasa.gov/reference/5-1-product-implementation/) gives a useful check on what must be ready to make, buy or reuse a product. Apply it where that decision is due. Reuse any preparation that already identifies what to do now and what the answer could change.

For an earlier design choice, [§4.3](33-syse-3---plan-the-next-system-realization-action.md#syse343---find-the-first-unsupported-answer) can leave preparation for unused alternatives undone. The saving depends on what can wait. If obtaining the means takes longer than will remain after the investigation, decide about them now. Include the cost of keeping alternatives available. Reconsider when another project claims the same means ([§5.1](33-syse-3---plan-the-next-system-realization-action.md#syse351---pumping-station-under-flood-risk) shows the stopping point for a single project).

### SYSE.3:12 - Relations

- A compatible `SYSE.6` architecture decision supplies only the selected structures, constraints, alternatives,
  accepted losses, and reopen conditions needed by this realization question. A compatible `SYSE.8` provider-
  arrangement account supplies only supported provider claims and design constraints that change a branch.
  Before relying on either account, check its subject, configuration, use, horizon, evidence window and availability. If it cannot supply the needed claim, use a
  qualified direct source or record the missing result.
- `C.30` supplies the grounded architecture question and claims; `C.32` supplies candidate configurations over
  selected structures; `C.32.PAD` supplies a project architecture decision when that question is current.
  A missing architecture function bearer reopens the bearer question under `A.6.F` and `C.32`.
- `A.1.STM` keeps the outside-use, architecture, and realization questions in attention while the engineer finds
  the first unsupported answer and later relates observed Work and change through independently grounded facts.
  It supplies neither Work order nor an actual realization network.
- `A.2` supplies the local `TransformerSystemRole` kind; `A.2.1` supplies an obtaining assignment; `A.2.2`
  supplies holder-dependent capability and its envelope, measures, qualification window, and currentness.
  Candidate wording and WorkPlan content establish none of these facts.
- `A.15.2` supplies a WorkPlan for intended Work. `A.15.1` and `A.3.1` govern actual Work and enacted Method.
  `A.3.4` governs actual bounded change, and `A.15.PROD` governs subject-specific production results and
  completion claims when those distinct questions are current.
- `E.18` supplies one selected transformation-flow structure. `E.18.NET` supplies a selected network only after
  independent members, obtaining relation occurrences, endpoint bindings, constraints, and use frame are
  established. Before that boundary, keep a provisional description and name the missing discriminator.
- Carry the dependencies that apply to the intended increment into [SYSE.11 §4.1.1](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression). What was actually tried? What follows for that increment if the trial used a substitute?
- Feasibility, integration, configuration, cost, delay, and evidence results can change the affected branch,
  architecture, concept, use or project-focus claims. Platform Engineering, Organization Change,
  Operations, portfolio selection, configuration, safety, security, governance, law, finance and other specialist practices supply the relevant Methods. Use effective decisions or obtain missing decisions from the parties holding the corresponding authority.

### SYSE.3:End
