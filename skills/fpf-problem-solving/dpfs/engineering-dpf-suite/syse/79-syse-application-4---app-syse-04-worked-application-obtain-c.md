## SYSE.Application:4 - APP-SYSE-04 — Worked application: obtain climate control for a new greenhouse configuration

When choosing how to obtain a system, consider which decisions about later changes the project team wants to retain. What knowledge, access and support would it need to make those decisions and put them into effect? Use the answers to construct alternatives. Check which one the team can pursue today and what it can already promise to deliver.

This example continues SYSE.24:5.1. A greenhouse owner has asked a small equipment company to supply climate control. The engineers compare divisions of work between the company, its suppliers and an AI assistant, including later support. They use specialist judgements on control, electrical safety, finance, agreements and organizational arrangements.


### SYSE.Application:4.1 - 1. Fix the System, use, and result to obtain

Using `SYSE.1`, the engineers check what the parties have already agreed. `GreenHeat-4` has undertaken to supply the integrated climate-control system. In this example the owner needs it commissioned by week twelve and has asked whether the company can commit to that date. The agreement identifies the product and its acceptance criteria. The date is still under negotiation.

The owner wants to keep temperature and humidity within bounds for the crops. The controller acts through equipment in the greenhouse. Since `GreenHeat-4` has undertaken to supply the integrated climate-control system, the team selects `GreenhouseClimateControl-GH2` as the intended holder of the SoI role. The greenhouse `GH-2` is where the owner will use it.

Under `SYSE.16`, establish which sensors, controls, equipment and interfaces the parties include in that system. Trace how heating, ventilation, misting and shading would affect the crops under the expected weather and electrical supply. Can the operator detect a failure and take over at the operator station in time? Under `SYSE.17`, follow the consequences to the crops and owner, the work of operators and maintainers and the support the equipment company might need to supply. Check any commitment to provide that support.

The receiving use is control during three representative conditions: a cold night, a rapid solar rise, and a
failed humidity sensor. `SYSE.2` supplies linked use and System concepts. The agreements call for bounded temperature
and humidity performance, no unsafe actuator command after sensor failure, identified controller and software
configuration, recoverable observations, and supported manual fallback. These are case inputs from greenhouse-
control and electrical-safety results, which supply the applicable thresholds.


### SYSE.Application:4.2 - 2. Construct complete obtaining arrangements

`GreenHeat-4`'s managers initially propose buying a controller or having an AI agent write the software. To construct alternatives through `SYSE.24:4.2–4.3`, the engineers ask which decisions the company needs to make for itself after commissioning.

The operating plan anticipates at least three changes to greenhouse-specific optimization in three years. How could the team make these changes while keeping qualified local control? Its supplier offers an interface for supervisory commands. If the controller can enforce its local limits even when those commands are missing or faulty, the team could develop the supervisory functions while retaining the supplier's controller. The team now has a reason to examine the interface and test the interaction. If it instead obtains the configured whole, the team needs to find out how quickly the supplier can make the same changes.

Trace who supplies each contribution through integration, acceptance and support. [SYSE.24 §5.1](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2451---climate-control-for-a-new-greenhouse-configuration) compares four complete arrangements. The custom provider misses week twelve at full scope. The laboratory slot covers a replay, leaving timely assurance of internal development with AI assistance unresolved. Compare the ready controller with an integrator and the same arrangement with an internal supervisory layer.

To compare these arrangements, the managers obtain estimates of cash and resource use from finance. With the organizational designers, they check how each arrangement divides the work among the firm's engineers, the AI assistant and the suppliers. Which decisions may each participant make and who can grant any missing authority? The safety specialist supplies the criterion for operation after sensor failure. The commercial and legal specialists identify the proposed terms for access, updates, data and remedies. The managers use these results in the `SYSE.24` comparison.


### SYSE.Application:4.3 - 3. Restore parity and choose the next probe

Compare each arrangement for the same three operating conditions, twelve-week commissioning target and field interfaces in the proposed `GH-2` configuration. Include the configuration evidence, assurance burden, data access, support horizon, internal capability, expected change latency and exit terms of each. Judge any provider demonstration and unfinished internal prototype against the agreed conditions for `GH-2`. Acceptance of the eventual installation remains open.




**What can the team learn in one week?** After a week to decide, the ready arrangement needs an estimated nine weeks and the hybrid eleven. The latter leaves no reserve. The participants and laboratory are available together. [In SYSE.24 §5.1 management chose the EUR 5,500 replay](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2451---climate-control-for-a-new-greenhouse-configuration) (`ChoiceResult-GH2-1`, **probe again**) within its EUR 7,000 authority. This uses all forty engineering hours and both laboratory days available that week. The safety specialist separately authorizes injecting the failed sensor in the laboratory.

