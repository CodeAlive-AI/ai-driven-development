## SYSE.Application:2 - APP-SYSE-02 — Navigation walkthrough: develop a district-heating inspection System family while the damage-detection problem changes

When an observation calls a design into question, find out which other designs depend on the same feature. That can change the choice of what to test and what to invest in so the team can produce and support the family.

For example, consider how a new suspicion of damage in buried pipes could affect both the inspection systems and the means of building them. Engineering team `ET2` develops successive Systems for district-heating networks. Candidate `IS-A` combines a mobile sensing unit, models, an operator interface and an evidence service. Candidate `IS-B` changes both sensing and the builder platform. The team investigates early recognition, false alarms, inaccessible locations, operating interruption, evidence for intervention and deployment burden.


### SYSE.Application:2.1 - 1. Bound the project and keep two portfolios visible

What have the parties undertaken to provide? In this example, suppose `ET2` and the operator have agreed to develop an inspection system to inform maintenance decisions. The intended inspection system is the product SoI under `SYSE.1`. The network is what the team will inspect. The builder platform helps produce the inspection systems. A change to the network can affect what the operator needs to inspect. A change to the platform can affect which instruments the team can build and test.

Under `SYSE.16`, trace how the sensing unit reaches the pipe and how the operator receives and uses its findings. Under `SYSE.17`, consider also which other users might lose service if inspection interrupts operation. Use `SYSE.22` to keep problem formulations and System-family options distinct but connected.
For each problem ask what would justify intervention, whose decision it is and which observations an inspection System could supply in time. For example, a reading on an accessible pipe can support a decision there while saying little about a buried section. If a new damage hypothesis concerns that section, ask whether either option can reach it or observe a signal that bears on damage there. Check when and where earlier observations were made. How well do they cover the section and the kind of damage now in question? Could the condition have changed since the inspection? Distinguish the team’s proposed comparison from any agreed condition of acceptance. Keep an open comparison visible where the evidence permits different answers. Preserve each option's family and configuration.


### SYSE.Application:2.2 - 2. Compare options and choose the next evidence

Start with `SYSE.2`. If the operator learned of the damage in time, could the maintenance team intervene? Could either proposal supply evidence in time for that intervention? Compare the functions, arrangements and evidence in `SYSE.5`–`SYSE.7`, `SYSE.10` and `SYSE.13` for the same configurations and uses.

For example, a trial on a representative buried section could establish whether the sensing unit can reach it. If access would still leave the operator unable to distinguish damage in time, check what else the trial would have to observe. Compare that investigation with the evidence already available. Under `SYSE.22` the authorized Agent can choose a feasible trial when the difference it could make warrants the cost, choose among the surviving options or reject the set. Record that decision in a `ChoiceResult`. Obtain any separate permission to use the section. For release to operational inspection use `SYSE.14`. Take an unresolved question to the party able to settle it.

How far could the access finding reach? For example, suppose several proposed variants all need to pass the same rigid sensing unit through the only opening. In the only permitted orientation, the unit is wider than the opening. This rules out those variants for this task. A variant that senses damage from outside would need evidence about the signal it could detect there. If a different unit fits through the opening, check the rest of the route and the measurement it could make in time. Apply each finding to the options that depend on it. The team can reject a design for that use without waiting for a field trial when its dimensions already settle the question.


### SYSE.Application:2.3 - 3. Separate the designated System, builder arrangement, platform, Method, Work, and culture

Use `SYSE.3`, `SYSE.11`, and `SYSE.12` to identify the realization arrangement, usable increments, and engineering
platform contribution. Use `SYSE.20` to identify which preparation can begin while another team is still producing an input and when the engineers will need that input. Use `SYSE.15` to check whether the team can distinguish the cases that call for different Methods when it has to choose. Use `SYSE.19` when a source changes. If the question concerns the spread or retention of a practice, trace later occasions for its use in the named population under `SYSE.21`.

A trial can settle whether a location is accessible while the project still has to decide how to support later changes. Use `SYSE.23` to ask what would remain difficult if only the inspection system changed, then if only its builders changed how they worked. Compare both proposals with changing the two together and with continuing as planned.

For example, suppose the next pipe diameter calls for a different sensor position. Can the mobile unit, a part of IS-A, hold the sensor there? Can the laboratory reproduce that geometry to check the measurement? If the unit already supports the position but the laboratory cannot reproduce it, investigate how to obtain the test. If both the mount and the laboratory setup need changing, compare changing both with obtaining a suitable unit and qualified test results from a supplier. Identify which installations and family members the results cover. If two variants need the same laboratory, check when they will each need it. A laboratory able to qualify either variant separately may need another fixture or more time to qualify both before delivery.

The terms of acceptance can change that investment. If a qualified supplier result suffices for release and the team is free to omit the local test, it can take that operation out of its Method. If the team has promised an independent in-house test, it needs the equipment, capability and time to perform it even when the supplier’s result is useful. Both arrangements call for preparation before testing. Which party undertakes the test changes the means the project needs. For a completed trial, establish who performed it and which observations came from it. For a claim that others have adopted the Method, use the separate inquiry under `SYSE.21`.


### SYSE.Application:2.4 - Result and stop

For the inspection decision, give the responsible Agent the current problem portfolio, the family options and the evidence connecting them, including any unresolved access or detection question. Return the `ChoiceResult` for the next investigation or design choice. For the investment decision, use the supported findings to compare how the proposed architectures and builder arrangements could accommodate subsequent changes. Keep the alternative specifications and the grounds for the investment or reconfiguration `ChoiceResult`. Here an access trial is one possible investigation. A record that the unit reached one section would support access there. To use it for another section, compare the route, the unit and how it would be deployed. If the investment turns on whether the laboratory can qualify a new sensor position, identify what would establish that capability and whether finding out now would be worth the cost.

Stop when the responsible parties can act on the decisions in their remit, or identify the missing result that still prevents a decision. For a family decision, carry forward what members share, what each variant can do and which resources they need together. For realization, adoption, continued use across a population or reliance on a future Open-Ended Evolution Engineering result, obtain the evidence for that question.
