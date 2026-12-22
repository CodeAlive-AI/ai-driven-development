## SYSE.5 - Develop an Engineered System's Functional Organization and Bearer Alternatives

> **Status:** Stable

### SYSE.5:0 - Use This When

Use this pattern when engineers can name a desired outside effect, use situation, or observed functioning
failure, but have treated one familiar bearer cue—for example, a component, product, service, software
partition, or supplier offering—as the only candidate. Use it also when a functional diagram exists but no one
can show which actual Systems or intended System referents could bear the contributions named by its claims under
decision-relevant conditions—for example, operating, interface, placement, integration, or assurance conditions.

The first result answers the question about the arrangement. It may establish what was assigned, how a whole can provide a service, what occurred in use, or why a specified arrangement cannot deliver the agreed effect under the stated conditions. For an open design choice, develop the materially different organizations or allocations that could change the decision. Identify relevant interfaces, conflicts, evidence limits and any dependency that blocks it.

**First move.** Which condition of the receiving system matters, and what must the engineer establish about it? An approved allocation can answer what a part was assigned to do. For an episode, trace the operation or failure as far as the evidence and the question require. For a question about capability, establish how the parts can achieve or maintain the condition together in the specified modes. For an open design choice, trace what the recipient needs back to the Systems that could supply it. Where would a change in the way they work together make a difference? Use `A.6.F` directly if only the function claim is in question.

Use this pattern when someone needs to explain an existing allocation of functions, establish whether a required allocation can work, or choose one. For one function-like
claim, use `A.6.F`; for one module or interface claim, use `A.6.M`; for transdisciplinary candidate synthesis
across several structures, use `C.32`; and for choosing an architecture from developed alternatives, use
`SYSE.6`. When a subject-specific Method—for example, one for physics, software semantics, clinical action,
electrical protection, or structural integrity—determines the answer, use the relevant application DPF with this
allocation account.

For software allocations, `SYSE.6:4.4` explains how layers, pipelines, plugins and service arrangements
change the candidate mechanisms and consequences to compare. Use that repertoire while developing
alternatives; the style name supplies no allocation or performance result.

#### SYSE.5:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| required outside effect | A claim about a change or preserved condition needed in a named receiving System under stated use and operating conditions. Actual occurrence of that effect needs separate evidence. |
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

An engineered System participates in a use situation through interactions under stated conditions. A desired outside effect can often
be produced by several functional organizations, and one functional contribution can often be borne by several
Systems together. Conversely, one System can bear several contributions in one configuration and different
contributions in another. Distribution can change, for example, across operating modes, failure states, product
variants, sites, and time.

The engineer therefore needs more than functional decomposition and more than a component search. The working
result links functional and constructive candidates to their outside use, proposed allocations, interface
realizations, placement, integration dependencies, and evidence. These selected structures answer different
questions. State how they correspond wherever the decision
depends on them.

### SYSE.5:2 - Problem

Starting from the incumbent construction makes familiar parts look necessary. Starting from a functional graph
alone makes abstract elements look like purchasable or assignable things. A supplier search can then be mistaken
for proof that the proposed functioning is feasible, while an unsuccessful search can be mistaken for proof
that no bearer is possible.

The result is an allocation that survives on paper but fails in use. For example, a bearer may lack power,
capacity, placement, access, timing, environmental tolerance, or realization support. Two nominally conforming
interfaces may fail to interoperate. Several Systems must cooperate but their joint contribution and failure
handling are absent. A standard connector admits a damaging wrong connection. A general-purpose supporting
System can reduce one development burden while increasing, for example, latency, energy use, certification Work,
or continuing-change burden. Procurement and Work are
then organized around functional labels before actual supply items, assembly relations, and evidence needs are
known.

To avoid endless decomposition and candidate generation, return the alternatives and conflicts needed for the named
decision. If feasibility depends on an unsupported claim, identify the missing support. Defer any new promise that relies on it. If an existing undertaking is at risk, alert the responsible parties and seek a remedy under its terms.

### SYSE.5:3 - Forces

The move must manage these recurring tensions:

- Reusing an incumbent construction saves effort, while it can hide a better physical principle or distribution.
- Functional abstraction protects solution freedom, while abstract labels can conceal, for example, physics,
  operating conditions, or what the bearers have to achieve together.
