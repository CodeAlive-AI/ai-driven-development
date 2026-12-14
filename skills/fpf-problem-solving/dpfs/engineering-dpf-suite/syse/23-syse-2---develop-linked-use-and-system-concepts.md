## SYSE.2 - Develop Linked Use and System Concepts

> **Status:** Stable

### SYSE.2:1 - Problem frame

Use this pattern when a project has selected an actual System, retained an intended System referent, or bounded
another engineering subject, but the proposed concept cannot yet be defended through concrete use. The team may
have, for example, an internal block diagram, requirement set, component list, product concept, or preferred
technical solution while phrases such as *environment*, *suprasystem*, *using system*, *Concept of Operations*, *use case*,
*scenario*, *requirement*, or *user story* stand in for several Systems, intended System referents, conditions,
relations, and effects. A compatible `SYSE.16` use-context account supplies decision-relevant operational
structures, neighbours, conditions, and outside changes. A compatible `SYSE.17` affected-system account supplies
qualified consequence claims and identifies any bearers whose identity or existence remains unresolved. Use the claims that apply to this decision.

Develop a **linked use-and-system concept proposal**. What change would help the user in a particular situation? How could the proposed System bring that change about? Give the grounds for each prediction and identify any uncertainty that could change the decision. One or more descriptions can carry these claims.

Start by linking a consequential use claim to the candidate concept. For a decision about that use, the connection may be a complete answer. When the concept promises several effects, determine whether the same arrangement must provide them separately, under a choice of modes or together. Retain any distinction in operating history, configuration or available action that could change that conclusion.

For example, a pump can pass a component test while its discharge worsens downstream flooding. A planning application can run successfully with data too old to support production decisions. A retrofit suitable for an empty building may be impossible to carry out while the building is occupied. Each case calls for tracing the proposed contribution through to its use.

The payoff is a revisable account that keeps outside use connected to the concept for the selected subject.
Evidence about use can change that concept, while architecture and realization findings can change the use,
boundary, or affected-System claims.

Use this pattern while a concrete use claim and a candidate System concept need to be developed together.
Use `C.30` and `C.32` when the current question is grounded architecture and candidate synthesis, `A.3.4` when
the question is whether one actual bounded change occurred, and the applicable Operations Management pattern
for continuing Work. Return to `SYSE.1` when evidence changes which System should orient the project.

When a source describes a feature, ask whose work or circumstances would change, how the System would contribute and who else could be affected. A ConOps, use case, scenario, requirements document, user story, diagram or model can supply part of that account. Recover the claims and check their grounds whatever the format.

When participants disagree about the concrete use, `SYSE.54` helps them reconstruct the events together. Which result did the recipient rely on, and when could they know it was available? If the accounts describe different practices, check which uses the proposed System will support. If a proposed change calls for a new agreement, identify the decision still needed. Reuse a sufficient scenario directly.

### SYSE.2:2 - Problem

A project-system choice does not determine the useful boundary or organization of the selected actual System or
intended referent. The same desired effect can be achieved through different actual or proposed changes—for
example, changes to the designated System, an external System, an interface, a
Work arrangement, or several sides together. A containing System may matter, but parthood must be established
directly. Use, interaction, placement, ownership, authority, affectedness, and shared environment are other
relation kinds and require their own grounds.

One-way handoffs make this worse. A supposedly complete use description is handed to concept development, then
architecture or realization discovers that the use cannot be supported. Conversely, one attractive technical
concept narrows the use description until only its successes remain visible. The recurring engineering problem
is to develop the use claims and system concepts together while preserving the distinctions needed to return a
failed claim.

### SYSE.2:3 - Forces

| Force | Tension |
| --- | --- |
| Outside effect and project boundary | Use justifies the System concept, while the useful change may cross the assumed boundary. |
| Several environment Systems and one simple story | A compact scenario helps reasoning, while one hierarchy can hide non-nested participants and affected Systems. |
| Function and feasible bearer | The functioning needed for a proposed use guides concept development, while a function word or diagram does not supply a bearer. |
| Working descriptions and physical grounding | Models and scenarios keep claims inspectable, while their form does not establish use, transformation, architecture, or evidence. |
| Early usefulness and completeness | One linked claim can expose the next question, while a comprehensive form can add work that does not change that question. |
| Continuing revision and decision stability | Use and concept claims must change with evidence, while each downstream architecture question needs a stated current basis. |

