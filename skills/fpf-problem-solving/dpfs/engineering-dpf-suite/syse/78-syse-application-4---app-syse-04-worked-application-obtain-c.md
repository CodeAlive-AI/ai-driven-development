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

For each proposed handover, the engineers trace the work left on both sides through integration and acceptance. This gives the four arrangements below.

| Arrangement | Agents, Work, Methods, and means | Evidence, integration, support, capability, and exit |
| --- | --- | --- |
| Ready controller plus integrator | The controller vendor's engineering team supplies a configured controller. The integration company's team performs sensor, actuator, network, and commissioning Work. `GreenHeat-4`’s engineering team checks the configuration against the greenhouse operating conditions and prepares acceptance within its remit. The specialist decides electrical-safety acceptance. | The controller supports the stated field interface and is estimated to take nine weeks to commission. The team still needs evidence of the response to a failed sensor and of configuration export for this greenhouse. This arrangement uses no supervisory commands. The vendor offers three years of support. Changes to the control logic depend on a vendor release. |
| Commissioned custom controller | The engineering provider's team designs and integrates a custom controller and supplies source, configuration, test evidence, and support. | The provider estimates sixteen weeks against a twelve-week need date. It proposes source escrow but has supplied no representative failed-sensor evidence for this hardware family. |
| Internal development with AI assistance | `GreenHeat-4`'s controls engineers lead the Work. A general AI Agent assists with code and test generation. An independent controls specialist reviews safety-relevant behaviour. | The company would retain knowledge and change access, but has secured laboratory time only for the comparison in :4.3. Full development needs a qualified hardware-in-the-loop environment for further work. The team has yet to establish how it could complete assurance in twelve weeks or even in twenty. Review of generated code can establish properties of that code. The schedule depends on the whole development and assurance effort. |
| Ready controller plus internal supervisory layer | The vendor controller retains local safety interlocks and manual fallback. `GreenHeat-4`'s controls team develops greenhouse-specific supervisory optimization through a documented interface. | The team estimates eleven weeks. With the necessary expertise and continued interface support, the internal team could make changes above the safety boundary. It still depends on configuration export, interface timing, and the vendor update policy; failure of any one defeats the arrangement. |

To compare these arrangements, the managers obtain estimates of cash and resource use from finance. With the organizational designers, they check how each arrangement divides the work among the firm's engineers, the AI assistant and the suppliers. Which decisions may each participant make and who can grant any missing authority? The safety specialist supplies the criterion for operation after sensor failure. The commercial and legal specialists identify the proposed terms for access, updates, data and remedies. The managers use these results in the `SYSE.24` comparison.


### SYSE.Application:4.3 - 3. Restore parity and choose the next probe

Compare each arrangement for the same three operating conditions, twelve-week commissioning target and field interfaces in the proposed `GH-2` configuration. Include the configuration evidence, assurance burden, data access, support horizon, internal capability, expected change latency and exit terms of each. Judge any provider demonstration and unfinished internal prototype against the agreed conditions for `GH-2`. Acceptance of the eventual installation remains open.




The custom provider offers the complete configuration in sixteen weeks. Its narrower offer for week twelve would change the result promised to the owner. The team lacks evidence for timely internal development. After a week for the decision, the estimates of nine weeks for the ready controller and eleven for the hybrid fit the remaining eleven weeks. The hybrid leaves no schedule reserve. Both proposals still need evidence about fallback and configuration export. For the hybrid the team also needs to know whether the interface is fast enough and what support the vendor offers.

The ready controller is estimated at EUR 84,000 and eighteen days of internal engineering work. The hybrid is estimated at EUR 96,000 and thirty-two days. A vendor change takes an estimated four to six weeks. The team expects to adapt its own supervisory layer in five working days if the interface remains supported. If both options qualify, management is willing to spend up to EUR 15,000 and fifteen internal engineering days more for faster changes.

The hybrid adds EUR 12,000 and fourteen engineering days. Before selecting it, the team checks whether the estimates include integration and acceptance work. For example, two omitted internal engineering days for the hybrid alone would reverse the preference if both options still qualified, even if they could run concurrently with other work. Here the team uses the estimates from SYSE.24:5.1, which include those activities. The ability to finish them on schedule remains to be established.