Test fallback and configuration export in both modes. Measure supervisory timing in the replay. For continued interface support, compare the vendor’s offer with the versions, permitted changes and period the hybrid needs. A failure confined to supervisory operation can leave the ready controller eligible. If the run stops early, retain what it settled. When the inquiry reaches an authorized limit, check what the evidence establishes for each arrangement. Keep an arrangement that qualifies on its own even if the other is still in doubt. If an unresolved check could still change the choice, return to the commissioning plan. Seek further authority or revise the plan.

**What would change the choice?** If both qualify, management accepts up to EUR 15,000 and fifteen internal engineering days extra for faster changes. The estimated hybrid premium including integration and acceptance is EUR 12,000 and fourteen days. Two omitted days for the hybrid alone would reverse the preference even if parallel work kept the dates. Choose the ready option if it alone qualifies. If only the hybrid qualifies, return its full cost, staffing and schedule to management. If both fail, return to design.

For this example assume the vendor offers to maintain the tested interface version over the three-year horizon and to let the team adjust the settings within the tested range without further vendor approval. Management accepts that offer as a planning assumption for further engineering. It will check the actual terms and means of continued support before relying on them for delivery.

In the replay the engineers use the same local controller and software configuration in two modes. They test fallback and export first with the supervisory interface inactive, then with test commands sent through that interface. In each mode the controller enters the supported fallback without an unsafe actuator command and the export identifies the tested controller and software values. In the hybrid test the command round trip stays within the operating profile's limit. The specialist confines the judgement to this failure and these configurations.

The team can now apply its preference rule. Both options meet the replay criteria. In this example management confirms that both estimates fit the approved budget and that the hybrid’s premium falls within both limits. Management records `ChoiceResult-GH2-2` under `C.11` as **choose now** for further engineering of the hybrid. If the vendor withdraws support or the applicable safety limit changes, reconsider that choice. The team still has to establish how it will finish the work in time with the support it can secure.


### SYSE.Application:4.4 - 4. Continue with realization, configuration, and assurance

Using `SYSE.3`, the team works back from commissioning in week twelve. Place the last tests and their prerequisites before commissioning, allowing for the evidence the owner must receive. Work back through integration. When could the team still take delivery of the configured supervisory software and finish in time? Compare the time left with the team's actual availability and the work needed to configure the software, integrate it and produce the commissioning evidence. Find when the team would have to take up the ready controller instead if that option is to stay open. For example, if the alternative still takes nine full weeks and no completed work shortens them, the team would have to start it by the end of week three. The supplier and integrator would also have to remain available. Find out when their offers expire before relying on that option.

Work by the vendor or an AI agent can contribute to integration. If the company also promises to make later changes itself, check what the team can decide and perform with the support it will retain. Trace a proposed change through the interfaces to the checks it affects. Establish which links the retained tools and instructions already supply and which the team must find. [Could the team itself identify which connections need checking](45-syse-21---decide-whether-and-how-to-change-systems-engineeri.md#syse21415---make-the-selected-way-available-to-receiving-work) before receiving a list with a proposed revision? Look for comparable work before such prompts and check how the team followed the dependencies. A claim that training developed the team's ability calls for a comparison with earlier independent work under comparable circumstances and grounds for attributing the change to training.

`SYSE.13` identifies controller, software, interface, sensor, and greenhouse configuration and effectivity.
`SYSE.10` keeps the hardware-in-the-loop replay results tied to the claims assessed by that replay. `SYSE.4` states which acceptance
claims may rely on those observations and which still need greenhouse commissioning evidence. `SYSE.14` governs
the later change and release decision. Performed integration Work, accepted configuration, payment, provider
duty, and changed internal capability remain results of their own Methods.


### SYSE.Application:4.5 - Result, stop, and reopen

The team has identified the project system, linked its use and design, constructed four ways to obtain it and chosen which to develop after the replay. For a similar choice, establish what the company has already undertaken and which decision the evidence supports today. Vary an estimate within its uncertainty against the agreed limits. When could we still start the fallback? Who could secure each commitment, and is there time to do so while the offer is open? Would those commitments make the supplier and integrator available when we need them, in time to start and finish? Here the company can pursue the hybrid within its authority. A commitment to week twelve still depends on continued support and timely integration. Installation and acceptance remain open.

Stop there. Reopen `SYSE.24` when the result, use, need date, provider capability, interface, configuration
export, support, internal capability, evidence or exit condition could alter the choice or its supported scope. Reopen the
affected realization or assurance result when the arrangement remains preferred but one branch or claim fails.