### SYSE.2:4 - Solution

#### SYSE.2:4.1 - Start with one decision-changing use situation

Find out who or what depends on the result. Follow the work that produces it and the work that uses it. Use a reliable account, observe the work or ask the participants to show you. What can the recipient do when the work succeeds? What happens when it fails? A request may name a device or feature. The work itself can reveal a different need, including one nobody has put into words. Describe a situation in which the difference would be observable. Identify what the parties have already agreed, who has undertaken what and which rules apply to this use.

Take the immediate engineering subject and its receiving purpose from the project-system choice account, or identify that bounded subject directly when no SoI question remains. For a creator, retain the product-use grounds while developing the creator's own use and System concepts. If that choice is
needed but no compatible `SYSE.1` account is available for the same subject and decision, use a qualified direct
source for the focus claim or record the missing project-focus result and stop only the linked claim
it blocks. A contributor can explore a linked proposal from a provisional focus. When its use depends on
joint action, use `SYSE.1:4.4.1` to establish the common referent and contribution connections for that action,
or retain the unresolved coordination condition. For an actual System, describe an actual or possible-future
situation in which it participates. For a not-yet-present referent, keep the
intended participation in modal plan, decision or description content; do not report the intended System or
participation as actual. State:

1. the subject that relies on, uses, changes, or is affected by the proposal;
2. the direct relation by which that subject enters the use;
3. the condition or change expected;
4. the outside effect that matters to the current decision; and
5. any uncertainty that could change the concept.

Name the relying subject under the kind that applies to it. People and technical systems are familiar examples, and other kinds are admissible. State the
direct relation by which it enters the use—for example, reliance, participation, performance of Work, or affectedness.
Include affected Systems or intended System referents whenever their qualified consequence claims can change the
decision; participation in or ownership of the designated System is not required.

#### SYSE.2:4.2 - Name the subjects and direct relations hidden by environment language

Use current `SYSE.16` and `SYSE.17` results that support this use decision. For a result from another subject, configuration or interval, identify what carries over: for example, the same interface limit covers the new installation if its loads and connections remain within the qualified range. Recover the subjects and direct relations needed for any claim still open. Use `SYSE.16` when the decision needs several operational structures or a co-change boundary, and
`SYSE.17` when it needs active discovery of consequence-bearing Systems. A neighbouring System may matter, for
example, through constructive parthood, placement, interface, interaction, causal participation, use,
transformation, collection membership, assignment, ownership, permission, authority, or affectedness. Distinguish
supported actual relations from those proposed for this use. Apply the FPF pattern that defines or constrains each claim.

Use `A.1.SCR` when the System status of a proposed participant or containing whole is unresolved. Use `A.22`
when the current question selects an organization among independently identified constituents and obtaining
relations for a named use. Keep several non-nested structures when one decomposition would hide a relevant
claim—for example, an interaction, control relation, affected System, or source-return condition.

Authority constrains who may change a System; it does not draw the System boundary. Ownership can matter to a
decision without establishing containment. A containing whole matters when its actual or proposed proper-part
relations and their consequences for the whole change the use or concept. Distinguish supported actual relations from
proposed relations and qualified predictions; a future whole need not already exist for its proposed
arrangement to affect the concept.

#### SYSE.2:4.3 - Develop the use claim and candidate system concept together

Ask what contribution from the system could change that outcome. Work back from the point of use to what has to arrive there, when and under which conditions. Then ask what could provide it. Try varying the provider, the path to the recipient or the time at which the contribution is made. These give different proposals whenever they change what reaches the recipient or what it takes to deliver it.

For each proposal, distinguish two predictions. If the contribution reaches the recipient as intended, how would that change what they can do? Can this arrangement actually deliver it? Identify an observation or calculation that could change each answer. Write the linked claims in terms the participants can check.

When the proposed System is unavailable, you may still be able to check the first prediction. Find a comparable occasion when the recipient obtained the contribution another way, or arrange a representative exercise. Match the properties the recipient depends on, including timing. Compare what the recipient can do with and without the contribution. If the substitute also supplies expert judgement or extra time, would the benefit persist without that help?

