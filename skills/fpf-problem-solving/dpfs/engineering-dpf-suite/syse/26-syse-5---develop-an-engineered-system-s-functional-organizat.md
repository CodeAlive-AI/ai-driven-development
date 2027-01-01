## SYSE.5 - Develop an Engineered System's Functional Organization and Bearer Alternatives

> **Status:** Stable

### SYSE.5:0 - Use This When

What makes a system deliver its effect in use? Could the same parts work together differently? Which functions could move to other parts, and which would disappear with a different design?

**First move.** If you need to find the effect, follow the use to the point where a missing or late contribution could interrupt the recipient’s work (§4.1). You can also start with an assignment, a reported failure or a statement of the effect sought. If someone has asked for a particular feature, trace how the recipient would use it and where the work might still fail (SYSE.2 §4.1). Check separately what the parties have promised. What do you need to establish?

- Which parts were assigned the function? Check the allocation in force.
- What actually worked or failed? Trace the interaction as far as the evidence and the question require. The outcome can be known even if you cannot yet say which part produced it.
- Could the arrangement deliver the service? Work out how the parts would do it together, or what would prevent them, under the specified operating conditions.
- What could you build? Work back from the effect to the interactions and systems that could produce it (§4.1.1). If you have only one familiar solution, vary how the parts cooperate. If you have only a functional diagram, find parts capable of the exchanges it depicts. Compare the arrangements that could change the choice. Identify interfaces, conflicts and gaps in the evidence.

For a single function claim use [A.6.F](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/30-a-6-f---function-and-functional-precision-restoration.md); for a module or interface claim use [A.6.M](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/31-a-6-m---module-and-interface-claim-repair.md). Use [C.32](../../../sections/09-part-c---kernel-extension-specifications/79-c-32---architecture-candidate-synthesis.md) to vary several structures together. For software, [SYSE.6 §4.4](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse644---compare-software-architecture-arrangements-by-their-mechanisms) suggests mechanisms to compare. A style name alone tells you neither which part performs a function nor how well. Establish what the parts could actually do by the relevant specialist methods. Take developed alternatives to [SYSE.6](27-syse-6---decide-and-reopen-the-engineering-architecture.md) for the architecture decision.

#### SYSE.5:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| required outside effect | A claim about what has to change or stay true in the receiving system for the stated use to succeed under the operating conditions in question. Work back from that use (§4.1, step 1), including any deadline or interval of continuous service. Try the activity with that effect absent. If a substitute keeps the activity going, check whether it supplies the same effect or makes it unnecessary for this use. To say it happened, check what observations establish at the receiving end (§4.1.1). |
| functional contribution claim | A function-like claim recovered through `A.6.F`: it names a predicate, a possible bearer, conditions, and the larger effect or functioning to which the contribution matters. A label such as *sense*, *control*, *store*, or *protect* is only a source cue until those positions are recoverable. |
| functional organization | A selected structure of required effects, functional contribution claims, and relations among them for a named System and use. Its description states what is proposed or supported; an account of actual functioning needs its own evidence. |
| candidate bearer | An actual System considered for a contribution, or an intended System referent in a proposal. Identify the proposed contribution and the System that could bear it. |
| constructive organization | A selected structure of actual Systems and relations such as parthood, connection, or placement, with decision-relevant modules and physical interfaces. Candidate content can propose such a structure before it exists. |
| interface specification | A statement of conditions for interaction across a boundary between named participants: for example, exchanged quantity, units, geometry, protocol states, timing, capacity, error handling, or effectivity. Identify actual connectors, conduits, interactions, and compatibility evidence separately. |
| proposed function-to-bearer allocation | A proposal associating one or more functional contribution claims with one or more candidate bearers for stated use, conditions, configuration, and horizon. Ground actual assignments, performed work, demonstrated capability, and actual functioning separately. |
| bearer-and-interface proposal | One linked candidate functional organization, constructive organization, proposed allocations, interface specifications or gaps, operating conditions, and predicted consequences. |
| materially different alternative | A proposal whose physical principle, distribution, placement, containment, redundancy, control boundary, interface grammar, realization dependency, or other selected structure can change the answer to a named decision question. Renaming the same arrangement or changing only drawing notation does not create another alternative. |
| allocation conflict | An explicit incompatibility between claims that cannot be satisfied together under the same conditions, or a protected loss created by one proposal. The account names the affected claims, Systems, characteristics, and conditions. |


Words such as *functional block*, *module*, *service*, *component*, *agent*, *sensor*, *platform*, and *open
interface* do not establish a common kind. Restore their subjects and relations before using them in an
allocation proposal.

### SYSE.5:1 - Problem Frame

Several systems may have to cooperate to perform one function. Conversely, one system can perform several functions. Change the operating mode or configuration and the same parts can divide the work differently. A functional model shows what they contribute together. To judge a design, show how the proposed parts, their placement and their connections could make those contributions possible.

### SYSE.5:2 - Problem

Starting from the incumbent construction makes familiar parts look necessary. Starting from a functional graph
alone makes abstract elements look like purchasable or assignable things. A supplier search can then be mistaken
for proof that the proposed functioning is feasible, while an unsuccessful search can be mistaken for proof
that no bearer is possible.

