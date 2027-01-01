## SYSE.Application:6 - APP-SYSE-06 - Worked application: qualify a machining path with an external operation

When another firm performs part of the work, start with what the recipient needs by the time of use. Work back through the operations that could still change the product, the checks needed before the recipient can use it and the time they take. At each handover, identify what each party can decide independently. Could each operation finish within its own time allowance and the recipient still get the product too late? Use the answer to decide which terms to propose, which means to provide and what the project can promise.

For example, a producer is considering whether to entrust part of a manufacturing process to another firm. The following comparison uses stipulated figures and trials.


### SYSE.Application:6.1 - Initial situation and the two users

An assembler asks whether a producer can supply 120 acceptable brackets in total per working day in an agreed mix of two fixture variants. The assembler’s drawing specifies a finished bore of 20.000 ± 0.020 mm. The producer currently machines the brackets internally. Coating can alter the dimension the assembly needs. The producer is considering how much of the work to place outside.

A shift contains 480 minutes. Two expected changeovers take 25 minutes each. A nominal three-minute machining cycle is quoted, but yield, rework, measurement uncertainty and sustained capability are not established.

Consider a difficulty the producer can already address. Planners and operators repeatedly have to reconstruct which drawing, material lot, fixture and numerical control (NC) program applied to the parts in a returned lot. They have a drawing file and a dispatch note. They can lose track of which revision and setup produced the parts the inspector is now assessing.

The platform users are the agents planning and carrying out production. They need to know which operations and inspections each lot has undergone. The assembler needs brackets that fit. A dispatch interface can identify the lot for inspection. The inspector still needs a way to judge the finished bore.


### SYSE.Application:6.2 - 1. Select an improvement and retain the whole obtaining comparison

Under `SYSE.25`, ask where a planner loses the connection between the parts and their processing history. If that link is missing before dispatch, a clearer return message cannot restore it. If it survives dispatch, check whether splitting or recombining lots breaks it and whether the inspector receives it. The producer proposes preserving the link from the request through machining, coating and return. Try a split lot. Can the operator recover which setup produced each part without asking the supplier to reconstruct the history? Check the effort on both sides. The inspector still needs a valid measurement of the finished bore.

Apply `SYSE.24` by asking who could supply which result. The producer could undertake both machining and coating, buy the finished bracket or place just the coating outside. Compare those three arrangements for the same finished dimension, daily mix and delivery horizon. For every operation kept in house, account for the equipment, expertise, capacity and continuing support it needs. For each operation entrusted to a provider, establish what it can deliver and the conditions for recovery and exit. Where work crosses that boundary, include the transfer, checks and waiting on both sides.

| Arrangement | What must be included in the comparison |
| --- | --- |
| Internal machining and coating | Tooling, process expertise, equipment, qualification, changeover, inspection, capacity, maintenance, support and continued provision. |
| External provision of finished brackets | Transferable design and acceptance basis, supplier capability, material and process evidence, delivery/transport, change commitments, recovery, rights and exit. |
| Internal machining with external coating | Tooling, process expertise, equipment, qualification, changeover, inspection, capacity, maintenance and support for internal machining, transport, the coater’s decisions about processing and scheduling, what it can supply for each lot and what it has agreed to deliver, intermediate/final identity and the receiving acceptance decision. |

Compare transport, waiting, rejected lots and the work of maintaining the provider relation along with each arrangement's quoted price.

The following construction explores the mixed arrangement. Selecting it requires the missing professional results and a comparison of its benefits and burdens with viable internal and fully external alternatives, including the work needed to make each usable.


### SYSE.Application:6.3 - 2. Construct the supported transfer and its failure return

Using `SYSE.26`, the producer designs two connected exchanges. The production planner requests work from the producer’s machining team. After machining, the producer sends parts to the coater and needs to identify what comes back. What will the inspector need to trace if the finished dimension is in doubt?

For the internal request, identify the design revision and finished dimension, material and lot, quantity and variant, fixture and NC program, the process conditions the qualified procedure calls for and the result to return. Follow the drawing and setup used for the actual parts. Give the coater the identity of the parts, the applicable coating instructions and the information it needs to report the result for each returned group.

At each handover find out who received the request, what still needs clarification and who may authorize the work. Record dispatch and receipt of the parts separately. After an interruption the planner needs to recover the original order, establish what has happened to the parts and reach the team responsible. The inspector needs the history of the parts actually returned.