Trace how the proposed System would deliver its contribution in those circumstances. Which System supplies each part of the contribution and what has to happen for the recipient to use it? A result arriving too late can defeat this arrangement even when receiving it in time would help. If the intended contribution arrives in full and the difficulty persists, reconsider what would help. If delivery failed, the question of usefulness may still be open. An existing observation can answer both questions when it covers both the delivery and its use.

```text
Linked use-and-system concept proposal:
  concrete use claim:
  candidate system-concept claim:
  what could change either prediction, and how to tell:
  decision the linked concept supports, including an architecture question if one remains:
  reopen condition:
```

Use any readable form for this content. The use claim names participating or affected Systems,
conditions, expected transformations or behavior, and outside effects only as far as the current decision
needs. The system-concept claim names what the proposed concept needs—for example, a boundary, functioning,
interface, resource, constraint, or placement—while leaving full architecture selection open.

When an available construction starts the inquiry, ask who could use it, in what situation, and for what
outside effect. Follow one consequential behaviour path from the triggering change through the participating
Systems to that effect. Try the condition most likely to defeat the proposal. Use the resulting success or
failure to revise the functioning, bearer, interface or use claim that made the difference. Expand the path
only when another condition could change the concept.

When the same proposal is meant to deliver several results together, follow what happens to the others as the System delivers each one. Try the case in which one use leaves the least time, capacity or freedom for another. If that case can occur, what can the operator still do? A response that protects one recipient may change what another can be offered. Compare changing the design with revising the offer. Return any change in an agreed promise to the parties entitled to decide.

Use `A.6.F` when function-like wording carries a claim. Name the required functioning and its proposed bearer.
Any remaining question—for example, about function, capability, Method, Work, module, interface, evidence, or
architecture—stays under the pattern that defines or constrains it. Use `A.6.M` only when a module or interface claim is
current. If no feasible bearer can provide the contribution, reconsider the arrangement. If delivering it would still leave the recipient unable to do the work, reconsider the contribution itself. Repeat the affected predictions and checks. Where an agreed condition remains out of reach, report the conflict to those entitled to change the terms before treating a different target as acceptable.

To report an actual transformation under `A.3.4`, identify the continuing subject and its boundaries. Establish what happened before, during and after the change and how you know it was the same subject throughout. A prediction, an undertaking to make the change and a simulated outcome each call for different evidence. For a claim about the actual System, obtain evidence about that System.

A functional or transformation-flow description of relevant environment structure can support the linked
proposal by showing selected functioning or flow relations for a named use. The proposal also states which use situation matters, which Systems participate or are affected, which outside
effect changes the decision, which candidate System concept is being considered, and any uncertainty that matters to the decision.
Model only the environment structure needed by those claims.

#### SYSE.2:4.4 - Compare changes on either side of the boundary

Develop alternatives when changing a different subject would change the engineering answer. Compare, for
example:

- an actual or proposed change to the designated System;
- a change to an external System or operating arrangement;
- a changed interface, placement, or resource relation; or
- coordinated changes on several sides.

Use a compatible `SYSE.8` provider-arrangement account when its supported claims
or design constraints change the use, candidate System or intended referent, boundary, interfaces, realization
needs, or evidence. Without a compatible current
`SYSE.8` account, use a qualified direct source for the needed provider-arrangement claim or record the missing
result and stop only the linked claim it blocks. Either account
may need revision when a shared claim changes; that dependency does not prescribe the order of engineering Work.
Obtain other decision-changing results from the specialist practice that owns them—for example, organization
change, Operations Management, Platform Engineering, Governance, safety, security, ethics, law, or finance. Keep each result claim linked to the
use or concept claim that depends on it.

For example, when source material names a product-service system, digital twin, digital thread, MBSE, PDM, PLM,
eXperience platform, or Multi-D arrangement, recover the actual contribution before using the umbrella term. A
concrete contribution—for example, a maintained model, configuration relation, simulation, observation return,
integration capability, or change decision—can enter the linked proposal through its direct claim. The umbrella
name alone does not decide whether this pattern, architecturing, realization, assurance, or a specialist practice
is the next use.

#### SYSE.2:4.5 - Expand only when another claim can change the candidate

