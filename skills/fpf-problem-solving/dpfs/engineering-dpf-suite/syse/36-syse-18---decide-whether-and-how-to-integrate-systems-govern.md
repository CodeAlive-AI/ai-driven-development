## SYSE.18 - Decide Whether and How to Integrate Systems Governed by Different Agents

> **Status:** Stable

### SYSE.18:0 - Use This When

**Can each party still change its own system without asking the others?** Use this pattern when a result depends on several systems and nobody can direct every change that could defeat it. Could individually permitted decisions together break the service? What would each party have to undertake, learn in time or provide to keep that combination from hurting the recipient?

An existing arrangement can suffice. Otherwise the first useful result may be the terms to negotiate and what remains possible without them. Make the decisions within your authority and identify who can settle the rest.

Where one party controls all relevant changes, use [architecture](27-syse-6---decide-and-reopen-the-engineering-architecture.md) or [integration](34-syse-11---integrate-a-system-for-one-bounded-use.md) directly. For a decision about ownership, organisational change or ongoing operations use the corresponding specialist practice.

#### SYSE.18:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| shared use | One named result or use whose conditions depend on several Systems. Any hierarchy or whole–part claim needs its own relation. |
| constituent System | An actual System whose participation, result, failure, change or withdrawal can alter the shared use. Keep track of an observed contributor even if its identity is unresolved. *Constituent* names that use-relative relation. State any proper-part relation separately. |
| independently governed | A decision relevant to the use—for example, a commitment, operating choice, configuration change, or withdrawal—is controlled outside the integrating Agent's authority. Independence concerns the named decision, not every aspect of the System. |
| system of systems | A source or domain label that prompts recovery of the actual Systems and relations relevant to the shared use. Classify those Systems and relations directly rather than treating the label as a universal kind. |
| interoperability | The evidence-backed ability of named Systems, under a stated configuration and conditions, to exchange results through identified interfaces and make those results usable for the shared use. Interface descriptions are epistemes about this ability, not participants in the exchange. |
| commitment | An obtaining duty relation with a bearer, referents, scope, validity, governing rule and instituting basis. Distinguish the commitment from any later Work, delivery or evidence that it was fulfilled. |
| constituent-integration decision | The episteme that selects one bounded coordination alternative within stated authority and states when to reconsider it, along with any outside decisions, unsupported dependencies or next Work. |
| observed-coordination claim | A later evidence-backed claim that named Systems coordinated for the shared use under stated configurations and conditions. Record the earlier decision, performed Work, commitments, observation, and claim interval separately. |