- A general-purpose bearer can absorb several contributions, while specialization can improve, for example,
  performance, safety, energy use, evidence production, or fault containment.
- Standard interfaces can reduce coordination cost, while compatibility, integration, substitutability, and
  correct-use claims need their own grounds.
- More alternatives preserve option value, while every alternative adds Work—for example, modeling, specialist
  analysis, comparison, or evidence production.
- Early quantitative estimates help eliminate infeasible candidates, while premature precision can hide
  unknown models, wrong subjects, or unsupported measurements.
- AI-assisted generation can widen a functional candidate set quickly, while bearer-feasibility and
  project-correctness claims need project evidence.
- Engineering Work must proceed under incomplete knowledge, while each commitment—for example, purchase,
  realization, integration or release—needs grounds appropriate to its consequences and conditions.
- Selected structures—for example, functional, constructive, placement, control, information, configuration,
  and evidence structures—constrain one another while each answers its own engineering question.

### SYSE.5:4 - Solution

Start with the effect the recipient needs. Work back to the contributions that could bring it about, identify Systems that could make those contributions and trace how they would work together. A contribution indispensable in one arrangement may disappear if another arrangement supplies the effect differently. Use §4.1.1 to find alternatives. If the allocation is fixed, examine the interfaces or feasibility issues that remain open. Use `C.32` for synthesis across structures and take the alternatives, conflicts, evidence and unresolved choices back to the engineering decision.

#### SYSE.5:4.1 - Perform the Move

Start with what the recipient needs to know about the specified system. For a question about the arrangement in force, recover it at the requested date. For a particular outcome, establish what the available evidence shows about the functioning or failure on that occasion. For qualification, determine whether the arrangement can deliver the service under the required conditions. For a design, develop alternatives for the choices still open. Apply the following operations wherever they affect that answer.

1. **Recover the engineering question.** Name the actual System or intended System referent whose functioning and bearer alternatives are under consideration, the requested explanation, qualification or design decision, the use situation, required outside effect or observed failure, configuration, operating envelope, horizon and protected characteristics. For a creator, state the products or classes of use that ground its required contribution; its own functions and construction remain the subject here. Use `SYSE.2` candidates and unresolved use–System mismatches when
   they are current and compatible; otherwise use a qualified direct source or record the missing result.
2. **Clarify the function-like claims that matter to the decision.** For each material contribution, use `A.6.F` to state the
   predicate, possible bearer, receiving whole or effect, conditions, and claim status. Begin from outside use,
   an observed internal failure, a candidate construction, or a feasibility result as the current question
   requires.
3. **Construct the functional organization needed by the decision.** Explain how the contributions cooperate under the relevant operating, degraded, maintenance or recovery conditions. Use §4.1.1 when the connection needs further explanation. Identify effects that would differ if the parts interacted differently, even with the same individual ratings. Compare organizations when this relation is open. When it is fixed, hold it constant while developing the bearers or interfaces still open to design.
4. **Develop the bearer arrangements the decision needs.** For a fixed allocation, assess how its bearers can work together under the required conditions. Develop and compare alternatives for choices that remain open. Start with actual or intended Systems that might
   carry the contributions. For each arrangement, state how each candidate System would be obtained and operated—
   for example, by using an available System, procuring or realizing one, relying on provider Work, or combining
   software and physical Systems. Include the shared resources and supporting Systems on which each route relies. One System can both perform a function and limit the routes that depend on it. Check a common capacity limit, outage or changeover delay where it could defeat the promised service. Vary decision-relevant structures—for example, physical principle,
   distribution, placement, redundancy, containment, control boundary, or interface grammar. State separately
   whether an actual System exists, whether it is procurable, what realization or provider Work is needed, and
   any candidate claim that lacks support.
