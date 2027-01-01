## MNT.1 - Identify the Maintained System, Use, and Permission Boundary

> **Type:** Method
> **Status:** Stable

### MNT.1:1 - Problem frame

Use this pattern when it is unclear which equipment a maintenance concern involves or what must keep working, in which configuration, for whom or under whose control. A planner asked to “fix PS17” needs a sufficiently bounded question before choosing a task or promising an outage.

Frame the maintenance question in terms the recipient can use. Identify the System, what it must do and any conditions on access or return to operation that affect the answer. If the request already settles those points, use it. To decide how to respond to the condition, use [MNT.6](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md). To check whether the proposed work will have the support it needs, including a suitable spare where required, use [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md). A change to the plant's service concept calls for the responsible engineering and operating decisions.

### MNT.1:2 - Problem

A stock number can identify a type of spare. An equipment tag may stay with a position through several replacements. Which unit occupied that position when the fault appeared, and what did the service require of it? Even a successful repair can leave the service unavailable if the team overlooked a shared controller, cooling supply or bypass.

The party requesting a recommendation may lack authority to stop the equipment, authorize intrusive work or accept restricted operation. Identify who can authorize the work before making a commitment to act.

### MNT.1:3 - Forces

A narrow boundary keeps the question answerable, but omitting a shared dependency can make the answer unusable. A broad inventory may reveal more equipment while delaying the urgent decision. Required functioning also varies with load, season and time horizon; a configuration adequate for reduced summer demand may be inadequate for peak demand. The useful boundary includes what changes this maintenance answer, not everything connected to the machine.

### MNT.1:4 - Solution

What must the recipient learn, decide or do? What are you to deliver, and by when? They may need an assessment of equipment condition, a policy, advice, an actual repair, evidence of functioning or a return to service.