The same team is authorized to spend up to EUR 7,000, forty engineering hours, two hardware-in-the-loop laboratory
days, and five elapsed working days on this decision. The safety specialist separately authorizes the failed-
sensor injection in the laboratory. `ChoiceResult-GH2-1` is **probe again**: a EUR 5,500 replay uses thirty-two
controls-engineering hours, eight integrator hours, two laboratory days, and the available five-day reserve.

Before spending the week, consider which decision each test result would support. Under the rule in SYSE.24 §5.1, exclude an arrangement for failed fallback or export when the failure applies to its operating mode. If the fault rules out both arrangements, return to design. A failure confined to supervisory operation, inadequate supervisory timing or loss of interface support can leave the ready controller available on its own. If it qualifies, management prefers it in that case.

If only the hybrid qualifies for development, take its full cost, staffing needs and schedule to management for a decision within its authority. The premium limits apply when both options qualify. If a run stops early, preserve what it settled. A missing timing result for the hybrid can leave the ready controller available. If a question common to both remains open when the team reaches its spending limit, return to the commissioning plan. Management judges the chance of retaining a suitable arrangement worth the trial cost. The participants and laboratory are available together within the week reserved for this decision.

For this example assume the vendor offers to maintain the tested interface version over the three-year horizon. Management accepts that offer as a planning assumption for further engineering. It will check the actual terms and means of continued support before relying on them for delivery.

In the replay the engineers use the same local controller and software configuration in two modes. They test fallback and export first with the supervisory interface inactive, then with test commands sent through that interface. In each mode the controller enters the supported fallback without an unsafe actuator command and the export identifies the tested controller and software values. In the hybrid test the command round trip stays within the operating profile's limit. The specialist confines the judgement to this failure and these configurations.

The team can now apply its preference rule. Both options meet the replay criteria. In this example management confirms that both estimates fit the approved budget and that the hybrid’s premium falls within both limits. Management records `ChoiceResult-GH2-2` under `C.11` as **choose now** for further engineering of the hybrid. If the vendor withdraws support or the applicable safety limit changes, reconsider that choice. The team still has to establish how it will finish the work in time with the support it can secure.


### SYSE.Application:4.4 - 4. Continue with realization, configuration, and assurance

Using `SYSE.3`, the team works back from commissioning in week twelve. When must the configured supervisory software be ready for integration and the last tests? Compare the time left with the team's actual availability and the work needed to configure the software, integrate it and produce the commissioning evidence. Find when the team would have to take up the ready controller instead if that option is to stay open. For example, if the alternative still takes nine full weeks and no completed work shortens them, the team would have to start it by the end of week three. The supplier and integrator would also have to remain available. Find out when their offers expire before relying on that option.

Work by the vendor or an AI agent can contribute to integration. If the company also promises to make later changes itself, check which decisions and operations its team can perform with the support it will keep. A claim that training developed the team's ability calls for a comparison with earlier independent work under comparable circumstances and grounds for attributing the change to training.

`SYSE.13` identifies controller, software, interface, sensor, and greenhouse configuration and effectivity.
`SYSE.10` keeps the hardware-in-the-loop replay results tied to the claims assessed by that replay. `SYSE.4` states which acceptance
claims may rely on those observations and which still need greenhouse commissioning evidence. `SYSE.14` governs
the later change and release decision. Performed integration Work, accepted configuration, payment, provider
duty, and changed internal capability remain results of their own Methods.


### SYSE.Application:4.5 - Result, stop, and reopen

The team has identified the project system, linked its use and design, constructed four ways to obtain it and chosen which to develop after the replay. For a similar choice, establish what the company has already undertaken and which decision the evidence supports today. What could still reverse it, and when would delay rule out a fallback? Here the company can pursue the hybrid within its authority. A commitment to week twelve still depends on continued support and timely integration. Installation and acceptance remain open.

Stop there. Reopen `SYSE.24` when the result, use, need date, provider capability, interface, configuration
export, support, internal capability, evidence or exit condition could alter the choice or its supported scope. Reopen the
affected realization or assurance result when the arrangement remains preferred but one branch or claim fails.