5. **Relate functions to their bearers.** Recover the allocation that the question asks about. An approved design can settle what it specified. For an actual installation or episode, identify bearers to the precision the claim needs. For a proposal, identify which bearers would contribute each function. The relation may be one-to-one, shared among several bearers or reused across functions. If a proposed allocation fixes a choice in a parent model, compare the designs it permits under the same operating conditions. Check that at least one feasible design remains. For every design the allocation permits, test all the parent commitments relevant to the inquiry, including the required contribution under its operating conditions. If a newly permitted design violates one such commitment, narrow the comparison to the service it does preserve or revise the allocation. For a claim of strict refinement, identify the answers admitted by each model to the same question under the same interpretation. At least one answer must remain admissible under the proposed allocation. Every answer it admits must also be admitted by the parent, and the allocation must exclude at least one answer the parent admitted. An excluded design proves exclusion when the design itself answers the question. An allocation can exclude a design while leaving every previously admissible service behavior possible. Where two competing allocations each allow a design the other excludes, keep them as alternatives under the parent (B.5.MR).
   Permit several bearers for one contribution, several contributions for one bearer, and different
   allocations by mode, use, configuration, place, or effectivity. Treat weak cues—for example, co-location,
   matching names, diagram overlap, product kind, ownership, or system-role assignment—only as possible evidence
   for a separately stated claim.
6. **Develop interface and placement conditions.** For every material interaction, state the boundary and
   participants. Add the conditions that matter to the decision—for example, exchanged quantity or signal,
   units, geometry, protocol states, timing, capacity, environment, error handling, configuration, and
   effectivity. Identify the physical realization or missing realization separately from the interface
   specification. Add decision-relevant constraints—for example, placement, access, assembly, maintenance,
   supply, or resource constraints—when they change feasibility.
7. **Challenge intended and unintended interaction.** Test the proposed arrangement against relevant cases—for
   example, loads, failures, swaps, reversals, stale configuration, unavailable resources, human or machine
   misuse, and external change. For consequential wrong use, compare candidate changes—for example, to geometry,
   keying, protocol, control, detection, containment, or operation. A test can settle the tested interaction. To use it elsewhere, establish which interface property prevents the same error across the proposed configurations and whether any admitted combination defeats it.
8. **Check realization and integration dependencies.** Identify each dependency needed to make and join the
   bearers—for example, a System, Method, capability, resource, service, assembly Work, configuration episteme,
   or specialist result. Record each dependency with its own kind and relation to the proposal. Distinguish a missing catalogue
   item from a missing physical principle and from a missing project capability. When a recursive realization
   dependency is current, use `SYSE.3` to develop it; do not hide it in a module name.
9. **Establish the engineering consequences.** For a fixed arrangement, establish its capability when that is the question. To explain a particular outcome, trace the contribution or failure under the conditions then in force. When comparing proposals, state their predicted gains, losses, and unknowns for the
   current decision. Compare proposals for the engineering concerns that matter, such as performance, energy,
   safety, security, fault containment, latency, placement, service access, manufacture, assembly, integration,
   supply, cost, configuration, changeability, evidence burden, and affected-System consequences. Express each
   comparison through a characteristic with an explicit subject, conditions, Scale, and comparison frame.
   Use the specialist methods needed to establish the physical and risk claims on which the comparison relies.
10. **Examine a representative slice.** Use available evidence that supports the present claim under the needed
    representative conditions. Preserve required inspections and trials. Where discretionary challenge Work could change the decision, use `C.11.DUA` and the
    applicable `C.11` or specialist experimental-design Method to decide whether to obtain it, comparing its
    attainable contribution with the whole burden. For selected Work, choose the Method suited to the claim—for
    example, computation or simulation, prototype-building and testing, or a physical trial. For an analysis
    or trial whose result is relied on, identify the performed work, its performer and Method, configuration
    and conditions, observations, and claim limits. A model, simulation result, or trial observation remains
    an input to later claim assessment; its form alone does not establish feasibility of the whole proposal.
11. **State the decision use and local stop.** Give the finding about the specified arrangement, its functioning or its capability. When alternatives are at issue, record which remain usable, were revised, combined or rejected, the reasons, protected losses and dependencies that block the receiving commitment. When an architecture
    decision is current, use this account as an input to the Work governed by `SYSE.6`. When no admitted bearer
    can satisfy a sound contribution, choose explicitly among another bearer, a changed functional organization,
    new realization or supporting-System capability, bounded exploratory Work, or stopping the current proposal. Identify which new commitments must wait and which existing ones need attention.

Revisit these questions in the order that helps answer the current decision. Functional reasoning,
construction search, realization, integration, and testing can overlap and recur. A claim's reliance on another
result does not require all work producing that result to finish before work on the dependent question starts.