Start with the linked use and concept claims needed for the receiving decision and the uncertainties that matter to it. A single pair may suffice.
Reuse an adequate scenario or use-case slice as the proposal: retain its compatible use and concept claims and
add only the missing relation, consequence or uncertainty needed for this decision. The progressive-slice
comparison in §11 helps choose when to continue toward implemented, tested behaviour.

Expand when further content could change the candidate. Examples include
another use situation, load, failure, participant, affected System, harm,
benefit or representation. Add the relevant:

- environment structures and obtaining relations;
- transformations, interactions, conditions, and effects;
- functioning, interface, placement, resource, and constraint claims;
- correspondence between a representation and the represented claims;
- alternatives, assumptions, evidence limits, and specialist returns.

If source words such as *operational system*, *system in operation*, *operations*, or *operational flow* are
current, distinguish two questions. Use this pattern for a System's participation in use and the concept that
supports it. Use Operations Management when the difficulty is managing continuing Work, queues, policies, or
flows.

#### SYSE.2:4.6 - Return the linked concept to its receiving decision and reopen from failed support

Stop when the linked proposal answers the receiving concept question or identifies the missing premise that blocks it. If architecture work must follow, supply `C.30` or `C.32` with the required functioning, operating conditions, outside effects, relevant structures and evidence limits. A sound decision to retain a concept, or to set it aside because no permitted arrangement can supply the required use, can complete the commission here.

If a use calls the shared design or permitted differences of a whole family into question, take the affected use, the proposed contribution and the reason for doubting it to `SYSE.22`. If the question is whether specific recipients may now use a configuration, carry the evidence about that configuration to `SYSE.14` with the proposed use and any terms the parties have agreed.

Use `C.30.ASV` only when a structural description and its adequacy for a selected architecture use are current.


Reopen the affected linked claims when:

- the use claim and concept claim no longer support each other;
- a candidate architecture lacks a feasible bearer or hides a harmful effect;
- realization evidence defeats an interface, resource, placement, or capability assumption;
- operating observation changes a condition or effect; or
- a specialist result changes permission, feasibility, harm, value, or the participating Work arrangement.

Return to `SYSE.1` when the failed claim changes the immediate engineering subject or the product and use grounds. Distinguish those returns: a changed local scope can preserve the product SoI.

### SYSE.2:5 - Archetypal Grounding


#### SYSE.2:5.1 - Pumping station under flood risk


This example tests whether a proposed contribution would help the intended users without shifting the loss elsewhere. In `SYSE.1` the engineer identified a proposed pumping station `PumpingStation-P1`. The station has yet to be built and downstream exposure is unresolved. The first proposal links the use and the design.

```text
use claim: during the selected flood, water in the protected area would stay below the level of concern without unacceptable harm downstream
system-concept claim: the description assigns pumping, positioning, power, control, and discharge functioning to the intended station referent
main uncertainty: downstream conditions may make the proposed discharge harmful
architecture question: which selected structures and possible bearers could support the claim
```

Start at the area to be protected. Would removing water at the proposed rate keep it below the flood level of concern? Follow the discharge to the downstream reach. Compare the flow it can take during the same flood with the flow already arriving there plus the proposed discharge. A pump test can support the station flow estimate, while the receiving reach could already be full. In that case compare delaying part of the discharge in storage with changing its destination. Check each option for both upstream flooding and downstream exposure. If the protection sought is still out of reach, state what fails and take any proposed change of protection back to the responsible parties. Use `C.30` and `C.32` to develop the candidate structures. Reopen the project-system choice if the station referent no longer supports the project decision.


#### SYSE.2:5.2 - Manufacturer's ERP-enabled planning change

This example starts with an available means. `ERP-Runtime-E3` can reschedule production after an order date changes. Could the manufacturer use the revised schedule to promise earlier delivery?

The manufacturer keeps `PlanningSystem-P1` as the intended creator being engineered; actual System identity remains unestablished. As in `SYSE.1:5.2`, the product SoIs remain the water-supply and irrigation installations in their intended uses. The planning capability must support their different orders and commitments with shared production resources. Actual person Systems `Planner-A` and `Planner-B` perform `PlanningWork-PW1`.
They use `ERP-Runtime-E3` and demand, capacity, material, and production-order records as resources and evidence.
The records are epistemes; `PlanningAPI-PA2` and the user interface are separately identified interfaces.
The common-focus exchange in `SYSE.1:5.2` has made the missing stock-information contribution visible.