For example, an exercise tests whether the machining team can catch a gap in the qualification of a program for the requested setup before acting on it. The planner’s request names drawing R7, lot L24 and fixture B. The attached NC program is qualified only for A. The team reports the mismatch to the planner and holds the job. Ask which program applies to B. If more than one program is available, identify who selects one and on what grounds. Correcting the reference to the selected program lets the team continue testing the interface. Before authorizing machining, establish how the program performs with fixture B.

Use `SYSE.13` to establish which drawing, material lot, fixture, program, setup and inspection result apply to each part. For example, if L24 is split for two setups and later recombined, the lot number alone cannot tell an inspector which parts to revisit after a setup error. Preserve that information through the split and return, by marking the parts or keeping the groups separately identified. Test the proposed transfer by tracing an affected part both ways.

For a missing dispatch acknowledgement, first recover the original lot's actual location and receiving state. If that cannot be established, report the uncertainty and stop any action that could produce duplicate or incompatible physical work. The coater may already have applied the coating. Ask for the status of the original order before considering a new operation.

This gives the producer a design for tracing the transfer, a tested response to the fixture mismatch and a proposed way to handle missing acknowledgements. The planner can use these results to prepare the exchange with the coater. Test whether each side can recover the history after a split or an interruption before relying on it in production.


### SYSE.Application:6.4 - 3. Construct the independent-provider relation and contribution path

The external coater controls its own process, scheduling and willingness to continue supply. With `SYSE.18`, identify the decisions it can take that would affect the producer's delivery. For example, suppose the coater offers to return all parts by the time the assembler wants delivery. A return at that hour would meet the offer and leave no time for the producer’s subsequent inspection and delivery.

Work back from delivery to find when each quantity of each variant has to be available for inspection. Check when the inspector, equipment and transport will be available together or in succession as the work needs. Try scheduling inspection and transport back from the delivery deadline. Count the parts of each variant that would have to reach the earlier inspection slots. Use those quantities and times to propose a partial return. Test whether the inspector can identify those parts (§6.3). Compare that arrangement with changing the inspection or delivery plan.

For the mixed arrangement, propose terms covering which incoming parts the coater can accept, which process variant applies, how to identify each lot, what evidence to return and which changes call for notice. Include the timing and contents of full or partial returns and the handling of failed or disputed lots. Check which terms are already in force. Where agreement is still needed, find out what the coater can undertake and who can commit each party. Until then, keep the proposed terms as assumptions in the delivery comparison.

Transfer and return exercises test whether both sides can recover the same lot, applicable drawing and disposition. Work back from the last time an alternative coater could take over. Compare it with when the producer could first detect a missed pickup or receive notice of delay. Test the proposed response even if notice never arrives. At the proposed time of the switch, check where the lot would be, what has already happened to it, and whether the alternative provider could accept and return those parts in time. A provider qualified for untreated parts might be available for the next lot while the present lot needs a separate recovery decision.

For the producer’s own machining operation, use `SYSE.27` to ask which users a fixture or NC program change would affect. Could an existing program run with the replacement fixture, or the new program with the old fixture during recovery? A controller may accept the file in either case. Check the locating datum, the resulting geometry and the changeover the operator would have to perform. Identify the pairings the machining team can support and which still need qualification. Establish who can maintain the contribution and who can accept it for use.


### SYSE.Application:6.5 - 4. Place the decisive dimensional control and expose what it still lacks

The agreed drawing specifies the finished bore. Coating can still change the diameter after machining, and here the engineer has no qualified bound on that change. Keep the earlier measurement for correcting machining. Place the acceptance check after coating. Identify the inspected parts and hold them out of assembly until the agent responsible for release can act on the results and has authorized their use. Use `SYSE.28:5` for an example where a qualified bound on the change already settles the tolerance question. A separate agreement to measure the finished parts still calls for measurement or a change agreed by the parties.

In this case the producer still needs a qualified way to measure finished parts, an account of measurement uncertainty for this procedure and a rule for deciding which parts to accept. Find out which parts the rule calls for inspecting and whether it prescribes a sampling plan or a guard band inside the tolerance limits.

For example, suppose the producer receives a report of 20.010 mm. Which part did the inspector measure and at what stage? Establish the part’s identity, the procedure and the uncertainty that applies before using the reading to decide whether to accept it.

For the measurement construction, [PHY.9](../../foundational-thinking-dpf-suite/phy/16-phy-9---construct-a-measuring-interaction-for-a-physical-dis.md) helps construct the measuring interaction; C.16.MR/IR relate its recorded result to values compatible with the stated error constraints. The instrument, material, procedure and applicable error account must still be supplied for this bore. For statistical inference under a probability model of the records, use [MMP.13](../../foundational-thinking-dpf-suite/mmp/18-mmp-13---infer-unknowns-statistically-under-a-stated-observa.md), retaining the meaning of its uncertainty statement.