##### SYSE.5:4.1.1 - Construct the Joint Functioning

Begin with the condition of the receiving system that the arrangement must change or maintain. For an actual episode, connect the evidence of the outside result to the interaction in question. Establish that at least one operating path fits the record. If several fit, what follows on all of them? An observed service can be reported even when the active bearer is uncertain. For attribution to a particular part, establish what it supplied or maintained under the conditions then in force. A direct trace may identify it, or the observed configuration and outcome may exclude every alternative. For a proposed design, trace how each candidate arrangement would work. For qualification, a failure under the prescribed operating rule can refute its guarantee. If the project may choose a recovery strategy, look for an initial action with a feasible continuation in every mode still possible to the operator. Allow different responses only once the operator can distinguish the modes that require them. A common constraint may exclude every strategy. Failure of one choice alone leaves others open.

When judging a change, compare what can reach the recipient in each configuration over the relevant modes and time. A standby can preserve the ability to deliver during an outage even when it supplies none of the normal flow. Establish that it can take over in time with the resources still available in that outage. Two routes may share the conversion, storage or authorization on which both rely. If loss of that common support is within scope, follow what remains available, including any independent supply or stored output over the required interval.

**Work back from the effect.** What has to reach or act on the receiving System, where and by when? Identify the inputs and initial states available to the proposed arrangement. What transformation, transfer, decision or continuing interaction could supply what is missing? Follow each intermediate result back to a possible producer or an available source. Identify the authority for decisions on which the proposal depends.

**Find where the design is still open.** Take a contribution that appears necessary and ask what would happen if it were unavailable when the recipient needed the effect. What would fail, and what in the proposed arrangement makes the effect depend on that contribution? Try supplying it elsewhere, supplying it earlier and preserving the result, or changing the interaction that made it necessary. Check whether any alternative can still produce the effect. If the parties have agreed to use a particular means, identify who can approve a change before relying on the alternative.

**Make the cooperation possible.** Connect what one contribution produces to what another needs, retaining
the identity and relevant properties of what passes between them. Distinguish an exchange from a condition
for starting, continuing, or stopping an operation. State where contributions must coexist, synchronize, wait,
or feed back, and what changes with the operating mode. If two inputs must meet, explain the operation that
combines them and how candidate bearers could perform it. If production and use occur at different times,
identify what preserves the needed material, energy, information, or state between them.

**Reason forward through one complete use.** Starting from the available inputs and states, explain what
each cooperating contribution changes, what becomes available next, and why the receiving System would obtain
the required effect. Use relevant domain relations: energy and material balances, a valid data transformation,
or an operating rule, for example. Include simultaneous contributions where the effect depends on them.
Check that the account has no required input without a source, unavailable initial state, incompatible
handover, or unexplained jump from individual contributions to the whole effect. State assumptions that still
need support. A coherent conditional explanation is a candidate for investigation, not observed functioning.

If automated numerical planning can help, supply compatible initial states, goal conditions, and permitted
quantitative transformations with their units and constraints. Use the generated arrangement only within
that model's scope. If a search stops without settling the modeled existence question, retain any support from other sources.
An unsuccessful search alone does not rule out a physical arrangement. §11 compares this branch
with construction that begins from less complete information.

**Compare what each arrangement depends on.** If the same interaction remains, change which System performs it and trace what must now cross a boundary. If the interaction changes, work through the new sequence or cooperation before assigning its functions to Systems. Check the inputs, resources and decisions available in each operating mode. State what works unchanged and where further evidence or a different interface is needed. If different teams will choose the parts, try to find a combination that works. Which properties of the parts make the interaction possible? Could the teams choose a combination that breaks it, even if each substitution works with the original parts? Use `SYSE.6:4.1` to decide which choices the teams can make independently. If no credible means of providing an intermediate result is known, use specialist development or the alternatives in step 11.

Choose a representation that exposes the difficult relation:

| When the decision depends on... | Make this visible |
| --- | --- |
| Transfer, conversion, accumulation, or loss | A flow account with the quantities and conditions needed to relate inputs, intermediate states, and outputs. |
| Permitted behavior in different situations | States, triggering conditions, transitions, and what remains available in each state. |
| Several participants cooperating | Exchanges, ordering or concurrency, and the conditions under which participants can use one another's results. |
| Regulation or coordination through feedback | What is observed and actuated, how decisions affect the plant, and the assumptions between control functions. |