The first proposal lets the software reschedule a moved order and issue a revised commitment. Who benefits from an earlier date? Suppose an installation team has a provisional booking. It can keep the slot if the manufacturer confirms delivery before the booking expires and delivers in time for installation. Check what happened on similar jobs when the planners arranged this by hand. Did the team keep the slot and complete the installation? Did the planners also have to arrange exceptional access? If access to the site was still blocked, earlier delivery alone would have been of little use.

Can the proposed planning system support that promise? Assume transport, site access and the effects on other orders have been checked. The planners still depend on current material and capacity information.

Follow the proposed behaviour. When an order needs six units, ten are recorded and available, and the
needed capacity is available, the proposed schedule has support for those constraints. Now try a failure path:
the imported record still shows ten unreserved units, but eight have since been allocated elsewhere. The moved
order needs six, while only two remain unreserved. A successful date recalculation leaves the proposed commitment
unsupported. The plan can still serve as a proposal while the planners seek current stock information.

Revise the proposed functioning. Prepare a schedule, confirm and reserve the necessary materials and capacity, and withhold the promise while their availability remains uncertain. The manufacturer could use `ERP-Runtime-E3` to propose a schedule and mark it unconfirmed. `Planner-A` would obtain the confirmations and reservations. Suppose the manufacturer authorizes `Planner-B` to make the promise once the planners have established that the manufacturer can meet the date. Giving the software that decision would need its own authorization.

This changes the proposed arrangement from software alone to the runtime working with the two planners. Check whether their organization qualifies as the intended System `PlanningSystem-P1`. A list of the participants and their records leaves their interaction open.

The resulting `C.32` question is which arrangement can support that functioning before the required commitment
time. Use `SYSE.5` to develop and compare event-fed information with reservation interfaces against provisional
software plans with human confirmation and a hold on unsupported commitments. Compare latency, available
contributions and the burden of exceptions as well as normal use. The concept now gives that comparison a
specific function, possible bearers, failure path and uncertainty; it does not select a finished architecture.

If confirmation cannot arrive in time, return to the timing claim or proposed allocation. If the required
stock-control contribution or authority cannot be obtained, hold the commitment relying on it and revisit the
affected concept claims or choice of the immediate engineering subject. Reopen the product SoI designation when its product, use or extended-enterprise agreement grounds change; a failed local arrangement or new contract alone does not make the planning creator the SoI.

The independent ERP supplier can select its software product as its own SoI on the usable supply, decision and acceptance grounds in `SYSE.1:5.2`. The manufacturer's planning project can close its agreed capability result through representative order changes and operating conditions. Software installation or an organization chart alone does not establish that capability or the existence of the composite `PlanningSystem-P1`. Its System identity, qualified capability and later product consequences require their respective evidence; local acceptance need not wait for every later product outcome.



#### SYSE.2:5.3 - Occupied building heat-pump control


This example shows how a design choice can change the service the operator can offer. For the next heating season, what reduction in electrical load could the operator sustain on request while keeping occupied rooms within range? Three contributions inform `ArchitectureDecision-AD1` for `HeatPumpPlant-HP1` with proposed `ControllerConfig-C2`.

- The use account in `SYSE.16` identifies the plant as a part of the building heating System, `BuildingHeatingSystem-BH1`. Electrical load can fall as the compressor reduces output. The effect on occupied rooms depends on heat transfer through the heating system, room losses and occupant action. Sensor delay, thermal response, insulation changes and cabinet clearance still need checking.
- The `SYSE.17` account identifies who could experience noise, loss of comfort or difficulty reaching the cabinet, and how restoring heat could change the load on the grid. The noise increase is a model prediction. Cabinet clearance, the time needed for an override and the resulting room temperatures remain open.
- Applying `SYSE.8`, the team finds that `HeatCare-7` has undertaken to supply the inspection result before the design decision. The building operator has granted access during specified windows. Remote monitoring would need a provider, communication arrangements, authority and a commitment if the operator is to rely on it.

