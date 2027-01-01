## MNT.10 - Verify Restored Functioning after Maintenance

> **Type:** Method
> **Status:** Stable

### MNT.10:1 - Problem frame

Use this pattern when a performed maintenance task is being used to claim that the System can again support its required use. A bearing replacement is complete, but the receiving operator needs evidence about functioning under the relevant configuration and load.

Establish the functioning claim that the available evidence supports, or return its unsupported portion. “Restored” means adequate for the stated use and envelope; it need not mean as-new equipment or absence of every defect. [MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) handles the distinct permission and transfer of control for resumed use.

### MNT.10:2 - Problem

A completed procedure can leave the original problem unresolved or introduce another fault. An unloaded spin can appear successful while a loaded duty fails. Conversely, repeating every earlier test wastes time when the intervention did not affect those claims and their earlier evidence remains applicable.

The check must be able to reveal the defect that would invalidate the receiving functioning claim.

### MNT.10:3 - Forces

Representative testing improves evidence but can consume the outage and create its own controlled exposure. A short test can support an immediate operating claim while leaving long-horizon reliability unresolved. Check whether a specialist finding or an independent check is due. For additional assurance, weigh the consequences of a mistaken conclusion and what the proposed check could reveal against its burden. Additional signatures support assurance only through the checks they represent.

### MNT.10:4 - Solution

State the required functioning claim, actual configuration, operating envelope and relevant horizon. Recover the operating and engineering acceptance basis. For each function in question, identify what would count as inadequate performance, failure of protection or a harmful interaction with other equipment. Even if a separate restriction prevents a return to service, establish any findings about functioning still due or state what the evidence leaves open.

Relate the intervention to those claims. Identify the functioning it was intended to restore and credible faults it could have introduced. Identify the property each earlier inspection or test established. Check the identity of the item and the range of duty the evidence covers. Reuse the evidence when it establishes the required property for the item now being returned, directly or through a qualified relation from the tested item and conditions. Reopen a check when a changed component, load or acceptance criterion defeats its grounds. If a new witnessed run was ordered, arrange it even when the technical question already has an answer.

To select a check, try an inadequate service that could still give the available readings. Trace how that shortfall would show up under the required duty and compare the expected observations with those for adequate service. Compare the possible readings, allowing for measurement uncertainty, with the rule for accepting the result. If inadequate service could pass, establish what risk of a mistaken decision the acceptance basis allows and whether the check meets it. If timely restoration depends on passing the check, also ask whether adequate service could fail it or leave the result open. Could you resolve that outcome before the service is needed? Keep any stronger claim open. Include observations during the intervention when later tests could miss an introduced fault (MNT.9 §4). Use the applicable equipment procedure, measurement basis and competent providers. Where real operating conditions cannot be represented, state what the test does and does not establish. A measurement needs suitable range, uncertainty and operating context for its acceptance comparison.

Check which relationships the claim or the terms of acceptance specify in addition to individual limits. Where several limits must hold together, establish that they hold at the same duty and time. For readings on different runs, try varying the load or distribution between them while keeping the readings unchanged. To infer simultaneous performance, establish a relation that rules out a shortfall under those operating conditions, or obtain evidence covering the same interval. For a limit that applies throughout, bound what could happen between readings. If a minimum varies, check the margin over the minimum in force at each instant. Include the part of the interval before the first reading and after the last. When a claim concerns service at several outlets, work back from what each must receive to the connections and operating states that determine the distribution. A reading of total flow can settle a limit on that total directly. For a minimum at each outlet, compare a supported lower bound for each branch with its own minimum under the same operating conditions. Use upper bounds for maxima. Select the observations or calculations still needed after using those grounds.