To [establish who acts](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/12-a-13---the-agential-role-agency-spectrum.md#a134---solution), look at the work and the choice in question. Receiving an output, owning the equipment and deciding how to respond to it are different relations. Find who or what actually performs the response, and who can change the rule for it.

### SYSE.18:1 - Problem Frame

A provider can change equipment or retire a service while another party still owes a result that depends on it. The provider may still meet every condition it accepted. Can the parties keep the service available without surrendering control of their own systems?

### SYSE.18:2 - Problem

What does the recipient have to be able to do, under which conditions and for how long? Which contributions could make that possible together? Where could a permitted change or withdrawal prevent it? Who can authorise a different arrangement, and how could we tell whether it worked?

### SYSE.18:3 - Forces

Recurring tensions include:

- The shared use needs coherent results; constituents retain other uses, priorities, owners, and decision centres.
- Integration benefits from stable interfaces and commitments; Systems and environments continue to change.
- Receiving decisions need comparable evidence; every source keeps its provenance, limits, and authority.
- One Agent can compare shared-use options while several Agents separately permit constituent changes.
- Some coordination can be agreed in advance; operating conditions can require continuing reconfiguration.
- A broad account reveals dependencies, while the current decision must remain feasible within the deciding Agent’s authority.

### SYSE.18:4 - Solution

**What can we leave to each party?** Start from [the test of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd). Try to make it fail while each participant keeps its undertakings. Then ask which failures of provision the service itself must withstand. The remedies can differ. Agreeing on an exchange may close a gap in the terms. To survive a missed exchange, someone must still be able to act.

#### SYSE.18:4.1 - Perform the Move

Use [the systems mantra](../../../sections/05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm431---assemble-and-revise-a-jointly-workable-account) to find a workable arrangement. [Return to the accepted problem](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e1814---solution). What does this arrangement settle? Which contribution is still missing?

For the use in question, who receives which result? Which systems supply it, constrain it or substitute for one another? Find the [decisions that can defeat the use](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18411---find-the-condition-that-breaks-the-shared-use), including changes that matter only together. A system can supply an external service without being part of the receiving system. Distinguish an observed participant whose identity is unknown from a possible one and from a proposed replacement.

For each decisive condition find who can change it, who could withhold what is needed and who may accept a loss. These can be different parties. Compare [feasible alternatives](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use) and [settle what each party will do](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18413---explain-the-technical-choice-and-resolve-its-effect-on-others). Establishing the terms can be enough for today's decision. To rely on actual provision or a later change [follow it in use](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18414---follow-changes-through-the-connection-that-depended-on-them). The participants can be operating, developing and changing their systems at the same time.

##### SYSE.18:4.1.1 - Find the condition that breaks the shared use

**When could both parties be right and the exchange still fail?** Follow one use forwards. Where and when does the result arrive? Can the receiving system use it there? Work back from [when the effect is needed](../../../sections/09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report). Must the operations overlap, meet exactly or leave time for transfer? How long must the result remain available? When two events have the same time, find out whether the applicable rule gives one priority or lets both take effect together. Check every outcome still allowed. Use the same course of events to meet all those conditions. A duty to send a message can leave the time of receipt open.

**How long could service be missing?** Count from loss of usable service until it returns, whether from the original source or a substitute. Include the receiving work before the substitute becomes useful. Trace the whole period the recipient needs the service, including gaps between successive undertakings. Check separately what each party owes and for how long ([§5.3](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1853---a-different-mismatch-needs-a-different-remedy)).

Suppose notice arrives *n* time units before interruption. Preparation takes *p* from receipt, including transfer, and the substitute can take over as soon as both ready and needed. Readiness must last until then. At interruption the substitute has had *n* time units to prepare. If the original service returns after *d*, the gap is the shorter of *d* and the unfinished time **max(0, p − n)**. Count only the part that overlaps the need. Apply this on each possible course. The shortest notice and longest preparation give an upper bound. For a positive gap to reach that bound, the limiting times must be possible together and both interruption and need must last through the gap ([§5.1](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1851---derive-and-compare-the-alternatives)).

If transfer takes *s* and must wait for both the interruption and the end of preparation, use *p* for preparation alone. Add *s* to its unfinished time before comparing with *d*. With partial service, use the actual flows in [§4.1.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use).

**Which terms need agreement?** For a guarantee on every use, mark the combinations proved to meet the test, including competing uses, transitions and any permitted withdrawal. If the response must be chosen before the other party’s decision is known, the [same response must work throughout](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) the cases still possible. If a combination defeats the agreed rule, the parties cannot offer all its choices independently with that guarantee. An untried one can leave the offer unproved. For two parties use [C.32.LCA §4.4](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) to extend an offer around the choices each insists on keeping. An offer neither can extend alone need not be the one they prefer.

**What could we ask a party to give up?** For a fixed operating rule and that guarantee, take a failed combination of the proposed choices, one per party. If those choices stay independent, at least one must go: otherwise the parties could reproduce the failure. For finite lists, set aside one negotiable option in that combination. Keep all choices owed and at least one per party. Continue from the next failure. Try the alternative withdrawals too before ruling out a solution by restriction. Every working restriction must block each failure. If the rule itself is open to choice, try other feasible rules before ruling out the offer. For an unresolved combination obtain the missing evidence or leave the offer conditional. When all pass, restore an option only if all combinations still pass with earlier restorations. Which restrictions remain? Whose consent would they need?

This argument assumes restricting the offer only removes combinations. If the terms affect provision or what the parties learn, test the changed arrangement. For choices to be made together [find which decisions to join](../../../sections/09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia44---how-can-we-divide-the-decisions-without-losing-a-promised-arrangement). For a response to a signal, check [what each participant can distinguish in time](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence). Test the [changeover itself](../../../sections/09-part-c---kernel-extension-specifications/77-c-31-ia---group-changes-for-independent-adoption.md#c31ia45---can-we-make-the-switches-we-have-promised). The parties may still owe service on earlier terms.

For a [target proportion of successful uses](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together), a failed combination need not disqualify the arrangement. Start from eligible requests before either arrangement could divert them. For each proposed rule estimate how many could take each path, including any change in the requests themselves. Count what happens to requests refused or redirected under the new terms. Reassess the proportion on the agreed population. With unknown frequencies, which conclusions hold across their possible values?

##### SYSE.18:4.1.2 - Compare arrangements that could actually supply the use

Can a change within your authority cover the failure? Compare a different receiving operation with a different source, timing, interface or means of recovery. Use [SYSE.13](38-syse-13---establish-configuration-identity-variants-and-effe.md) to match configurations and [SYSE.20](44-syse-20---reconcile-overlapping-engineering-work-and-require.md) for joint demands on resources. If the parties maintain separate models, [identify the source](28-syse-7---keep-engineering-descriptions-usable-together-for-d.md#syse741---perform-the-move) of each decisive value and [the configuration and interval it describes](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim). Establish that the terms at the receiving end refer to the same thing under the same conditions. Take a disagreement back to the source. Matching descriptions cannot establish actual interoperability.

**What could you cover without renegotiation?** For a buffer, [follow the balance](../../../sections/09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) from its actual starting contents. Add cumulative arrivals and subtract departures and losses at every instant. Use the flows to be accommodated, before limiting them to fit the store. For those flows the least upper bound on contents across all admissible courses is the required capacity if filling to the limit is allowed. Check the lower limit too. More space cannot supply a missing input. Check location, transfer rates and permitted losses.

With a constant positive net inflow and permission to fill to the limit, divide free space by that rate to obtain the duration it can cover. If the interruption cannot outlast this duration, storage alone imposes no advance notice. For a longer interruption during which service remains due, the substitute must take over within the covered time *g*. If the entire preparation including transfer can precede the stop, require **p ≤ n + g**. Hence the least advance notice is max(0, *p* − *g*). If transfer must wait as in §4.1.1, it consumes *s* of that duration. If *s* > *g*, even unlimited advance notice cannot cover the transfer. Otherwise only *g* − *s* remains to finish preparation. Keep notice, starting contents, inflow and takeover time on the same course. Each limit is necessary only if the service must be maintained for that long and the limiting conditions can occur together ([§5.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1852---connect-the-decision-to-performance-and-a-changed-condition)). For varying flows return to the balance.

**How long must the substitute stay ready?** One party can stop reception at any time *t* from *a* to *b*. The other must book one continuous interval of readiness before learning *t*. Each possible stop may require takeover. Suppose a buffer allows a delay of exactly *g* time units, the switch can take effect at any instant of readiness from *t* onwards and service then continues. Both limits are usable. Whoever initiates the switch learns of the stop as it happens. For each stop the booked interval must overlap the closed interval [*t*, *t* + *g*], even if only at an endpoint. It must start no later than *a* + *g* and end no earlier than *b*. These conditions also suffice: switch at the later of the stop and the start of readiness.

With free placement, book from *a* + *g* to *b* when the former is earlier. When *b* ≤ *a* + *g*, booking the instant *b* suffices. Thus for a freely placed interval the least duration is **max(0, b − a − g)**. For a positive switching time, late information or expiring support, work back from restored service to the [actual opportunities to act](../../../sections/09-part-c---kernel-extension-specifications/54-c-27-ta---temporal-aspect-time-windows-rhythm-cadence-and-cu.md#c27ta44---rhythm-cadence-and-synchronization).

**For the next call**, [test the ability to repeat](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse641---perform-the-move). How much must be free by the next possible interruption? What service must continue during recovery? Include overlapping calls. Restoring less than the original reserve can suffice. Repeated losses of reserve can defeat an arrangement that works once.

**Compare the terms.** Can the proposal pass the test? Can the parties authorise, supply and qualify it in time? Is it worth the whole cost, including changeover, upkeep and reversal? Keep an adequate current arrangement where the extra burden buys no needed result. A proposal awaiting agreement is a negotiating option, not an available fallback. If refused or delayed, try what the remaining parties could do. A reduction in service needs a decision by whoever may accept the loss.

Compare admissible proposals for the same use and interval. Do not trade away a protected condition in a weighted score. Use [SYSE.6 §4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse64---solution) for an architectural choice. Obtain the findings called for by the applicable rules, assignments and agreements. For an optional check of an outstanding fact, [ask for evidence](30-syse-9---use-or-request-specialist-engineering-results.md) when the [decision warrants the cost and delay](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value). If the parties agree on the facts but disagree about the burden, take the alternatives to those entitled to decide. Absence of an agreed way to compare them is not a tie.

##### SYSE.18:4.1.3 - Explain the technical choice and resolve its effect on others

Follow the same occurrence and then a failure or change under the proposed terms. Compare what each party needs to know and receive by each decision with what the other must supply by then. Acknowledgement, for instance, can establish receipt while leaving completion open. Take any mismatch or unresolved expectation to those who can agree the terms and those responsible for the work. What would the next operation do on the evidence actually received ([§5.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1852---connect-the-decision-to-performance-and-a-changed-condition))? For an automated response, derive what the rule permits or requires on those inputs and permissions. To establish how the installation acted, check the record of the exchange. Exercise the rule where a trial is due or can resolve a material question about performance.

Correct a misunderstanding before relying on the exchange. Missing capacity or skill calls for provision or redesign. A substantive objection can change the proposal. A willingness to discuss it is no commitment. Settle what you can, identify what others must decide and agree how the participants will recognise which terms apply. Each needs to understand the dependencies affecting its own decisions, not the internals of every other system.

##### SYSE.18:4.1.4 - Follow changes through the connection that depended on them

**How will we know?** [Use applicable acceptance evidence and run tests still due](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) at the scales the claim needs. A substitute may have supplied the result while a constituent failed. To establish fulfilment, observe what the particular party owed. To establish coordination, observe the interaction and what the recipient could do with the result. For evidence from a different configuration see [SYSE.11 §4.1.1](34-syse-11---integrate-a-system-for-one-bounded-use.md#syse11411---choose-the-joint-change-and-integration-progression).

**Who can switch?** Start with what the dispatcher, controller or other decision maker can observe. When could the switch still protect the service? Would completion exactly at the limit count? Work back through the actions and approvals to a symptom the decision maker could observe or a notice they could use in time. Try the rule both when a notice is missing and when the original service is still working. Is there still authority, capacity and time to complete it? Compare keeping a qualified substitute ready with finding, qualifying and engaging one in operation. If you rely on preparing a substitute, [test the ability to prepare and qualify it](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production) under the competing demands. A switch to an already prepared unit can leave that question open. Trace a refusal, partial transfer, recovery and the next call under the rules and loads in question. Keep any trial already due and exercise the steps whose actual performance still warrants checking. What happens to work in progress? Could a late response undo the transfer? If the switch cannot be made in time, arrange protection in advance or withhold that promise.

**What would we decide now?** Compare what actually happened with the division of authority. Did anyone outside it withhold a needed contribution? Did the outcome change who has the means, knowledge or incentive to take part, or who can decide? Use the record of the change. Check any consequential uncertainties with those affected. Trace each changed condition through the [decisions that relied on it](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation). A measured value can remain valid yet no longer suffice ([§5.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1852---connect-the-decision-to-performance-and-a-changed-condition)). Retain conclusions whose grounds still hold.

#### SYSE.18:4.2 - Record the Result

Use the existing agreement or decision record where it suffices. State the use and interval, the systems, configurations and exchanges relied on, what the parties can decide independently and what must hold together. Identify the basis and limits of each commitment or permission. Explain the alternatives, the choice and who accepted which loss. Name any missing evidence or decision, who can supply it and what to do if it fails to arrive.

Keep the decision and its grounds when integration work follows. Establish who performed the work, by what method, when, what changed and which configuration resulted. Report subsequent observations with their scope and what would reopen the decision.

#### SYSE.18:4.3 - What Changes in Practice

The engineer can tell the parties which freedoms they can keep, what they would have to settle together and what could still be provided if one refused. A decision to proceed can stand while performance is still to be demonstrated.

### SYSE.18:5 - Archetypal Grounding

**Emergency Discharge Across Four Independently Governed Systems.** This example illustrates how to derive the change to seek from another participant and how to design an alternative under one's own control. Here the decision concerns one planned interruption. The quantities, permissions and technical qualifications are given for this comparison.

The station owner authorises the integrator to hire qualified equipment within budget, arrange installation, maintenance and tests, and invoke the agreed escalation. The river agency sets the upstream gate limits. The municipal operator controls when the drainage network receives water. The regional emergency service controls dispatch and the mobile pumping units. Its dispatcher sends the crew. The crew connects and runs the units. The integrator cannot change the gate limits or either service’s undertakings.

The station must accommodate up to 50 m³/h within the stated hydraulic, water quality and gate limits. It cannot count on cutting inflow at the gate. The municipal operator must give the station controller at least four hours’ notice of a planned stop. On receipt the controller immediately calls the regional service. That service undertakes to take the full inflow no later than six hours after that receipt or, if municipal reception stops later, as soon as it stops. The six hours include dispatch, escalation for a missing acknowledgement and transfer. Readiness can be maintained. Both interruption and need can persist for four hours at full inflow even with the shortest notice and slowest response. An unannounced outage needs a separate arrangement.

#### SYSE.18:5.1 - Derive and compare the alternatives

Apply [§4.1.1](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18411---find-the-condition-that-breaks-the-shared-use). Here the limits can occur together. Notice can arrive exactly four hours before reception ends, the fallback can take the full inflow six hours after receipt, and the full 50 m³/h can continue with no other outflow. Both the need and the interruption can last through the gap. With notice delivered as agreed, the longest unsupported interval is two hours. Under [§4.1.2](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use), an initially empty buffer therefore needs **50 m³/h × 2 h = 100 m³** of usable storage to cover every admitted case. For varying flows, follow the contents from the actual starting volume, adding inflow and subtracting actual discharge as each occurs. Size for the highest volume reached over all covered intervals. A later drawdown can hide an earlier overflow in an end-of-period total.

A supplier offers an existing mobile buffer with **120 m³ of usable storage**, qualified for the stated
medium and connection. The supplied hydraulic assessment supports its inlet rate, location and recovery
path; the 120 m³ is available storage after its required reserves. It can be installed before the required
date within the station integrator's delegated budget. The fallback has qualified spare capacity to empty it
after hour 6 without losing the continuing 50 m³/h service. These are necessary specialist and provision
inputs; the volume calculation supplies none of them.

The same decision compares the following arrangements for the same service interval:

| Arrangement | Result under the stated premises | Authority, availability and burden | Present disposition |
| --- | --- | --- | --- |
| Retain the four-hour notice with no buffer | Cannot cover the permitted two-hour gap at 50 m³/h | Immediately available; cannot meet the required coverage | Excluded for this use. |
| Obtain six-hour notice | Could remove the unsupported interval with the current fallback | Municipal operator controls the change and cannot commit before the required date | Keep as a possible later improvement; it is unavailable for the current reliance. |
| Be ready within four hours of receipt and remain so until the stop | Could remove the same interval | Six hours is the supported upper bound. Readiness at four hours is unverified. | Establish how dispatch and changeover could meet the shorter time and what would qualify that arrangement. |
| Install the qualified 120 m³ buffer | Holds the required 100 m³ and retains 20 m³ of additional usable capacity | Within the integrator's authority and date; adds hire, installation, inspection and later removal | Feasible for the declared use. |
| Narrow the offered discharge provision | May reduce the required storage or avoid the interval | The receiving authority has not accepted the lost coverage | A different result requiring a scope decision. |
| Stop the proposed service increment | Makes no unsupported service promise | Leaves the receiving need unmet | Retain if no admissible arrangement can be supplied. |

Of these proposals only the qualified buffer has been shown to cover the gap in time with the authority and budget available to the integrator. The integrator arranges hire and maintenance under the owner’s mandate. An agreement to give the station earlier notice could change that choice. The engineering question for negotiation is how much notice would suffice with the equipment the station could have in place.

#### SYSE.18:5.2 - Connect the decision to performance and a changed condition

The integrator explains the timeline and choice to station, municipal and dispatch participants ([§4.1.3](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18413---explain-the-technical-choice-and-resolve-its-effect-on-others)). In their
walkthrough, dispatch initially treats acknowledgement as confirmation that the fallback has taken over. The station team asks where the water will go while the crew mobilizes. The acknowledgement records receipt of the request. What commits the regional service to supply capacity is the dispatch agreement. Neither tells the station that the water is flowing through the fallback. The participants agree to track dispatch from acknowledgement and confirm separately when the fallback takes the full inflow. They correct the receiving instruction and retain the escalation for a missed acknowledgement. The municipality's four-hour commitment remains unchanged.

[Test the arrangement](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18414---follow-changes-through-the-connection-that-depended-on-them). The station team installs the buffer and checks the connection. Start with 120 m³ free, four hours’ notice, immediate acknowledgement and a constant inflow of 50 m³/h. Stop municipal reception for four hours. Assume no storage losses. The station controller must keep storage available despite the acknowledgement. Observe when the regional units actually take the full flow. Expect takeover by hour six after notice, with at most 100 m³ accumulated. Reaching 100 m³ requires zero discharge until takeover at the deadline. Check that the crew can restore the reserve while the inflow continues.

Suppose the trial meets these expectations. It supports timely transfer and the shared result on that occasion. Avoiding overflow alone would not prove timely transfer: the extra 20 m³ could conceal a delay. To test escalation, repeat with acknowledgement withheld.

Now suppose the municipality proposes reducing notice to **two hours**. The four-hour commitment remains in force during negotiations. Under the proposal the gap could grow to four hours. At the full inflow, an initially empty buffer would need **50 m³/h × 4 h = 200 m³**. The qualification of the existing 120 m³ buffer still holds. Its capacity has not changed. Its adequacy for the new proposal has. If dispatch also changed the version of its interface, [§4.1.4](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18414---follow-changes-through-the-connection-that-depended-on-them) would send us back to qualification of the exchange without necessarily reopening the question of who controls dispatch.

What terms could the integrator propose instead? At full inflow the empty buffer covers 120 ÷ 50 = 2.4 hours, or 2 hours 24 minutes. With readiness within six hours of receipt and maintained until needed, notice reaching the station at least **3 hours 36 minutes** before interruption would suffice. With exactly two hours' notice and a long interruption, the fallback would have to take the full inflow within **4 hours 24 minutes** of receipt. If instead the interruption itself were limited to two hours, even a slower transfer could suffice: the old service would be back before the empty buffer filled. The two bounds on notice and response assume the full usable capacity is free, the limiting times and inflow can coincide and there is no other outflow during the gap.

Can dispatch meet the shorter response time alongside the other calls it may receive ([OPS.10 §4.3](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1043---choose-the-smallest-adequate-service-analysis))? If neither the faster transfer nor earlier notice is available, the station could instead [design for the longer gap](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions). Fit and configure the enlarged buffer and its controls. Can the station take 50 m³/h for four hours without discharge, keep within the same limits and restore the reserve? Return the usable storage and recovery time to the operating decision. The parties could also combine changes or agree to narrower service. Until they secure enough provision, the proposal leaves a possible shortfall. For late notice in operation, reassess remaining time and capacity even if the original commitment still stands.

Keep the present 120 m³ buffer. Suppose each of the following two proposals is feasible. The municipal operator could have notice reach the station at least 3 hours 36 minutes before reception stops. Under each of the three notice periods assume that it must fix the interruption time by the notice deadline and that delivery is immediate. It would give up 96 minutes of planning time compared with its two-hour proposal, though it would gain 24 minutes compared with the current agreement. Alternatively, with two hours of notice, the regional service and station operator could agree on readiness within 4 hours 24 minutes of receipt, maintained until needed. This could require a standby crew. The integrator can put both proposals to the parties.

[Can they choose independently](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18411---find-the-condition-that-breaks-the-shared-use)? With 3 hours 36 minutes’ notice and readiness in 4 hours 24 minutes, 48 minutes of inflow need just 40 m³. But two hours’ notice and six hours to transfer would require 200 m³. Of the four combinations only this one exceeds 120 m³. One party can preserve the other’s freedom by giving up the shorter notice or the longer response time, whichever it controls. To keep both original offers available, how will the station, municipality and dispatch crew know which pair applies before anyone relies on it? Try the change with a call already in progress. They can agree on the times and still disagree on who should carry the burden.

For another interruption under the original terms, check how much usable storage will be free when reception stops and whether the qualifications and permissions still apply. To cover the two-hour gap the station needs 100 m³ free. If the operating limits allow it, up to 20 m³ can remain in the buffer. With 30 m³ left, only 90 m³ would be free and the station could have to accommodate another 10 m³ elsewhere. Reuse the earlier assessment where its premises still hold. Reconsider the affected connections where they have changed.

#### SYSE.18:5.3 - A different mismatch needs a different remedy

Apply [§4.1.1](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18411---find-the-condition-that-breaks-the-shared-use) to find how long one system needs to keep a result available while another finishes its work. A seller depends on a stock provider to hold an item for the buyer until a payment provider confirms payment. Has the stock provider reserved it, and until when? When can the payment provider’s confirmation reach the seller? From each possible arrival, allow for the time the seller needs to make the sale effective at the stock provider. Will the hold protect the buyer throughout? A report of current stock gives the seller no period of reserved use. If the hold expires at the instant the sale is recorded, which takes effect first? If payment can remain pending indefinitely, no fixed hold alone guarantees the item.

If the reservation can expire too soon, negotiate a longer hold or find a way to finish the sale sooner. A refund after a failed sale would give the buyer a different result. Find out whether the buyer would accept it and who can authorize a refund and who can carry it out.

To prepare a negotiation, derive the contribution each participant needs from the others over the interval at risk. In these examples the station needs capacity until the fallback operates and the seller needs a reservation until the stock provider is bound to supply the item. Establish who can agree to each contribution and how the participants could provide it.

**When the full pattern is unnecessary.** Use ordinary architecture, configuration, integration and Work
patterns when one Agent controls every decision that can change the integration result. Reuse an adequate
constituent-coordination decision when the present use and its relied-on conditions are unchanged.

### SYSE.18:6 - Bias Annotation

Systems-of-Systems literature is influenced by defence, formal model federation, and software orchestration. Use
each source for the Method and case it studies. A cross-domain constituent classification, governance
form, representation, or integration Method needs its own evidence. Official attention and conformance describe
publications or declared rules; project use and effectiveness need evidence from performed Work and outcomes.

Compare several decision centres by their actual authority, operations, outcomes, and feedback. Distributed and
centralized arrangements can each help or harm; the label decides nothing.

### SYSE.18:7 - Conformance Checklist

- [ ] State the shared use, conditions, interval, affected Systems, decision at issue and who can make it. Identify any unresolved question of authority.
- [ ] The account identifies the actual participating systems and the separate or joint changes that could alter the use. A substitute and the conditions under which it can take over are included where the decision relies on them. Proposed participants remain identified as such.
- [ ] Each relied-on relation has its own predicate and participants; no umbrella contribution relation replaces it.
- [ ] Independence is stated for named decisions and relations, not as an absolute property.
- [ ] Identify the relevant assignments, permissions, conflicts and means of escalation for each party. Distinguish powers already granted from those still needed.
- [ ] Interface syntax is supplemented by configuration-bound exchange and use evidence where interoperability is
      claimed.
- [ ] Compare arrangements for the same result. Keep a proposed reduction in service separate until the recipient accepts the change. Include protected conditions, competing uses, the whole burden and unresolved premises.
- [ ] Which terms remain open, who can agree to them and what evidence is still needed? If the parties prefer different arrangements, who can resolve the disagreement?
- [ ] For a fallback, can the participants recognize the need even if an expected signal is missing and complete the switch in time for the agreed service? Identify the event that confirms the transfer.
- [ ] For a selection, check that each deciding Agent can authorize its part. Identify outstanding decisions by others. Check which alternatives the evidence and agreed priorities support. Where several remain, who may choose? To explain an actual selection, trace the decision to the grounds the chooser used. From the terms and signals available to each participant, establish what that participant can and must do by when. If actual understanding matters, use evidence of their work or explanation and resolve any consequential doubt (§4.1.3). Address objections, missing resources and missing professional means where they affect the work.
- [ ] A claimed integration change identifies the performing Agent, Method, dated Work, change or relation and resulting configuration. A claim
      about coordination in use identifies the relevant observations and their limits.
- [ ] Any decision has its own grounds. When Work is performed, a world-side change occurs or coordination is observed, identify and ground
      those claims separately.

### SYSE.18:8 - Common Failures and Repairs

These recurring failures hide a relation, deciding Agent, or evidence boundary:

| Failure | Repair |
| --- | --- |
| *System of systems* is treated as a kind and explanation | Recover actual Systems, use-relative relations, and decision boundaries. |
| Participation is treated as parthood | State the direct relation and keep Work, capability, commitment, interface, resource, and evidence claims separate. |
| Interface syntax is treated as interoperability | Obtain configuration-bound evidence that results are exchanged and usable. |
| Agreement is treated as performance | Separate commitment, later Work, delivered result, and fulfilment evidence. |
| Integrator is assumed to own constituent decisions | Identify the Agent with authority over each decision. For any unresolved obstacle to authorization, state which decision it prevents. |
| Decision record is treated as coordination change | Before claiming a change, establish which authorized Work was performed and what it changed. If the required Work is pending, carry it out under the applicable authority before relying on the change. |
| Decentralized is assumed to be better | Compare decision centres, operations, outcomes, and feedback for this use. |
| Model federation is treated as physical integration | Trace one exchange through the installed configurations. Compare what actually reached the recipient and enabled the use with what each model assumed. Check the integration work separately (§4.1.4). |

### SYSE.18:9 - Consequences

The arrangement shows how decision authority is distributed and which unsupported dependencies, if any, could defeat the shared use. The
integrating Agent can retain a sufficient arrangement or make a bounded change within its
authority. Identify the conditions on which the use relies and any monitoring needed to maintain them.

The cost is negotiation and maintenance of constituent claims. Keep the account focused on Systems that can
affect the shared use, and reopen only the claims a change affects.

### SYSE.18:10 - Rationale

Shared use depends on actual relations among Systems while authority and evolution remain distributed. Treating
every constituent as an owned component hides withdrawal and decision boundaries. Engineers can act through
named interfaces, commitments, buffers, and fallbacks. Separate decisions, Work, changes, and observations make
bounded integration possible.

### SYSE.18:11 - SoTA and Source Use

**Do we need a full model of the possible assignments?** [Raz et al., §§III–IV, Algorithm 1](https://doi.org/10.1109/JSYST.2024.3409231) compare ways to accomplish the same mission. Adapt their test in §§4.1.1–2 when alternative allocations change where and when operations can meet. A list of capable participants can miss that conflict. The order of intervals alone gives no duration. For a single gap with known bounds a timeline can settle the matter ([§5.1](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse1851---derive-and-compare-the-alternatives)). Model more combinations if they could change the choice. Neither calculation confers authority.

**What must we test together?** Adopt the distinction between a supplier’s action and the recipient’s ability to act. [Cloudflare’s 2023 outage report](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/) identifies a power change invisible to the service team. [Its June 2025 timeline](https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/) distinguishes the start of recovery from the end of impact. In §§4.1.1 and 4.1.4 test notice, response and service at the boundaries each party relies on. For software, adapt [Pact’s version matrix](https://docs.pact.io/pact_broker/can_i_deploy) in §4.1.1: match the versions that could interact to the contract tests they passed. An untested combination, a shared resource or an unfinished request can require a wider trial.

| Source and question | Contribution used here | Retained boundary |
| --- | --- | --- |
| [Baldwin et al. 2024](https://doi.org/10.1111/psj.12518), context–operations–outcomes–feedbacks framework; [Papadopoulos, Tortola and Geyer](https://doi.org/10.1080/13597566.2024.2334470), online 2024, issue 2025 | Compare interacting decision centres, outcomes and adjustment, rather than preferring centralization or decentralization by label; :4.1.3–:4.1.4 retain the affected participants and returns. | Use these analyses to investigate who can bring about a change. They do not establish that a particular division of authority will work. |
| [Swickline, Mazzuchi and Sarkani 2024](https://doi.org/10.1002/sys.21727), model-federation contribution | In §4.1.2, where constituent descriptions are separately maintained, preserve their source responsibility and compare compatible configuration claims before using them together. | The SysML/Cameo treatment supplies description integration; it does not establish installed interoperability. Use it when a disagreement between descriptions could change the decision. |
| [Ashfaq et al. 2026](https://doi.org/10.1016/j.jss.2025.112661), runtime-composition review | Repeated operational reconfiguration needs its own arrangement and evaluation; :4.1.4 keeps that question distinct from one integration decision. | The computational literature contains several approaches and transfer gaps. Neither its prevalence findings nor a simulation establish field suitability or authorize autonomous changes. |

Reconsider a used claim when a relevant source correction, comparative result or observed use failure
changes its configuration, authority, outcome or transfer premise. Preserve useful unaffected contributions.

### SYSE.18:12 - Relations

- A compatible `SYSE.6` result supplies architecture constraints for the same shared use. Ground constituent
  participation, commitments, authority, and interoperability under their direct patterns.
- `A.1.SCR` governs actual System recognition; `A.22` governs selected structures; `E.18.NET` governs a
  transformation-flow network only when its members and relations are independently established.
- `A.6.P`, `A.2.2`, `A.2.8`, and `A.10` separately govern service wording, capability, commitment, and evidence
  claims.
- `A.2.1`, `A.2.8.PER`, `A.15.1`, `A.3.1`, `A.3.4`, and `A.15.PROD` govern assignment, permission, Work, Method,
  actual change, and production claims. Another Agent's decision authority still needs its own direct claim.
- For specialist contributions in Organization Change, Corporate Governance, Operations, Configuration, Maintenance, safety, security, law, finance or contracting, identify the Method and the party entrusted with the decision.
- `SYSE.11` can use a compatible observed-coordination claim for the same constituent Systems, configuration,
  shared use, and interval. Ground any later fulfilment or authority claim separately.

### SYSE.18:End
