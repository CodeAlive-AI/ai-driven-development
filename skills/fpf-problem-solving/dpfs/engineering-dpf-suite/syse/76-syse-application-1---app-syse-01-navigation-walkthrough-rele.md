## SYSE.Application:1 - APP-SYSE-01 — Navigation walkthrough: release a vibration-control change for a district-heating pump station

This example illustrates how to decide whether evidence about a part can support release of a changed system. The operator of `DistrictHeating-PumpStation-17` asks whether to release the proposed station configuration `PS17-C42` to service. It combines a physical pump-train modification, control-software changes and updated operating limits. The project has also tried an AI-assisted analysis Method.

In this example the operator has agreed to maintain heat delivery to the connected users. The alteration provider has undertaken to demonstrate restored functioning to the operator after the change. That demonstration is due before release. The operator's release procedure calls for a separate permission from its safety authority. The engineer advises the operator's release board. A change to a source during preparation may affect the advice.


### SYSE.Application:1.1 - 1. Recover the subject, use, and consequences

Which System are the parties changing so that connected users can continue to receive heat? In this example the operator and alteration provider have agreed on a change to the station and a demonstration of restored station functioning. The pump train contributes to circulation as a part of that station. Under `SYSE.1`, the station is the existing product in the SoI role for this undertaking. Check the maintenance organization’s contribution and the authority on which the change relies.

Use `SYSE.16` to trace the flow from the station through the connected heating network and back. How would a change to circulation at the station affect heat delivery? Under `SYSE.17`, check which users could lose heat, which service obligations the operator might miss and what extra work the maintainers might face. In `SYSE.2` compare the proposed operating limits with the circulation needed for delivery. A limit that protects the pump train can leave some users short of heat.

When the participants speak of restoring operation, ask what each expects to work afterwards. The supplier may have undertaken to restore the pump train to a specified duty. The station operator needs to know whether the station can keep supplying heat with the proposed control change. The same pump train can be the product of the supplier's project and part of the product in the station project.

For the station decision, identify the configuration, the heating system in which it will operate, the period of use and the effect on users that the engineer needs to assess. If one of these is uncertain, identify which conclusion depends on it. A test result for the train can remain useful while the operator clarifies which demand the station will have to meet.


### SYSE.Application:1.2 - 2. Compare architecture choices

Before choosing a design, ask what has to change for the station to deliver heat while keeping vibration within the proposed operating limits. Trace what determines vibration, what the controls can observe and which interventions would alter flow. An alteration to the pump train could change the vibration it generates. A different control law could avoid an operating region but also leave some heat demand unmet. Use `SYSE.5` to develop these or combined alternatives and compare their physical and software bearers and interfaces. Use `SYSE.6` to select an architecture candidate and state the trade-offs, any accepted losses, the evidence and the conditions for reconsideration. The engineers can compare designs while a test is in progress. Ask what they could still recommend if the test favoured a different design. Keep open the part of the choice that depends on the result.


### SYSE.Application:1.3 - 3. Bind change and evidence to configuration

Use `SYSE.13` to identify the proposed station configuration, the pump train, its variant, the installed software and settings, and the modes and period covered by each record. Suppose the team has a satisfactory pump-train test for one duty. Does the test concern the assembly in this proposal? For example, `C42` in the PS17 maintenance case in [MNT.10](../mnt/21-mnt-10---verify-restored-functioning-after-maintenance.md) identifies a pump-train configuration after a bearing replacement. Here `PS17-C42` identifies the proposed station configuration, including the control change. To use the maintenance result, establish which train was fitted, whether its relevant state has been preserved and which duty the test covers.

Now apply `SYSE.4`. Suppose the controller reduces pump speed to limit vibration. The pump could pass the earlier test while users receive too little heat when demand rises. Take a demand the station must serve. Compare the circulation needed with what the control law permits as vibration rises. Include the transition into restricted operation and any delay before it affects delivery. What do the available records or a qualified analysis establish about vibration and heat delivery together in those modes? Check the delivery point named in the agreement. If the agreement concerns users, account for what happens between the station and those users.

A component result can settle a question about the whole. For example, suppose one mode within the proposed service needs a flow that this pump cannot deliver in its installed configuration. If there is no other path and that mode can occur, the station cannot cover the full service. For a positive judgement, evidence covering the station and network together can establish that heat delivery reaches the agreed minimum while vibration stays within the specified limit throughout the intended range. Check whether the agreed restoration check has been performed and what it covered.

In this example the records identify the tested train as the one fitted and support the test result for that duty. The effect of the control change on heat delivery is still unknown. The provider has yet to demonstrate restored functioning and the safety authority has yet to give permission. The engineer recommends holding the service release. Use `SYSE.14` to connect the proposal, actual changes, configuration, evidence and outstanding actions to the board's decision. The engineer proposes that the provider include the modes where the controller limits speed under high demand in the restoration demonstration. Check whether the team can follow vibration, speed and heat delivered to users through the same episode. Allow for transport delay and stored heat. Check whether the observations cover the full interval at the delivery points named in the agreement. If the demonstration covers only some of those modes, seek grounds for the others. If the installed software changes during preparation, identify the configuration under `SYSE.13`. Reassess the affected observations under `SYSE.4` and the recommendation under `SYSE.14`. If a supporting specification or other source changes, trace its effects under `SYSE.19`.


### SYSE.Application:1.4 - 4. Bound the Method and cultural return

Use `SYSE.15` to ask what the team could repeat on the next control change. For example, suppose the engineers named the operating modes to examine and the AI assistant identified an effect in each one. On the next change, who will identify the affected modes? The trial leaves selection by the assistant open. For evidence of that ability, look for comparable work in which the assistant received the design and intended uses without the selection. Compare its choices with a separate engineering analysis. Obtain a new attempt on those terms if required or if the remaining doubt warrants it. To assess the earlier trial, check which effects the assistant identified and what the engineers verified independently. Compare the scope of any source used with the configurations still possible when the team must choose the Method. Which differences can the team resolve in time? Use the trial for the operations and claims it covers.

Use `SYSE.21` when the question concerns the practice across engineers or teams. Look for later changes where the analysis could have helped. Who had access to the sources then, who chose the Method and what did the team do? A record of the first trial can already answer a question confined to that use.


### SYSE.Application:1.5 - Result and stop

Give the board the configuration, period, operating modes, evidence and limits behind the recommendation. If the recommendation relies on the AI-assisted analysis, show which part of the judgement the trial supports. Here the engineer can ask the provider to observe both vibration and heat delivery to users in the agreed demonstration. The release board will also need the safety authority’s permission.

If the evidence already settles operation, use it. Complete any check still owed under the agreement or obtain an authorized change. If the station meets the operating criteria, the provider has fulfilled its agreement and only safety permission remains open, the engineer can recommend release subject to that permission. The board can release the station to service when the applicable criteria and permissions are satisfied.

Reopen conclusions that relied on a changed component, software or premise, including premises challenged by evidence from another source.

For another project, start with the service the recipient counts on. Follow the contribution of each changed part to that service. The point where a difference could alter the result in use tells you which earlier evidence to reconsider, which observation could resolve the question and which conclusions remain available.