For a complete flow balance at the same duty, subtract an upper bound on all simultaneous diversions, losses and accumulation from a lower bound on total inflow. The remainder is a lower bound on delivery to the outlet in question. If it falls short, can the low inflow and high diversions actually occur together? To disprove the guarantee, establish a feasible distribution that leaves this outlet short. See the [change from total delivery to delivery at each outlet](21-mnt-10---verify-restored-functioning-after-maintenance.md#mnt105---archetypal-grounding).

Plan the check's controlled state transitions with [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) and its time with MNT.7. Verification that requires energization or other exposure does not inherit unrestricted permission from the earlier protected repair. The applicable procedure governs how the test state is established and ended.

Compare observed outcomes with the stated basis. Retain the actual subject, load, duration and material limitations. Give the resulting claim for that duty. To extend it, establish how the observed property carries to the proposed conditions and which acceptance basis applies there. A failed result returns to the affected diagnosis, intervention or engineering question; unrelated passing tests do not cancel it.

Return qualified functioning evidence. A restricted-use claim may be supportable when unrestricted use is not, provided the relevant acceptance and authority conditions allow that distinction. Check the terms of the job, the applicable rules and the grounds needed to rely on this finding (MNT.11 §4). Obtain any certification or independent check they call for, even for routine work.

Stop when the receiving functioning question is adequately answered. A recurrence or life-extension claim may remain unresolved without defeating the narrower current-use result. Select further evidence only when its obtainable contribution or operative requirement justifies it.

### MNT.10:5 - Archetypal Grounding

For the extended constructed PS17 case, the tested installed configuration is C42, with the bearing replacement recorded in MNT.9. The following values are invented to demonstrate a comparison; they are not pump acceptance limits.

The case's agreed immediate-duty basis requires at least 20 litres per second at a differential pressure of at least 150 kilopascals during a 30-minute representative run. Its supplied acceptance rule is simple comparison of the reported values with those limits, using an already qualified measurement basis for this range and duty. The premise includes a prior assessment of calibration and measurement uncertainty, with the resulting decision risk accepted for this limited claim; it does not assume zero uncertainty or make simple comparison suitable for every use. Instrument drift or changed measurement conditions that invalidate that assessment reopen the comparison.

Under those supplied conditions, the constructed observation is 20.8 litres per second at 154 kilopascals throughout that run, with the applicable equipment-specific condition checks also satisfied: 20.8 exceeds 20 and 154 exceeds 150 under the stated rule. The 45-minute test allowance in [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) includes this run and its controlled transitions. A flow observation on one run and a pressure observation on another would still leave open whether both were high enough together.

Those observations establish the immediate-duty result. A winter-peak claim would need a relation covering that load or further evidence there. An as-new lifetime and elimination of the recurrence mechanism each need different engineering grounds. The operator receives that scope explicitly.

Suppose a different order requires each of two outlets to receive at least 9 litres per second throughout the run. For this decision, suppose separate evidence establishes a lower bound of 20.8 litres per second on actual total delivery throughout the run. All delivered flow goes to the two outlets, and a total of exactly 20.8 is possible. Without further restrictions, a split of 10.4 and 10.4 would meet the requirement, while 12.8 and 8.0 would fail it. If the installed arrangement also limits each outlet to 11.5 throughout the run, the other receives at least 20.8 − 11.5 = 9.3. Then both meet the requirement. Without that upper bound, use other applicable delivery evidence or identify the open question. The original pump-duty assessment used its own acceptance rule. Return to the [balance in §4](21-mnt-10---verify-restored-functioning-after-maintenance.md#mnt104---solution) if any flow can go elsewhere.

If the loaded test instead reaches only 18 litres per second, the performed bearing replacement can still be correctly recorded while the required functioning claim fails. The team returns to diagnosis or the relevant engineering question. The 18-litre-per-second result remains below the required 20 even if the test is marked complete.

### MNT.10:6 - Bias-Annotation

The effort already spent on repair creates pressure to interpret a marginal test as success. A familiar easy-to-measure property can also displace the required operating contribution. State the acceptance basis before reading the outcome where that prevents retrospective adjustment.

### MNT.10:7 - Conformance Checklist

Does the evidence concern the actual resulting configuration and required use? Can the selected checks expose the intervention's relevant failure or introduced fault? Are measurement and test conditions suitable for the claim? How do the observations support the required combination of duties? Establish joint delivery, a handover, or coverage of the operating cases according to the service requested. Can the answer be established by the existing evidence or a sufficient bound, and has a separately required test been performed? Are required specialist or independent returns present where applicable?

A supported current-use answer closes this question. It does not claim long-term reliability or authorize resumed use by itself.

### MNT.10:8 - Common Anti-Patterns and How to Avoid Them

“Part replaced” is used as evidence of service. Establish the functioning the recipient needs with applicable evidence. Perform a required test. If functioning remains uncertain, what loss of service could escape the checks already made? Look for a record, a bound or a permitted test that distinguishes adequate from inadequate performance under the conditions of use (§4). “It ran unloaded” becomes permission for full-duty operation. Limit the finding to the duty covered or show why it extends to full load. Check permission to resume use separately (MNT.11).

Every historical test is repeated after a small change. Reopen the affected claims, while preserving any concrete requirement for the current verification.

### MNT.10:9 - Consequences

The operator receives an applicable functioning result and can distinguish it from completed maintenance work. Some repairs return for further action; some systems support only a narrower use. Verification effort is concentrated on claims and consequences rather than repeated by checklist inertia.

### MNT.10:10 - Architectural Rationale

The Method is separate from both intervention and release because their outcomes can differ. A task can be performed correctly without restoring the required contribution, and functioning can be established while control or permission remains unresolved.

Claim-specific checking permits adequate prior evidence to remain useful. It also makes a configuration or load change visible as a reason to reopen the affected conclusion.

### MNT.10:11 - SoTA-Echoing

The practice question is what evidence warrants a restored-functioning claim after maintenance. This pattern adapts [FPF B.3](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/17-b-3---is-this-claim-supported-for-this-use-trust-and-assuran.md)'s use-specific assurance and [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md)'s measurement discipline to intervention-induced failure and operating-envelope checks. Against task-sign-off or indiscriminate retesting, the Method selects checks for the functioning claims and reuses adequate evidence for unaffected claims. The PS17 comparison under load illustrates this reasoning. State the immediate use the result supports and keep any lifetime claim open until it has evidence. The applicable equipment procedures supply the acceptance criteria. Reopen when configuration, required duty, consequence or the earlier evidence's applicability changes.

### MNT.10:12 - Relations

[MNT.1](12-mnt-1---identify-the-maintained-system-use-and-permission-bo.md) supplies the required functioning and [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md) the performed intervention and resulting state. [MNT.8](19-mnt-8---isolate-make-safe-and-authorize-the-maintenance-inte.md) governs test protection; [MNT.7](18-mnt-7---coordinate-maintenance-intervention-and-continuing-o.md) includes its time. [MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) consumes the supported functioning claim for hand-back. [MNT.12](23-mnt-12---maintain-maintenance-information-and-configuration.md) retains the useful evidence and [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) addresses later recurrence learning. [FPF B.3](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/17-b-3---is-this-claim-supported-for-this-use-trust-and-assuran.md), [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) and [FPF C.16](../../../sections/09-part-c---kernel-extension-specifications/27-c-16---measurement-metrics-characterization.md) support assurance, evidence and measurement.

### MNT.10:End