For a given reduction and duration, which occupied room could leave the selected range first? How soon must heat reach it? Work back through the time needed to detect cooling, decide on an override and deliver heat. Compare local and remote response on that basis. Would an override restore power demand before the requested interval ends? Check what the operator could know before accepting the request. The inspection arranged before the design decision concerns the existing installation. Who would notice cooling during operation, and who could intervene in time?

```text
use claim: maintain the selected temperature range in occupied rooms. For each accepted request, also sustain the stated load reduction for its duration. Respect the limits on night noise and the space needed for maintenance.
system-concept claim: with ControllerConfig-C2, the controller would estimate how long the rooms could stay within range at reduced power, limit cycling, allow quieter operation and support a local override. Compare cabinet positions for inspection access.
main uncertainty: what the operator can establish before accepting a request, how quickly the override would work and whether it would end the reduction early. Night noise and cabinet clearance remain unmeasured. Remote monitoring is still a proposal.
architecture question: which sensors, controls, communications and equipment could deliver both results with the proposed operating arrangements?
reopen condition: new evidence changes the feasible reductions, the thermal response or the provisions for noise, access or monitoring
```

For a proposed service, identify at least one request the operator could accept on this basis. If the earliest necessary override would cut the reduction short, try a smaller reduction, a shorter interval or another means of supplying heat. Check which offers the grid company could use and how both parties would establish the reduction at the meter. If the parties have already agreed a service, establish who can change those terms. A remote option still depends on a provider with the necessary means, authority and commitment.

Keep cabinet relocation, access preparation and tests in the realization proposal and WorkPlan. Revise the linked use and System concepts if the design cannot support them together. Reconsider the product SoI under `SYSE.1` if the grounds for selecting it have changed.

### SYSE.2:6 - Biases to Watch

Two recurring biases matter here. **Representation lock-in** treats a familiar use-model form as the use itself;
recover the represented Systems, relations, conditions, and effects. **Concept lock-in** narrows use until the
preferred concept always succeeds; keep the use claim open to revision and return evidence to whichever use or concept claim it challenges.

### SYSE.2:7 - Conformance Checklist

| ID | Condition for conformance |
| --- | --- |
| `CC-SYSE2-1` | A conforming use SHALL identify the intended use or range of uses, the expected contribution to it, how the candidate System could supply that contribution and any consequential uncertainty before requesting fuller documentation. Where several uses depend on one arrangement, a conforming use SHALL identify which results have to hold together, how the arrangement could provide them and any remaining conflict. When success depends on a choice during use, state what the operator could know and still do at that time. |
| `CC-SYSE2-2` | It SHALL name the participating and affected subjects and SHALL state each decision-changing relation through the applicable FPF pattern. |
| `CC-SYSE2-3` | It SHALL distinguish parthood, placement, interaction, use, ownership, authority, and affectedness when more than one is current. |
| `CC-SYSE2-4` | Function-like wording SHALL identify the required functioning and proposed bearer through `A.6.F` before architecture use relies on it. |
| `CC-SYSE2-5` | A conforming use SHALL distinguish intended changes, predictions, commitments and simulated results from actual transformations. An actual transformation claim SHALL satisfy `A.3.4`. |
| `CC-SYSE2-6` | A conforming use SHALL distinguish a ConOps, use case, scenario, requirements document, model, diagram or other representation from the claims it presents. |
| `CC-SYSE2-7` | Conditional expansion SHALL add only information that can change the current concept, architecture question, evidence use, or return. |
| `CC-SYSE2-8` | The stop SHALL return what the use–concept connection supports for the receiving question, including any material unresolved premise. When architecture work is needed, it SHALL expose the grounded `C.30` or `C.32` question. |
| `CC-SYSE2-9` | A challenge from architecture, realization, observation or specialist evidence SHALL be applied to the use, concept or project-focus claims it affects. State which prediction it tests and which claims remain open. |