A separate example illustrates how the measurement error can change a decision about one part. The reading for the finished bore is 20.014 mm. Suppose any additive reading error from −0.008 to +0.008 mm is possible, with no further restriction. Diameters 20.014 and 20.022 mm can each produce this reading. One meets the specification [19.980, 20.020] mm and the other exceeds it, so the reading leaves conformity undecided. If the specialist supplied only an outer bound, ask which errors could occur before concluding that a diameter outside tolerance was possible. With a justified hard bound of ±0.004 mm for this same reading, every compatible diameter lies in [20.010, 20.018] mm and meets the dimensional specification. If the specialist reports a confidence interval instead, ask what quantity was estimated and what risk of a mistaken acceptance the agreed decision rule allows. Use C.11.DUA to weigh another measurement against improving the existing calculation when either could change the decision.

This calculation concerns the stated part and error model. For a lot, establish whether the decision rule calls for checking every part or permits a conclusion from a sample. If sampling is used, establish the applicable plan and its reach.

Hold the acceptance decision for the identified finished lot until the necessary measurement and decision basis are available. Independent work on the interface, provider commitments or test preparation can continue.


### SYSE.Application:6.6 - 5. Separate nominal cycle arithmetic from qualified delivery capability

Work back from the quantity the assembler can accept by the deadline. First check what counts towards the agreed mix. For example, if the order calls for 60 parts from each of two fixture variants, 80 from one and 40 from the other give 120 in total but leave 20 missing from the second. For comparison, if a different order leaves the producer free to choose the fixture for an interchangeable part, the fixture choice affects production planning and qualification. The assembler can then count any part that meets the agreed specification.

For the following calculation assume one shift per day and one machine producing one bracket per cycle in either variant. Suppose each bracket needs a single pass and no opening stock is used. How much machining time remains for other work?

- Subtract the two expected changeovers. 480 − 2 × 25 = 430 minutes.
- At three minutes per cycle, 430 / 3 = 143⅓. At most 143 whole cycles fit. Check the uninterrupted runs between stops if a cycle cannot be split.
- 120 × 3 = 360 nominal machining minutes, leaving 70 minutes before other demands on that same capacity.

Find out what the three minutes include. Loading, extra passes after a failed check and inspection on the same machine can use some of the remaining time. Allow for interruptions and losses. Work on independent equipment can overlap machining. Trace each lot through coating, inspection and transport to find out whether enough acceptable parts of each variant can reach the assembler by the deadline. A coater who waits for a full batch could miss the last opportunity to return a partial lot.

Use [OPS.10.1](../../management-dpf-suite/ops/41-ops-10-1---construct-and-compare-operating-capacity-models.md) to construct the capacity account from the needed acceptable output, actual processing and rework passes, opening work, resource demands and provider returns. Use [OPS.10.2](../../management-dpf-suite/ops/42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md) to place those operations within their availability and delivery constraints. To qualify delivery, obtain the production values and limits needed for that claim. An established capacity bound may already rule out an arrangement.

For example, suppose 71 additional minutes of machine unavailability leave 359 minutes after changeovers. If three minutes is only a nominal cycle, 120 passes of 2.99 minutes would take 358.8 minutes. Check whether the machine could run that fast for this work. If every required pass instead has an established lower bound of three minutes, this machine cannot complete 120 new passes today. For a conclusion about delivery, include eligible stock and work already done, together with what other routes can supply by the deadline. If every allowed combination still requires more than 359 minutes here, delivery is impossible. For example, if work in progress saves at most 0.2 minute of machining and there is no other supply, at least 359.8 minutes are still needed. Available finished stock could change the delivery answer while leaving the machine bound intact. Conversely, 430 available minutes cover the nominal machining load; they leave yield, coating and timely return to establish.

For recurring deliveries, use observations over time to assess stability and variation in the process. The [NIST/SEMATECH process-capability Method](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) describes a classical comparison. Where its assumptions hold, compare the performance of a stable process with the specification limits using the applicable capability indices. Check the distribution and sampling assumptions first. Qualify the measurement chain separately. Distinguish relevant variants and operating conditions, and justify any pooling before interpreting a capability index.