**Can the advice be given before the work is ready?** Consider the combinations of conditions still possible. Could delays that the team can absorb separately prevent timely restoration if they occur together? Which response would you recommend in each case, given the time and risks involved? If the recommendation could change, obtain the missing evidence, qualify the recommendation or compare other responses ([MNT.6 §4](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt64---solution)). If the same advice holds in all remaining cases, give it with its conditions. That can complete a request for advice alone. The team may still have to establish that a particular crew or spare is suitable for the job ([MNT.5 §4](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md#mnt54---solution)).

If only a service shortfall is known, locate the affected point and time. Follow the supply and control connections back through the equipment in use then, including shared supplies. Keep more than one candidate if the evidence permits it. For an individual job, locate the actual unit and maintenance-relevant configuration. For a proposed policy, identify which installations, duties and times its terms would cover. A request about one recorded inspection can start with the item and time in that record. Where identity matters, find out what the tag identifies. For a position, use the installation and removal history to identify the unit in place at the time ([MNT.12 §4](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt124---solution)). Reconcile the installed constituents with the applicable descriptions where a difference could change the answer. If a configuration detail is unknown, ask which findings or actions depend on it. Establish what you can and identify what the missing fact still prevents.

**What must keep working?** Follow the service to the work that depends on it. On paper, vary the service level or duration. Trace its effects on the work and on others exposed to the change. Where possible, establish with those affected which losses matter to them even if work continues. Compare the service needed with any commitments the operator has made. Check the operating rules and the engineering limits for the installed configuration. Does a limit apply to the whole service, to particular users or to the equipment itself? For the service needed and for any service promised, specify the level of performance, delivery point, operating conditions and duration. Where there is a promise, identify any work that could still fail if the operator delivered exactly what was promised. What observable shortfall would count as a functional failure even while the equipment keeps running? Establish how much service loss is permissible. Check the evidence for available capacity, including any fallback, under those same conditions. If a limit or permission must be set or changed, obtain that decision from its authorized holder.

**Which functions could fail while normal output stays the same?** Check the protection and standby arrangements against the events the installation must handle. For each relevant event, identify what the equipment must do, how well and how soon. Could normal operation look the same if the response had failed? If so, look for evidence of how the equipment responds to that demand under the required conditions. [MNT.2 §4](13-mnt-2---select-and-reopen-the-maintenance-policy.md#mnt24---solution) helps decide whether a failure-finding task is warranted.

Trace the required contribution through the installed connections. Which supplies, controls or other units would the work affect, and which duties depend on them? Could configurations or operating states that fit the same evidence differ in the service to a user or in what the crew must verify? Follow the connections that could account for such a difference. Stop when the remaining details, taken together, cannot affect any requested answer, its grounds or the work due ([MNT.Reference §6](06-mnt-reference-6---applying-and-checking-the-whole-language.md)). If several units share an electrical supply, can service continue with those units isolated together? Check what each fallback can deliver under the planned isolation. Include affected people and other Systems wherever exposure, access or loss of service matters to the answer or limits the available work.

**What could the team repair or replace?** If the scope of work is open, start with the locations still consistent with the evidence ([MNT.3 §4](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md#mnt34---solution)). Use the installed arrangement and applicable maintenance procedures to find what can be repaired in place and which assemblies containing the fault can be isolated, reached and exchanged. The defective part may be inside a larger line replaceable unit. For each option, identify what the crew must disconnect, what can keep running, which connections and functions they must verify afterwards and what work remains on the removed unit.

Would the proposed work restore the required function? If the fault could lie outside the assembly, or a common cause could defeat its replacement, seek the evidence that would change the choice or find a response that covers the remaining possibilities ([MNT.6 §4](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt64---solution)). When the work is already specified, check its scope against the duty and configuration at hand.

Who may request the advice, and what may you tell the recipient? If a restriction also covers what the recipient could infer, consider the answer together with what the recipient already knows. For advice alone, settle the questions of authority that affect giving, interpreting or using it.

For the proposed work, use the operating rules and any applicable permits or delegations to establish who may permit access, stop operation and authorize the intervention. Who will have control? If control changes hands, who may transfer it to whom? Identify both who may authorize a return to use and whom those terms allow to resume use, including any restart. Check the scope and duration of each authority the proposed work requires. A participant who holds one of these powers may need separate authority for another.

Return the question in the existing work discussion or record. Identify each requested result, the equipment and configuration concerned, the required duty and period, and any operating limit, restriction on authority or unresolved fact that could affect that result or the work required. If the existing request already does this, use it.

**What does the test order require?** Does the requester need a test design, the performance of a specified test, a finding or a combination of these? An applicable earlier finding can settle a question about functioning. If a new test is required, keep it in the plan.

To design a test, take the duties and operating conditions you identified. How could performance fall short at each point of use, or a required response fail? Could the available readings agree in two states that call for different actions or give different answers to a question you must settle? Use the equipment connections and failure mechanisms to find where, when and under what load a difference could be observed. Check whether the observations together with existing evidence suffice under the acceptance criteria ([MNT.10 §4](21-mnt-10---verify-restored-functioning-after-maintenance.md#mnt104---solution)). If not, revise the test or identify what it leaves open. A supplied test may leave interpretation to the engineer. Before treating the work as evidence of design skill, find out who chose the conditions and observations.

For a consequential reliance claim, inspect the identity evidence, operating-source applicability and actual permission basis. Recognition of the right equipment is a lighter claim than assurance that a proposed act is permitted. A disagreement about the merits of a requirement belongs in a separate appraisal under [FPF C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md); it does not silently alter present authority.

### MNT.1:5 - Archetypal Grounding

In the constructed PS17 case, the request on 18 September 2026 concerns PumpTrain-PS17-B in configuration C41. Its bearing vibration is rising. The planner is asked whether to recommend bearing replacement at the next suitable outage. Permission to begin removing the bearing is a separate question. DistrictHeatingOperation-East can tolerate the agreed reduced-capacity state for four hours under the demand and standby conditions in its capacity assessment.

The planner compares the flow and pressure needed at the district heating delivery point this season with the agreed service. The running pump could supply both together even if the standby pump would fail to start on demand. The planner checks whether the evidence covers startup within the allowed delay under the load and supply conditions in the capacity assessment, then traces the standby supply against the proposed isolation boundary. Successful startup with the normal supply intact would not settle this second question. The planner checks that the capacity assessment covers the proposed isolation.

Inspection locates a defect in the bearing. In this installation the procedure allows the team to replace the bearing on site. That requires taking the pump train out of service. In this case the standby remains available and can provide the agreed service during isolation. The mounting and lubrication findings support replacing the bearing without changing the design. Given the permitted temporary duty and the alternatives compared in [MNT.6 §5](17-mnt-6---diagnose-condition-and-choose-a-maintenance-response.md#mnt65---archetypal-grounding), the planner can recommend replacement. To use this outage the team must receive timely confirmation from the specialist that the spare is suitable for C41 ([MNT.5 §5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md#mnt55---archetypal-grounding)). The operating controller decides whether to authorize shutdown and whether to permit the receiving operator to resume the duty.

If the standby train later becomes unavailable, the planner must reassess the service the other equipment can provide and whether the work can still be scheduled. The earlier assessment no longer justifies the four-hour allowance.

For a small noncritical fan with an unambiguous tag, known function and a currently applicable work procedure, the existing identification can be enough.

### MNT.1:6 - Bias-Annotation

An equipment register can omit a shared supply or a contractor's access needs. Find out who could lose service and who controls the affected equipment. Include the people and organizations whose exposure or authority affects the answer or the work, even if they have no entry in the register.

### MNT.1:7 - Conformance Checklist

For the requested use, can the recipient identify the item or range the claim concerns and the configuration distinctions that affect the answer? If a finding about a constituent decides a question about service, what supports the connection under the required operating conditions? Is required functioning tied to the relevant operating envelope and horizon? Are material service dependencies and loss allowances supported? What must any test establish? Does the order require you to design it, carry it out or interpret its results? If the scope of repair is open, what can the team actually separate and restore in this installation? Where authority affects the next step, have you distinguished who may permit access, authorize the work, transfer or accept control, authorize a return to use and resume operation?

An adequate existing answer closes this identification task. These questions do not require a complete inventory, a new permission record for advice or examination of unaffected constituents.

### MNT.1:8 - Common Anti-Patterns and How to Avoid Them

“Fix asset 204” leaves the required service unstated. Ask what the unit must contribute, under which conditions, and how to check that contribution after repairing a component. Include any required response that normal operation would leave untested. Stop tracing dependencies when the remaining details together cannot change the answer, the evidence required or the work due. For a bearing repair, check a shared supply if isolation could disable a standby unit.

A requester's urgency can also be mistaken for operating authority. For advice alone, check what the recipient may receive and give the recommendation within those limits. Before intervening, establish that the applicable authority covers this work ([MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md)).

### MNT.1:9 - Consequences

The recipient can see which equipment, duty and decisions the answer covers. Checking what the installation can deliver against what users need and any service commitments takes effort and can reveal why the question cannot yet be answered as phrased. Even when an operating limit or a missing permission prevents the work, the recommendation can help the recipient decide which condition to address.

### MNT.1:10 - Architectural Rationale

Function, configuration and control are identified together because each can invalidate the same apparently sensible repair. Checking them together can reveal that the team is about to diagnose the wrong unit or rely on permission that covers a different intervention. For a condition, policy or fleet question, you can start with existing identification if it is adequate.

Maintenance retains the function-in-use question. Broader investment, disposal and service redesign remain decisions of their own practices.

### MNT.1:11 - SoTA-Echoing

Which service and performance requirements must the maintenance regime sustain? This question follows from the account of maintenance delivery in [IAM’s *An Anatomy of Asset Management*, version 4 (2024), §7.7.5](https://theiam.org/media/5615/iam-anatomy-version-4-final.pdf#page=84). Use [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) for configuration identity. The historical [NASA RCM Guide, §§4.1.1–4.1.3](https://www.nasa.gov/wp-content/uploads/2023/06/nasa-rcmguide.pdf#page=34) relates system boundaries and performance requirements to functional failure. In [Driessen and colleagues’ analysis of line replaceable units](https://doi.org/10.1002/nav.22146), connections and disassembly affect the choice of which parts to replace together. For a given installation, use those distinctions to find the options its design and procedures allow. Here the practitioner also establishes who controls the proposed change and which service obligations still apply during the work. Reopen the boundary when a changed use, installed configuration or shared dependency could change the maintenance answer or invalidate its grounds.

### MNT.1:12 - Relations

[MNT.2](13-mnt-2---select-and-reopen-the-maintenance-policy.md) uses the bounded functioning question to select a policy; [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) and [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) use it to interpret failure and condition. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) and [MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) develop the action-specific permission and return-to-use results. [FPF A.1.SCR](../../../sections/05-part-a---kernel-architecture-cluster/05-a-1-scr---finding-the-acting-or-changed-system.md) supports System recognition, [FPF A.2.8.PER](../../../sections/05-part-a---kernel-architecture-cluster/17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md) supports permission and [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) supplies configuration identity and effectivity. [OPS.10](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md) supplies an operating capacity result when the maintenance question consumes it.

### MNT.1:End