### SYSE.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Working symptom | Repair |
| --- | --- | --- |
| Environment-as-container | One box called environment, owner, or suprasystem is assumed to contain every relevant System. | Name the participating and affected Systems and the direct relation by which each changes the decision. |
| Representation lock-in | The team selects a ConOps, use-case, SysML, FAS, requirements or story format before establishing which claims the decision needs. | Start from one linked claim and choose representations only for the use they improve. |
| Concept-as-finished-architecture | An internal concept diagram is treated as the selected architecture and other structures disappear. | Return the supported use–concept link. If a structural choice remains open, use `C.30` and `C.32` for that choice. |
| Fixed outside world | External Systems and Work arrangements are treated as fixed while only the designated System or its intended design may change. | Compare actual or proposed changes to the designated System, an external System, their relations, or several subjects; obtain specialist results where needed. |
| Test-as-benefit | One component or integration test is used as proof of outside use, benefit, acceptance, or complete assurance. | State which claim the evidence can support, its conditions, and which use or concept claim remains open. |

### SYSE.2:9 - Consequences

The project can compare designs as soon as it can explain what users would obtain from each and what is still uncertain. It can revisit a particular prediction when new evidence arrives. The same comparison can cover the product, its parts and the external Systems that interact with them.

The cost is ongoing concept maintenance. A use claim, System concept and representation can diverge as new
evidence arrives. Keep each description connected to the use or concept it represents, and revise or retire it
when that connection no longer holds.

### SYSE.2:10 - Rationale

A System concept becomes useful to an engineering decision through concrete relations with other Systems and
conditions, while a chosen containing whole or representation can omit a consequential relation. Linking
use and System concepts makes the outside reason and inside proposal inspectable while leaving architecture
selection to the applicable FPF patterns.

One use claim linked to one concept claim can reveal a
missing bearer, harmful effect, or misplaced boundary. Fuller descriptions are justified by decisions they can
change, not by a prescribed documentation sequence.

### SYSE.2:11 - SoTA-Echoing

The practice question is how much use description is needed to change the concept or expose the next
architecture question. The selected approach develops a small linked proposal with progressive behavioural
detail. Existing scenarios and slices can supply that content directly.