These are choices for the current question, not four required diagrams. A short explanation can suffice;
combine representations only when one hides a consequential relation. A control-layer split is also not a
physical containment hierarchy. When reliance depends on stability, response bounds, capacity, or another
specialist property, obtain the relevant domain construction and evidence; use `C.30.LCA` for the conditions
of a relied-on layered-control view. This pattern does not derive a controller or establish physical
adequacy from the organization alone.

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

An AI coding Agent proposes a fourth function graph and controller split. That Agent and the engineers perform
candidate-generation and criticism Work; the generated graph is a description candidate. It enters the
account only after its functional claims, candidate bearers, interface assumptions, and any unsupported physical
dependencies are recovered.

Proposal 1 leaves the isolated units able to stop but unable to regulate heat delivery. The owner's continuity condition therefore excludes it. If the owner accepted shutdown during communication loss, the engineers would still have to establish whether the local stop provided the specified protection. Keep proposals 2 and 3 for the architecture comparison in `SYSE.6`. Carry forward their different allocations, the possible loss of comfort, the open questions about charging and cycling and the circumstances in which to reconsider each proposal.

Return to the design question. Proposal 2 changes where regulation takes place. Proposal 3 also changes when heat is produced. Tracing each alternative back to the same effect in use distinguishes a function the building still needs from a dependency introduced by one way of supplying it.

#### SYSE.5:5.1 - Small Wrong-Use Check

A second example tests whether changing an interface could prevent a damaging mistake. A service machine takes lubricant and cleaning solvent in separate cartridges. Swapping them damages seals. A label helps the operator choose a port. If the design is to prevent a swap even when the operator chooses the wrong port, compare which cartridges can physically connect. The engineer proposes distinct keyed couplings compatible with the fluids, pressure, assembly and service conditions.

Try each intended connection and each damaging swap under the stated service conditions. If an intended connection fails or a damaging swap remains possible, reconsider the allocation and interface. The trial covers the tested configurations. To extend the finding to all production units, establish whether the specified key geometry and tolerances both permit the intended connection and prevent the swap under the relevant loads and whether production units meet those specifications.

### SYSE.5:6 - Biases to Watch

Three recurring biases matter here. **Incumbent-form bias** lets a function tree, current parts, or a supplier catalogue determine the candidate architecture. Start from the outside effect. Compare materially different arrangements when the design choice is open. A fixed or historical arrangement can be examined on its own terms. **Conformance-label bias** lets an interface name, standard, or certificate replace project evidence;
state the interface claim and test it under the relevant conditions. **Fluent-generator bias** makes a plausible function graph look feasible
even when the proposed bearers cannot deliver its effects. Recover the claims, candidate Systems and any unsupported dependencies.


### SYSE.5:7 - Conformance Checklist

| ID | A conforming use... |
| --- | --- |
| `CC-SYSE5-1` | names the actual System or intended System referent selected for engineering, decision, use, configuration, operating envelope, horizon and required effect or failure; for a creator, preserves the product-use grounds of its required contribution. |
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
| Diagram overlap as relation | Matching labels or co-located symbols establish identity, allocation, or functioning. | State the direct claim and supporting evidence; keep representation correspondence separate. |
| Interface label as proof | *Standard*, *open*, or a connector name establishes compatibility or substitution. | State interface conditions and test conformance, integration, intended interaction, and consequential wrong use separately. |
| Available product as only candidate | Catalogue availability is treated as the boundary of possible construction. | Keep physical candidate generation separate from the choice of obtaining arrangement; use `SYSE.24` when that obtaining choice becomes current. |
| Unavailable product as no construction | An unsuccessful search erases candidate bearer descriptions already examined. | Retain the candidates and failure reasons; distinguish market absence, physical infeasibility, and missing project capability. |
| Fewer bearers as automatic improvement | Consolidation or a universal platform is assumed superior. | State transferred contributions, affected characteristics, scale window, losses, and evidence burden; keep it as one candidate. |
| AI graph as design truth | A generated function graph is accepted because it is connected or plausible. | Recover claims and bearers, challenge physical and interface dependencies, and qualify the generator and evidence. |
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
transmission, and joining conditions in §4.1.1; use the fuller ESD when a systematic flow representation is
needed. SYSE.5 makes representation conditional and carries the construction into alternative allocations,
obtaining arrangements, evidence limits, and local return. Compared with developing one ESD arrangement,
that adds comparison and realization work. The gain is that the next decision can distinguish
different ways of obtaining the effect and any dependency that still needs support. The heat-pump case supports
this conditional reasoning; it establishes neither measured effort savings nor general superiority.