Even a part rated for the load may lack the power, time or access it needs where it will operate. Interfaces that meet the same specification can fail to work together or permit a damaging connection. A common platform may save development work but add latency, energy consumption or the need to qualify every change across several products. Check interactions and the cost of realizing them while the choice of parts remains open.

To avoid endless decomposition and candidate generation, return the alternatives and conflicts needed for the named
decision. If feasibility depends on an unsupported claim, identify the missing support. Defer any new promise that relies on it. If an existing undertaking is at risk, alert the responsible parties and seek a remedy under its terms.

### SYSE.5:3 - Forces

- Reusing a familiar arrangement saves effort but can hide a better physical principle or distribution of functions.
- Functional abstraction keeps the choice of parts open. It can also hide what their physical interaction demands.
- One general-purpose system can carry several functions. Separating them can contain a fault or let us change one without requalifying the others.
- Standard interfaces can ease coordination. Check separately whether parts work together, can replace each other and prevent damaging errors.
- Generating alternatives can be cheap. Establishing which ones can work takes engineering effort. An early estimate can rule a design out only if the grounds and precision support that conclusion. Distinguish what suffices for further exploration from what would justify committing to a design.

### SYSE.5:4 - Solution

Start with the effect the recipient needs. Work back to the contributions that could bring it about, identify Systems that could make those contributions and trace how they would work together. A contribution indispensable in one arrangement may disappear if another arrangement supplies the effect differently. Use §4.1.1 to find alternatives. If the allocation is fixed, examine the interfaces or feasibility issues that remain open. Use `C.32` for synthesis across structures and take the alternatives, conflicts, evidence and unresolved choices back to the engineering decision.

#### SYSE.5:4.1 - Perform the Move

For the question you chose in §0, use the following operations where they can affect the answer. For an assignment, check which allocation applied at the time in question. For an episode, which configuration was actually in use?