| Current practice line | What changes in this pattern | Source and use | Adoption status |
| --- | --- | --- | --- |
| Current use-case practice starts from user goals, admits human and nonhuman participants and failure paths, and revises end-to-end slices as work proceeds. Model-based system-architecture practice connects use cases to candidate functional groupings and interfaces. | Start from a concrete use situation. As the use and the candidate System concept change, show how participants’ behaviour on success and failure paths connects the proposed use to the candidate concept. | Jacobson et al., *Use-Case 3.0: The Definitive Guide — Refreshed* (2024); Weilkiens et al., *Model-Based System Architecture*, 2nd ed. (2022). These are provider and textbook Methods, not comparative proof of one universal sequence. | **Adopt and adapt.** Use revisable slices and explicit links to candidate functioning; choose the representation form for the receiving engineering decision. |
| Agile and continuing requirements research treats models, requirements, traceability, monitoring, and compliance links as maintained parts of changing work rather than one frozen preliminary package. | The linked proposal stays revisable, and representations are chosen for the decision and maintained only while they continue to carry useful claims. | Liebel and Knauss, [*Aspects of modelling requirements in very-large agile systems engineering*](https://doi.org/10.1016/j.jss.2023.111628) (2023; [author preprint](https://arxiv.org/abs/2209.01993)), report one Ericsson case, including model-maintenance and tool trade-offs. [SYSE.19:11](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1911---sota-and-source-use) gives the distinct source scopes and references for Hernández, Moros and Nicolás (2023), Norheim et al. (2024), and Kosenkov et al. (2025): DevOps requirements management, LLM requirements tasks, and regulatory compliance. | **Adapt.** Maintain useful claims and choose representations by use; let the receiving project determine how requirements Work is organized. |
| Product-service system and servitization research treats useful offerings as configurations of products, service Work, provider and customer relations, capabilities, operations, digital support, and consequences. Reported performance is mixed and configuration-dependent. | The Solution compares actual or proposed changes to the designated System, external Systems, interfaces, and Work arrangements and asks for the specialist results that make those alternatives credible. | [Brambila-Macias, Sakao and Kowalkowski (2018)](https://doi.org/10.1017/dsj.2018.3), [Braga Junior, de Toledo and González (2020)](https://doi.org/10.4322/pmd.2019.017), [Kim (2020)](https://doi.org/10.1017/dsj.2019.30), [Brax et al. (2021)](https://doi.org/10.1108/IJOPM-08-2020-0535), [Åkesson et al. (2024)](https://doi.org/10.1108/JMTM-11-2021-0457), [Menon et al. (2024)](https://doi.org/10.1016/j.jclepro.2024.142459), and [Zhao et al. (2025)](https://doi.org/10.1016/j.jclepro.2025.146690). [SYSE.8:11](29-syse-8---develop-an-integrated-offering-and-provider-concept.md#syse811---sota-echoing) develops the bounded offering/provider comparison. | **Adapt.** Use the cross-boundary design pressure; establish each System, Work, provider relation, Method, and consequence directly in the receiving project. |

A serious alternative is a progressive use-case slice following the
[Use-Case 3.0 guide](https://www.ivarjacobson.com/files/use-case_3.0_v1.0.pdf). It starts with a user goal and can
grow from a sketch through selected normal and failure paths toward a testable increment. It need not enumerate
all scenarios before useful work starts.

Compare the two on the same moved-order facts in §5.2, including the stale stock record. A small slice for
rescheduling an order can reveal the unsupported commitment and supply a failure path that holds it.
The linked proposal should reveal the same failure. Its selected next result is the architecture question:
which functioning, people, runtime and interfaces could support a commitment under the stated conditions?
An adequate slice can supply those claims directly.

The trade-off depends on the next result. This linked proposal leaves implementation and path-specific
acceptance tests unprovided while the bearer and interface choices remain open. Progressive slice practice
supplies the route toward implemented, tested behaviour when that is needed. Neither representation earns a
general effort advantage from being called small. In the ERP case, the proposed confirmation and reservation
arrangements still need comparison, so §§4.3–4.6 return the functional and bearer question to `C.32` and
`SYSE.5`; a later testable slice can use that result.

Reopen the choice of a thin linked proposal when it appears coherent but a consequential path changes the
functioning or bearer—for example, when another order consumes the promised stock between proposal and
commitment. Add the missing path or use the progressive slice directly. Prefer an available scenario treatment
when it supplies the required architecture claims with less reconstruction or maintenance. These are selection
conditions, not evidence that one description form has superior project outcomes.

These current lines support continuing, use-led, model-linked revision in the settings examined. This pattern connects a use situation, subjects and relations, qualified consequences and a candidate concept, using compatible SYSE.16, SYSE.17 and SYSE.8 results. Relate evidence to the claim it can change. Assess transfer to another setting against the receiving use, Systems, relations and evidence.

### SYSE.2:12 - Relations

- A `SYSE.1` account can supply the immediate engineering subject, its relation to the product SoI, current reason, boundary question, alternatives and reopening condition. Use the subject of the present concept question; developing a creator's concept retains the product grounds. Return a changed local subject or product purpose to the corresponding choice.
- A compatible `SYSE.16` result supplies selected operational structures, conditions, and unsupported
  assumptions; a compatible `SYSE.17` result supplies qualified consequence claims and unresolved representation
  or protection needs; a compatible `SYSE.8` account supplies only its supported provider-arrangement claims and
  design constraints. Establish which property of each result bears on this use, including any difference of subject, configuration, horizon or evidence window. The engineering Work can occur in different orders.
- Use `A.3.4` for the identity and boundary test of an actual bounded transformation. Intended, required, and
  simulated transformations remain claims or representations until that test applies.
- Use `A.6.F` to recover the object or claim meant by function-like wording and select the direct subject
  pattern. Use `A.6.M` only when a module or interface claim is current.
- Use `A.22` for selected-structure identity in decision-relevant environment structures. Use `C.30.ASV` for
  structural-view adequacy only when a description is relied on for a selected architecture use.
- The linked use-and-system concept proposal supplies functioning, operating conditions, outside effects,
  selected environment structures, assumptions, and evidence limits to the architecture question. `C.30`
  defines grounded architecture claims and relations; `C.32` guides candidate synthesis over selected
  structures. `SYSE.5` develops the engineering functional and bearer alternatives, their allocations,
  interfaces and feasibility limits from those compatible claims.
- Architecture, realization, operation, or assurance evidence returns to the affected linked claims it can
  change. Practitioners in organization change, Operations Management, Platform Engineering, Governance, safety,
  security, ethics, law, finance, and other specialist practices keep their Methods and supply only the results
  used in the linked proposal.

### SYSE.2:End