For a compatible quantified problem, [Rosenthal, Heesch, and Niggemann (2026),
§§3–5](https://doi.org/10.1017/pds.2026.10437) offers a serious numerical-planning alternative.
The cited formulation is linear; inherently nonlinear couplings such as pump or fan flow losses fall outside
it. Before choosing the method, check that the relations needed for the decision fit this boundary. For an
unsupported relation, justify a linear approximation for a stated operating range and error tolerance, with
evidence adequate for the intended decision, or use another Method with its own applicability and evidence
limits. Otherwise leave the affected quantitative conclusion unsupported.
**Adapt** the cited method's explicit states, goal conditions, and admissible quantitative transformations for the optional
automated branch in §4.1.1. Its two cases demonstrate model-level consistency, with results dependent on the
specified problem and search; they do not qualify this plant or every realization. Preparing that model costs
work. Prefer the branch when its consistency checks or search can change the decision and the requisite model
can be supplied. **Reject** making that formalization a prerequisite for every early alternative: unresolved
operating concepts may first need the joint reasoning and specialist inquiry described here. This choice
accepts less automatic assurance in exchange for useful conditional development with incomplete inputs.

The constructive connection and its realization/decision use are this pattern's authored synthesis. The
sources below support particular premises and limits, with their dispositions stated at that scope.

| Source line and role | Use here | Epistemic boundary |
| --- | --- | --- |
| [Eisenbart, Gericke, and Blessing 2017, §4.7](https://doi.org/10.1007/s00163-016-0242-3): evidence against a single function-model purpose | **Adopt** the distinction among modeling purposes and connected function/solution reasoning; §4.1.1 chooses representation for the consequential relation. | The ten-company exploration reports heterogeneous practice and collaboration gains; it does not establish controlled general effectiveness or one best notation. |
| [She, Belanger, and Bartels 2024, Abstract and §5](https://doi.org/10.1007/s00163-024-00434-w): bounded decomposition and metric alternative | **Adapt** exploratory decomposition as a way to generate candidates; **reject** a decomposition metric as sufficient grounds for selecting a bearer organization in steps 3 and 9. | The preliminary metrics, simple examples and subjective benchmark leave semantic coverage and its cost material. Decomposition quality alone does not decide the engineering consequences. |
| [Monetti, Lundström, and Maffei 2025](https://doi.org/10.1080/21693277.2025.2566066) and [Grønvald et al. 2026, §§4–5](https://link.springer.com/article/10.1007/s11740-025-01412-4): assembly consequences and evidence of data limits | **Adapt** early assembly consideration and **adopt** explicit economic/data limits in steps 8–9. | The bounded assembly and company evidence does not establish general modularity benefit, cost reduction, substitutability, or Method dominance. |
| [Haddad and Seibel 2025, §§3.3–4.2 and §5](https://doi.org/10.1017/pds.2025.10205) | Supports AI-assisted generation and iterative refinement of candidate function structures. | In the automated graph evaluation of 50 products, GPT-4o + MCTS-FD produced 42% of outputs without errors detected by the study's semantic/structural checks and 72% without disconnected components. The graduate-student comparison was a separate qualitative study. Non-functional requirements, domain interdependencies, physical effects, and principal solutions remained outside the demonstrated result. These graph metrics support the bounded generation use; project correctness, bearer feasibility, and architecture selection require project evidence. |
| [Jones (2025), *Common Cause Failures Dominate and Defeat Redundancy*](https://ntrs.nasa.gov/citations/20240013164) | **Adopt** the check for shared support in redundant arrangements. Trace which paths a common loss would disable and what service would remain through the required interval. | Sharing a resource identifies a possible common dependency. The project determines whether its loss is in scope and which other paths or reserves are available. |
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