Which contribution should the producer seek first? Follow one returned lot through the decisions above. A measurement specialist could design a procedure and establish its uncertainty for parts made with both fixture variants. The producer would still need access to the instrument, an agent able to use it and authority to decide acceptance. Use `SYSE.9` for the specialist question and `SYSE.3` to plan how to make the means available. When measurement relies on a shared facility, use `SYSE.12` to check whether the operators, equipment and support could handle the lots when they arrive. A qualified outside provider could perform the measurements instead. Include the time for that work and find out who will handle disputed results.

Work on the capacity estimate that uses only the known time limits can proceed in parallel. If a known operating limit already rules out an arrangement, decide whether the other work would still help qualify a remaining alternative before commissioning it. The following contributions serve different decisions.

| Contribution needed for this production case | What its receiver needs before the dependent claim can proceed |
| --- | --- |
| Tooling, program and changeover qualification | An operative procedure and evidence for the intended machine, material, fixture variants, program/configuration and changeover conditions, including the failed or interrupted case. |
| Finished-part measurement and acceptance | A qualified measurement chain with applicable uncertainty and an authorized decision rule for the coated bore and identified part/lot population. |
| Sustained process capability | Suitable observations from the qualified measurement process, stability and model checks, and a justified capability result for the relevant conditions. The NIST source is used only where its Method applies. |
| Acceptable-part delivery capacity | How many acceptable parts of each variant can arrive by the agreed time, accounting for yield, rework, constrained resources, provider capacity, transport and waiting. |
| Nonconforming-material and recovery disposition | An authorized way to identify and segregate affected material, determine permitted inspection/rework/replacement or acceptance, and establish the result before reuse. |

Use the available Library Methods for the stated constructions. Obtain or develop the physical procedures still missing, and obtain the case inputs and qualification results needed by the receiving decision.


### SYSE.Application:6.7 - 5.1. Compare independent preparation and a transferable setting

When an operation appears to need the whole machine, find out what has to be present for the operation to work. To shorten a changeover, identify which operations actually use the stopped machine or a fixture tied to it. For other operations, check whether the necessary people, equipment and inputs can be available while the machine runs. For example, consider one of the 25-minute changeovers. The machine works until minute 20. Preparation takes 12 minutes, installation and datum establishment 10, and the stipulated qualification operation 3. Performing all three after the stop gives the next start at minute 45.

With a second module, a free operator and a separate station, preparation can run during minutes 8–20. Installation and qualification then occupy the machine for thirteen minutes. The next start is at minute 33 if the setting remains valid on the machine. [OPS.11.1](../../management-dpf-suite/ops/44-ops-11-1---construct-and-reconcile-operating-models-across-s.md) keeps the operator, station, module and machine demands in the same operating account. If the only fixture required for preparation remains occupied on the machine until minute 20, preparation cannot begin at minute 8 and this alternative returns to minute 45. A calendar change alone cannot create the missing independent means.