1. **What must the system do?** For each relevant configuration, take the activity the existing or proposed system must enable. Try delaying or interrupting its contribution while allowing reserves and substitutes to respond. Look for the first loss in that activity or evidence it could continue without that contribution. Work back to what must arrive by when or stay within limits throughout. Trace any other use that relies on the operation or protection. Check whether the participants need it in its own right and what an applicable rule or agreement prescribes, even when a substitute keeps the activity going. For a reported failure, establish what was expected under the conditions then in force. If designing a system that makes or tests another, work back from what has to be possible with its products. Here you are designing the maker or tester itself. Start with the applicable [tests of use](23-syse-2---develop-linked-use-and-system-concepts.md#syse24---solution) and unresolved discrepancies. If they do not cover the question, seek direct evidence or identify the gap.
2. **What contributes to that effect?** You can start from use, an internal failure, a design or a feasibility finding. Use [A.6.F](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/30-a-6-f---function-and-functional-precision-restoration.md) to say what could perform each function, under what conditions, for which larger effect and on what grounds.
3. **Construct the functional organization needed by the decision.** Explain how the contributions cooperate under the relevant operating, degraded, maintenance or recovery conditions. Use §4.1.1 when the connection needs further explanation. Identify effects that would differ if the parts interacted differently, even with the same individual ratings. Compare organizations when this relation is open. When it is fixed, hold it constant while developing the bearers or interfaces still open to design.
4. **What could carry each function?** Try changing the physical principle, the distribution of functions or where the parts connect. For a fixed allocation, examine how the parts would work together. In either case, what would it take to obtain and operate each part? Distinguish what already exists, what you can buy, what has to be built or provided as a service and what remains conjectural. A shared system may perform a function and limit it at the same time. Check load, outages and changeover together with the other uses of that system (§4.1.1).
5. **Which parts perform which functions?** For an assignment, consult the applicable design. For an installation or a particular use, identify the parts actually involved to the extent the conclusion needs. For a proposal, show which parts would contribute each function, including joint and shared contributions. If an allocation is meant to refine a parent design, check that a feasible design remains and that every admitted design meets the relevant parent commitments in the same conditions. Otherwise revise the allocation or limit the claim to the service preserved. For [strict refinement](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness) show which previously possible answer to the same question has become impossible. Excluding a design can leave every service behaviour possible. Two allocations can each exclude a design the other admits. Keep them as alternatives.
   Check the allocation again wherever a change in mode, use, configuration, location or date could shift a contribution to another system. A role, ownership, co-location or a match on a diagram can suggest an allocation. What establishes it?
6. **Can the parts interact where they will be installed?** State what must cross each boundary, between which parts, in what form and quantity, and when. Match units, timing and protocol states through errors and recovery as well as normal use. Compare the interface specification with the actual connection or the means of making it. Check fit, access, environment, supply and capacity through assembly, operation and maintenance.
7. **What else can that connection do?** Check the connection under the loads, faults and external changes the design must withstand. Which wrong connections, reversals, outdated settings or missing resources could matter? Use evidence covering those conditions. If a trial is needed, arrange a controlled way to check whether the harmful connection is possible without causing the damage (step 10). What harmful interaction could an operator or an automatic system still cause? Try preventing it at the connection, detecting it in time or containing its effects. Check that the remedy still admits the intended interactions. For a wider claim, find the property responsible and check it across the permitted combinations (§5.1).
8. **Can the system be made and assembled?** Trace each dependency to what it supplies and how. A missing catalogue item, an unknown physical principle and a missing production capability call for different work. When the means of building or testing must themselves be engineered, apply [SYSE.3](33-syse-3---plan-the-next-system-realization-action.md#syse344---how-far-back-should-we-trace-the-means-of-production).
9. **How would that affect the choice?** Compare gains, losses and unknowns for the systems affected, including what it will take to make, maintain and change each arrangement. For each characteristic name the system, conditions, scale and basis of comparison. Use specialist methods for the physical effects and risks at issue.
10. **What would settle the remaining question?** Keep required inspections and trials. Use evidence that covers the relevant conditions. For further investigations use [C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md) to compare what you could learn with the full cost and [C.11](../../../sections/09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md) or specialist experimental design to choose the comparison. For each analysis or trial you rely on, establish who did what, by which method, in which configuration and conditions, what they observed and how far it applies. What could still fail in the whole?
11. **What can be decided?** Give the finding about the arrangement. Which proposals could you retain, combine, revise or rule out, and why? Identify any loss of a protected property and any unresolved dependency. Take the remaining alternatives to [SYSE.6](27-syse-6---decide-and-reopen-the-engineering-architecture.md) for the architecture decision.
    If no admissible part can make an essential contribution, reconsider how the system is to work, develop a new part or the means of making it, investigate a specific uncertainty or stop the proposal. Which new commitments must wait? Which existing ones need action?

Revisit these questions in the order that helps answer the current decision. Functional reasoning,
construction search, realization, integration, and testing can overlap and recur. A claim's reliance on another
result does not require all work producing that result to finish before work on the dependent question starts.

##### SYSE.5:4.1.1 - Construct the Joint Functioning

Begin with the condition of the receiving system that the arrangement must change or maintain. For an actual episode, match observations at the recipient to that use and time. For a continuing condition, check whether a breach could fit between readings, allowing for measurement error (§7 of SYSE.Reference). Trace the effect back to the interaction in question. Establish that at least one operating path fits the record. If several fit, what follows on all of them? An observed service can be reported even when the active bearer is uncertain. For attribution to a particular part, establish what it supplied or maintained under the conditions then in force. A direct trace may identify it, or the observed configuration and outcome may exclude every alternative. For a proposed design, trace how each candidate arrangement would work. For qualification, a failure under the prescribed operating rule can refute its guarantee. If the project may choose a recovery strategy, look for an initial action with a feasible continuation in every mode still possible to the operator. Allow different responses only once the operator can distinguish the modes that require them. A common constraint may exclude every strategy. Failure of one choice alone leaves others open.

**What can take over?** Compare what reaches the recipient in each configuration over time and across operating modes. A standby may carry no flow in normal operation. Can it take over in time with what remains during an outage? Look for common causes of failure. Two routes may depend on the same converter, store or authorization. Even separate supplies can fail together through a design error, a maintenance procedure or a common exposure. For each cause in scope, trace all the effects it could have together. What would still be supplied, perhaps late or in error? Would the standby even start? Trace the service still possible, including how long stored output would last. Would separation, shielding or a different operating principle break that particular dependence? Test the revised arrangement under the same disturbance.

**Work back from the effect.** What has to reach or act on the receiving System, where and by when? Identify the inputs and initial states available to the proposed arrangement. What transformation, transfer, decision or continuing interaction could supply what is missing? If no producer comes to mind, look for another operation that has this effect, even as a by-product. What would have to reach the point of use, and how would diverting it affect the work that now uses or disposes of it? If no available source fits, work back through the governing relation. Hold the required effect fixed and vary the inputs and couplings it allows. Follow each intermediate result back to a possible producer or an available source. Identify the authority for decisions on which the proposal depends.

**Find where the design is still open.** Take a contribution that appears necessary and ask what would happen if it were unavailable when the recipient needed the effect. What would fail, and what in the proposed arrangement makes the effect depend on that contribution? Try supplying it elsewhere, supplying it earlier and preserving the result, or changing the interaction that made it necessary. Check whether any alternative can still produce the effect. If the parties have agreed to use a particular means, identify who can approve a change before relying on the alternative.

**Connect the flows.** Try substituting a second item with the same reported properties. Check whether the receiving operation would still work and whether the terms allow substitution. Trace what it needs from the actual item and what a signal or permission alone can supply. Locate the points where contributions must coexist, synchronize, wait or feed back. If production precedes use, what preserves the material, energy, information or state in between?

At a junction, how could the proposed parts combine the inputs to produce the needed output? At a fork, what can reach each branch in full and what has to be divided? For demands that can coincide, work out the quantities needed on each branch and at the inlet. Account for losses and changes in storage. Find a device or interaction that can actually produce the split. As demand changes on one branch, what reaches the others? Repeat the check in each relevant operating mode.

**Reason forward through one complete use.** Starting from the available inputs and states, explain what
each cooperating contribution changes, what becomes available next, and why the receiving System would obtain
the required effect. Use relevant domain relations: energy and material balances, a valid data transformation,
or an operating rule, for example. Include simultaneous contributions where the effect depends on them.
Check that the account has no required input without a source, unavailable initial state, incompatible
handover, or unexplained jump from individual contributions to the whole effect. State assumptions that still
need support. A coherent conditional explanation is a candidate for investigation, not observed functioning.

**Which steps must the design provide?** If you can specify the initial quantities and states, target conditions and allowed transformations with their units and constraints, a numerical planner can search for a sequence. To construct one in a finite deterministic model, begin with the available state. Try each allowed operation whose conditions hold. Update the quantities, time and outstanding obligations. For overlapping work include starts and completions with the resources still occupied. To find one sequence, keep each reachable state and one way of reaching it. If two paths leave exactly the same possibilities and duties for the rest of the job, either can supply that continuation. Continue from each new state until a path meets the target or you have checked every next step from every state reached. Every feasible finite path starts at the initial state and each permitted next step is covered in turn. For this argument the states and possible steps must be enumerable in full, their tests decidable and all constraints, including those between events, accounted for. At each step, are its inputs still available in the quantities it needs? Recompute the balances after removing a step or changing the order. If the revised sequence works without the step, that step is dispensable for this purpose. If it fails, look for a different sequence. To establish necessity, show what no permitted sequence without that step could supply in time. Which operations could run together? Check each limit while it applies and each target when it must be reached.

A solution establishes feasibility in that model. Check the relations it leaves out before committing to a design (§11). If the search stops without an answer, keep alternatives supported on other grounds. Failure to find a sequence does not establish physical impossibility.

**Compare what each arrangement depends on.** If the same interaction remains, change which System performs it and trace what must now cross a boundary. If the interaction changes, work through the new sequence or cooperation before assigning its functions to Systems. Check the inputs, resources and decisions available in each operating mode. State what works unchanged and where further evidence or a different interface is needed. If different teams will choose the parts, try to find a combination that works. Which properties of the parts make the interaction possible? Could the teams choose a combination that breaks it, even if each substitution works with the original parts? Use `SYSE.6:4.1` to decide which choices the teams can make independently. If no credible means of providing an intermediate result is known, use specialist development or the alternatives in step 11.

Try changing the order, a quantity or a signal the current account leaves open. If the engineering conclusion changes, choose a representation that shows what it depends on.

| When the decision depends on... | Make this visible |
| --- | --- |
| Transfer, conversion, accumulation, or loss | A flow account with the quantities and conditions needed to relate inputs, intermediate states, and outputs. |
| Permitted behavior in different situations | States, triggering conditions, transitions, and what remains available in each state. |
| Several participants cooperating | Exchanges, ordering or concurrency, and the conditions under which participants can use one another's results. |
| Regulation or coordination through feedback | What is observed and actuated, how decisions affect the plant, and the assumptions between control functions. |

Use the simplest account that shows the relation. Combine views when one hides a dependency. In a generated function graph check the number and meaning of the inputs and outputs of each operation. Trace each required flow through to its use. If a connection is missing or has the wrong meaning, correct the proposed operation or connection and repeat the trace. What actual parts could make those exchanges? Check their joint behaviour against the same effect in use.

A split into control layers need not correspond to physical containment. Use [C.30.LCA](../../../sections/09-part-c---kernel-extension-specifications/72-c-30-lca---control-structure-view-adequacy.md) for the conditions of a layered control description. Use [C.32.LCA](../../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md) to develop and compare control architectures. Establish stability, response bounds and capacity by the relevant domain methods.

#### SYSE.5:4.2 - Record the Result

Use the positions relevant to the finding being returned. A sufficient account of an allocation or an outcome can be brief. A claim about qualification or replacement also covers the conditions on which that conclusion depends.

| Result position | Content for that use |
| --- | --- |
| bounded use | Project System or intended referent, question about existing functioning, qualification or design, outside effect or observed failure, use situations, configuration, operating envelope, horizon, and protected characteristics. |
| functional organization | For an explanation or qualification, give the interaction or constraint that establishes the conclusion about the whole under the relevant conditions. An observed outcome can be established while its path remains open. For a question confined to the assigned organization, identify the applicable allocation. For design, describe the organizations needed for the choice and why they cover it. |
| bearers and interfaces | The actual Systems or proposed bearers, obtaining or proposed constructive and placement structures, interface specifications and physical realizations or gaps, separate existence, procurement, provider-Work, and realization claims, and materially distinguishing principles. |
| allocation of functions | Identify the function–bearer associations needed for the use, configuration, place, mode and time in question. For a proposal, state its feasibility conditions. For an account of an execution, state what the evidence establishes about the operating relations at the precision required. |
| feasibility and conflict | Capability needs, loads, margins, resources, placement, realization and integration dependencies, wrong-use cases, conflicting characteristics, supported and unsupported claims, and the first unsupported dependency if one blocks the intended commitment. |
| evidence boundary | Models, sources, analyses or trials relied on; for performed analysis or trial work, its performer, Method, configuration, conditions, observations, uncertainty, and the claims those observations do and do not support. Retain source editions where the claims depend on them. |
| decision use and local stop | The receiving work and the finding it needs. For a decision among arrangements, give the alternatives retained, revised, combined or rejected, with their grounds, significant losses and any unsupported commitment. |

The account can use several linked representations. Each representation names the functional organization,
constructive organization, or engineered System it describes, and the account states the correspondence among
those subjects.

#### SYSE.5:4.3 - What Changes in Practice

Engineers can read what an allocation requires, explain an episode at the precision the evidence supports and qualify a fixed arrangement. A negative finding can identify the condition the arrangement would violate. When the allocation is open to change, compare arrangements by the outside effects they could deliver in use. An interface specification and evidence of compatibility help decide which change is feasible and which dependency needs more work.

### SYSE.5:5 - Worked Case: Heat-Pump Plant Control and Protection

This example shows how to derive contributions from a use and develop alternatives by changing who or what supplies them and when. Earlier concept work identified two promising ways of serving the building, with and without a heat store. The building owner wants a heat-pump plant to respond to electricity prices and grid requests while keeping occupied rooms comfortable. For the next three heating seasons the owner specifies local compressor protection and continued heat regulation in plant configuration `HP-2` even if supervisory communication fails. At the stated cold load an extended shutdown would leave rooms outside the agreed range. A supervisor could use plant and tariff information to coordinate units. When would that help, and which decisions could it take? Which have to remain possible at each unit?

Work back from the two situations that constrain this choice. During a loss of communication, the rooms still need heat and the compressors still need protection. For a grid request, the plant has to determine whether it can change electricity use while continuing both services. These uses give the team four groups of contributions to allocate.

- modulate heat production against building demand under temperature, occupancy, tariff, and plant conditions;
- keep compressor pressure, temperature, cycling, and flow within protected limits;
- accept, validate, and act on external price or flexibility signals within declared timing and authority;
- maintain local safe operation and recover after communication loss. Establish separately whether the owner also requires recovery from sensor and controller failures.

First try concentrating the decisions in the supervisor. Then consider losing the connection. What could the units still decide locally? Finally, ask whether the heat needed during a peak has to be produced during that peak. Each question suggests a different allocation.

1. A central building controller carries demand estimation, optimization, dispatch, and most protection logic;
   unit controllers provide actuation and an emergency stop.
2. Local unit controllers carry protection and normal regulation; a supervisor sends bounded set-points and
   coordinates units, while loss of the supervisor leaves a declared local operating envelope.
3. Thermal storage and a tariff scheduler carry most time-shifting; local controllers retain protection and
   regulation, so grid response is split across storage, scheduler, drives, sensors, and plant state estimation.

To construct proposal 2, the team works back from room comfort. In this case the rooms receive heat through
water-fed emitters. Maintaining the selected room condition therefore requires heat delivery that can meet the
building's changing loss, a circulating water path, and suitable water conditions at the emitters. The heat
pump must transfer energy from its source, with electrical input, to that water circuit. This identifies a
cooperating thermal path before deciding which controller should carry each decision.

Suppose the two rooms lose 6 and 4 kW respectively. To hold both temperatures steady with no other heat exchange, the emitters must supply those amounts to the respective rooms. The total alone would not distinguish 6 and 4 kW from 8 and 2 kW. Increasing the total supply could overheat the first room further. Check how the valves and pipework distribute the flow and measure the heat delivered to each room as the other valve moves.

The team then connects regulation to that path. Room and water observations support an estimate of demand;
unit-state observations delimit the operating capability. A valid price or flexibility request can change
the supervisor's requested operating point within those limits. The local controller accepts a compatible
request and regulates the unit using local observations. Local protection can restrict or stop actuation
when a protected condition would be violated. Heat delivery requires the thermal source, electrical supply,
circulation, emitters, and admissible actuation to work together; issuing a set-point alone cannot produce
the outside effect.

In normal operation, a change in room demand can alter the requested and locally accepted operating point,
which changes heat transfer and subsequent room observations. Price information influences that choice but
does not replace the heat demand or the protection condition. During communication loss, the proposed local
mode continues regulation only from information and authority available locally; an unavailable remote
request cannot remain a required input. If local conditions permit protection but insufficient heat delivery,
the equipment remains protected while the comfort condition can fail.
Make that loss of comfort visible in the architecture decision.

Now change the relation between heat production and room delivery. Proposal 3 inserts thermal storage:
the plant can charge it when permitted, while the distribution circuit can draw stored energy later.
The scheduler consequently needs an estimate of usable stored energy and the permitted charge and discharge
conditions, as well as demand and external signals. Local protection and the heat-delivery path remain
necessary. What changes is the timing dependency: current delivery can depend on an earlier charge rather
than simultaneous compressor operation. Storage, sensors, valves, and circulation must realize that changed
relation.

For proposal 3, suppose the store can hold and deliver enough usable heat for one requested interval. How much heat would it contain when the request arrived? The answer depends on the earlier load and opportunities to charge. Ask for a thermal and hydraulic analysis covering demand, usable temperatures, delivery rate and losses, together with evidence about cycling. If the store cannot cover the interval, consider a shorter interval where the use permits it, change the storage or operating proposal, or retain proposal 2. Both proposals still depend on local protection and heat delivery. Their physical margins and control behaviour remain to be qualified.

The functional contribution claims and candidate bearers are not one-to-one. Protection is distributed across
software, local electronics, sensors, drive limits, valves, and physical pressure relief. Grid response depends
on the supervisor or scheduler, communication bearer, unit capability and operating permission. In proposal 3 the response also depends on how much usable heat is in storage.
Every bearer entry identifies an actual System or intended referent and its proposed allocation. A model-box
label such as *protection* or *optimization* is only a cue for recovering those claims.

The interface account separates signal semantics, units, timestamps, command validity, latency, state quality,
fallback behavior, configuration identity, and physical connections. The team separately tests rejection of stale
commands, agreement of sensor units, local fallback behavior, and the integrated plant contribution. Simulation
Work challenges thermal and tariff behavior; Hardware-in-the-Loop Work
challenges timing and fallback; a bounded plant trial challenges actual integration. Each produces observations
with different claim limits.

An AI coding agent proposes a fourth split. Its graph feeds the supervisor’s request straight into the drive. The engineers restore the local controller’s comparison with the protection limits. Now disconnect the supervisor. Where does the local demand signal come from? They must find an available measurement and test regulation on that signal before relying on the new design.

Proposal 1 leaves the isolated units able to stop but unable to regulate heat delivery. The owner's continuity condition therefore excludes it. If the owner accepted shutdown during communication loss, the engineers would still have to establish whether the local stop provided the specified protection. Keep proposals 2 and 3 for the architecture comparison in `SYSE.6`. Carry forward their different allocations, the possible loss of comfort, the open questions about charging and cycling and the circumstances in which to reconsider each proposal.

Return to the design question. Proposal 2 changes where regulation takes place. Proposal 3 also changes when heat is produced. Tracing each alternative back to the same effect in use distinguishes a function the building still needs from a dependency introduced by one way of supplying it.

#### SYSE.5:5.1 - Small Wrong-Use Check

A second example tests whether changing an interface could prevent a damaging mistake. A service machine takes lubricant and cleaning solvent in separate cartridges. Swapping them damages seals. A label can tell the operator which port to use. If the design is to prevent a swap even when the operator chooses the wrong port, compare which cartridges can physically connect. The engineer proposes distinct keyed couplings compatible with the fluids, pressure, assembly and service conditions.

Try each intended connection and each damaging swap under the stated service conditions. If an intended connection fails or a damaging swap remains possible, reconsider the allocation and interface. The trial covers the tested configurations. To extend the finding to all production units, establish whether the specified key geometry and tolerances both permit the intended connection and prevent the swap under the relevant loads and whether production units meet those specifications.

### SYSE.5:6 - Biases to Watch

Three recurring biases matter here. **Incumbent-form bias** lets a function tree, current parts, or a supplier catalogue determine the candidate architecture. Start from the outside effect. Compare materially different arrangements when the design choice is open. A fixed or historical arrangement can be examined on its own terms. **Conformance-label bias** lets an interface name, standard, or certificate replace project evidence;
state the interface claim and test it under the relevant conditions. **Fluent-generator bias** makes a plausible function graph look feasible
even when the proposed bearers cannot deliver its effects. Recover the claims, candidate Systems and any unsupported dependencies.


### SYSE.5:7 - Conformance Checklist

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE5-1` | identifies the actual or intended System and what is to be established about it (§0). Specify the use, configuration, operating envelope, horizon and required effect or failure where they affect the finding. For a system that makes or tests another, trace its required contribution to the use of its products. |
| `CC-SYSE5-2` | restores function-like claims through their predicates, possible bearers, conditions, and receiving effects rather than relying on functional labels. |
| `CC-SYSE5-3` | establishes the requested conclusion about the arrangement. For capability under a fixed arrangement, it explains how the parts deliver the effect in the specified modes or establishes a violation of the required condition. If the question is whether some permitted recovery strategy can preserve that condition, show how to choose it with the information then available or cover every permitted choice in ruling it out. Identify what keeps the answer open if neither result is established. For an occurrence, it supports the outcome and the attribution actually claimed. For a question confined to an allocation, the identification of what was assigned can suffice. For an open design choice, shows how to obtain materially different arrangements from the needed effect and compares the dependencies that could change the choice. |
| `CC-SYSE5-4` | keeps functional organization, constructive organization, placement, Work, Method, descriptions, and evidence distinct. |
| `CC-SYSE5-5` | identifies the function–bearer relations on which the conclusion depends. An assignment has grounds in the arrangement that designated the bearer. An actual installation or episode has grounds for the physical or operating relations claimed. For a proposed allocation, state the intended relation. Include use, mode, configuration, place and time where they change the answer. |
| `CC-SYSE5-6` | separates interface specifications, physical realizations, connections, interactions, and compatibility evidence. |
| `CC-SYSE5-7` | when the conclusion depends on load, failure, integration or a possible misuse, examines those conditions using available evidence, states its supported and unexamined boundaries, and selects discretionary further Work only when its attainable contribution warrants the whole burden. |
| `CC-SYSE5-8` | grounds claims about the system that actually operated. For claims about procurement or realization, identifies the relevant conditions, provider work and any unsupported commitment. |
| `CC-SYSE5-9` | identifies each relevant dependency and how it bears on the existing arrangement, its qualification or the proposed design. |
| `CC-SYSE5-10` | makes the finding and any material conflicts usable by the receiving work, including an architecture decision when one is due. Selection and realization have their own work and evidence. |

### SYSE.5:8 - Common Failures and Repairs


| Failure | Symptom | Repair |
| --- | --- | --- |
| Incumbent-parts decomposition | The current bill of materials becomes the functional organization. | Identify the outside effect and the interactions or constraints that explain the result. For a fixed allocation, determine whether the arrangement provides the intended effect under the stated conditions. Develop alternative allocations when the decision leaves them open. |
| Functional element as purchase item | A box named *sensor*, *protection*, or *storage* is treated as a procurement specification or purchase item. | Recover the function-like claim, candidate actual or intended bearer, interfaces, placement, capability need, and assembly relation. |
| One-to-one allocation | Every contribution is forced into one component and every component into one contribution. | Permit many-to-many and mode-dependent proposals; inspect joint and shared functioning. |
| Diagram overlap as relation | Matching labels or co-located symbols establish identity, allocation, or functioning. | Trace the matching symbols to the allocation in force, then to the installed parts and exchanges for the episode in question (§4.1, step 5). Stop at the assignment if that is all you need. |
| Interface label as proof | *Standard*, *open*, or a connector name establishes compatibility or substitution. | State interface conditions and test conformance, integration, intended interaction, and consequential wrong use separately. |
| Available product as only candidate | Catalogue availability is treated as the boundary of possible construction. | Keep physical candidate generation separate from the choice of obtaining arrangement; use `SYSE.24` when that obtaining choice becomes current. |
| Unavailable product as no construction | An unsuccessful search erases candidate bearer descriptions already examined. | Retain the candidates and failure reasons; distinguish market absence, physical infeasibility, and missing project capability. |
| Fewer bearers as automatic improvement | Consolidation or a universal platform is assumed superior. | State transferred contributions, affected characteristics, scale window, losses, and evidence burden; keep it as one candidate. |
| AI graph as design truth | A generated function graph is accepted because it is connected or plausible. | Trace the proposed flows and check the bearers and interfaces against the required effect (§4.1.1). Assess the generator’s performance on relevant work if you intend to rely on that performance. |
| Trial as universal proof | One simulation or bench result establishes full functioning and architecture adequacy. | State the Agent, Method, conditions, configuration, observations, claim limits, and the later claim-assessment Work that can use them. |
| Architecture decision hidden in generation | The preferred candidate is silently selected during modeling. | Preserve the decision-usable candidate account, including explicit losses and unresolved claims, as an input to architecture-decision Work governed by `SYSE.6`. |
| Whole-project stop | One missing bearer blocks every Work stream. | Defer only new promises that depend on that bearer. Address any existing undertaking at risk. Try another bearer, revise the function, change realization capability, explore or stop the bounded proposal. |

### SYSE.5:9 - Consequences

Engineers gain alternatives that can survive contact with physical realization, integration, procurement, and
operation. Functional freedom remains tied to stated bearer claims and use conditions. Supplier
claims and AI-generated candidates become inspectable inputs. Wrong-use cases, interface gaps, unallocated
contributions, and unsupported realization dependencies appear early enough to change the architecture choice.

The cost is maintaining correspondence among several selected structures and qualifying claims by use,
configuration, and evidence. Candidate diversity also costs modelling and specialist work. Stop when the alternatives suffice for the decision,
or identify the first unsupported dependency that prevents a commitment.

### SYSE.5:10 - Rationale

FPF explains functions, structures, modules, interfaces, candidate synthesis, and architecture choices.
Apply these to engineering by keeping the required outside effect and use visible while engineers iteratively
develop functional organizations, actual or intended bearer arrangements,
many-to-many allocations, physically meaningful interfaces, realization dependencies, wrong-use challenges,
and bounded evidence use for one engineered-System decision. Procurement, realization, assurance, and continuing
engineering Work need those constructive and integration details.

### SYSE.5:11 - SoTA and Source Use

**Working question.** How can an engineer construct and vary the joint functioning that could produce a
required outside effect, while keeping bearer, interface, and realization choices usable for the next
architecture decision?

The selected answer is the synthesis in §4.1: construct a cooperating arrangement from relevant inputs and
states, reason through its effect, and vary its relations together with possible bearers. Preserve unknowns
where the decision can proceed conditionally; obtain a missing physical or operational result from an existing source
or a contributor who can produce it. §4.1.1 supplies that connection and §5 works it through a changed timing dependency.

A serious alternative is the enhanced sequence diagram of [Yildirim and Campean (2020),
§§3–4.3](https://doi.org/10.1007/s00163-020-00343-8). It connects functional flows with possible design
elements and supports changes to an existing arrangement. **Adapt** its treatment of transformation,
transmission, joining and branching (§3.4, Fig. 5) in §4.1.1. Use the full diagram when a systematic flow representation is
needed. SYSE.5 makes representation conditional and carries the construction into alternative allocations,
obtaining arrangements, evidence limits, and local return. Compared with developing one ESD arrangement,
that adds comparison and realization work. The gain is that the next decision can distinguish
different ways of obtaining the effect and any dependency that still needs support. The heat-pump case supports
this conditional reasoning; it establishes neither measured effort savings nor general superiority.

[Rosenthal, Heesch and Niggemann (2026), §§3–5](https://doi.org/10.1017/pds.2026.10437) give the numerical method in §4.1.1. Their two solutions include unnecessary operations and show one ordering of steps, some of which could run in parallel. Hence the check on what the design actually needs. Use the planner when the constraints can guide a consequential choice and justify the cost of building the model. With less information we can still trace conditional alternatives back from the effect.

Their formulation is linear. It omits nonlinear couplings such as flow losses in pumps and fans. To use a linear approximation, justify its error over the operating range and check whether that error could reverse the decision. If so, use a suitable model or test, or leave that conclusion open.

These studies supply different parts of the argument. Here we use them together to find ways of producing an effect and to decide what it would take to realize them.

| Source line and role | Use here | Epistemic boundary |
| --- | --- | --- |
| [Eisenbart, Gericke, and Blessing 2017, §4.7](https://doi.org/10.1007/s00163-016-0242-3): evidence against a single function-model purpose | **Adopt** the distinction among modeling purposes and connected function/solution reasoning; §4.1.1 chooses representation for the consequential relation. | The ten-company exploration reports heterogeneous practice and collaboration gains; it does not establish controlled general effectiveness or one best notation. |
| [She, Belanger, and Bartels 2024, Abstract and §5](https://doi.org/10.1007/s00163-024-00434-w): bounded decomposition and metric alternative | **Adapt** exploratory decomposition as a way to generate candidates; **reject** a decomposition metric as sufficient grounds for selecting a bearer organization in steps 3 and 9. | The preliminary metrics, simple examples and subjective benchmark leave semantic coverage and its cost material. Decomposition quality alone does not decide the engineering consequences. |
| [Monetti, Lundström, and Maffei 2025](https://doi.org/10.1080/21693277.2025.2566066) and [Grønvald et al. 2026, §§4–5](https://link.springer.com/article/10.1007/s11740-025-01412-4): assembly consequences and evidence of data limits | **Adapt** early assembly consideration and **adopt** explicit economic/data limits in steps 8–9. | The bounded assembly and company evidence does not establish general modularity benefit, cost reduction, substitutability, or Method dominance. |
| [Haddad and Seibel 2025, §§3.3–4.2 and §5](https://doi.org/10.1017/pds.2025.10205) | Use the checks on node inputs and connections to refine a generated function structure (§4.1.1). | In the automated graph evaluation of 50 products, GPT-4o + MCTS-FD produced 42% of outputs without errors detected by the study's semantic/structural checks and 72% without disconnected components. The graduate-student comparison was a separate qualitative study. Non-functional requirements, domain interdependencies, physical effects, and principal solutions remained outside the demonstrated result. These graph metrics support the bounded generation use; project correctness, bearer feasibility, and architecture selection require project evidence. |
| [Jones (2025), *Common Cause Failures Dominate and Defeat Redundancy*](https://ntrs.nasa.gov/citations/20240013164) | In §4.1.1 trace a common cause across redundant paths. Compare separation and diversity by the failure they could prevent. | Different manufacturers can implement the same faulty design. Assess independence for the causes and conditions at issue before multiplying failure probabilities. |
| Current FPF `A.6.F`, `A.6.M`, `A.22`, `C.30`–`C.32`, representation, comparison, evidence, and assurance patterns: governing distinctions and general synthesis | **Adopt** the distinctions and **adapt** the candidate palette to the engineering use in §4.1 and §12. | These contributions constrain claims, structures, interfaces and candidate use. The engineering construction and its subject-specific adequacy still need the explanation and domain grounds required here. |

For the AI-generation branch, **adapt** generated graphs as proposals to examine; **reject** using graph
connectivity or a study score as bearer-feasibility evidence. This is the boundary applied to the fourth
proposal in §5.

Reopen the selected construction when a credible rival produces equally usable alternatives and local returns
at lower total effort, when an actual use exposes a missing cooperation relation, or when a changed problem
makes the quantitative branch newly useful or inadmissible. Reopen only the dependent allocation, interface
test, AI-use boundary, or assembly/economic claim when its source or use conditions change.

### SYSE.5:12 - Relations

- Practitioners can use linked use/System candidates and unresolved mismatches from `SYSE.2` when its result fits the present subject,
  configuration, horizon and evidence needs. Establish that fit from the available grounds.
  Keep any unresolved condition with the proposal it affects.
- Use `A.6.F` to restore each function-like claim and possible bearer. `A.6.M` governs module and interface
  claims; `A.22` and `C.30` govern selected structures and architecture relations. Applying those patterns alone
  does not produce the Systems Engineering allocation account defined here.
- Use `C.32` for general multi-structure architecture-candidate synthesis: vary selected structures and retain
  their gains, losses, and next use. SYSE.5:4.1.1 develops the engineering connection from required effect to
  cooperating contributions and possible bearers; the remaining move supplies physical interfaces, realization,
  integration, wrong-use challenge, and decision use. Reuse a C.32 palette when its subject and content fit this
  question. For a relied-on layered-control view, `C.30.LCA` supplies its interlayer conditions; it does not
  prescribe a universal number of layers or replace specialist controller design.
- The allocation-alternative account is an input to architecture-decision Work governed by `SYSE.6`. That Work
  may produce a chosen architecture and conditions for revisiting it. Candidate generation in `SYSE.5` does not
  select the architecture.
- When an unsupported realization or build-the-builder dependency, evidence claim, description-correspondence
  problem, or assurance question is current, apply `SYSE.3`, `SYSE.10`, `SYSE.7`, or `SYSE.4` respectively to
  its own subjects and sources. The same work may supply several answers if each meets the conditions of its receiving question. Distinguish the descriptions from the candidate Systems, allocations,
  interfaces, and the selected architecture.
- Practitioners can reuse a compatible `SYSE.5` result in `MDPE.3` when an engineered instrument,
  robot, hybrid body, venue, or software System is an architecture subject in the performing whole. Recheck
  the reused result against the MDPE subjects, authority, conditions, evidence, and current music-and-dance
  sources.
- Agents performing downstream application Work—for example procurement, manufacturing, configuration,
  maintenance, operations, software, electrical, mechanical, safety, or human-factors Work—use the result through
  their own Methods, authority, conditions, and evidence.

### SYSE.5:End