The [SMED distinction between internal and external setup](https://www.lean.org/lexicon-terms/single-minute-exchange-of-die/) helps find that opportunity. A possible physical construction is a separately prepared module with a setting that can be transferred to the actual production pairing. The [MIT kinematic-coupling proposal](https://pergatory.mit.edu/kinematiccouplings/html/design_process/improvement.html) uses measured parameters of the mating halves and calibration against a known counterpart. It distinguishes the repeatability of one pair from interchangeability across pairs. For the proposed pairing, establish the geometry, contact, load, friction and deformation conditions on which transfer depends.

[MMP.18](../../foundational-thinking-dpf-suite/mmp/25-mmp-18---couple-models-with-compatible-exchanges-and-scales.md) constructs the correspondence between the calibration and receiving descriptions; C.29.1 preserves the conditions under which the mathematical result can be used. Trace the same physical mark on the same module from calibration to the production setup. Check the origins, units, axis directions and how the module seats. To use a translation alone, establish that the mark’s position relative to the module still applies after allowing for the new origin. In a translation-only illustration, a reference pairing places the module origin at 0.020 mm in the reference station's coordinates. A module fiducial reads 10.020 mm there, so its coordinate relative to the module origin is 10.000 mm. The production pairing places the module origin at 0.035 mm in the production frame. The predicted fiducial coordinate there is 10.035 mm. Reusing the reference reading 10.020 mm would differ by 0.015 mm.

Suppose the module-coordinate calibration has a complete hard error bound of ±0.003 mm, already including uncertainty from the reference pairing, and the production-origin offset has a complete bound of ±0.002 mm. These bounds enclose the production coordinate in [10.030, 10.040] mm. If the entire interval fits the receiving tolerance, this settles the threshold question. If it crosses the tolerance, determine whether a violating combination of the two errors can actually occur. The enclosing interval alone supplies neither the exact coordinate nor every attainable value. The calculation assumes the stated one-dimensional correspondence; it supplies neither the physical measurements nor a model of rotation, deformation or loss of contact.

**What if the planner wants to choose the machine after preparation?** Extend this example to a second qualified pairing with an offset of 0.050 mm and the same error bounds. Its interval is [10.045, 10.055] mm. Suppose the receiving tolerance is [10.030, 10.040] mm and a correction translates the coordinate exactly. With the first pairing no correction is needed. With the second, subtracting 0.015 mm works. Can the station set one correction before it knows the pairing?

For this comparison suppose both ends of each interval are attainable and the station can apply either correction. Subtract the lower endpoint from the lower tolerance limit to find the least correction and the upper endpoint from the upper limit to find the greatest. For a guarantee both ends must fit. Each interval is as wide as the tolerance. The first permits only zero correction and the second only −0.015 mm. Each pairing can meet that tolerance separately, yet the station cannot guarantee the result while leaving that later choice open. Compare assigning a machine earlier, applying the correction on the identified machine and improving the transfer. For a correction on the machine, establish how its operator identifies the pairing and how long adjustment and qualification will take before counting any time saved.

Return to the single machine of §6.6 with the pairing known before preparation. With SYSE.26 and SYSE.27, the proposed supported variant now states which prepared module and pairing it uses, which setting is returned and which conditions support that transfer. A different pairing or load that invalidates the correspondence returns the affected qualification question. The incumbent arrangement remains an alternative; a new coupling is unnecessary when a simpler arrangement already gives the required result.

The proposed change would reduce one stop from 25 to 13 minutes if the resources are available and the setting transfers. The team still has to establish the time and evidence needed to qualify the process. The example allows three minutes for that operation.

What would this change in the comparison in §6.6? Suppose the 71 minutes of unavailability fall outside both changeovers and leave the proposed preparation possible. Recovering twelve minutes would give the machine 371 minutes instead of 359. The earlier argument for ruling out this arrangement on machining time alone would cease to apply. At exactly three minutes per pass, 120 passes would leave eleven minutes. Check the actual cycle, yield and remaining operations. A late return from coating could still defeat delivery. Use SYSE.24 to compare the complete alternatives before adopting the change.


### SYSE.Application:6.8 - 6. Recover physical work and make exit real

A returned lot can need further work for different reasons. Keep the affected parts separate from released parts while the responsible agent establishes what happened. Identify the parts and configurations concerned and check who may decide their disposition.

For example, if the final measurement report is missing, try to recover it and establish that it covers these parts. Arrange qualified inspection where needed. If a qualified inspection has already found a nonconformity, establish what rework, replacement or exceptional acceptance the authorized agent can consider. Check the resulting parts before releasing them under the applicable rule. The decision depends on the present state of the material. Account for material already removed and coating already applied even if the program has since changed or the order was cancelled.

Use `SYSE.29` to decide which support can end. Suppose the parties have agreed to transfer the existing setup. The receiver needs usable tooling, programs, process information, rights, material and evidence. Check that the receiver can use the transferred inputs and arrange support for outstanding lots. Under an order for conforming lots that permits another setup, check whether the successor can supply them using its own qualified equipment. For an agreed end to production, identify who authorized it and who still owes what for earlier work.

An old support route can remain necessary for a disputed or infrequently ordered lot even when ordinary new orders use another provider. Ending new orders and ending responsibility for old results are different decisions.


### SYSE.Application:6.9 - Result and practical change

Which decisions can the producer make now? In this example the machining team detected a fixture and program mismatch in an exercise. The producer can continue developing the exchange and take proposed return terms to the coater. Use `SYSE.11` to assess what the planner and inspector can already do with the information they receive. A question about a failed lot can start with the recovery decision in §6.8. A provider change can lead directly to `SYSE.18` or `SYSE.29`.

Before promising 120 acceptable brackets each working day, put the results together for the same arrangement. Follow each variant from machining through coating, inspection and release to delivery. Match the quantities ready at each handover to the scheduled work on the same lots. Include unfinished work from earlier days and check that the next day can start as planned. The shorter changeover could make enough machining time available. Its feasibility, the finished-part measurements and the schedule for the lots still need evidence. Compare the mixed arrangement with keeping both operations in house or ordering finished parts. Use `SYSE.14` for the production release decision.

For another project, work back from the result at the point of use to the latest useful handovers. A missed handover can rule out a proposal. To recommend it, check that the proposed participants can perform their work in time with the equipment and evidence they will actually have, and establish which terms the parties have accepted.
